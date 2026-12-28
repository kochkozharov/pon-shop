#!/bin/sh
exec docker compose exec -T kafka /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server localhost:9092 --topic review_service_logs --from-beginning
