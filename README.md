# Julli Feedback Agent — Ollama AI

Microsserviço de análise de sentimento para feedbacks de clientes, powered by LLM local via [Ollama](https://ollama.com). Recebe uma lista de feedbacks e um contexto de negócio, e retorna um sumário de sentimento, insights priorizados por severidade e uma recomendação estratégica.

## Requisitos

- Python 3.12+
- [Ollama](https://ollama.com) instalado e rodando localmente

## Instalação do Ollama

```bash
# Linux / WSL
curl -fsSL https://ollama.com/install.sh | sh

# Baixar o modelo (llama3 é o padrão)
ollama pull llama3
```

## Configuração do ambiente virtual (venv)

```bash
# 1. Criar o venv
python3 -m venv venv

# 2. Ativar
# Linux / macOS / WSL
source venv/bin/activate

# Windows (PowerShell)
.\venv\Scripts\Activate.ps1

# 3. Instalar dependências
pip install -r requirements.txt
```

> Para desativar o venv quando terminar: `deactivate`

## Variáveis de ambiente

Copie o arquivo de exemplo e ajuste conforme necessário:

```bash
cp .env.example .env
```

| Variável                    | Padrão                    | Descrição                          |
|-----------------------------|---------------------------|------------------------------------|
| `SECRET_KEY`                | `your-secret-key-...`     | Chave JWT — troque em produção     |
| `ALGORITHM`                 | `HS256`                   | Algoritmo de assinatura do token   |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `30`                    | Tempo de expiração do token        |
| `OLLAMA_BASE_URL`           | `http://localhost:11434`  | Endereço do servidor Ollama        |
| `OLLAMA_MODEL`              | `llama3`                  | Modelo LLM a ser usado             |

## Rodando o projeto

Com o venv ativo e o Ollama rodando, inicie o servidor:

```bash
uvicorn src.main:app --reload
```

A API estará disponível em `http://localhost:8000`.

Documentação interativa (Swagger UI): `http://localhost:8000/docs`

## Uso da API

### 1. Autenticação — obter token

```bash
TOKEN=$(curl -s -X POST http://localhost:8000/v1/auth/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=secret" \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['access_token'])")
```

> Credenciais padrão para desenvolvimento: **admin** / **secret**

### 2. Analisar feedbacks

```bash
curl -s -X POST http://localhost:8000/v1/analyze \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "feedbacks": [
      "O atendimento foi péssimo, fiquei 40 minutos esperando.",
      "Produto excelente! Superou minhas expectativas.",
      "A entrega atrasou 3 dias e a embalagem chegou amassada.",
      "O site trava muito no celular, quase desisti de comprar.",
      "Preço justo e ótima variedade, voltarei a comprar.",
      "Tentei cancelar o pedido e ninguém me respondeu em 2 dias."
    ],
    "context": "Loja de e-commerce de eletrônicos com foco em smartphones e acessórios."
  }' | python3 -m json.tool
```

#### Resposta esperada

```json
{
  "request_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "data": {
    "sentiment_summary": "Os feedbacks revelam uma experiência polarizada: elogios à qualidade do produto e ao preço, mas insatisfação grave com atendimento, logística e suporte pós-venda.",
    "top_insights": [
      {
        "issue": "Tempo de espera no atendimento",
        "severity": 9,
        "evidence": "Cliente relatou 40 minutos de espera sem resolução."
      },
      {
        "issue": "Falhas na logística de entrega",
        "severity": 8,
        "evidence": "Atraso de 3 dias e embalagem danificada em múltiplos relatos."
      },
      {
        "issue": "Ausência de canal de cancelamento",
        "severity": 7,
        "evidence": "Cliente sem resposta por 2 dias ao tentar cancelar pedido."
      }
    ],
    "strategic_recommendation": "Priorizar a reestruturação do suporte ao cliente com SLA definido e canal dedicado para cancelamentos, e auditar o processo logístico para reduzir avarias na entrega."
  }
}
```

### Usando o Swagger UI

1. Acesse `http://localhost:8000/docs`
2. Clique em **Authorize** → informe `admin` / `secret`
3. Expanda `POST /v1/analyze` → **Try it out**
4. Cole um payload e clique **Execute**

## Estrutura do projeto

```
src/
├── api/
│   ├── deps.py          # Dependência de autenticação JWT
│   └── routes.py        # Endpoints /auth/token e /analyze
├── core/
│   ├── config.py        # Configurações via variáveis de ambiente
│   └── security.py      # Hash de senha e geração de token
├── schemas/
│   ├── auth_schema.py   # Modelos de token
│   └── feedback_schema.py  # Request / Response do análise
├── services/
│   └── analyser_service.py  # Lógica de prompt e chamada ao Ollama
└── main.py              # App FastAPI e CORS
```

## Cenários de teste prontos

O arquivo [mock_feedbacks.md](mock_feedbacks.md) contém payloads prontos para quatro cenários:
**E-commerce**, **Restaurante/Delivery**, **Clínica/Saúde** e **SaaS**.
