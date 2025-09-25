from fastapi import FastAPI
from routers import config

app = FastAPI(title="EnvHub")

# ルーターをinclude
app.include_router(config.router, prefix="/config", tags=["Config"])
