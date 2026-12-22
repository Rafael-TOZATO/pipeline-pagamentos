-- Flink SQL template for velocity-based fraud alerts.
-- Source and sink tables must be registered in the target Flink catalog before execution.
SET 'sql.tables.scan.idle-timeout' = '5s';

CREATE TEMPORARY VIEW transactions_enriched AS
SELECT
    tx_id,
    account_id,
    card_id,
    amount,
    `timestamp` AS tx_timestamp,
    PROCTIME() AS proc_time
FROM transactions;

INSERT INTO desafio_fraud_detected
SELECT
    card_id,
    'RULE_VELOCITY' AS detection_rule,
    COUNT(*) AS transaction_count,
    MIN(tx_timestamp) AS window_start,
    MAX(tx_timestamp) AS window_end,
    CURRENT_TIMESTAMP AS alert_timestamp
FROM TABLE(
    TUMBLE(
        TABLE transactions_enriched,
        DESCRIPTOR(tx_timestamp),
        INTERVAL '60' SECOND
    )
)
GROUP BY card_id, window_start, window_end
HAVING COUNT(*) >= 3;
