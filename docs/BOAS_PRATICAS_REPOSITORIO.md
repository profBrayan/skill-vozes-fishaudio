# Boas práticas aplicadas neste repositório

Referência para criar repositórios de "skills" que IAs e leigos consigam seguir sozinhos.

## Nome
- `skill-<assunto>-<ferramenta>`, minúsculo, hífens, sem acentos/espaços: `skill-vozes-fishaudio`.
- Diz o que faz (vozes) e com o quê (fishaudio); fácil de achar e de citar em comandos.

## Estrutura
| Item | Por quê |
|---|---|
| `README.md` | Porta de entrada para humanos: o que é, resultado, passo a passo, custos |
| `AGENTS.md` | Padrão aberto lido por vários agentes de IA: regras, fluxo, limites |
| `skills/<nome>/SKILL.md` | Skill com frontmatter (`name`, `description` clara de *quando usar*) |
| `SECURITY.md` | Política de segredos e resposta a vazamento |
| `docs/` | Detalhes (instalação, custos, ética) sem inflar o README |
| `templates/` | Modelos dos documentos gerados |
| `.env.example` | Mostra quais segredos existem, sem valores |
| `.gitignore` | Bloqueia `.env`, mídia, saídas |
| `requirements.txt` | Dependências reproduzíveis |

## Para a IA conseguir agir sozinha
- Fluxo em **tabela numerada**, com comando exato e resultado esperado de cada passo.
- Pontos em que **deve perguntar ao humano** marcados explicitamente.
- Regras proibitivas curtas e no topo ("nunca imprimir chaves").
- Erros comuns com solução.
- Comandos idempotentes e com mensagens de erro claras (`ERRO: ...` + o que fazer).

## Para o leigo
- Linguagem simples, sem pressupor terminal avançado; instalação por SO.
- Aviso claro de **custos** antes do primeiro comando que gasta dinheiro.
- Previews de áudio para decidir sem entender de áudio.

## Segurança
- O código pode ser público porque **nenhum dado pessoal ou segredo** vive nele: vídeos, vozes e chaves ficam só na máquina do usuário.
- Segredos só em `.env`; chave de uso exclusivo; limite de gasto; nada de segredo em saída/log.
- Proteja a branch principal e ative *secret scanning* / *push protection* no GitHub (Settings → Code security).
- Mídia fora do Git (use armazenamento próprio).

## Checklist antes de tornar público
- [x] Nenhum segredo, e-mail, caminho local ou nome pessoal em arquivos **nem no histórico** (`git log -p` / varredura)
- [x] `.env.example` sem valores reais; `.gitignore` cobrindo `.env`, mídia e saídas
- [x] Commits com e-mail `noreply` do GitHub
- [x] `LICENSE`, `README`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`
- [x] Modelos de issue/PR que alertam para não colar segredos
- [x] Aviso de ética/direitos sobre vozes
- [ ] Ativar *secret scanning* + *push protection* e proteção da branch `main`
- [ ] Revogar qualquer chave que alguma vez tenha sido usada em testes
