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

## Resultados medidos — holdout estratificado

Execução realizada sobre o arquivo completo de referência, com divisão estratificada de 80% para treino e 20% para teste, estado aleatório 42 e limiar de decisão 0,30. O teste contém 56.962 transações, das quais 98 são fraudes. Os parâmetros dos modelos foram fixados no módulo para reproduzir esta configuração.

| Modelo | Precisão fraude | Recall fraude | F1 fraude | ROC-AUC | Average Precision |
|---|---:|---:|---:|---:|---:|
| Regressão Logística | 0,0262 | 0,9184 | 0,0510 | 0,9711 | 0,7113 |
| Random Forest | 0,8632 | 0,8367 | 0,8497 | 0,9467 | 0,8537 |
| XGBoost | 0,2377 | 0,8878 | 0,3750 | 0,9808 | 0,8326 |

O Random Forest apresentou o melhor F1 e Average Precision entre os modelos testados nesse holdout. No limiar 0,30, a matriz de confusão do Random Forest foi: 56.851 verdadeiros negativos, 13 falsos positivos, 16 falsos negativos e 82 verdadeiros positivos.

### Sensibilidade ao limiar — Random Forest

| Limiar | Precisão | Recall | F1 |
|---:|---:|---:|---:|
| 0,10 | 0,7016 | 0,8878 | 0,7838 |
| 0,20 | 0,8252 | 0,8673 | 0,8458 |
| 0,30 | 0,8632 | 0,8367 | 0,8497 |
| 0,40 | 0,9294 | 0,8061 | 0,8634 |
| 0,50 | 0,9494 | 0,7653 | 0,8475 |
| 0,60 | 0,9615 | 0,7653 | 0,8523 |

O limiar 0,30 é mantido para comparação com a proposta do desafio. A escolha operacional depende do custo relativo de falsos positivos e falsos negativos. Os valores acima são resultados desta divisão e configuração, não uma garantia de desempenho em outras amostras.

O notebook contém a busca de hiperparâmetros por recall e a análise SHAP para o Random Forest. As saídas gráficas e a execução reprodutível devem ser salvas após executar todas as células no Colab.
