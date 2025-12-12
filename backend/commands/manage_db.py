import os
import typer
from dotenv import load_dotenv
from sqlalchemy import text, create_engine

from backend.config import  DB_NAME
from backend.database_controller import DBController

load_dotenv()

server_url = (f"postgresql://{os.getenv('POSTGRESQL_USER')}"
              f":{os.getenv('POSTGRESQL_PASSWORD')}"
              f"@{os.getenv('POSTGRESQL_HOST')}"
              f":{os.getenv('POSTGRESQL_PORT')}"
              f"/postgres")

server_engine = create_engine(server_url)

def main(
    operation: str = typer.Option('check', '-op', '--operation', help='выбор операции'),
    json_path: str = typer.Option(None, '-p', '--path', help='путь к JSON файлу')
):
    if operation == 'create':
        create_db()
    elif operation == 'drop':
        drop_db()
    elif operation == 'load':
        try:
            print('загрузка данных из json')
            DBController().load_from_json(json_path)
        except Exception as e:
            print('ошибка неверно передан путь или что то другое',e)


    else:
        check_db()


def create_db():
    """создает базу данных на основе env"""
    print('cоздание базы')
    db_exist = check_db()
    if not db_exist:
        with server_engine.connect() as conn:
            conn.execution_options(isolation_level="AUTOCOMMIT")
            stmt = text(f"CREATE DATABASE IF EXISTS {DB_NAME}")
            conn.execute(stmt)

        print('База данных создана успешно')
    else:
        print("Ошибка создания база существует")

def drop_db():
    """Удаляет базу данных на основе env"""
    db_exist = check_db()
    if not db_exist:
        print("Ошибка удаления базы не существует")
        return
    with server_engine.connect() as conn:
        conn.execution_options(isolation_level="AUTOCOMMIT")
        stmt = text(f"DROP DATABASE IF EXISTS {DB_NAME}")
        conn.execute(stmt)

    print('База данных Удалена успешно')


def check_db():
    try:
        with server_engine.connect() as conn:
            result = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                {"db_name": DB_NAME}
            )
            db_exists = result.scalars()
    except Exception as e:
        print('Ошибка базы данных')
        print(e)
        return False

    if db_exists:
        return True
    else:
        return False



if __name__ == "__main__":
    typer.run(main)
