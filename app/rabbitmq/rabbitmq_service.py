import aio_pika
from app.core.config import get_settings

settings = get_settings()


async def get_connection():
    return await aio_pika.connect_robust(
        host=settings.RABBIT_HOST,
        port=settings.RABBIT_PORT,
        login=settings.RABBIT_USER,
        password=settings.RABBIT_PASSWORD
    )


async def publish_message(message: str, queue_name: str = None):
    queue_name = queue_name or settings.RABBIT_QUEUE

    connection = await get_connection()

    async with connection:
        channel = await connection.channel()
        queue = await channel.declare_queue(queue_name, durable=True)

        await channel.default_exchange.publish(
            aio_pika.Message(body=message.encode()),
            routing_key=queue_name
        )

    print(f"[RabbitMQ] Message sent → {message}")
