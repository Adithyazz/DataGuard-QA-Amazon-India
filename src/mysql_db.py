"""Simple MySQL 8 connection used by all Python database scripts."""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()

def get_engine():
    """Connect to the dataguard database using MySQL 8 and PyMySQL."""
    url = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        database=os.getenv("MYSQL_DATABASE", "dataguard"),
        query={"charset": "utf8mb4"},
    )
    return create_engine(url, pool_pre_ping=True)
