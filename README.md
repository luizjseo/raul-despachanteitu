# Raul Despachante Policial: one page de primeiro contato

Página estática em arquivo único (`index.html`, ~113 KB, com logo, boneco e favicon embutidos; sem dependências nem fontes externas) que qualifica o lead antes de abrir o WhatsApp (11) 98106-2025.

## O que a Fase 1 entrega

- **Formulário**: nome, serviço, placa, Renavam, observação opcional e consentimento LGPD.
- **Campos condicionais**: placa e Renavam são obrigatórios em IPVA, multas, transferência e licenciamento. Em **1º emplacamento** (0 km ainda não tem placa nem Renavam) e **CNH** os campos somem e aparece um aviso.
- **Placa**: aceita a antiga (`ABC-1234`) e a Mercosul (`ABC1D23`), com máscara e reconhecimento do tipo.
- **Renavam**: 11 dígitos com DV por módulo 11 (pesos 3,2,9,8,7,6,5,4,3,2). Renavam antigo de 9 dígitos é completado com `00`. Rejeita sequências repetidas (`00000000000`).
- **Ajuda "Onde encontro meu Renavam?"**: esquema do CRLV com o campo destacado, passo a passo no app Carteira Digital de Trânsito, e lembrete de que também aparece no boleto do IPVA e no ATPV.
- **Envio**: abre o `wa.me` do número configurado em `_src/build.py` com a mensagem pronta:

  ```
  Olá, Raul! Vim pelo site e quero atendimento.

  *Nome:* Maria Silva
  *Serviço:* IPVA
  *Placa:* ABC1D23
  *Renavam:* 83422912240

  _Autorizo o uso destes dados para o meu atendimento (LGPD)._
  ```
- **Seções**: hero com o formulário em cima, "como funciona" em 4 passos, serviços (o clique pré-seleciona o serviço no formulário), sobre, FAQ, rodapé e WhatsApp flutuante (fica oculto enquanto o formulário está na tela).
- **Medição**: `dataLayer.push({event:"lead_whatsapp", servico, placa_tipo, origem})` e `whatsapp_flutuante`. A origem vem das UTMs.
- **Links diretos**: `?servico=ipva|multas|transferencia|licenciamento|emplacamento|cnh|antt|certificado` já abre com o serviço escolhido (útil em anúncios e nos posts do WordPress).
- **SEO local**: title/description, Open Graph, JSON-LD `LocalBusiness`.

## Como editar

**Telefone e endereço** ficam no topo de `_src/build.py` (`TELEFONE` e `ENDERECO`). Hoje o telefone é o de teste (11) 92579-0130; o do Raul é (11) 98106-2025.

O conteúdo fica em `_src/index.template.html`. Depois de editar, rode:

```bash
python3 _src/build.py
```

Isso gera o `index.html` com o logo, o boneco e o favicon embutidos e monta o schema FAQPage a partir das perguntas do FAQ. Não edite o `index.html` direto, porque ele é sobrescrito.

## SEO: mapa de palavras-chave

Base: export do Semrush com as posições orgânicas do despachantedok.com.br (dez/2026, 3 mil palavras-chave, quase todas nacionais).

| Onde | Palavra-chave | Volume na base |
|---|---|---|
| title, H1, H2 de serviços, FAQ, rodapé | **despachante em Itu** (principal) | não está na base, é local |
| H2 "o que faz", FAQ | despachante · o que é despachante | 40.500 · ~8.000 somando variações |
| pill, H2 "como funciona", FAQ | despachante online | 8.100 |
| H3 Licenciamento | licenciamento 2026 · licenciamento 2026 sp · pagar licenciamento atrasado · emitir/imprimir CRLV | 135.000 · 49.500 · 2.900 · 18.100/22.200 |
| H3 IPVA | ipva 2026 sp · consulta ipva sp · ipva atrasado · parcelamento ipva | 90.500 · 18.100 · 3.600 · 22.200 |
| H3 Multas | consultar multas pela placa · como ver multas do carro | 18.100 · 1.300 |
| Card Transferência, FAQ | transferência de veículo · documentos para transferência | 14.800 · 2.400 |
| Card Débitos, FAQ | debitos veiculos · consulta renavam · como descobrir o renavam pela placa | 9.900 · 27.100 · 3.600 |

