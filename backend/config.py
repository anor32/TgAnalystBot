from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
load_dotenv()
SQL_DB_URL = (f"postgresql://{os.getenv('POSTGRESQL_USER')}"
              f":{os.getenv('POSTGRESQL_PASSWORD')}"
              f"@{os.getenv('POSTGRESQL_HOST')}:"
              f"{os.getenv('POSTGRESQL_PORT')}"
              f"/{os.getenv('POSTGRESQL_DATABASE')}")

BOT_TOKEN = os.getenv('BOT_TOKEN')
engine = create_engine(SQL_DB_URL)
DB_NAME = os.getenv('POSTGRESQL_DATABASE')

session_local = sessionmaker(autoflush=False, autocommit=False, bind= engine)
