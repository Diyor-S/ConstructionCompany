import uvicorn
from core.config import settings


def run():
    uvicorn.run(
        "main:app",
        host=settings.run.host,
        port=settings.run.port,
        reload=True
    )


if __name__ == "__main__":
    run()
