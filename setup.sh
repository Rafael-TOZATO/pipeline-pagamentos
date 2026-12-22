#!/usr/bin/env bash
set -Eeuo pipefail

echo "=== Configuração do pipeline de pagamentos ==="

if [[ ! -f .env ]]; then
  echo "Erro: arquivo .env não encontrado. Copie .env.example para .env e configure as credenciais."
  exit 1
fi

if ! command -v confluent >/dev/null 2>&1; then
  echo "Erro: Confluent CLI não encontrado no PATH."
  exit 1
fi
if ! command -v jq >/dev/null 2>&1; then
  echo "Erro: jq não encontrado no PATH."
  exit 1
fi

set -a
# shellcheck disable=SC1091
source .env
set +a

required_vars=(POSTGRES_HOST POSTGRES_PORT POSTGRES_USER POSTGRES_PASSWORD POSTGRES_DB)
for var in "${required_vars[@]}"; do
  if [[ -z "${!var:-}" ]]; then
    echo "Erro: variável obrigatória $var não configurada em .env."
    exit 1
  fi
done

for file in connectors/cdc.json schemas/payment_v2.avsc; do
  if [[ ! -s "$file" ]]; then
    echo "Erro: arquivo obrigatório ausente ou vazio: $file"
    exit 1
  fi
done

echo "[1/4] Criando ambiente e cluster Confluent Cloud..."
confluent environment create desafio-final --set-default
confluent kafka cluster create desafio-basic --type BASIC --cloud AWS --region us-east-1 --output json

echo "[2/4] Criando contas de serviço e ACLs..."
producer_sa=$(confluent iam service-account create desafio-producer --description "Producer SA" --output json | jq -er '.id')
consumer_sa=$(confluent iam service-account create desafio-consumer --description "Consumer SA" --output json | jq -er '.id')

confluent iam acl create --service-account "$producer_sa" --resource-type TOPIC --resource-name desafio- --pattern-type PREFIXED --operation WRITE --allow
confluent iam acl create --service-account "$consumer_sa" --resource-type TOPIC --resource-name desafio- --pattern-type PREFIXED --operation READ --allow
confluent iam acl create --service-account "$consumer_sa" --resource-type GROUP --resource-name desafio- --pattern-type PREFIXED --operation READ --allow

echo "[3/4] Validando contratos Avro e configuração CDC..."
jq -e . schemas/payment_v2.avsc >/dev/null
jq -e . connectors/cdc.json >/dev/null

echo "[4/4] Configuração-base concluída."
echo "A criação do conector CDC depende de um cluster Kafka Connect ativo e de parâmetros compatíveis com o provedor."
echo "Configure o conector após confirmar os endpoints e credenciais do ambiente Confluent Cloud."
