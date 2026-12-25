# Segurança

## Segredos

| Segredo | Para quê | Onde guardar |
|---|---|---|
| `FISH_API_KEY` | Clonar e gerar voz (gera custo!) | `.env` local |
| `HF_TOKEN` | Baixar o modelo de detecção de personagens (Hugging Face) | `.env` local |

Regras:
1. `.env` está no `.gitignore`. **Nunca** use `git add -f .env`.
2. Só `.env.example` (sem valores reais) vai para o Git.
3. Chaves não aparecem em `VOZ.md`, `voz.json`, logs nem mensagens de commit.
4. Use uma chave **exclusiva** para este projeto, para poder revogá-la sem afetar outros.
5. Defina um **limite de gasto/alerta** na conta da Fish Audio, se disponível.
6. Em equipe/CI, use gerenciador de segredos (GitHub Secrets, Infisical etc.), não arquivos.

## Se uma chave vazou

1. Revogue/gere nova chave no painel da Fish Audio (ou Hugging Face) **imediatamente**.
2. Remova do histórico (`git filter-repo`) e force o push; trate a chave antiga como comprometida mesmo assim.
3. Confira o consumo na conta.

## Dados sensíveis

Vídeos e vozes são dados pessoais (voz é dado biométrico pela LGPD). `entrada/`, `trabalho/` e `saida/` ficam
fora do Git (`.gitignore`). Nunca os envie em issues ou pull requests, mesmo com o repositório público.

O identificador da voz gravado em `VOZ.md` e `voz.json` não é uma credencial,
mas é informação privada da conta. Não publique nem compartilhe esses arquivos
sem necessidade.

## Dependências e modelos externos

- Instale em ambiente virtual isolado, a partir do índice oficial padrão do
  `pip`, usando as faixas com teto de `requirements.txt`.
- `torch` e `torchaudio` devem permanecer na mesma série menor. Subir versão
  exige testar isolar, detectar personagens, cortar, clonar e falar.
- Modelos baixados no uso: `htdemucs` pela biblioteca Demucs e
  `pyannote/speaker-diarization-3.1` com `pyannote/segmentation-3.0` pelo
  Hugging Face. Confira o nome exato na origem oficial e não baixe modelo de
  link de terceiro.
- Token do Hugging Face somente de leitura, guardado no `.env` local.

## Reportar problema

Vulnerabilidades: use *Security → Report a vulnerability* do GitHub (relato privado). Demais problemas: abra uma issue **sem** incluir chaves ou trechos de `.env`.
