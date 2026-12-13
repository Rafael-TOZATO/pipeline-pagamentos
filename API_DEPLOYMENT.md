# API de detecção de fraude — implantação

## Escopo
Este serviço expõe inferência síncrona do modelo Random Forest treinado com o benchmark público de cartões. O serviço recebe os componentes anonimizados V1–V28, o tempo relativo e o valor da transação. Não é possível inferir os componentes PCA a partir de dados cadastrais comuns; a integração com dados reais exige uma transformação compatível e validada.

## Endpoints
- `GET /`: metadados e links.
- `GET /health`: saúde do processo e disponibilidade do modelo.
- `POST /transactions/score`: pontuação individual.
- `POST /transactions/batch-score`: lote de até 100 transações.
- `GET /docs`: OpenAPI/Swagger.

## Exemplo de requisição
Use o payload sintético em `examples/rapidapi-score-request.json` como modelo estrutural. Os valores V1–V28 do exemplo são apenas ilustrativos e não representam uma transação real nem uma transformação validada.

```bash
curl -X POST https://SEU-HOST/transactions/score \\
  -H 'Content-Type: application/json' \\
  -H 'X-RapidAPI-Proxy-Secret: $RAPIDAPI_PROXY_SECRET' \\
  --data-binary @examples/rapidapi-score-request.json
```

## Treinamento
O Dockerfile instala dependências e treina o artefato durante a construção da imagem. Para treino local:
```bash
pip install -r requirements-api.txt
python scripts/train_model.py
```

## Execução local
```bash
uvicorn api.main:app --reload
```
O modelo precisa existir em `artifacts/fraud_model.joblib`. O endpoint de saúde permanece acessível sem o modelo; os endpoints de pontuação retornam HTTP 503 até que o artefato seja carregado.

## RapidAPI
1. Hospede o container em um serviço público HTTPS compatível com Docker.
2. Cadastre a URL base do serviço como API host na RapidAPI.
3. Configure `RAPIDAPI_PROXY_SECRET` no ambiente do host com o segredo fornecido pela RapidAPI.
4. Mantenha `REQUIRE_RAPIDAPI_SECRET=true`. A API valida `X-RapidAPI-Proxy-Secret`.
5. Importe o contrato OpenAPI de `/openapi.json` e configure planos, limites e preços no painel RapidAPI.

A RapidAPI administra a autenticação dos consumidores e a cobrança de planos. O segredo do proxy protege o host contra chamadas diretas que não passem pelo gateway. Não publique o segredo no repositório.

## Variáveis de ambiente
- `RAPIDAPI_PROXY_SECRET`: segredo privado do proxy.
- `REQUIRE_RAPIDAPI_SECRET`: exige segredo configurado.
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
