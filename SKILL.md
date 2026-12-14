---
name: pipeline-pagamentos-fraude-streaming
description: Arquitetura pipelines de pagamentos em tempo real com PostgreSQL CDC, Debezium, Avro e Flink SQL, além de API FastAPI para inferência de risco de fraude, autenticação, validação e Quality Gate.
---

# Pipeline de Pagamentos em Tempo Real e Detecção de Fraude

## Quando usar esta skill
Use esta skill para arquitetar, revisar, implementar ou documentar soluções de processamento de pagamentos e detecção de fraude. Abrange a cadeia PostgreSQL → CDC Debezium → tópicos Avro → Flink SQL → consumo, além da API HTTP de inferência do repositório, contratos de dados, segurança, testes e governança de qualidade.

## Escopo funcional

### 1. Pipeline de streaming
- Modelagem de tabelas PostgreSQL e captura de alterações por Debezium CDC.
- Definição de tópicos, contratos Avro e compatibilidade de schemas.
- Processamento e enriquecimento com Flink SQL, janelas temporais e tratamento de eventos atrasados ou duplicados.
- Configuração de ACLs com princípio do menor privilégio para produtores e consumidores.
- Validação de conectores, schemas, scripts e configurações.

### 2. API de inferência
A aplicação FastAPI disponibiliza:
- `GET /`: metadados básicos do serviço.
- `GET /health`: estado do serviço e disponibilidade do modelo.
- `GET /docs`: documentação OpenAPI/Swagger.
- `POST /transactions/score`: pontuação individual.
- `POST /transactions/batch-score`: pontuação em lote de 1 a 100 transações.

Os endpoints de pontuação exigem autenticação direta por chave privada no cabeçalho HTTP `X-API-Key`. Não pressupor dependência de RapidAPI ou de outro gateway. A chave deve ser armazenada como variável sensível `API_KEY` no ambiente de execução e nunca deve ser incluída no código, em exemplos públicos, URLs ou logs.

### 3. Contrato atual do modelo
Cada transação enviada à API contém:
- `transaction_id`: identificador opcional.
- `time`: tempo relativo em segundos, conforme a base de referência.
- `amount`: valor numérico não negativo.
- `features`: objeto com exatamente 28 componentes numéricos finitos, de `V1` a `V28`.

A API deriva `Amount_log = log1p(amount)`, valida a estrutura e organiza os atributos na ordem esperada pelo modelo. A resposta apresenta `risk_score`, `risk_level`, `decision`, `threshold` e `model_version`. A decisão `approve` ou `review` é indicativa e não equivale a autorização financeira.

**Limitação obrigatória de domínio:** V1–V28 são componentes anonimizados/PCA do benchmark público utilizado no treinamento. Não podem ser reconstruídos diretamente a partir de campos convencionais, como número do cartão, titular, estabelecimento, moeda ou valor. O repositório não fornece conversor validado de dados convencionais de adquirentes ou processadores para V1–V28. Não afirmar compatibilidade universal com payloads de pagamentos reais nem recomendar decisões financeiras automatizadas com base apenas nessa saída.

## Entradas esperadas
- Estrutura dos eventos de pagamento: identificador, valor, moeda, timestamp, origem/destino, método e status, conforme disponibilidade e política de dados.
- Critérios de enriquecimento e regras de fraude: janelas temporais, limites, frequência anômala e cruzamento de histórico.
- Para a API atual, payload compatível com o contrato V1–V28 do benchmark.
- Camada desejada: conector CDC, schema Avro, consulta Flink SQL, ACLs, endpoint HTTP, autenticação, testes ou checklist de Quality Gate.

## Fluxo recomendado de execução
1. **Modelar ingestão CDC e contratos Avro:** identificar tabelas monitoradas, configurar Debezium, tópicos e schemas com tipagem e compatibilidade explícitas.
2. **Estruturar processamento Flink SQL:** desenvolver enriquecimento e regras de detecção com janelas, chaves de particionamento e tratamento de eventos fora de ordem ou duplicados.
3. **Configurar governança de acesso:** separar identidades e permissões por menor privilégio. Utilizar variáveis de ambiente e arquivos de exemplo com placeholders, sem credenciais reais.
4. **Integrar a API quando aplicável:** documentar URL base, método, endpoint, corpo JSON, cabeçalho `X-API-Key`, códigos HTTP e estrutura de resposta. Nunca expor a chave em frontend público ou repositório.
5. **Validar o contrato e a inferência:** testar schema, atributos obrigatórios, autenticação válida/inválida/ausente, limites de lote, disponibilidade do modelo e resposta HTTP.
6. **Aplicar Quality Gate:** executar detecção de segredos, validações de sintaxe, lint, validação de JSON/Avro e testes automatizados antes do merge e deploy.

## Segurança e governança
- Nunca versionar credenciais, tokens, URLs de conexão reais, IDs privados de contas ou dados pessoais.
- Manter arquivos `.env` fora do Git e fornecer `.env.example` apenas com placeholders.
- Armazenar `API_KEY` como segredo no provedor de hospedagem e rotacioná-la imediatamente em caso de exposição.
- Não colocar a chave de API em código cliente, query string, documentação pública com valor real ou logs.
- Diferenciar validação estática, teste automatizado, teste de integração cloud e homologação de negócio.
- Tratar `401` como ausência ou invalidade da chave; tratar `503` como indisponibilidade de configuração/artefato conforme o serviço.
- Não considerar a implantação concluída como evidência suficiente de prontidão para produção financeira.

## Limitações e critérios para uso financeiro real
Antes de utilizar o modelo em operações reais, exigir:
- transformação validada dos dados do adquirente/processador para atributos compatíveis;
- dados representativos e validação temporal e de domínio;
- calibração do limiar conforme custos de falsos positivos e falsos negativos;
- avaliação de segurança, privacidade e requisitos regulatórios;
- monitoramento de deriva, desempenho e qualidade dos dados;
- revisão operacional e mecanismo de intervenção humana.

As métricas obtidas no benchmark são experimentais e não demonstram desempenho em produção. A saída da API não deve, isoladamente, aprovar, bloquear ou liquidar pagamentos.

## Referências do repositório
- `README_API.md`: visão geral do contrato HTTP.
- `API_DEPLOYMENT.md`: implantação, autenticação, exemplos e limitações.
- `DEPLOYMENT_STATUS.md`: situação documentada do deployment.
- `api/main.py` e `api/schemas.py`: implementação e schemas da API.
- `tests/test_api.py`: testes automatizados do contrato.
