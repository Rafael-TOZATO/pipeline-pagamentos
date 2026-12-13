# Real-Time Payment Fraud Detection API

Camada HTTP de inferência para o projeto [pipeline-pagamentos](https://github.com/Rafael-TOZATO/pipeline-pagamentos). A API acrescenta pontuação síncrona de risco sem substituir a arquitetura de streaming existente.

Consulte [API_DEPLOYMENT.md](API_DEPLOYMENT.md) para instalação, configuração do gateway RapidAPI, endpoints, variáveis de ambiente e limitações do modelo.

**Importante:** o modelo atual foi treinado com variáveis PCA anonimizadas V1–V28. Uma integração comercial com transações reais requer transformação de entrada compatível, validada e documentada. Não use a saída como decisão financeira automática.
