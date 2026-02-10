from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError, ProgrammingError

# Database credentials
USER = "svc"
PASSWORD = "Apfhd951!"
HOST = "localhost"
PORT = "3306"
DB_NAME = "student_management"

def migrate():
    url = f"mysql+mysqlconnector://{USER}:{PASSWORD}@{HOST}:{PORT}/{DB_NAME}"
    engine = create_engine(url)

    connection = engine.connect()
    print("Connected to database...")

    # 1. Add 'note' to 'attendance'
    try:
        print("Adding 'note' column to 'attendance' table...")
        connection.execute(text("ALTER TABLE attendance ADD COLUMN note VARCHAR(255) NULL"))
        print("Success.")
    except ProgrammingError as e:
        if "Duplicate column name" in str(e):
            print("Column 'note' already exists in 'attendance'. Skipping.")
        else:
            print(f"Error adding 'note': {e}")
    except Exception as e:
        print(f"Unexpected error on 'attendance': {e}")

    # 2. Add 'phone_number' to 'users'
    try:
        print("Adding 'phone_number' column to 'users' table...")
        connection.execute(text("ALTER TABLE users ADD COLUMN phone_number VARCHAR(20) NULL"))
        print("Success.")
    except ProgrammingError as e:
        if "Duplicate column name" in str(e):
            print("Column 'phone_number' already exists in 'users'. Skipping.")
        else:
            print(f"Error adding 'phone_number': {e}")
    except Exception as e:
        print(f"Unexpected error on 'users': {e}")

    connection.close()
    print("Migration completed.")

if __name__ == "__main__":
    migrate()
