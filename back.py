import urllib.parse
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

SERVER = 'localhost'
DATABASE = 'master'
USERNAME = 'sa'
PASSWORD = 'your_password'
DRIVER = 'ODBC Driver 17 for SQL Server'

TARGET_DB_NAME = 'MyRestoredDatabase'
BACKUP_FILE_PATH = r'C:\backups\my_database_backup.bak'

def restore_database():
    url = 'тут был текст'
    
    engine = create_engine(url)

    kill_connections_sql = f"""
    IF DB_ID('{TARGET_DB_NAME}') IS NOT NULL
    BEGIN
        ALTER DATABASE [{TARGET_DB_NAME}] SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    END
    """

    restore_sql = f"""
    RESTORE DATABASE [{TARGET_DB_NAME}] 
    FROM DISK = N'{BACKUP_FILE_PATH}' 
    WITH REPLACE, RECOVERY;
    """

    multi_user_sql = f"""
    ALTER DATABASE [{TARGET_DB_NAME}] SET MULTI_USER;
    """

    try:
        print(f"Подключение к серверу {SERVER}...")
        with engine.connect() as conn:
            print(f"Подготовка базы данных '{TARGET_DB_NAME}' (закрытие активных соединений)...")
            conn.execute(text(kill_connections_sql))
            
            print(f"Восстановление базы данных из '{BACKUP_FILE_PATH}'...")
            conn.execute(text(restore_sql))
            
            print("Возврат базы в многопользовательский режим...")
            conn.execute(text(multi_user_sql))
            
        print("Восстановление успешно завершено!")
        
    except SQLAlchemyError as e:
        print(f"Произошла ошибка при работе с базой данных:\n{e}")
    except Exception as e:
        print(f"Неизвестная ошибка:\n{e}")

if __name__ == "__main__":
    restore_database()