# Detecção de Fraudes em Cartões — Machine Learning

Módulo de classificação supervisionada complementar ao pipeline de pagamentos em tempo real. A camada existente de PostgreSQL, CDC Debezium, tópicos Avro e Flink SQL permanece preservada. Este módulo acrescenta análise batch sobre o dataset público de cartões.

## Objetivo e desbalanceamento
O alvo `Class` vale 1 para fraude e 0 para transação normal. A classe fraude é rara. Acurácia isolada é inadequada: comparar precisão, recall, F1 e Average Precision/PR-AUC, além de ROC-AUC e matriz de confusão.

## Executar no Google Colab
1. Abra `notebooks/deteccao_anomalias_transacoes.ipynb` no Colab.
2. Execute as células em ordem. O notebook lê diretamente a URL pública da base; o CSV não deve ser versionado.
3. Salve as saídas de execução no notebook antes de publicar a entrega.

## Estrutura
- `notebooks/`: análise, comparação, limiar e explicabilidade.
- `src/fraud_pipeline.py`: ingestão, preparação e construção dos modelos.
- `tests/`: testes unitários.
- `requirements.txt`: dependências.

## Etapas analíticas
1. Exploração e proporção de fraudes.
2. Transformação `log1p` de `Amount`.
3. Divisão treino, validação e teste com estratificação.
4. Regressão Logística, Random Forest e XGBoost com ponderação de classe.
5. Comparação por precisão, recall, F1, ROC-AUC e Average Precision.
6. Ajuste de limiar e busca de hiperparâmetros por recall.
7. Importância das variáveis e explicabilidade SHAP.

## Prevenção de vazamento
Transformadores ficam dentro dos pipelines e são ajustados somente no treino. Escolha de limiar e hiperparâmetros usa validação; o teste final fica separado para avaliação final.

## Relação com o pipeline de pagamentos
A camada de streaming identifica padrões operacionais e eventos em janelas temporais. Este módulo demonstra classificação supervisionada offline sobre atributos transacionais. São componentes complementares, não substitutos.

## Limitações
As variáveis `V1` a `V28` são componentes PCA anonimizados. SHAP explica contribuições do modelo nesses componentes, sem revelar diretamente atributos originais de cartão ou identidade.
