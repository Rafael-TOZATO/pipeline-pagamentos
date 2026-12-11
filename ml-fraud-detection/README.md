# Detecção de Fraudes em Cartões — Machine Learning

Módulo de classificação supervisionada complementar ao pipeline de pagamentos em tempo real. A camada existente de PostgreSQL, CDC Debezium, tópicos Avro e Flink SQL permanece preservada. Este módulo acrescenta análise batch sobre o dataset público de cartões.

## Objetivo e desbalanceamento

O alvo `Class` vale 1 para fraude e 0 para transação normal. A base contém 284.807 transações, das quais 492 são fraudes, correspondendo a aproximadamente 0,1727%. Acurácia isolada é inadequada: comparar precisão, recall, F1, Average Precision/PR-AUC, ROC-AUC e matriz de confusão.

## Executar no Google Colab

1. Abra `notebooks/deteccao_anomalias_transacoes.ipynb` no Colab.
2. Execute as células em ordem. O notebook lê diretamente a URL pública da base; o CSV não deve ser versionado.
3. As métricas e tabelas de avaliação estão registradas no notebook. As células de visualização reproduzem as curvas ROC, Precisão-Recall, importância das variáveis e explicabilidade SHAP ao executar o notebook.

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
6. Ajuste de limiar e GridSearchCV orientado a recall.
7. Importância das variáveis e explicabilidade SHAP.

## Prevenção de vazamento

Imputação e padronização ficam dentro dos pipelines e são ajustadas no treino. A seleção do modelo e a análise de limiar usam validação; o teste final permanece separado até a avaliação final.

## Relação com o pipeline de pagamentos

A camada de streaming identifica padrões operacionais e eventos em janelas temporais. Este módulo demonstra classificação supervisionada offline sobre atributos transacionais. São componentes complementares, não substitutos.

## Resultados medidos — holdout estratificado

Execução sobre o dataset integral, com divisão estratificada de 60% para treino, 20% para validação e 20% para teste, estado aleatório 42 e limiar 0,30. Os modelos foram comparados na validação. Os parâmetros foram dimensionados para execução reproduzível em ambiente de recursos limitados: Random Forest com 25 árvores e XGBoost com 100 estimadores.

### Comparação na validação

| Modelo | Precisão fraude | Recall fraude | F1 fraude | ROC-AUC | Average Precision |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0,8736 | 0,7677 | 0,8172 | 0,9234 | 0,8055 |
| Regressão Logística | 0,0301 | 0,9091 | 0,0583 | 0,9749 | 0,6773 |
| XGBoost | 0,0951 | 0,8586 | 0,1712 | 0,9741 | 0,6757 |

O Random Forest apresentou a maior Average Precision e o melhor F1 na validação, no limiar 0,30.

### Avaliação final — teste

| Métrica | Resultado |
|---|---:|
| Precisão fraude | 0,8617 |
| Recall fraude | 0,8265 |
| F1 fraude | 0,8438 |
| ROC-AUC | 0,9484 |
| Average Precision | 0,8434 |

Matriz de confusão do Random Forest no teste:

| | Previsto normal | Previsto fraude |
|---|---:|---:|
| Real normal | 56.851 | 13 |
| Real fraude | 17 | 81 |

### Sensibilidade ao limiar — Random Forest na validação

| Limiar | Precisão | Recall | F1 |
|---:|---:|---:|---:|
| 0,10 | 0,7596 | 0,7980 | 0,7783 |
| 0,20 | 0,8478 | 0,7879 | 0,8168 |
| 0,30 | 0,8736 | 0,7677 | 0,8172 |
| 0,40 | 0,9125 | 0,7374 | 0,8156 |
| 0,50 | 0,9481 | 0,7374 | 0,8295 |
| 0,60 | 0,9452 | 0,6970 | 0,8023 |

### Busca de hiperparâmetros

O GridSearchCV foi executado com scoring por recall, em amostra estratificada de 3.000 observações do treino, validação cruzada de 2 folds e duas configurações de C. Melhor parâmetro: `C=0.1`; recall médio na validação cruzada: 0,5000. O escopo reduzido está explícito no notebook e não deve ser interpretado como busca exaustiva sobre todo o conjunto de treino.

## Explicabilidade e limitações

A importância das variáveis e os valores SHAP foram calculados para o Random Forest usando uma amostra de 100 registros do conjunto de teste. As variáveis `V1` a `V28` são componentes PCA anonimizados; SHAP explica contribuições do modelo nesses componentes, sem revelar diretamente atributos originais de cartão ou identidade.

Os resultados pertencem a esta divisão e configuração. A escolha operacional do limiar depende do custo relativo de falsos positivos e falsos negativos. Antes de uso operacional, recomenda-se validação temporal, monitoramento de deriva e calibração de probabilidades.
