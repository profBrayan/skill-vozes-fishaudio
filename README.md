# skill-vozes-fishaudio

Transforma a fala de **um personagem de um vídeo** em uma **voz clonada** na [Fish Audio](https://fish.audio),
pronta para gerar novas falas.

```
vídeo ──► Demucs (só a voz) ──► escolher personagem ──► cortes (< 90 s) ──► áudio de referência
                                                                    │
                                          Fish Audio (clonar) ◄─────┘
                                                  │
                                    VOZ.md (ID da voz + onde está a chave)
```

## O que você recebe no final

Em `saida/<personagem>/`:

| Arquivo | Para quê |
|---|---|
| `voz_referencia.wav` / `.mp3` | Áudio limpo do personagem, **menos de 90 s** |
| `VOZ.md` | Documento com o **ID da voz** e o **nome/local da chave de API** |
| `voz.json` | Mesmo ID, em formato para programas |
| `fala.mp3` | Fala gerada com a voz clonada (etapa opcional) |

> A **chave de API nunca é escrita** em arquivos de saída. Fica só no `.env` (ignorado pelo Git).

## Passo a passo (resumo)

1. Instale as dependências → [docs/INSTALACAO.md](docs/INSTALACAO.md)
2. Crie sua conta e chave na Fish Audio → [docs/FISH_AUDIO.md](docs/FISH_AUDIO.md)
3. `cp .env.example .env` e preencha `FISH_API_KEY` (e `HF_TOKEN` para detectar personagens)
4. Coloque o vídeo em `entrada/` e rode:

```bash
python voz.py isolar      --video entrada/video.mp4 --nome meu_video
python voz.py personagens --nome meu_video            # lista vozes + previews para ouvir
python voz.py cortar      --nome meu_video --personagem SPEAKER_00 --slug heroi
python voz.py clonar      --slug heroi --titulo "Voz do Herói" --confirmo-direitos
python voz.py falar       --slug heroi --texto "Olá, eu sou o herói."
```

Sem `HF_TOKEN`? Use cortes manuais: `cortar --manual "12.5-18,40-52" --slug heroi`.

## 💳 Recursos pagos

| Recurso | Pago? | Observação |
|---|---|---|
| Demucs, ffmpeg, pyannote | Não | Gratuitos, rodam no seu computador |
| **API da Fish Audio** (clonar e gerar voz via código) | **Sim**, por consumo | Exige créditos na conta |
| **Gerar voz na plataforma** (site, sem código) | **Sim**, assinatura | Plano com geração de voz |

Detalhes e como não ter surpresa na fatura: [docs/CUSTOS.md](docs/CUSTOS.md).

## Segurança e ética (leia antes)

- Segredos só no `.env`. Veja [SECURITY.md](SECURITY.md).
- Clone apenas vozes que você **tem direito de usar**. Veja [docs/ETICA_E_LEGAL.md](docs/ETICA_E_LEGAL.md).

## Para IAs / agentes

Leia [AGENTS.md](AGENTS.md) e a skill em [skills/vozes-fishaudio/SKILL.md](skills/vozes-fishaudio/SKILL.md).

## Estrutura

```
skill-vozes-fishaudio/
├── README.md            # visão geral (humanos)
├── AGENTS.md            # instruções para IAs
├── SECURITY.md          # política de segredos
├── voz.py               # CLI das 5 etapas
├── requirements.txt
├── .env.example         # modelo de segredos (sem valores reais)
├── skills/vozes-fishaudio/SKILL.md
├── templates/VOZ.md     # modelo do documento de saída
├── docs/                # instalação, Fish Audio, custos, ética, boas práticas
├── entrada/             # seus vídeos (ignorado pelo Git)
├── trabalho/            # arquivos intermediários (ignorado)
└── saida/               # resultados (ignorado)
```
