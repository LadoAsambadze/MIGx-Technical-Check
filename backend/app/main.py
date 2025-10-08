from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from sqlalchemy import text
from contextlib import asynccontextmanager
from starlette.middleware.sessions import SessionMiddleware
from starlette.requests import Request
from sqladmin import Admin
import logging
from app.core.config import settings
from app.core.database import engine, Base
from app.api.deps import get_db
from app.api.auth import router as auth_router
from app.api.participant import router as participants_router
from app.admin.auth import AdminAuth
from app.admin.views import UserAdmin, ParticipantAdmin
from app.core.init_db import init_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        if settings.ENVIRONMENT.lower() == "development":
            # Create tables first
            Base.metadata.create_all(bind=engine)
            logger.info("✅ Database connected and tables created (development mode).")

            # Then initialize with default data
            init_db()
            logger.info("✅ Database initialization completed.")
        else:
            logger.info("🚀 Production mode: database tables not auto-created.")

        yield

    except Exception as e:
        logger.error(f"❌ Startup error: {e}")
        raise
    finally:
        logger.info("👋 App shutting down!")


app = FastAPI(
    title="MIGx Technical Challenge",
    version="1.0.0",
    description="MIGx Technical Challenge API",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)


app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(participants_router, tags=["Participants"])


authentication_backend = AdminAuth(secret_key=settings.SECRET_KEY)
admin = Admin(
    app,
    engine,
    authentication_backend=authentication_backend,
    title="MIGx Admin Panel",
    base_url="/admin",
)
admin.add_view(UserAdmin)
admin.add_view(ParticipantAdmin)


@app.get("/", tags=["Health"])
async def root():
    return {
        "status": "online",
        "message": "MIGx Technical Challenge API",
        "version": app.version,
    }


@app.get("/db-test", tags=["Health"])
async def test_database_connection(db: Session = Depends(get_db)):
    try:
        result = db.execute(text("SELECT 1")).scalar()
        if result == 1:
            return {"status": "success", "message": "Database connection working!"}
        raise HTTPException(status_code=500, detail="Unexpected database response")
    except Exception as e:
        logger.error(f"Database connection error: {e}")
        raise HTTPException(
            status_code=503, detail=f"Database connection failed: {str(e)}"
        )


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "message": "An error occurred"},
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
