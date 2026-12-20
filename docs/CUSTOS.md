# Custos — o que é pago

> Preços mudam. Sempre confirme em https://fish.audio/pricing antes de contratar. Este documento não fixa valores.

## Gratuito (roda no seu computador)

- ffmpeg, Demucs, pyannote.audio, Python
- Conta no Hugging Face (o modelo de personagens exige aceitar termos, mas é grátis)

## Pago (Fish Audio)

### 1. API — cobrança por consumo (obrigatório para usar via código)
- Necessária para os comandos `clonar` e `falar` deste repositório.
- Funciona com créditos/saldo na conta; o consumo da geração é medido pelo tamanho do texto.
- Gerar a chave: https://fish.audio → Conta → API Keys.
- Dica: cada `falar` custa. Teste com textos curtos primeiro.

### 2. Plano pago — geração direto na plataforma (site)
- Para criar falas pela interface, sem programar, com a voz clonada.
- Exige assinatura de um plano que inclua geração de voz/clonagem.
- Planos gratuitos costumam ter limites ou restrições de uso comercial: leia os termos do seu plano.

> API e assinatura são cobradas separadamente. Quem só usa o site precisa do plano; quem usa
> este repositório precisa da API (créditos).

## Como evitar surpresa na fatura

1. Comece com poucos créditos.
2. Use chave exclusiva e revogue se não for mais usar.
3. Não coloque `falar` em loops automáticos sem limite.
4. Acompanhe o consumo no painel da conta.
