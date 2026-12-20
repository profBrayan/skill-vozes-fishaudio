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

## Reportar problema

Vulnerabilidades: use *Security → Report a vulnerability* do GitHub (relato privado). Demais problemas: abra uma issue **sem** incluir chaves ou trechos de `.env`.
