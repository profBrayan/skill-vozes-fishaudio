#!/usr/bin/env python3
"""skill-vozes-fishaudio — CLI único em 5 etapas.

  python voz.py isolar     --video entrada/video.mp4 --nome meu_video
  python voz.py personagens --nome meu_video
  python voz.py cortar     --nome meu_video --personagem SPEAKER_00 --slug heroi
  python voz.py clonar     --slug heroi --titulo "Voz do Herói"
  python voz.py falar      --slug heroi --texto "Olá, mundo!"

Segredos (FISH_API_KEY, HF_TOKEN) vêm do arquivo .env ou do ambiente. Nunca são gravados em saídas.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
TRABALHO = RAIZ / "trabalho"   # intermediários (ignorado pelo git)
SAIDA = RAIZ / "saida"         # resultados finais (ignorado pelo git)
LIMITE_DURO = 90.0             # regra do projeto: referência < 90 s
ALVO_PADRAO = 80.0             # margem de segurança
API = "https://api.fish.audio"


# ---------- utilidades ----------
def carregar_env():
    """Lê .env simples (CHAVE=valor) sem depender de bibliotecas."""
    arq = RAIZ / ".env"
    if not arq.exists():
        return
    for linha in arq.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#") or "=" not in linha:
            continue
        k, v = linha.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def exigir(binario, dica):
    if not shutil.which(binario):
        sys.exit(f"ERRO: '{binario}' não encontrado. {dica}")


def rodar(cmd):
    subprocess.run([str(c) for c in cmd], check=True)


def slugificar(txt):
    s = re.sub(r"[^a-z0-9_-]+", "-", txt.lower()).strip("-")
    if not s:
        sys.exit("ERRO: nome inválido (use letras, números, - ou _).")
    return s


def duracao(arq):
    exigir("ffprobe", "Instale o ffmpeg (docs/INSTALACAO.md).")
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(arq)],
        capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def chave_fish():
    carregar_env()
    k = os.environ.get("FISH_API_KEY", "").strip()
    if not k or k.startswith("cole_"):
        sys.exit("ERRO: defina FISH_API_KEY no arquivo .env (copie de .env.example).")
    return k


# ---------- etapa 1: isolar voz ----------
def cmd_isolar(a):
    exigir("ffmpeg", "Instale o ffmpeg (docs/INSTALACAO.md).")
    nome = slugificar(a.nome)
    pasta = TRABALHO / nome
    pasta.mkdir(parents=True, exist_ok=True)
    audio = pasta / "audio.wav"
    rodar(["ffmpeg", "-y", "-i", a.video, "-vn", "-ac", "2", "-ar", "44100", audio])
    # htdemucs separa em "vocals" e "no_vocals" (trilha, ruídos, efeitos)
    rodar([sys.executable, "-m", "demucs", "--two-stems=vocals", "-n", a.modelo,
           "-o", pasta / "demucs", audio])
    voc = pasta / "demucs" / a.modelo / "audio" / "vocals.wav"
    if not voc.exists():
        sys.exit(f"ERRO: Demucs não gerou {voc}")
    shutil.copy(voc, pasta / "vocals.wav")
    print(f"OK: voz isolada em {pasta / 'vocals.wav'}")


# ---------- etapa 2: descobrir personagens (vozes) ----------
def cmd_personagens(a):
    carregar_env()
    nome = slugificar(a.nome)
    pasta = TRABALHO / nome
    voc = pasta / "vocals.wav"
    if not voc.exists():
        sys.exit("ERRO: rode 'isolar' antes.")
    token = os.environ.get("HF_TOKEN", "").strip()
    if not token or token.startswith("cole_"):
        sys.exit("ERRO: defina HF_TOKEN no .env (veja docs/INSTALACAO.md) ou use "
                 "'cortar --manual' informando os trechos à mão.")
    from pyannote.audio import Pipeline
    try:
        pipe = Pipeline.from_pretrained("pyannote/speaker-diarization-3.1", token=token)
    except TypeError:
        pipe = Pipeline.from_pretrained("pyannote/speaker-diarization-3.1", use_auth_token=token)
    saida = pipe(str(voc))
    diar = getattr(saida, "speaker_diarization", saida)
    falas = [{"speaker": spk, "start": round(t.start, 2), "end": round(t.end, 2)}
             for t, _, spk in diar.itertracks(yield_label=True)]
    (pasta / "falas.json").write_text(json.dumps(falas, indent=1), encoding="utf-8")

    total = {}
    for f in falas:
        total[f["speaker"]] = total.get(f["speaker"], 0) + f["end"] - f["start"]
    prev = pasta / "previews"
    prev.mkdir(exist_ok=True)
    print("\nPersonagens detectados (ouça o preview para identificar cada um):")
    for spk, seg in sorted(total.items(), key=lambda x: -x[1]):
        melhor = max((f for f in falas if f["speaker"] == spk), key=lambda f: f["end"] - f["start"])
        ini, fim = melhor["start"], min(melhor["end"], melhor["start"] + 8)
        arq = prev / f"{spk}.wav"
        rodar(["ffmpeg", "-y", "-loglevel", "error", "-ss", ini, "-to", fim, "-i", voc, arq])
        print(f"  {spk}: {seg:6.1f}s de fala  ->  {arq}")
    print("\nPróximo passo: python voz.py cortar --nome", nome,
          "--personagem <ID acima> --slug <nome-do-personagem>")


# ---------- etapa 3: cortar só a voz do personagem (< 90 s) ----------
def sobrepoe(a, b):
    return a["start"] < b["end"] and b["start"] < a["end"]


def escolher_trechos(falas, personagem, alvo, minimo):
    """Pega falas limpas (sem outro personagem falando junto), das maiores para as menores."""
    outros = [f for f in falas if f["speaker"] != personagem]
    meus = [f for f in falas if f["speaker"] == personagem]
    limpos = [f for f in meus
              if f["end"] - f["start"] >= minimo and not any(sobrepoe(f, o) for o in outros)]
    limpos.sort(key=lambda f: f["start"] - f["end"])  # maiores primeiro
    usados, soma = [], 0.0
    for f in limpos:
        d = f["end"] - f["start"]
        if soma + d > alvo:
            d = alvo - soma
            if d < minimo:
                continue
            f = {**f, "end": f["start"] + d}
        usados.append((f["start"], f["end"]))
        soma += d
        if soma >= alvo - 0.5:
            break
    return sorted(usados)


def parse_manual(txt):
    return sorted((float(x), float(y)) for x, y in
                  (p.split("-") for p in txt.replace(" ", "").split(",") if p))


def cmd_cortar(a):
    exigir("ffmpeg", "Instale o ffmpeg (docs/INSTALACAO.md).")
    nome, slug = slugificar(a.nome), slugificar(a.slug)
    pasta = TRABALHO / nome
    voc = pasta / "vocals.wav"
    if not voc.exists():
        sys.exit("ERRO: rode 'isolar' antes.")
    alvo = min(a.alvo, LIMITE_DURO - 5)
    if a.manual:
        trechos = parse_manual(a.manual)
    else:
        if not a.personagem:
            sys.exit("ERRO: informe --personagem (ex.: SPEAKER_00) ou --manual 'ini-fim,ini-fim'.")
        falas = json.loads((pasta / "falas.json").read_text(encoding="utf-8"))
        trechos = escolher_trechos(falas, a.personagem, alvo, a.minimo)
    if not trechos:
        sys.exit("ERRO: nenhum trecho limpo encontrado. Tente --minimo menor ou --manual.")

    out = SAIDA / slug
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        lista = tmp / "lista.txt"
        linhas = []
        for i, (ini, fim) in enumerate(trechos):
            p = tmp / f"p{i:03d}.wav"
            fade = f"afade=t=in:d=0.03,afade=t=out:st={max(fim - ini - 0.03, 0):.3f}:d=0.03"
            rodar(["ffmpeg", "-y", "-loglevel", "error", "-ss", ini, "-to", fim, "-i", voc,
                   "-ac", "1", "-ar", "44100", "-af", fade, p])
            linhas.append(f"file '{p.as_posix()}'")
        lista.write_text("\n".join(linhas), encoding="utf-8")
        wav = out / "voz_referencia.wav"
        rodar(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
               "-i", lista, "-af", "loudnorm=I=-18:TP=-1.5", "-ar", "44100", "-ac", "1", wav])
    mp3 = out / "voz_referencia.mp3"
    rodar(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "192k", mp3])
    dur = duracao(wav)
    if dur >= LIMITE_DURO:
        sys.exit(f"ERRO: referência com {dur:.1f}s (limite {LIMITE_DURO}s). Reduza --alvo.")
    print(f"OK: {len(trechos)} trechos, {dur:.1f}s -> {wav} e {mp3}")
    print("Ouça o arquivo antes de clonar! Se tiver outra voz/ruído, use --manual.")


# ---------- etapa 4: clonar na Fish Audio e documentar ----------
def cmd_clonar(a):
    import requests
    slug = slugificar(a.slug)
    wav = SAIDA / slug / "voz_referencia.wav"
    if not wav.exists():
        sys.exit("ERRO: rode 'cortar' antes.")
    if duracao(wav) >= LIMITE_DURO:
        sys.exit("ERRO: referência passa de 90 s.")
    if not a.confirmo_direitos:
        sys.exit("ERRO: confirme que tem direito/autorização de usar esta voz: --confirmo-direitos "
                 "(leia docs/ETICA_E_LEGAL.md).")
    chave = chave_fish()
    with open(wav, "rb") as f:
        r = requests.post(
            f"{API}/model",
            headers={"Authorization": f"Bearer {chave}"},
            data={"type": "tts", "title": a.titulo, "train_mode": "fast",
                  "visibility": "private", "enhance_audio_quality": "true"},
            files=[("voices", (wav.name, f, "audio/wav"))],
            timeout=300)
    if r.status_code >= 300:
        sys.exit(f"ERRO {r.status_code} da Fish Audio: {r.text[:300]}")
    vid = r.json().get("_id")
    if not vid:
        sys.exit(f"ERRO: resposta sem _id: {r.text[:300]}")
    (SAIDA / slug / "voz.json").write_text(
        json.dumps(
            {
                "titulo": a.titulo,
                "reference_id": vid,
                "_aviso": "Arquivo privado: contem o identificador da voz. Nao publique nem compartilhe sem necessidade.",
            },
            indent=1,
            ensure_ascii=False,
        ),
        encoding="utf-8")
    modelo = (RAIZ / "templates" / "VOZ.md").read_text(encoding="utf-8")
    doc = (modelo.replace("{{TITULO}}", a.titulo).replace("{{SLUG}}", slug)
           .replace("{{REFERENCE_ID}}", vid))
    (SAIDA / slug / "VOZ.md").write_text(doc, encoding="utf-8")
    print(f"OK: voz criada. reference_id = {vid}\nDocumento: {SAIDA / slug / 'VOZ.md'}")


# ---------- etapa 5: gerar fala com a voz clonada ----------
def cmd_falar(a):
    import requests
    slug = slugificar(a.slug)
    cfg = SAIDA / slug / "voz.json"
    if not cfg.exists():
        sys.exit("ERRO: rode 'clonar' antes.")
    vid = json.loads(cfg.read_text(encoding="utf-8"))["reference_id"]
    chave = chave_fish()
    r = requests.post(
        f"{API}/v1/tts",
        headers={"Authorization": f"Bearer {chave}", "model": a.modelo},
        json={"text": a.texto, "reference_id": vid, "format": "mp3"},
        timeout=300)
    if r.status_code >= 300:
        sys.exit(f"ERRO {r.status_code} da Fish Audio: {r.text[:300]}")
    destino = Path(a.saida) if a.saida else SAIDA / slug / "fala.mp3"
    destino.write_bytes(r.content)
    print(f"OK: {destino}")


# ---------- CLI ----------
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("isolar", help="Demucs: remove trilha, ruídos e efeitos")
    s.add_argument("--video", required=True)
    s.add_argument("--nome", required=True, help="nome curto do projeto")
    s.add_argument("--modelo", default="htdemucs")
    s.set_defaults(f=cmd_isolar)

    s = sp.add_parser("personagens", help="Lista as vozes (personagens) com preview")
    s.add_argument("--nome", required=True)
    s.set_defaults(f=cmd_personagens)

    s = sp.add_parser("cortar", help="Monta a referência (< 90 s) do personagem")
    s.add_argument("--nome", required=True)
    s.add_argument("--slug", required=True, help="nome do personagem (pasta de saída)")
    s.add_argument("--personagem", help="ex.: SPEAKER_00")
    s.add_argument("--manual", help="trechos em segundos: '12.5-18,40-52'")
    s.add_argument("--alvo", type=float, default=ALVO_PADRAO)
    s.add_argument("--minimo", type=float, default=1.5)
    s.set_defaults(f=cmd_cortar)

    s = sp.add_parser("clonar", help="Cria a voz na Fish Audio e gera VOZ.md")
    s.add_argument("--slug", required=True)
    s.add_argument("--titulo", required=True)
    s.add_argument("--confirmo-direitos", action="store_true")
    s.set_defaults(f=cmd_clonar)

    s = sp.add_parser("falar", help="Gera áudio com a voz clonada")
    s.add_argument("--slug", required=True)
    s.add_argument("--texto", required=True)
    s.add_argument("--modelo", default="s1")
    s.add_argument("--saida")
    s.set_defaults(f=cmd_falar)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
