# API de detecção de fraude — implantação

## Escopo
Este serviço expõe inferência síncrona do modelo Random Forest treinado com o benchmark público de cartões. O serviço recebe os componentes anonimizados V1–V28, o tempo relativo e o valor da transação. Não é possível inferir os componentes PCA a partir de dados cadastrais comuns; a integração com dados reais exige uma transformação compatível e validada.

## Endpoints
- `GET /`: metadados e links.
- `GET /health`: saúde do processo e disponibilidade do modelo.
- `POST /transactions/score`: pontuação individual, exige `X-API-Key`.
- `POST /transactions/batch-score`: lote de até 100 transações, exige `X-API-Key`.
- `GET /docs`: OpenAPI/Swagger.

## Autenticação direta
A API utiliza uma chave privada própria, sem dependência da RapidAPI.

1. Gere uma chave aleatória forte, com pelo menos 32 bytes de entropia.
2. Cadastre-a na Vercel como variável de ambiente sensível chamada `API_KEY`, nos ambientes Production e Preview.
3. Envie a chave pelo cabeçalho HTTP `X-API-Key` em todas as chamadas de pontuação.
4. Nunca inclua a chave em código-fonte, repositório, exemplos públicos, parâmetros de URL ou logs.
5. Em caso de exposição, gere uma nova chave e atualize a variável. A rotação invalida a chave anterior após o novo deployment.

Exemplo:
```bash
curl -X POST https://SEU-HOST/transactions/score \
  -H 'Content-Type: application/json' \
  -H "X-API-Key: $API_KEY" \
  --data-binary @examples/rapidapi-score-request.json
```

Chamadas sem chave ou com chave inválida recebem HTTP 401. Se `API_KEY` não estiver configurada no servidor, os endpoints de pontuação falham de forma fechada com HTTP 503. Os endpoints `/` e `/health` permanecem públicos e não retornam segredos.

## Exemplo de requisição
Use o payload sintético em `examples/rapidapi-score-request.json` como modelo estrutural. Os valores V1–V28 do exemplo são apenas ilustrativos e não representam uma transação real nem uma transformação validada.

## Treinamento
O Dockerfile instala dependências e treina o artefato durante a construção da imagem. Para treino local:
```bash
pip install -r requirements-api.txt
python scripts/train_model.py
```

## Execução local
Configure `API_KEY` no ambiente local e execute:
```bash
uvicorn api.main:app --reload
```
O modelo precisa existir em `artifacts/fraud_model.joblib`. O endpoint de saúde permanece acessível sem o modelo; os endpoints de pontuação retornam HTTP 503 até que o artefato seja carregado.

## Variáveis de ambiente
- `API_KEY`: chave privada de autenticação dos consumidores; obrigatória para pontuação.
- `FRAUD_THRESHOLD`: limiar probabilístico entre 0 e 1, padrão 0.30.
- `MODEL_PATH`: caminho do artefato serializado.

## Limitações críticas
- O benchmark contém componentes PCA anonimizados. Clientes não podem enviar somente valor, moeda, titular e estabelecimento e esperar inferência válida.
- O modelo é demonstrativo e não está validado para decisões financeiras reais.
- O limiar deve ser calibrado conforme custos de falso positivo e falso negativo.
- Antes de uso real, executar validação temporal, monitoramento de deriva, calibração, revisão de segurança e avaliação regulatória.
- O Docker build baixa a base de treinamento pública e pode consumir tempo e memória relevantes. Não use a imagem de produção como ambiente de treinamento recorrente.

## Testes
```bash
pytest -q
```
