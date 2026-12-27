---
name: pipeline-pagamentos-fraude-streaming
version: 2.0.1
description: Projete, valide e documente pipelines de pagamentos em tempo real com PostgreSQL CDC, Debezium, Kafka, Avro, Flink SQL e detecção de fraude, incluindo APIs FastAPI seguras e Quality Gates. Use esta skill quando o usuário solicitar arquitetura de pagamentos em streaming, schemas Avro, regras antifraude, consultas Flink SQL, integração CDC, autenticação de APIs ou auditoria técnica e operacional.
---

# Pipeline de Pagamentos em Tempo Real e Detecção de Fraude

## Finalidade
Esta skill orienta atividades de arquitetura, implementação, revisão técnica, validação e documentação de soluções de processamento de pagamentos e análise de risco. O escopo combina streaming orientado a eventos com uma API complementar de inferência de Machine Learning.

## Quando utilizar
- Projetar ou revisar captura de alterações PostgreSQL por CDC.
- Definir contratos Avro e estratégia de compatibilidade de schemas.
- Desenhar ingestão e processamento de eventos com Kafka e Flink SQL.
- Implementar autenticação, validação e endpoints HTTP para pontuação de risco.
- Revisar testes, automações CI/CD, segurança e Quality Gates.
- Documentar limitações de domínio, qualidade dos dados e critérios de homologação.

## Arquitetura de referência
1. PostgreSQL armazena os registros transacionais.
2. Debezium captura inserções, atualizações e exclusões por Change Data Capture.
3. Kafka distribui os eventos em tópicos.
4. Avro define contratos tipados e versionados.
5. Flink SQL enriquece eventos, aplica janelas temporais e identifica padrões.
6. Consumidores analíticos recebem eventos processados e alertas.
7. O módulo Python de Machine Learning executa análise complementar; a API FastAPI expõe inferência HTTP síncrona.

A camada batch de Machine Learning e a API não substituem o pipeline de streaming. Devem ser tratadas como componentes complementares.

## Contrato da API de inferência
A aplicação está implementada em `api/main.py` e documentada em `README_API.md`. Disponibiliza:
- `GET /`: metadados do serviço.
- `GET /health`: estado do processo e disponibilidade do modelo.
- `GET /docs`: documentação OpenAPI.
- `POST /transactions/score`: pontuação individual.
- `POST /transactions/batch-score`: pontuação de 1 a 100 transações.

Os endpoints de pontuação exigem chave privada no cabeçalho HTTP `X-API-Key`. A chave deve ser configurada como variável sensível `API_KEY` no ambiente de execução. Não utilizar credenciais de gateway externo, não inserir chaves no código, em URLs, exemplos públicos ou logs.

### Campos de entrada
Cada registro contém:
- `transaction_id`: identificador opcional.
- `time`: tempo relativo em segundos, conforme a base de referência.
- `amount`: valor numérico não negativo.
- `features`: objeto com exatamente 28 componentes numéricos finitos, de `V1` a `V28`.

A API deriva `Amount_log = log1p(amount)`, valida os atributos e organiza as colunas na ordem esperada pelo modelo. A resposta inclui `risk_score`, `risk_level`, `decision`, `threshold` e `model_version`.

## Limitação obrigatória do modelo
Os componentes V1–V28 são atributos anonimizados/PCA do benchmark público utilizado no treinamento. Não podem ser reconstruídos diretamente a partir de campos convencionais como número do cartão, titular, estabelecimento, moeda ou valor. O repositório não fornece transformador validado de dados convencionais de adquirentes ou processadores para V1–V28.

Consequentemente:
- Não declarar compatibilidade universal com payloads de pagamentos reais.
- Não afirmar que a API processa diretamente qualquer transação de adquirente.
- Não tratar `approve` ou `review` como autorização financeira.
- Não utilizar a pontuação isoladamente para aprovar, bloquear ou liquidar pagamentos.
- Identificar métricas do benchmark como experimentais, não como desempenho de produção.

## Fluxo recomendado
1. Identificar tabelas PostgreSQL, chaves e dados estritamente necessários.
2. Autenticar previamente a Confluent CLI com `confluent login`; configurar `.env` a partir de `.env.example` com os dados PostgreSQL e executar `./setup.sh`. O script cria ambiente, cluster Basic, service accounts, ACLs e conector PostgreSQL CDC Source V2. A criação de recursos Confluent pode gerar cobrança e deve ocorrer apenas no ambiente autorizado.
3. Confirmar que Schema Registry está provisionado no ambiente Confluent, versionar schemas Avro e verificar compatibilidade entre versões. O conector CDC usa o formato Avro e gera os schemas a partir das tabelas capturadas.
4. Configurar Flink SQL com chaves, event time, watermark, janelas e tratamento de duplicidade e atraso.
5. Aplicar ACLs de menor privilégio para produtores e consumidores.
6. Configurar segredos exclusivamente no ambiente de execução.
7. Validar o contrato da API, autenticação, limites de lote e disponibilidade do artefato.
8. Executar verificações estáticas, testes automatizados e testes de integração.
9. Registrar evidências, limitações conhecidas e critérios de aceite.

## Segurança e governança
- Nunca versionar senhas, tokens, chaves, URLs de conexão com credenciais ou dados pessoais.
- Manter arquivos `.env` fora do Git e fornecer apenas arquivos de exemplo com placeholders.
- Armazenar `API_KEY` como segredo no provedor de hospedagem e rotacioná-la após qualquer exposição.
- Aplicar ACLs específicas por identidade e recurso, evitando permissões amplas.
- Tratar HTTP 401 como chave ausente ou inválida e HTTP 503 como configuração ou artefato indisponível.
- Diferenciar validação estática, testes unitários, testes de integração cloud e homologação de negócio.
- Não considerar deployment bem-sucedido como evidência suficiente de prontidão para produção financeira.

## Quality Gate
O repositório contém workflows em `.github/workflows/`. A validação deve contemplar:
- detecção de segredos;
- sintaxe e lint de scripts shell;
- sintaxe JSON dos conectores e evidências;
- estrutura dos contratos Avro;
- testes automatizados da API;
- autenticação válida, inválida e ausente;
- validação de atributos, transformação e limites de lote;
- inferência HTTP com artefato de modelo treinado.

Testes de integração com Confluent Cloud, PostgreSQL, Schema Registry e Flink devem ser identificados separadamente e não podem ser declarados como executados quando não houver ambiente disponível. O script de provisionamento exige uma sessão Confluent CLI autenticada e credenciais PostgreSQL válidas em `.env`; essas credenciais não são armazenadas no repositório.

## Critérios para uso em produção financeira
Antes de qualquer aplicação operacional, exigir dados representativos, transformação de atributos validada, avaliação temporal, calibração do limiar conforme custos de falso positivo e falso negativo, monitoramento de deriva, avaliação de segurança e privacidade, revisão regulatória e mecanismo de intervenção humana.

## Arquivos de referência
- `README.md`: visão geral e arquitetura do projeto.
- `README_API.md`: contrato HTTP da API.
- `API_DEPLOYMENT.md`: implantação, autenticação e exemplos.
- `DEPLOYMENT_STATUS.md`: estado documentado do deployment.
- `api/main.py`: implementação FastAPI.
- `tests/test_api.py`: testes automatizados do contrato.
- `schemas/`: contratos Avro versionados.
- `sql/`: consultas e processamento Flink SQL.
