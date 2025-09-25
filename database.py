from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./env_info.db"

# DBの接続情報
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
# DBへのセッション
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
