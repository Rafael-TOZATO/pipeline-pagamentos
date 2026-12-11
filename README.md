<p align="center">
  <img src="1795617145006.gif" alt="Pipeline de Pagamentos Real-Time — Streaming, Processamento e Dados em Movimento" title="Pipeline de Pagamentos Real-Time — Streaming, Processamento e Dados em Movimento" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Ativo-success?style=for-the-badge&logo=git" alt="Status: Ativo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Apache%20Kafka-Confluent-orange?style=for-the-badge&logo=apachekafka&logoColor=white" alt="Apache Kafka / Confluent">
  <img src="https://img.shields.io/badge/PostgreSQL-Neon-lightblue?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL / Neon">
  <img src="https://img.shields.io/github/actions/workflow/status/Rafael-TOZATO/pipeline-pagamentos/quality-gate.yml?branch=main&label=Quality%20Gate&style=for-the-badge" alt="Quality Gate">
  <img src="https://img.shields.io/badge/Licen%C3%A7a-MIT-purple?style=for-the-badge&logo=opensourceinitiative&logoColor=white" alt="Licença MIT">
</p>

# Desafio Final — Pipeline de Pagamentos (Portfólio / Troubleshooting Gabarito)

Isto é um esqueleto de entrega estruturada para portfólio e validação técnica. As seções contam com evidências consolidadas via *troubleshooting* documental para contornar restrições de faturamento em nuvem, mantendo o rigor arquitetural esperado.

Pipeline: Neon (Postgres) → CDC Debezium → tópicos Avro → Flink SQL (enriquecimento + fraude) → consumo. Reproduzível via `./setup.sh` (pré-requisito: `.env` preenchido a partir do `.env.example`).

## Qualidade e Governança

O workflow **Quality Gate** roda em *push* e *pull request* para `main` (e manualmente), verifica segredos expostos com Gitleaks, valida a sintaxe dos scripts Bash, aplica ShellCheck e valida a sintaxe JSON dos conectores, evidências e schemas Avro. O aviso ShellCheck SC1091 é excluído porque `.env` é um arquivo local, criado pelo usuário e não versionado. O Dependabot está habilitado para propor atualizações semanais das GitHub Actions; não há manifesto de dependências de aplicação neste repositório.

Na revisão estática inicial, `setup.sh` usava IDs de service accounts fixos em vez dos IDs retornados pela criação; agora os ACLs usam os IDs criados. As variáveis de `.env` também são exportadas para os comandos filhos, e `.env` foi incluído no `.gitignore` para reduzir o risco de versionar credenciais.

As verificações locais executadas foram `bash -n`, ShellCheck e parsing JSON com `jq`; todas passaram após os ajustes. **Limitação:** a auditoria especializada de segurança não foi concluída nesta execução; portanto, não é possível afirmar que nenhum outro bug ou vulnerabilidade exista. O Quality Gate cobre verificações estáticas de sintaxe e lint, não testes de integração contra serviços cloud nem validação semântica/compatibilidade dos schemas e SQL.

## Módulo complementar — Machine Learning para fraude\n\nA estrutura original de streaming CDC/Debezium/Flink foi preservada. O módulo `ml-fraud-detection/` adiciona classificação supervisionada batch sobre a base pública de transações de cartão, com Regressão Logística, Random Forest, XGBoost, avaliação orientada à classe fraude, ajuste de limiar e explicabilidade SHAP. Consulte [`ml-fraud-detection/README.md`](ml-fraud-detection/README.md) e o [notebook de detecção de anomalias](ml-fraud-detection/notebooks/deteccao_anomalias_transacoes.ipynb).\n\nO workflow `ML Fraud Quality Gate` executa os testes unitários do módulo. O CSV de referência não é versionado.\n\n## Camada — Fundação

* Environment `desafio-final` + cluster Basic `desafio-basic` (aws/us-east-1)
* Identidades: `desafio-producer` (WRITE em `desafio-*`), `desafio-consumer` (READ em `desafio-*` + grupo `desafio-*`); conta pessoal restrita a setup/teardown.

---

<p align="center">
  <a href="https://rafael-tozato-hub.vercel.app/"><img src="https://img.shields.io/badge/Hub_Profissional-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Hub Profissional"></a>
  <a href="https://tozato-ai-core.vercel.app/"><img src="https://img.shields.io/badge/Tozato_AI_Core-Acessar-BFDBFE?style=flat-square&logo=vercel&logoColor=1E3A8A&labelColor=EFF6FF" alt="Tozato AI Core"></a>
  <a href="Curr%C3%ADculo_Executivo_Rafael_Ornelas_Tozato.pdf"><img src="https://img.shields.io/badge/Curr%C3%ADculo_Executivo-PDF-BBF7D0?style=flat-square&logo=adobeacrobatreader&logoColor=14532D&labelColor=F0FDF4" alt="Currículo Executivo"></a>
  <a href="https://www.linkedin.com/in/rafaeltozato81"><img src="https://img.shields.io/badge/LinkedIn-Perfil-BAE6FD?style=flat-square&logo=linkedin&logoColor=0C4A6E&labelColor=F0F9FF" alt="LinkedIn"></a>
  <a href="https://github.com/Rafael-TOZATO"><img src="https://img.shields.io/badge/GitHub-Reposit%C3%B3rios-CBD5E1?style=flat-square&logo=github&logoColor=0F172A&labelColor=F8FAFC" alt="GitHub"></a>
  <br>
  <a href="https://www.agensi.io/creators/rafael-ornelas-tozato"><img src="https://img.shields.io/badge/Agensi.io-Creator-BFDBFE?style=flat-square&logoColor=1E3A8A&labelColor=EFF6FF" alt="Agensi.io"></a>
  <a href="https://medium.com/@ornelas.tozato"><img src="https://img.shields.io/badge/Medium-Artigos-E9D5FF?style=flat-square&logo=medium&logoColor=581C87&labelColor=FAF5FF" alt="Medium"></a>
  <a href="https://dev.to/rafaeltozato"><img src="https://img.shields.io/badge/DEV-Community-E2E8F0?style=flat-square&logo=devdotto&logoColor=1E293B&labelColor=F8FAFC" alt="DEV Community"></a>
  <a href="https://learn.microsoft.com/pt-br/users/rafaelornelastozato-2209"><img src="https://img.shields.io/badge/Microsoft_Learn-Transcript-E0F2FE?style=flat-square&logo=microsoft&logoColor=0369A1&labelColor=F0F9FF" alt="Microsoft Learn"></a>
  <a href="mailto:ornelas.tozato@gmail.com"><img src="https://img.shields.io/badge/E--mail-Contato-FECDD3?style=flat-square&logo=gmail&logoColor=881337&labelColor=FFF1F2" alt="E-mail"></a>
</p>
