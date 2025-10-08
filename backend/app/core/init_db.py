from sqlalchemy.orm import Session
from passlib.context import CryptContext
import logging

from app.core.database import SessionLocal, engine, Base
from app.models.user import User


logger = logging.getLogger(__name__)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def init_db() -> None:

    logger.info("🧱 Creating database tables (if not exist)...")
    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()
    try:
        user_count = db.query(User).count()

        if user_count == 0:
            logger.info("📝 No users found. Creating default admin user...")

            admin_user = User(
                first_name="Admin",
                last_name="User",
                email="admin@example.com",
                hashed_password=pwd_context.hash("admin123"),
                is_active=True,
            )

            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)

            logger.info("✅ Admin user created successfully!")
            logger.info("   📧 Email: admin@example.com")
            logger.info("   🔑 Password: admin123")
            logger.info("   ⚠️  Please change the password after first login!")
        else:
            logger.info(
                f"ℹ️ Database already has {user_count} user(s). Skipping initialization."
            )

    except Exception as e:
        logger.error(f"❌ Error initializing database: {e}")
        db.rollback()
        raise
    finally:
        db.close()
        logger.info("✅ Database initialization completed.")
