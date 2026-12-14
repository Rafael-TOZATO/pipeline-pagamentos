# API de detecção de fraude — implantação

## Escopo funcional

O serviço disponibiliza inferência HTTP síncrona sobre o modelo Random Forest treinado com o benchmark público de transações de cartão. O contrato de entrada exige:

- `transaction_id`: identificador opcional da transação.
- `time`: tempo relativo em segundos, conforme a base de referência.
- `amount`: valor numérico não negativo.
- `features`: objeto com exatamente 28 componentes numéricos finitos, de `V1` a `V28`.

O serviço calcula `Amount_log = log1p(amount)` e organiza as colunas na ordem esperada pelo modelo. Não aceita campos adicionais no objeto principal. O lote admite de 1 a 100 transações.

**Limite de domínio:** V1–V28 são componentes anonimizados/PCA do benchmark. Não podem ser reconstruídos a partir de campos convencionais como número do cartão, titular, estabelecimento, moeda ou valor. O projeto não contém um transformador validado de dados reais para V1–V28. Portanto, o contrato está validado para o formato do benchmark, não para payloads arbitrários de adquirentes ou processadores.

## Endpoints

- `GET /`: metadados do serviço.
- `GET /health`: estado do processo e disponibilidade do modelo.
- `GET /docs`: documentação OpenAPI/Swagger.
- `POST /transactions/score`: pontuação individual, exige `X-API-Key`.
- `POST /transactions/batch-score`: pontuação em lote, exige `X-API-Key`.

## Autenticação direta

A API utiliza uma chave privada própria, sem dependência de gateway externo.

1. Cadastre uma chave aleatória forte como variável sensível `API_KEY` na Vercel, nos ambientes Production e Preview.
2. Envie a chave no cabeçalho HTTP `X-API-Key` em todas as chamadas de pontuação.
3. Não inclua a chave em código-fonte, repositório, exemplos públicos, parâmetros de URL ou logs.
4. Em caso de exposição, faça a rotação da chave e gere um novo deployment.

Chamadas sem chave ou com chave inválida recebem HTTP 401. Se `API_KEY` não estiver configurada no servidor, os endpoints de pontuação falham de forma fechada com HTTP 503. Os endpoints de sistema permanecem públicos e não retornam segredos.

## Exemplo de requisição

O arquivo `examples/rapidapi-score-request.json` contém um payload sintético apenas para demonstrar a estrutura de entrada. O nome histórico do arquivo não indica dependência de RapidAPI. Os valores de V1–V28 são ilustrativos e não representam uma transformação de dados reais.

```bash
curl -X POST https://SEU-HOST/transactions/score \
  -H 'Content-Type: application/json' \
  -H "X-API-Key: $API_KEY" \
  --data-binary @examples/rapidapi-score-request.json
```

A resposta inclui `risk_score`, `risk_level`, `decision`, `threshold` e `model_version`. A decisão `approve` ou `review` é uma saída probabilística baseada no limiar configurado, não uma autorização financeira.

## Treinamento e execução local

```bash
pip install -r requirements-api.txt
python scripts/train_model.py --output artifacts/fraud_model.joblib
API_KEY='sua-chave-local' uvicorn api.main:app --reload
```

O modelo precisa existir em `artifacts/fraud_model.joblib`. Sem artefato carregado, os endpoints de pontuação retornam HTTP 503.

## Variáveis de ambiente

- `API_KEY`: chave privada dos consumidores; obrigatória para pontuação.
- `FRAUD_THRESHOLD`: limiar probabilístico, padrão 0.30.
- `MODEL_PATH`: caminho do artefato serializado.

## Critérios de validação automatizada

O Quality Gate executa testes de transformação, schema, autenticação válida/inválida/ausente, lote, rotas públicas, contrato OpenAPI, indisponibilidade do modelo e inferência HTTP com artefato treinado. O teste de fumaça usa uma chave efêmera exclusiva do CI, sem reutilizar a credencial de produção.

## Limitações para uso real

- O benchmark contém componentes anonimizados V1–V28. Não há mapeamento validado a partir de dados transacionais convencionais.
- As métricas do benchmark não demonstram desempenho em produção.
- O limiar deve ser calibrado conforme custos de falso positivo e falso negativo.
- Antes de uso financeiro real, são necessários dados representativos, engenharia de atributos validada, teste temporal, calibração, monitoramento de deriva, avaliação de segurança e revisão operacional/regulatória.
- A saída não deve ser usada isoladamente para aprovar, bloquear ou liquidar pagamentos.
