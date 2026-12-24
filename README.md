<p align="center">
  <img src="banner-pipeline-pagamentos-animado.gif" alt="Pipeline de Pagamentos — Streaming, Machine Learning e Detecção de Fraudes" title="Pipeline de Pagamentos Real-Time" width="100%">
</p>

<p align="center">
  <strong>PIPELINE DE PAGAMENTOS · REAL-TIME DATA · FRAUD ANALYTICS</strong><br>
  Arquitetura orientada a eventos, processamento de dados e aprendizado de máquina.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/STATUS-ATIVO-16A34A?style=for-the-badge&logo=github" alt="Status ativo">
  <img src="https://img.shields.io/badge/PYTHON-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/APACHE_KAFKA-STREAMING-231F20?style=for-the-badge&logo=apachekafka&logoColor=white" alt="Apache Kafka">
  <img src="https://img.shields.io/badge/POSTGRESQL-NEON-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/FLINK_SQL-PROCESSAMENTO-E6526F?style=for-the-badge&logo=apacheflink&logoColor=white" alt="Flink SQL">
  <img src="https://img.shields.io/github/actions/workflow/status/Rafael-TOZATO/pipeline-pagamentos/quality-gate.yml?branch=main&label=QUALITY%20GATE&style=for-the-badge" alt="Quality Gate">
</p>

<p align="center">
  <a href="#visao-geral"><img src="https://img.shields.io/badge/01_VIS%C3%83O_GERAL-0F172A?style=for-the-badge" alt="Visão geral"></a>
  <a href="#arquitetura"><img src="https://img.shields.io/badge/02_ARQUITETURA-0F172A?style=for-the-badge" alt="Arquitetura"></a>
  <a href="#machine-learning"><img src="https://img.shields.io/badge/03_MACHINE_LEARNING-0F172A?style=for-the-badge" alt="Machine Learning"></a>
  <a href="#qualidade-e-governanca"><img src="https://img.shields.io/badge/04_QUALIDADE-0F172A?style=for-the-badge" alt="Qualidade"></a>
</p>

---

## Visão geral

Projeto de portfólio que demonstra uma arquitetura de processamento de pagamentos orientada a eventos, integrando captura de alterações, mensageria, processamento de streams e uma camada complementar de análise de fraude com Machine Learning.

O fluxo principal conecta **Neon / PostgreSQL → CDC Debezium → tópicos Avro → Apache Flink SQL → consumo analítico**. A estrutura original de streaming foi preservada; a camada de ML opera separadamente em processamento batch.

## Arquitetura

<p align="center">
  <img src="https://img.shields.io/badge/INGEST%C3%83O-PostgreSQL%20%2F%20Neon-4169E1?style=flat-square" alt="Ingestão">
  <img src="https://img.shields.io/badge/CAPTURA-CDC%20%2F%20Debezium-6DB33F?style=flat-square" alt="CDC">
  <img src="https://img.shields.io/badge/MENSGERIA-Kafka%20%2B%20Avro-231F20?style=flat-square" alt="Mensageria">
  <img src="https://img.shields.io/badge/PROCESSAMENTO-Flink%20SQL-E6526F?style=flat-square" alt="Processamento">
  <img src="https://img.shields.io/badge/AN%C3%81LISE-Python%20%2B%20ML-3776AB?style=flat-square" alt="Análise">
</p>

- **PostgreSQL / Neon:** persistência dos registros transacionais.
- **Debezium:** captura de alterações por Change Data Capture.
- **Kafka / Avro:** distribuição e serialização dos eventos.
- **Flink SQL:** enriquecimento e processamento de eventos em fluxo.
- **Python / Machine Learning:** classificação supervisionada offline para análise de fraude.

A execução da infraestrutura utiliza `./setup.sh`, com as variáveis locais configuradas a partir de `.env.example`. Credenciais e arquivos `.env` não devem ser versionados.

## Machine Learning

O módulo complementar `ml-fraud-detection/` implementa classificação supervisionada sobre uma base pública de transações de cartão. A análise compara Regressão Logística, Random Forest e XGBoost, considerando o desbalanceamento da classe fraude.

**Componentes do estudo:**
- Transformação logarítmica de `Amount` e preparação dos dados.
- Divisão estratificada entre treino, validação e teste.
- Precisão, recall, F1, ROC-AUC, Average Precision e matriz de confusão.
- Avaliação de limiar de decisão e busca de hiperparâmetros orientada a recall.
- Importância de variáveis e explicabilidade com SHAP.

<p align="center">
  <a href="ml-fraud-detection/notebooks/deteccao_anomalias_transacoes.ipynb"><img src="https://img.shields.io/badge/ABRIR_NOTEBOOK-Jupyter%20%2F%20Colab-F37626?style=for-the-badge&logo=jupyter&logoColor=white" alt="Abrir notebook"></a>
  <a href="ml-fraud-detection/README.md"><img src="https://img.shields.io/badge/RESULTADOS-E%20METODOLOGIA-2563EB?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resultados e metodologia"></a>
</p>

O CSV é obtido diretamente da URL pública durante a execução e não é armazenado no repositório. As métricas documentadas no módulo correspondem ao holdout e à configuração descritos no respectivo README. As saídas gráficas, a busca de hiperparâmetros e a execução integral do notebook devem ser salvas após a execução no Colab.

