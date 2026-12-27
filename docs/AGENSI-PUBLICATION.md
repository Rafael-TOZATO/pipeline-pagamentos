# Agensi — Material de publicação

## Nome da habilidade
Pipeline de Pagamentos e Detecção de Fraudes

## Resumo
Projeta, documenta e valida pipelines de pagamentos em tempo real com PostgreSQL CDC, Debezium, Kafka, Avro e Flink SQL, incluindo uma API FastAPI complementar para pontuação experimental de risco de fraude.

## O que ela faz
- Projeta a arquitetura de ingestão e processamento de pagamentos orientada a eventos.
- Define e revisa contratos Avro versionados e estruturas de eventos CDC.
- Configura fluxos PostgreSQL, Debezium, Kafka e processamento Flink SQL.
- Implementa e valida APIs FastAPI para pontuação de risco com autenticação por chave.
- Executa verificações de qualidade, testes automatizados e documentação de homologação.

## Para quem é

### 1. Engenheiros de dados e arquitetos de streaming
**Recebem:** arquitetura de referência, tópicos, contratos Avro, orientação de CDC e consultas Flink SQL.
**Pedido de exemplo:** "Revise minha arquitetura PostgreSQL CDC com Debezium e Kafka e proponha um fluxo Flink SQL com controle de eventos atrasados."

### 2. Desenvolvedores Python e equipes de API
**Recebem:** revisão do contrato FastAPI, validação Pydantic, autenticação, tratamento de erros e testes HTTP.
**Pedido de exemplo:** "Analise a API de pontuação antifraude, valide os endpoints individual e em lote e verifique os casos HTTP 401 e 503."

### 3. Equipes de risco, prevenção a fraudes e analytics
**Recebem:** explicação do pipeline de risco, avaliação de atributos, limites do modelo e critérios de validação operacional.
**Pedido de exemplo:** "Avalie os riscos de usar este modelo de fraude e produza uma matriz de limitações, métricas e controles antes de um piloto."

### 4. QA, DevOps e responsáveis por governança técnica
**Recebem:** Quality Gates, inventário de arquivos, evidências, testes de regressão e critérios de aceite.
**Pedido de exemplo:** "Faça a homologação do pacote, valide os schemas Avro, os scripts Bash, as referências documentais e a integridade do ZIP."

## Descrição completa

### Problema que resolve
Projetos de pagamentos frequentemente combinam persistência transacional, captura de alterações, mensageria, contratos de dados, processamento de eventos e análise de risco. Sem contratos consistentes e verificações reproduzíveis, a integração tende a acumular divergências de schema, permissões excessivas, falhas de implantação e documentação que não corresponde aos arquivos entregues.

### Como funciona
A habilidade utiliza a estrutura real deste repositório como referência técnica. O fluxo de streaming parte de PostgreSQL, utiliza Debezium para Change Data Capture, distribui eventos em Kafka com contratos Avro e aplica processamento temporal com Flink SQL. Em paralelo, o módulo Python oferece treinamento e inferência experimental de fraude. A API FastAPI recebe transações no formato específico do benchmark, valida os componentes V1–V28, deriva Amount_log e expõe pontuação individual ou em lote protegida por X-API-Key.

A habilidade pode inspecionar os arquivos, identificar inconsistências, propor correções, executar testes e produzir documentação de validação. O provisionamento de infraestrutura cloud exige credenciais e autorização próprias do comprador; nenhuma chave real é fornecida no pacote.

### Frameworks e ferramentas
Python, FastAPI, Pydantic, pandas, NumPy, scikit-learn, XGBoost, joblib, PostgreSQL, Debezium, Apache Kafka, Avro, Apache Flink SQL, Confluent CLI, Bash, Docker e GitHub Actions.

### Por que usar esta habilidade
O pacote reúne código, contratos, scripts, testes e documentação em uma estrutura verificável. A skill explicita a separação entre streaming e ML batch, distingue testes locais de integrações cloud e documenta as limitações do benchmark, evitando promessas de compatibilidade ou desempenho que os artefatos não sustentam.

### Casos de uso
- Revisão de arquitetura de pagamentos baseada em eventos.
- Validação de schemas Avro e evolução de contratos.
- Auditoria de configuração PostgreSQL CDC e Kafka.
- Revisão de consultas Flink SQL e regras de velocidade transacional.
- Testes de autenticação e validação de payloads FastAPI.
- Homologação técnica de pacotes, scripts e documentação.

### Limitações conhecidas
O modelo foi treinado com componentes anonimizados/PCA V1–V28 de um benchmark público. O repositório não contém transformação validada de dados convencionais de adquirentes ou processadores para esses componentes. As métricas do benchmark não comprovam desempenho em produção. A resposta approve/review é indicativa e não constitui autorização financeira. Não utilizar a pontuação isoladamente para aprovar, bloquear ou liquidar pagamentos. Integrações reais exigem dados representativos, validação temporal, calibração, monitoramento de deriva, controles de segurança e revisão operacional/regulatória.

