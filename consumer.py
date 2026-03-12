import json
import time
import pika

QUEUE_NAME = "events.task"

def process_message(channel: pika.adapters.blocking_connection.BlockingChannel, method, properties, body) -> None:
    payload = json.loads(body.decode("utf-8"))
    print(f"[consumer] received: {payload}")

    time.sleep(1)

    channel.basic_ack(delivery_tag=method.delivery_tag)

def main() -> None:
    connection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost"))
    channel = connection.channel()

    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=process_message)

    print("[consumer] waiting for messages")
    channel.start_consuming()

if __name__ == "__main__":
    main()
