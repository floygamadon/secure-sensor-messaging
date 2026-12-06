from metrics import MetricsLogger

logger = MetricsLogger("test_metrics.csv")

message = {
    "sensor_id": "sensor_1",
    "topic": "temperature",
    "sequence": 1,
    "value": 25.31
}

logger.log_message(message, 5.2)

message["sequence"] = 2
logger.log_message(message, 8.4)

message["sequence"] = 3
logger.log_message(message, 1005.3)

logger.print_summary()
