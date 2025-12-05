import pika
from app.core.config import get_settings

settings = get_settings()

def get_connection():
    credentials = pika.PlainCredentials(
        settings.RABBIT_USER,
        settings.RABBIT_PASSWORD
    )

    return pika.BlockingConnection(
        pika.ConnectionParameters(
            host=settings.RABBIT_HOST,
            port=settings.RABBIT_PORT,
            credentials=credentials
        )
    )

def publish_message(message: str, queue_name: str = None):
    queue_name = queue_name or settings.RABBIT_QUEUE

    connection = get_connection()
    channel = connection.channel()

    channel.queue_declare(queue=queue_name, durable=True)

    channel.basic_publish(
        exchange='',
        routing_key=queue_name,
        body=message
    )

    connection.close()

    print(f"[RabbitMQ] Message sent → {message}")
