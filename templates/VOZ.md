# Voz: {{TITULO}}

> Documento gerado por `skill-vozes-fishaudio`. **Não contém a chave de API** (de propósito).
>
> **Documento privado:** ele contém o identificador da voz. Não é uma credencial,
> mas não publique nem compartilhe este arquivo ou o `voz.json` sem necessidade.

## Identificação da voz

| Campo | Valor |
|---|---|
| Nome | {{TITULO}} |
| Pasta (slug) | `{{SLUG}}` |
| **ID da voz (`reference_id`)** | `{{REFERENCE_ID}}` |
| Plataforma | Fish Audio (https://fish.audio) |
| Visibilidade | privada |

O ID da voz **não é uma credencial** e só funciona com a conta que o criou (voz privada),
mas deve ser tratado como informação privada da sua conta.

## Chave de API

| Campo | Valor |
|---|---|
| Nome da variável | `FISH_API_KEY` |
| Onde fica | arquivo `.env` local (nunca no Git) ou gerenciador de segredos |
| Como obter | https://fish.audio → Conta → API Keys → criar chave |
| Valor | **NUNCA escrever aqui** |

## Como usar

**Pelo repositório:**
```
python voz.py falar --slug {{SLUG}} --texto "Seu texto aqui"
```

**Pela API (curl):**
```
curl -X POST https://api.fish.audio/v1/tts \
  -H "Authorization: Bearer $FISH_API_KEY" \
  -H "Content-Type: application/json" \
  -H "model: s1" \
  -d '{"text":"Olá!","reference_id":"{{REFERENCE_ID}}","format":"mp3"}' \
  --output fala.mp3
```

**Pela plataforma (site):** entre em fish.audio, abra "Minhas vozes", selecione esta voz e gere
o texto direto na interface (exige plano pago — veja `docs/CUSTOS.md`).

## Recursos pagos

- **API (consumo):** cobrança por uso, exige créditos/saldo na conta.
- **Geração direto na plataforma:** exige assinatura paga (plano com geração de voz).
- Valores atuais: https://fish.audio/pricing — confirme antes de contratar.
