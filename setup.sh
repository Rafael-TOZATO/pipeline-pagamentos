#!/usr/bin/env bash
set -Eeuo pipefail
umask 077

ENVIRONMENT_NAME="${CONFLUENT_ENVIRONMENT_NAME:-desafio-final}"
CLUSTER_NAME="${KAFKA_CLUSTER_NAME:-desafio-basic}"
CLOUD="${KAFKA_CLOUD:-aws}"
REGION="${KAFKA_REGION:-us-east-1}"
TOPIC_PREFIX="${KAFKA_TOPIC_PREFIX:-cdc_payments}"
CONNECTOR_NAME="PostgresCdcSourceV2Connector_Payments"

echo "=== Provisionamento do pipeline CDC de pagamentos ==="

if [[ ! -f .env ]]; then
  echo "Erro: arquivo .env não encontrado. Copie .env.example para .env."
  exit 1
fi
if ! command -v confluent >/dev/null 2>&1; then
  echo "Erro: Confluent CLI não encontrado."
  exit 1
fi
if ! command -v jq >/dev/null 2>&1; then
  echo "Erro: jq não encontrado."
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

for file in connectors/cdc.json schemas/payment_v2.avsc schemas/payment_v3.avsc; do
  [[ -s "$file" ]] || { echo "Erro: arquivo obrigatório ausente: $file"; exit 1; }
done

# A autenticação administrativa da Confluent CLI é feita previamente com:
# confluent login
if ! confluent environment list --output json >/dev/null 2>&1; then
  echo "Erro: Confluent CLI sem sessão válida. Execute confluent login e repita."
  exit 1
fi

echo "[1/7] Criando ambiente Confluent..."
environment_json=$(confluent environment create "$ENVIRONMENT_NAME" --set-default --output json)
environment_id=$(jq -er '.id' <<<"$environment_json")

echo "[2/7] Criando cluster Kafka..."
cluster_json=$(confluent kafka cluster create "$CLUSTER_NAME" --type BASIC --cloud "$CLOUD" --region "$REGION" --environment "$environment_id" --output json)
cluster_id=$(jq -er '.id' <<<"$cluster_json")
confluent kafka cluster use "$cluster_id"

echo "[3/8] Aguardando o cluster Kafka ficar operacional..."
cluster_status=""
for attempt in $(seq 1 30); do
  cluster_status=$(confluent kafka cluster describe "$cluster_id" --output json | jq -r '.status // empty')
  if [[ "$cluster_status" == "UP" || "$cluster_status" == "READY" ]]; then
    break
  fi
  echo "Cluster ainda não está pronto (status: ${cluster_status:-desconhecido}); tentativa $attempt/30."
  sleep 10
done
if [[ "$cluster_status" != "UP" && "$cluster_status" != "READY" ]]; then
  echo "Erro: cluster Kafka não ficou operacional dentro do limite de espera."
  exit 1
fi

echo "[4/8] Confirmando Schema Registry do ambiente..."
# Em Confluent CLI v4, o Schema Registry é provisionado automaticamente no ambiente
# após a criação do primeiro cluster Kafka.
confluent schema-registry cluster describe --output json >/dev/null

echo "[5/8] Criando identidades e permissões de menor privilégio..."
producer_sa=$(confluent iam service-account create payments-cdc-producer --description "PostgreSQL CDC source connector" --output json | jq -er '.id')
consumer_sa=$(confluent iam service-account create payments-stream-consumer --description "Payments stream consumer" --output json | jq -er '.id')

confluent kafka acl create --allow --service-account "$producer_sa" --operations describe --cluster-scope
confluent kafka acl create --allow --service-account "$producer_sa" --operations create,write --prefix --topic "$TOPIC_PREFIX"
confluent kafka acl create --allow --service-account "$consumer_sa" --operations read --prefix --topic "$TOPIC_PREFIX"
confluent kafka acl create --allow --service-account "$consumer_sa" --operations read --prefix --consumer-group "payments-"

echo "[6/8] Gerando credencial Kafka restrita ao service account do conector..."
key_json=$(confluent api-key create --resource "$cluster_id" --service-account "$producer_sa" --description "Payments CDC connector" --output json)
kafka_api_key=$(jq -er '.key' <<<"$key_json")
kafka_api_secret=$(jq -er '.secret' <<<"$key_json")

echo "[7/8] Gerando configuração efêmera do conector CDC..."
tmp_config=$(mktemp)
trap 'rm -f "$tmp_config"' EXIT
jq \
  --arg name "$CONNECTOR_NAME" \
  --arg topic_prefix "$TOPIC_PREFIX" \
  --arg kafka_key "$kafka_api_key" \
  --arg kafka_secret "$kafka_api_secret" \
  --arg db_host "$POSTGRES_HOST" \
  --arg db_port "$POSTGRES_PORT" \
  --arg db_user "$POSTGRES_USER" \
  --arg db_password "$POSTGRES_PASSWORD" \
  --arg db_name "$POSTGRES_DB" \
  '. + {
    name: $name,
    "kafka.api.key": $kafka_key,
    "kafka.api.secret": $kafka_secret,
    "database.hostname": $db_host,
    "database.port": $db_port,
    "database.user": $db_user,
    "database.password": $db_password,
    "database.dbname": $db_name,
    "topic.prefix": $topic_prefix
  }' connectors/cdc.json > "$tmp_config"
chmod 600 "$tmp_config"

echo "[8/8] Criando conector PostgreSQL CDC Source V2..."
confluent connect cluster create --config-file "$tmp_config"

echo "Aguardando o conector entrar em RUNNING..."
connector_status=""
for attempt in $(seq 1 30); do
  connector_status=$(confluent connect cluster list --output json | jq -r --arg name "$CONNECTOR_NAME" '.[] | select(.name == $name) | .status' | head -n 1)
  if [[ "$connector_status" == "RUNNING" ]]; then
    break
  fi
  if [[ "$connector_status" == "FAILED" ]]; then
    echo "Erro: o conector entrou em FAILED. Consulte os logs no Confluent Cloud."
    exit 1
  fi
  echo "Conector ainda não está pronto (status: ${connector_status:-desconhecido}); tentativa $attempt/30."
  sleep 10
done
if [[ "$connector_status" != "RUNNING" ]]; then
  echo "Erro: conector não atingiu RUNNING dentro do limite de espera."
  exit 1
fi

echo "Conector CDC operacional. Verifique a chegada de eventos nos tópicos ${TOPIC_PREFIX}.*."
echo "O segredo Kafka foi mantido apenas na configuração temporária e não foi gravado no repositório."
