from models import Base, ServiceConfig
from database import engine, SessionLocal

# テーブル作成
Base.metadata.create_all(bind=engine)

# サンプルデータ投入
db = SessionLocal()
try:
    db.add_all([
        # 開発環境のDB
        ServiceConfig(service="db", environment="dev", key="url", value="sqlite:///./dev.db"),
        ServiceConfig(service="db", environment="dev", key="username", value="dev_user"),
        ServiceConfig(service="db", environment="dev", key="password", value="dev_pass"),
        # 本番環境のDB
        ServiceConfig(service="db", environment="prod", key="url", value="postgresql://prod-db:5432/app"),
        ServiceConfig(service="db", environment="prod", key="username", value="prod_user"),
        ServiceConfig(service="db", environment="prod", key="password", value="prod_pass"),
        # APIの例
        ServiceConfig(service="api", environment="dev", key="url", value="http://localhost:8000"),
        ServiceConfig(service="api", environment="prod", key="url", value="https://example.com/api"),
        ServiceConfig(service="api", environment="prod", key="token", value="prod_secret_token"),
    ])
    db.commit()
finally:
    db.close()
