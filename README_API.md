# Real-Time Payment Fraud Detection API

Camada REST de inferência síncrona do projeto [pipeline-pagamentos](https://github.com/Rafael-TOZATO/pipeline-pagamentos).

## Contrato da ferramenta

A pontuação recebe `transaction_id` opcional, `time`, `amount` e um objeto `features` contendo exatamente `V1` até `V28`. A API deriva `Amount_log`, valida os dados e retorna pontuação, nível de risco e decisão indicativa. O endpoint em lote aceita até 100 registros.

- `GET /health`: disponibilidade do serviço e do modelo.
- `GET /docs`: contrato OpenAPI interativo.
- `POST /transactions/score`: pontuação individual.
- `POST /transactions/batch-score`: pontuação em lote.

Os endpoints de pontuação exigem uma chave privada própria no cabeçalho `X-API-Key`. Não há dependência de gateway RapidAPI.

## Validação e limites

O Quality Gate cobre schema, transformação de atributos, autenticação, contrato OpenAPI e inferência HTTP com modelo treinado. O formato V1–V28 corresponde a componentes anonimizados/PCA do benchmark público. Não há no repositório conversor validado de dados convencionais de pagamentos para esses componentes. A ferramenta está validada para o contrato do benchmark, não para integração direta com qualquer adquirente ou processador.

Consulte [API_DEPLOYMENT.md](API_DEPLOYMENT.md) para configuração, exemplos de requisição, implantação e limitações de uso.