## Qualidade e governança

O repositório possui workflows de automação para verificações estáticas e testes do módulo de Machine Learning.

- **Quality Gate:** Gitleaks, sintaxe Bash, ShellCheck e validação de arquivos JSON.
- **ML Fraud Quality Gate:** execução dos testes unitários do módulo.
- **Dependabot:** propostas de atualização das GitHub Actions.
- **Proteção de credenciais:** `.env` é local e está incluído no `.gitignore`.

As verificações estáticas e os testes automatizados não substituem testes de integração com serviços cloud nem uma auditoria especializada de segurança. A compatibilidade semântica de schemas e consultas deve ser validada no ambiente de execução.

## Execução

1. Clone o repositório e instale a Confluent CLI e `jq`.
2. Autentique a CLI com `confluent login`.
3. Configure o arquivo `.env` com base em `.env.example`, informando host, porta, banco, usuário e senha PostgreSQL com permissão de replicação lógica.
4. Execute `./setup.sh`. O script provisiona recursos Confluent Cloud, cria ACLs de menor privilégio, gera uma chave Kafka temporária para o service account do conector e cria o PostgreSQL CDC Source V2. A configuração temporária com segredos é removida ao final.
5. Confirme o estado do conector com `confluent connect cluster list` e valide a chegada de eventos nos tópicos `cdc_payments.*`.
6. Para executar o processamento Flink, registre as tabelas de origem e destino no catálogo do ambiente e então aplique o modelo SQL em `sql/fraud_detection.sql`.
7. Para a análise batch de fraude, abra o notebook no Google Colab e execute as células em sequência.

## Tecnologias

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Apache_Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white" alt="Apache Kafka">
  <img src="https://img.shields.io/badge/Debezium-000000?style=flat-square&logo=debezium&logoColor=white" alt="Debezium">
  <img src="https://img.shields.io/badge/Apache_Flink-E6526F?style=flat-square&logo=apacheflink&logoColor=white" alt="Apache Flink">
  <img src="https://img.shields.io/badge/Avro-BD1E2D?style=flat-square&logo=apache&logoColor=white" alt="Avro">
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/XGBoost-EC6B23?style=flat-square" alt="XGBoost">
  <img src="https://img.shields.io/badge/SHAP-7C3AED?style=flat-square" alt="SHAP">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">
</p>

---

## API de inferência antifraude

O repositório inclui uma camada REST para pontuação síncrona de risco transacional. Consulte [README_API.md](README_API.md) e [API_DEPLOYMENT.md](API_DEPLOYMENT.md) para contrato de entrada, autenticação direta por chave privada, endpoints, testes e implantação. O serviço exige componentes anonimizados V1–V28 compatíveis com o benchmark; não converte dados convencionais de pagamentos e não deve ser usado para decisões financeiras reais sem validação específica.

## Links profissionais

<p align="center">
  <a href="https://rafael-tozato-hub.vercel.app/"><img src="https://img.shields.io/badge/PORTF%C3%93LIO_PROFISSIONAL-Acessar_Hub-0F172A?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfólio profissional"></a>
  <a href="https://tozato-ai-core.vercel.app/"><img src="https://img.shields.io/badge/TOZATO_AI_CORE-Acessar-312E81?style=for-the-badge&logo=openai&logoColor=white" alt="Tozato AI Core"></a>
  <a href="https://www.linkedin.com/in/rafaeltozato81"><img src="https://img.shields.io/badge/LINKEDIN-Perfil-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://github.com/Rafael-TOZATO"><img src="https://img.shields.io/badge/GITHUB-Reposit%C3%B3rios-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"></a>
</p>
<p align="center">
  <a href="Curr%C3%ADculo_Executivo_Rafael_Ornelas_Tozato.pdf"><img src="https://img.shields.io/badge/CURR%C3%8DCULO-Visualizar_PDF-166534?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Currículo executivo"></a>
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato"><img src="https://img.shields.io/badge/AGENSI.IO-Perfil-334155?style=for-the-badge" alt="Agensi.io"></a>
  <a href="https://medium.com/@ornelas.tozato"><img src="https://img.shields.io/badge/MEDIUM-Artigos-000000?style=for-the-badge&logo=medium&logoColor=white" alt="Medium"></a>
  <a href="https://dev.to/rafaeltozato"><img src="https://img.shields.io/badge/DEV.TO-Community-0A0A0A?style=for-the-badge&logo=devdotto&logoColor=white" alt="DEV.to"></a>
  <a href="https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209"><img src="https://img.shields.io/badge/MICROSOFT_LEARN-Transcript-5E5E5E?style=for-the-badge&logo=microsoft&logoColor=white" alt="Microsoft Learn"></a>
  <a href="mailto:ornelas.tozato@gmail.com"><img src="https://img.shields.io/badge/CONTATO-E--mail-B91C1C?style=for-the-badge&logo=gmail&logoColor=white" alt="E-mail"></a>
</p>

<p align="center"><sub>Projeto técnico de portfólio — Rafael Ornelas Tozato</sub></p>
