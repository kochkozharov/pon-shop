from app.application.services.user_service import ReviewCountUpdater
from app.config import settings

if __name__ == "__main__":
    ReviewCountUpdater(settings.KAFKA_BROKER_URL, "review_service_logs").run()
