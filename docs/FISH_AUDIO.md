# Fish Audio — conta, chave e ID da voz

Documentação oficial: https://docs.fish.audio

## 1. Criar conta e chave de API
1. Acesse https://fish.audio e crie uma conta.
2. Adicione créditos (API) e/ou assine um plano (site) — veja [CUSTOS.md](CUSTOS.md).
3. Vá em **API Keys**, crie uma chave com nome `skill-vozes-fishaudio` e copie.
4. Cole no `.env`: `FISH_API_KEY=sua_chave` (o `.env` nunca vai para o Git).

## 2. O que este repositório chama
| Ação | Requisição |
|---|---|
| Clonar voz | `POST https://api.fish.audio/model` (multipart: `type=tts`, `title`, `train_mode=fast`, `visibility=private`, `voices=<áudio>`) |
| Gerar fala | `POST https://api.fish.audio/v1/tts` (JSON: `text`, `reference_id`, `format`; header `model`) |
| Autenticação | Header `Authorization: Bearer <FISH_API_KEY>` |

A resposta do clone traz `_id`: é o **ID da voz** (`reference_id`) gravado em `saida/<slug>/VOZ.md`.

## 3. Boa referência de voz
- Uma só pessoa falando, sem música/efeitos (Demucs cuida disso).
- Entre ~10 e 90 s de fala limpa; mais não melhora muito e passa do nosso limite.
- Emoção e ritmo variados ajudam; evite trechos com gritos distorcidos ou sussurros.

## 4. Usar a voz depois
- Código: `python voz.py falar --slug <personagem> --texto "..."`
- Site: fish.audio → minhas vozes → selecionar → gerar (plano pago).