## Detalhes técnicos
Skill universal em SKILL.md, com implementação Python/FastAPI, Pydantic, pandas, NumPy, scikit-learn, PostgreSQL CDC, Debezium, Kafka, Avro e Flink SQL. Inclui api/main.py, api/schemas.py, testes pytest, scripts Bash, schemas Avro, configuração de conector, SQL, exemplos, evidências e workflows GitHub Actions. Requer Python 3.12+ para a API, Docker opcional e Confluent CLI autenticada para provisionamento cloud. A API usa API_KEY, FRAUD_THRESHOLD e MODEL_PATH por variáveis de ambiente. Não inclui credenciais reais. O modelo requer artefato treinado e entradas V1–V28 compatíveis com o benchmark.

## Veja em ação — Demo

### O pedido
"Faça uma revisão técnica completa do repositório de pipeline de pagamentos. Confirme se a API FastAPI valida corretamente os componentes V1 a V28, se exige X-API-Key nos endpoints de pontuação, se os schemas Avro v2 e v3 estão estruturalmente válidos e se a evolução de v2 para v3 mantém os campos existentes. Revise também os scripts de provisionamento, as referências do SKILL.md e dos READMEs, os testes e o pacote ZIP para publicação. Não declare integração cloud ou desempenho de produção sem evidências."

### O resultado

#### Resumo
A revisão deve separar o pipeline de streaming da camada complementar de Machine Learning. A API fornece inferência síncrona para um contrato de benchmark com atributos anonimizados V1–V28; ela não transforma diretamente payloads convencionais de adquirentes. A validação técnica verifica estrutura, autenticação, contratos, scripts, testes e documentação antes da distribuição.

#### Matriz de verificação

| Área | Verificação | Evidência esperada |
|---|---|---|
| API | Rotas públicas e protegidas | TestClient e OpenAPI |
| Autenticação | Chave ausente/inválida e segredo não configurado | HTTP 401 e 503 |
| Payload | Exatamente V1–V28, valores finitos, amount não negativo | Testes de validação |
| Lote | Limite de 1 a 100 transações | Testes de contrato |
| Modelo | Artefato carregado e inferência real | Smoke test HTTP |
| Avro | Parsing e campos obrigatórios | Validação de schemas |
| Evolução | Campos v2 mantidos em v3 e novos campos com default | Comparação estrutural |
| Bash | Sintaxe e lint dos scripts | bash -n e ShellCheck |
| Documentação | Links e caminhos citados existentes | Checagem de referências |
| Distribuição | SKILL.md no nível zero e ZIP íntegro | Listagem, CRC e SHA-256 |

#### Contrato HTTP de exemplo
```http
POST /transactions/score
Content-Type: application/json
X-API-Key: <chave-configurada-no-ambiente>
```

```json
{
  "transaction_id": "tx-demo-001",
  "time": 1200,
  "amount": 149.90,
  "features": {
    "V1": 0.01, "V2": -0.02, "V3": 0.03, "V4": 0.01,
    "V5": -0.01, "V6": 0.02, "V7": 0.00, "V8": 0.01,
    "V9": -0.02, "V10": 0.01, "V11": 0.02, "V12": -0.01,
    "V13": 0.00, "V14": 0.01, "V15": -0.02, "V16": 0.03,
    "V17": 0.01, "V18": -0.01, "V19": 0.02, "V20": 0.00,
    "V21": 0.01, "V22": -0.02, "V23": 0.01, "V24": 0.00,
    "V25": -0.01, "V26": 0.02, "V27": 0.01, "V28": -0.01
  }
}
```

A resposta contém risk_score, risk_level, decision, threshold e model_version. O valor é probabilístico e deve ser interpretado como sinal auxiliar, nunca como autorização financeira.

#### Próximos passos
1. Corrigir somente as divergências comprovadas e preservar o banner e a arquitetura existente.
2. Executar os testes automatizados, validações de schema, sintaxe e referências.
3. Executar integrações cloud apenas em ambiente autorizado e registrar seus resultados separadamente.
4. Conferir a raiz do ZIP, o manifesto, o limite de tamanho e o SHA-256.
5. Submeter o pacote à Agensi e aguardar o resultado oficial da revisão.

## Compatibilidade
- Formato: SKILL.md universal, utilizável por agentes compatíveis com skills.
- Python 3.12 ou superior para a API.
- Docker para execução conteinerizada.
- PostgreSQL com replicação lógica, Confluent Cloud/CLI e permissões adequadas para o provisionamento CDC.
- Integração de inferência opcional por Vercel ou outro host compatível com ASGI.

