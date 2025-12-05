import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.models import user, post, comment, notification

import pika
import json
import asyncio
from app.core.config import get_settings
from app.database import AsyncSessionLocal
from app.services.notification_service import NotificationService

settings = get_settings()
service = NotificationService()


def callback(ch, method, properties, body):
    data = json.loads(body)
    print(" [x] Received →", data)

    async def process():
        try:
            async with AsyncSessionLocal() as db:
                await service.save_notification(
                    user_id=data["user_id"],
                    message=data["message"],
                    db=db
                )
            print("✅ Notification saved to DB")

        except Exception as e:
            print("❌ ERROR while saving notification:", e)

    asyncio.run(process())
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

    print(f" Waiting for messages in '{settings.RABBIT_QUEUE}' ...")
    channel.basic_consume(
        queue=settings.RABBIT_QUEUE,
        on_message_callback=callback
    )

    channel.start_consuming()


if __name__ == "__main__":
    start_worker()
