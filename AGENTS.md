# AGENTS.md — instruções para IAs

Este repositório guia **usuários leigos** a clonar a voz de um personagem de vídeo na Fish Audio.
Se você é uma IA (Claude Code, Codex, Cursor, etc.), conduza o usuário passo a passo, em português do Brasil,
sem jargão, e **execute os comandos por ele quando tiver permissão**.

## Regras inegociáveis

1. **Nunca** escreva, imprima, comite ou registre em log o valor de `FISH_API_KEY` ou `HF_TOKEN`.
   Só o *nome* da variável pode aparecer em documentos.
2. **Nunca** leia `.env` em voz alta nem cole seu conteúdo na conversa. Para checar se existe, teste só a presença.
3. A referência de voz deve ter **menos de 90 s** (`voz.py` já bloqueia). Alvo padrão: 80 s.
4. **Antes de clonar**, pergunte: "Você tem direito/autorização para usar esta voz?" Só use
   `--confirmo-direitos` depois de uma resposta afirmativa explícita. Veja `docs/ETICA_E_LEGAL.md`.
5. **Avise sobre custos** antes de chamar a API (`clonar` e `falar` consomem créditos). Veja `docs/CUSTOS.md`.
6. Não faça push de `entrada/`, `trabalho/`, `saida/`, `.env` (já no `.gitignore`).
7. Se algo falhar, mostre o erro, explique em linguagem simples e proponha a correção. Não invente endpoints.

## Fluxo

| # | Comando | Resultado | Confirmar com o usuário |
|---|---|---|---|
| 0 | checar `ffmpeg`, `python -m demucs`, `.env` | ambiente pronto | — |
| 1 | `python voz.py isolar --video ... --nome X` | `trabalho/X/vocals.wav` | caminho do vídeo |
| 2 | `python voz.py personagens --nome X` | previews em `trabalho/X/previews/` | **qual SPEAKER é o personagem** (peça para ouvir) |
| 3 | `python voz.py cortar --nome X --personagem S --slug Y` | `saida/Y/voz_referencia.wav` (< 90 s) | ouvir o resultado; se tiver outra voz, usar `--manual` |
| 4 | `python voz.py clonar --slug Y --titulo ... --confirmo-direitos` | `saida/Y/VOZ.md` com o ID | direitos + custo |
| 5 | `python voz.py falar --slug Y --texto ...` | `saida/Y/fala.mp3` | texto (cobra por caractere) |

## Escolha do personagem (etapa 2)

A diarização (pyannote) usa rótulos genéricos (`SPEAKER_00`...). **Você não sabe qual é o personagem.**
Peça ao usuário para ouvir os previews e dizer qual é. Sem `HF_TOKEN`, peça os minutos/segundos em que o
personagem fala sozinho e use `--manual "ini-fim,ini-fim"`.

## Saída esperada

`saida/<slug>/VOZ.md` contendo: ID da voz (`reference_id`), nome da variável da chave (`FISH_API_KEY`),
onde obtê-la e como usar. Gerado a partir de `templates/VOZ.md`. Não altere a regra de não gravar a chave.

## Limites conhecidos

- Demucs separa voz de música/efeitos, mas não remove outras vozes: a etapa 3 descarta trechos com fala sobreposta.
- Endpoints/modelos da Fish Audio podem mudar. Confira https://docs.fish.audio antes de alterar `voz.py`.
- Preços mudam: nunca afirme valores; remeta a https://fish.audio/pricing.

## Convenções do repositório

- Código e docs em português do Brasil; identificadores técnicos em inglês quando padrão.
- Uma responsabilidade por subcomando em `voz.py`. Sem dependências novas sem necessidade.
- Commits pequenos e descritivos. Nunca versionar mídia nem segredos.
