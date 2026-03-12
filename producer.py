import json
import time
import uuid
import pika

QUEUE_NAME = "events.task"

def main() -> None:
    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()

    channel.queue_declare(queue=QUEUE_NAME, durable=True)

    for i in range(1, 6):
        payload = {
            "event_id": str(uuid.uuid4()),
            "type": "task.created",
            "sequence": i,
            "message": f"event ke-{i}",
            "timestamp": time.time(),
        }
        body = json.dumps(payload).encode("utf-8")

        channel.basic_publish(
            exchange="",
            routing_key=QUEUE_NAME,
            body=body,
            properties=pika.BasicProperties(delivery_mode=2),
        )
        print(f"[producer] sent: {payload}")
        time.sleep(0.5)

    connection.close()

if __name__ == "__main__":
    main()