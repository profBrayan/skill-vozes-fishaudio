---
name: vozes-fishaudio
description: Clona a voz de um personagem de um vídeo na Fish Audio. Isola a voz com Demucs (remove trilha, ruído e efeitos), deixa o usuário escolher o personagem, corta uma referência com menos de 90 s e gera um VOZ.md com o ID da voz e onde fica a chave de API. Use quando o usuário pedir para clonar/extrair/usar a voz de um personagem de vídeo, ou gerar fala com a voz dele.
---

# Skill: vozes-fishaudio

Execute a partir da raiz do repositório. Leia `AGENTS.md` primeiro (regras de segurança e custos).

## Quando usar
- "Quero a voz do personagem X do vídeo Y"
- "Clone a voz desse vídeo na Fish Audio"
- "Gere uma fala com a voz que já clonamos" (pule para a etapa 5)

## Pré-requisitos (verifique antes)
1. `ffmpeg -version` e `python -m demucs -h` funcionam; senão, siga `docs/INSTALACAO.md`.
2. `.env` existe com `FISH_API_KEY` (e `HF_TOKEN` para detectar personagens). Teste só a presença, sem exibir valores.
3. O usuário sabe que API e plano são **pagos** (`docs/CUSTOS.md`).

## Passos
1. `python voz.py isolar --video <arquivo> --nome <projeto>`
2. `python voz.py personagens --nome <projeto>` → peça ao usuário para ouvir `trabalho/<projeto>/previews/*.wav` e escolher.
3. `python voz.py cortar --nome <projeto> --personagem <SPEAKER_xx> --slug <personagem>` → peça para ouvir `saida/<personagem>/voz_referencia.wav`.
   Alternativa sem HF_TOKEN: `--manual "ini-fim,ini-fim"`.
4. Pergunte sobre direitos de uso da voz; então `python voz.py clonar --slug <personagem> --titulo "<nome>" --confirmo-direitos`.
5. `python voz.py falar --slug <personagem> --texto "<texto>"`

## Entrega
Informe ao usuário o caminho de `saida/<personagem>/VOZ.md` e resuma: ID da voz, nome da variável da chave
(nunca o valor) e como gerar fala (API ou site com plano pago).

## Não faça
- Expor chaves; commitar `.env`, mídia ou `saida/`; passar de 90 s; clonar sem confirmação de direitos.
