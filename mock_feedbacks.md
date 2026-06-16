# Mock de Feedbacks para Simulação

Cole o JSON abaixo diretamente no campo **Request body** do Swagger (`http://localhost:8000/docs`)
ou use com curl (exemplos no final).

---

## Cenário 1 — E-commerce de Eletrônicos

```json
{
  "feedbacks": [
    "O atendimento foi péssimo, fiquei 40 minutos esperando para ser atendido.",
    "Produto excelente! Superou minhas expectativas, chegou bem embalado.",
    "A entrega atrasou 3 dias e a embalagem chegou completamente amassada.",
    "O site trava muito no celular, quase desisti de comprar.",
    "Preço justo e ótima variedade de produtos, voltarei a comprar.",
    "Tentei cancelar o pedido e ninguém me respondeu em 2 dias."
  ],
  "context": "Loja de e-commerce de eletrônicos com foco em smartphones e acessórios."
}
```

---

## Cenário 2 — Restaurante / Delivery

```json
{
  "feedbacks": [
    "A pizza chegou fria e com 1 hora de atraso, uma decepção total.",
    "Massa fresca incrível, melhor carbonara que já comi na cidade!",
    "O garçom foi grosseiro quando reclamei do pedido errado.",
    "Ambiente super aconchegante, ótimo para jantares românticos.",
    "Já é a terceira vez que erram meu pedido, não peço mais.",
    "Porções generosas e preço justo, recomendo demais.",
    "Aplicativo de delivery travou na hora do pagamento."
  ],
  "context": "Restaurante de comida italiana com serviço de delivery próprio."
}
```

---

## Cenário 3 — Clínica / Saúde

```json
{
  "feedbacks": [
    "Esperei 2 horas além do horário marcado sem nenhuma explicação.",
    "Médica muito atenciosa, explicou tudo com clareza e sem pressa.",
    "Recepção confundiu meu horário duas vezes no mesmo mês.",
    "Resultado dos exames demorou 15 dias, achei muito lento.",
    "Ambiente limpo e organizado, transmite muita confiança.",
    "Impossível ligar para remarcar consulta, ninguém atende."
  ],
  "context": "Clínica médica de medicina preventiva e check-up."
}
```

---

## Cenário 4 — SaaS / Software

```json
{
  "feedbacks": [
    "O sistema caiu 3 vezes no fechamento do mês, perdi dados importantes.",
    "Integração com o banco foi rápida e sem complicação, adorei.",
    "Suporte demora mais de 48h para responder tickets urgentes.",
    "Interface muito intuitiva, minha equipe aprendeu em um dia.",
    "Falta integração com NF-e, precisamos exportar tudo manualmente.",
    "Relatórios financeiros são completos e fáceis de exportar.",
    "O app mobile não sincroniza em tempo real, fica desatualizado."
  ],
  "context": "Plataforma SaaS de gestão financeira para pequenas empresas."
}
```

---

## Como usar no Swagger

1. Acesse `http://localhost:8000/docs`
2. Clique em **Authorize** → login com `admin` / `secret`
3. Clique em `POST /v1/analyze` → **Try it out**
4. Cole um dos JSONs acima no campo **Request body**
5. Clique **Execute**

---

## Como usar com curl

```bash
# 1. Obter token
TOKEN=$(curl -s -X POST http://localhost:8000/v1/auth/token \
  -d "username=admin&password=secret" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")

# 2. Enviar feedbacks (substitua o JSON pelo cenário desejado)
curl -s -X POST http://localhost:8000/v1/analyze \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "feedbacks": ["feedback 1", "feedback 2"],
    "context": "seu contexto aqui"
  }' | python3 -m json.tool
```
