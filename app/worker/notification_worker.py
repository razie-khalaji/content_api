import pika
import json
import asyncio
from app.core.config import get_settings
from app.services.notification_service import NotificationService

settings = get_settings()
service = NotificationService()

def callback(ch, method, properties, body):
    data = json.loads(body)
    print(" [x] Received →", data)

    asyncio.run(service.save_notification(
        user_id=data["user_id"],
        message=data["message"]
    ))

    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_worker():
    credentials = pika.PlainCredentials(settings.RABBIT_USER, settings.RABBIT_PASSWORD)

    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=settings.RABBIT_HOST,
            port=settings.RABBIT_PORT,
            credentials=credentials
        )
    )

    channel = connection.channel()
    channel.queue_declare(queue=settings.RABBIT_QUEUE, durable=True)

    print(" [*] Waiting for messages...")
    channel.basic_consume(
        queue=settings.RABBIT_QUEUE,
        on_message_callback=callback
    )

    channel.start_consuming()

if __name__ == "__main__":
    start_worker()