## Modelo de precificação sugerido
Compra única. O pacote entrega uma skill técnica e seus artefatos; custos de Confluent Cloud, hospedagem, dados, computação e ferramentas externas são cobrados diretamente pelos respectivos provedores.

## Tags
payments, payment-streaming, fraud-detection, real-time-data, kafka, debezium, postgresql, flink-sql, avro, fastapi, python, machine-learning, data-engineering, api-security, quality-assurance, devops

## Categorias
1. Desenvolvimento de software
2. Dados e analytics
3. Segurança e prevenção a fraudes

## Casos de uso
Arquitetura de streaming financeiro; integração CDC; evolução de schemas Avro; processamento Flink SQL; API de risco; validação antifraude experimental; auditoria de qualidade; preparação de releases.

## Permissões

### Requer
- Acesso de leitura aos arquivos do projeto.
- Terminal/Shell para executar verificações e testes locais.
- Python 3.12+ e pip para a API e testes.
- Capacidade de ler e gravar arquivos no diretório do projeto.
- Acesso à rede somente quando instalar dependências ou baixar o benchmark público.
- Variáveis de ambiente para configurar API_KEY, MODEL_PATH e FRAUD_THRESHOLD.
- Git para versionamento e inspeção de alterações.

### Opcional
- Docker para build e execução do serviço.
- Confluent CLI autenticada e conta Confluent Cloud para provisionar PostgreSQL CDC, Kafka e conectores.
- PostgreSQL com usuário e permissões de replicação lógica.
- Conta Vercel ou host ASGI para implantação da API.
- Acesso ao Google Colab para executar o notebook analítico.

### Nota para compradores
A criação de recursos Confluent Cloud pode gerar cobrança. Configure segredos localmente ou no host; nunca compartilhe chaves reais. A API usa atributos anonimizados V1–V28 e não autoriza pagamentos.

### Ferramentas utilizadas
- Terminal / Shell: sim, para Bash, Python, pytest, Git e CLI.
- Ler arquivos: sim.
- Gravar arquivos: sim, para correções e artefatos solicitados.
- Navegador: opcional, para documentação e serviços externos.
- Acesso à rede: opcional, para dependências, dataset e cloud.
- Variáveis de ambiente: sim, para configuração segura.
- Docker: opcional, para empacotamento e execução.

### Serviços conectados
Confluent Cloud e PostgreSQL são necessários apenas para provisionamento e execução do pipeline CDC. Vercel é opcional para hospedagem da API. Nenhuma conta ou credencial é embutida no ZIP.

### Escopos de arquivo
`SKILL.md`, `README.md`, `README_API.md`, `API_DEPLOYMENT.md`, `DEPLOYMENT_STATUS.md`, `api/**`, `connectors/**`, `evidencias/**`, `examples/**`, `ml-fraud-detection/**`, `schemas/**`, `scripts/**`, `sql/**`, `tests/**`, `.github/workflows/**`, `Dockerfile`, `Procfile`, `render.yaml`, `requirements*.txt`, `pyproject.toml`, `pytest.ini`, `setup.sh`, `teardown.sh`, `.env.example`, `.env.api.example`.

## FAQ

### 1. A skill processa pagamentos reais automaticamente?
Não. Ela orienta e valida uma arquitetura técnica. A pontuação de fraude é experimental e não substitui autorização financeira.

### 2. A API aceita qualquer payload de adquirente?
Não. O contrato exige os 28 componentes anonimizados V1–V28 do benchmark, além de time e amount.

### 3. Como autenticar a API?
Configure uma chave forte na variável API_KEY do ambiente e envie-a no cabeçalho X-API-Key. Nunca use chave real em exemplos ou no repositório.

### 4. Quais respostas indicam falha de autenticação?
HTTP 401 indica chave ausente ou inválida. HTTP 503 indica configuração de autenticação ou artefato do modelo indisponível.

### 5. Qual o limite de transações em lote?
O endpoint batch-score aceita de 1 a 100 transações por chamada.

### 6. Quais tecnologias compõem o pipeline?
PostgreSQL, Debezium, Kafka, Avro, Flink SQL, Python, FastAPI e ferramentas de Machine Learning.

### 7. A skill provisiona Confluent Cloud?
Pode orientar e executar o script de provisionamento quando o comprador fornece ambiente autorizado, CLI autenticada e credenciais válidas. A operação pode gerar custos.

### 8. O pacote contém credenciais?
Não. Apenas arquivos de exemplo com placeholders. Segredos devem ser configurados no ambiente de execução.

### 9. Os resultados de benchmark garantem desempenho em produção?
Não. Métricas públicas são experimentais e dependem da divisão e configuração documentadas. Produção exige validação com dados representativos e monitoramento.

### 10. Quais agentes são compatíveis?
Agentes que suportam o padrão aberto SKILL.md e conseguem ler arquivos do projeto. Execução de comandos depende das permissões concedidas pelo ambiente.
