import json
import asyncio
import aio_pika
from app.core.config import get_settings
from app.services.notification_service import NotificationService
from app.database import AsyncSessionLocal

settings = get_settings()
service = NotificationService()


async def on_message(message: aio_pika.IncomingMessage):
    async with message.process():
        data = json.loads(message.body)
        print(" [x] Received →", data)

        try:
            async with AsyncSessionLocal() as db:
                await service.save_notification(
                    user_id=data["user_id"],
                    message=data["message"],
                    db=db
                )

            print("✅ Notification saved")

        except Exception as e:
            print("❌ Error saving notification:", str(e))


async def start_worker():
    connection = await aio_pika.connect_robust(
        host=settings.RABBIT_HOST,
        port=settings.RABBIT_PORT,
        login=settings.RABBIT_USER,
        password=settings.RABBIT_PASSWORD
    )

    channel = await connection.channel()
    queue = await channel.declare_queue(settings.RABBIT_QUEUE, durable=True)

    print(f" [*] Waiting for messages on '{settings.RABBIT_QUEUE}' ...")

    await queue.consume(on_message)

    await asyncio.Future()   # run forever


if __name__ == "__main__":
    asyncio.run(start_worker())
