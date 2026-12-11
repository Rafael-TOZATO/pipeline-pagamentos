# Detecção de Fraudes em Cartões — Machine Learning

Módulo de classificação supervisionada complementar ao pipeline de pagamentos em tempo real. A camada existente de PostgreSQL, CDC Debezium, tópicos Avro e Flink SQL permanece preservada. Este módulo acrescenta análise batch sobre o dataset público de cartões.

## Objetivo e desbalanceamento

O alvo `Class` vale 1 para fraude e 0 para transação normal. A base contém 284.807 transações, das quais 492 são fraudes, correspondendo a aproximadamente 0,1727%. Acurácia isolada é inadequada: comparar precisão, recall, F1, Average Precision, ROC-AUC e matriz de confusão.

## Executar no Google Colab

1. Abra [o notebook de detecção de anomalias](notebooks/deteccao_anomalias_transacoes.ipynb) no GitHub.
2. Selecione **Open in Colab** ou faça o download do notebook e abra-o no Google Colab.
3. Execute as células em ordem. O notebook lê a URL pública do dataset; o CSV não é versionado no repositório.
4. A execução integral foi validada: exploração, divisão estratificada, três modelos, curvas ROC e Precisão-Recall, ajuste de limiar, GridSearchCV, avaliação no teste, importância de variáveis e SHAP.

## Estrutura

- `notebooks/`: análise, comparação, limiar e explicabilidade.
- `src/fraud_pipeline.py`: ingestão, preparação e construção dos modelos.
- `tests/`: testes unitários.
- `requirements.txt`: dependências.

## Etapas analíticas validadas

1. Exploração e proporção de fraudes.
2. Transformação `log1p` de `Amount`.
3. Divisão estratificada: 60% treino, 20% validação e 20% teste.
4. Regressão Logística, Random Forest e XGBoost com ponderação de classe.
5. Comparação por precisão, recall, F1, ROC-AUC e Average Precision.
6. Ajuste de limiar e GridSearchCV orientado a recall.
7. Importância das variáveis e explicabilidade SHAP sobre amostra de 100 transações.

## Resultados efetivamente executados

Execução sobre o dataset integral, estado aleatório 42 e limiar 0,30. O Random Forest apresentou a maior Average Precision na validação e foi avaliado no conjunto de teste separado.

### Comparação na validação

| Modelo | Precisão | Recall | F1 | ROC-AUC | Average Precision |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0,8736 | 0,7677 | 0,8172 | 0,9234 | 0,8055 |
| Regressão Logística | 0,0301 | 0,9091 | 0,0583 | 0,9749 | 0,6773 |
| XGBoost | 0,0951 | 0,8586 | 0,1712 | 0,9741 | 0,6757 |

### Avaliação final — teste

| Métrica | Resultado |
|---|---:|
| Precisão fraude | 0,9231 |
| Recall fraude | 0,8571 |
| F1 fraude | 0,8889 |
| ROC-AUC | 0,9432 |
| Average Precision | 0,8409 |

Matriz de confusão:

| | Previsto normal | Previsto fraude |
|---|---:|---:|
| Real normal | 56.857 | 7 |
| Real fraude | 14 | 84 |

### Busca de hiperparâmetros

GridSearchCV executado com scoring por recall, amostra estratificada de 3.000 registros, validação cruzada de 2 folds e duas configurações de C. Melhor parâmetro: `C=0.1`; recall médio na validação cruzada: 0,5000. A busca reduzida não equivale a uma otimização exaustiva.

## Prevenção de vazamento e limitações

Imputação e padronização ficam dentro dos pipelines. A seleção do modelo usa validação e o teste permanece separado. As variáveis `V1` a `V28` são componentes PCA anonimizados; SHAP explica contribuições do modelo nesses componentes, sem revelar diretamente atributos originais de cartão ou identidade.

Os resultados pertencem a esta divisão e configuração. A escolha operacional do limiar depende do custo relativo de falsos positivos e falsos negativos. Antes de uso operacional, recomenda-se validação temporal, monitoramento de deriva e calibração de probabilidades.

## Relação com o pipeline de pagamentos

A camada de streaming identifica padrões operacionais e eventos em janelas temporais. Este módulo demonstra classificação supervisionada offline sobre atributos transacionais. São componentes complementares, não substitutos.
