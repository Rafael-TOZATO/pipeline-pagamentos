# Real-Time Payment Fraud Detection API

Camada HTTP de inferência para o projeto [pipeline-pagamentos](https://github.com/Rafael-TOZATO/pipeline-pagamentos). A API acrescenta pontuação síncrona de risco sem substituir a arquitetura de streaming existente.

A autenticação é direta, por chave privada própria, enviada no cabeçalho `X-API-Key`. A configuração operacional, os endpoints, os testes e os procedimentos de rotação estão documentados em [API_DEPLOYMENT.md](API_DEPLOYMENT.md). Não há dependência de gateway RapidAPI.

**Importante:** o modelo atual foi treinado com variáveis PCA anonimizadas V1–V28. Uma integração comercial com transações reais requer transformação de entrada compatível, validada e documentada. Não use a saída como decisão financeira automática.
