# How to Run the Project

## 1. Install dependencies
```pip install -r requirements.txt```

## 2. Configure environment variables
Create a .env file in the project root and add:
DATABASE_URL=postgresql+asyncpg://USER:PASSWORD@localhost/DBNAME

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

# Redis
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
REDIS_EXPIRE=60

# RabbitMQ
RABBIT_HOST=localhost
RABBIT_PORT=5672
RABBIT_USER=guest
RABBIT_PASSWORD=guest
RABBIT_QUEUE=notifications

