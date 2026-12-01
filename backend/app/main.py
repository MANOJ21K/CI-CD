from time import monotonic

from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import CONTENT_TYPE_LATEST, Gauge, generate_latest

from app.config import settings
from app.models import InfoResponse, Message, MessageCreate, MessageList
from app.store import store

STARTED_AT = monotonic()
MESSAGE_COUNT = Gauge(
    "chat_messages_total",
    "Current number of messages held in memory",
)


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, version=settings.app_version)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/healthz")
    def healthz() -> dict[str, object]:
        return {
            "status": "ok",
            "service": settings.app_name,
            "version": settings.app_version,
            "uptime_seconds": int(monotonic() - STARTED_AT),
        }

    @app.get("/readyz")
    def readyz() -> dict[str, str]:
        return {"status": "ready", "environment": settings.environment}

    @app.get("/metrics")
    def metrics() -> Response:
        MESSAGE_COUNT.set(store.count())
        return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)

    @app.get("/api/info", response_model=InfoResponse)
    def info() -> InfoResponse:
        return InfoResponse(
            name=settings.app_name,
            version=settings.app_version,
            environment=settings.environment,
        )

    @app.get("/api/messages", response_model=MessageList)
    def list_messages() -> MessageList:
        return MessageList(messages=store.list())

    @app.post("/api/messages", response_model=Message, status_code=201)
    def create_message(payload: MessageCreate) -> Message:
        return store.add(payload)

    return app


app = create_app()