Área de atendimento: Itu, Sorocaba e região (Salto, Cabreúva, Porto Feliz), citada no hero, na seção sobre, no FAQ, na chamada final, no rodapé e no schema.

Ordem da página (a história): topo e formulário → serviços → como funciona → o que faz um despachante → sobre o Raul → dúvidas → chamada final. Tom: humano e profissional, sem gíria.

Termos estaduais de RJ, MG e PR e as buscas por modelo de carro ou tabela FIPE ficaram de fora: não são público do Raul.

Schema: `LocalBusiness` (com áreas atendidas e catálogo de serviços) e `FAQPage`.
 (ex.: `atendimento.rauldespachante.com.br`)

1. Criar o subdomínio no painel da hospedagem (cPanel → Subdomínios) apontando para uma pasta própria, fora do WordPress.
2. Subir o `index.html` nessa pasta (as imagens já vão dentro dele). A pasta `img/` só é necessária para a prévia em redes sociais (og:image).
3. Ativar SSL (AutoSSL/Let's Encrypt).
4. Ajustar o `<link rel="canonical">` se o subdomínio for outro.
5. Opcional: colar o snippet do GTM/GA4 no `<head>` e criar a conversão em cima do evento `lead_whatsapp`.

Alternativa sem mexer na hospedagem: Netlify, Cloudflare Pages ou GitHub Pages, com CNAME do subdomínio.

## Revisar com o Raul antes de publicar

- [x] Endereço: Av. da Paz Universal, 2031, Cidade Nova, Itu/SP, CEP 13308-000 (tirado da página de contato do site atual)
- [ ] Horário de atendimento, e conferir se o endereço está idêntico ao Perfil da Empresa no Google (NAP)
- [ ] Trocar o WhatsApp de teste pelo do Raul antes de divulgar
- [ ] Conferir com o Raul os fatos dos textos (prazos de 30 dias da transferência, regras do IPVA e do licenciamento em SP)
- [ ] O boneco foi recortado do flyer. Se houver o arquivo original em alta (PNG sem fundo), trocar `img/raul.webp` e embutir de novo no `index.html`
- [ ] Notas dos serviços ANTT e certificado digital (o que o Raul pede no primeiro contato)
- [ ] Texto da política de privacidade (controlador, contato do encarregado/DPO)
- [ ] Se quer selos ou credenciais (ex.: número de registro no Detran/SSP). Não inventei nenhum
- [ ] Depoimentos ou nota do Google, se houver: dá para trocar a seção "sobre"

## Fase 2: consulta automática de débitos

```
Formulário ──► webhook n8n/Make ──► API de consulta veicular ──► resumo ──► WhatsApp/e-mail do Raul
     └──────────► wa.me (o cliente continua indo direto para o WhatsApp, como hoje)
```

1. **Gancho já pronto**: em `index.html`, preencha `CONFIG.webhookUrl`. O formulário passa a enviar um JSON por `navigator.sendBeacon` em paralelo, sem atrasar a abertura do WhatsApp:
   ```json
   {"nome":"Maria Silva","servico":"IPVA","servico_id":"ipva","placa":"ABC1D23","placa_tipo":"mercosul",
    "renavam":"83422912240","obs":"","origem":"google / cpc","consentimento_lgpd":true,"enviado_em":"2026-12-20T13:00:00.000Z"}
   ```
   É enviado como `text/plain` para não disparar preflight de CORS. No n8n, faça o parse do corpo como JSON.
2. **No n8n/Make**: validar de novo o Renavam no servidor, deduplicar por placa+Renavam e chamar a API (ex.: Infosimples Detran-SP, que exige as credenciais/certificado do Detran do próprio Raul).
3. **Resumo para o Raul**: IPVA em aberto, multas, licenciamento, restrições (alienação, RENAJUD, roubo/furto) e uma sugestão de serviço. Mandar pela WhatsApp Cloud API, Telegram ou e-mail.
4. **Cuidados**:
   - A chamada à API tem que ficar no n8n, nunca no front, porque o token não pode ficar exposto.
   - Custo por consulta: pôr limite por IP/placa e um captcha leve (Turnstile) para não pagar consulta de bot.
   - LGPD: atualizar a política dizendo que os dados passam a ser armazenados e consultados em bases oficiais, definir por quanto tempo ficam guardados e não registrar o Renavam completo em logs.
