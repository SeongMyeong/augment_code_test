import sys
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.exc import OperationalError

def get_engine(user, password, host, port, db_name):
    # Using mysql-connector-python driver
    url = f"mysql+mysqlconnector://{user}:{password}@{host}:{port}/{db_name}"
    return create_engine(url)

def explore_db():
    host = "localhost"
    port = 3306
    db_name = "student_management"
    password = "Apfhd951!"
    
    # Try 'svc' first, then 'root'
    users_to_try = ["svc", "root"]
    engine = None
    connected_user = None

    print(f"Attempting to connect to database '{db_name}' on {host}:{port}...")

    for user in users_to_try:
        try:
            print(f"Trying user '{user}'...")
            temp_engine = get_engine(user, password, host, port, db_name)
            with temp_engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print(f"Successfully connected with user '{user}'.")
            engine = temp_engine
            connected_user = user
            break
        except OperationalError as e:
            print(f"Failed to connect with user '{user}': {e}")
        except Exception as e:
            print(f"An unexpected error occurred with user '{user}': {e}")

    if not engine:
        print("Could not connect to the database with any provided credentials.")
        sys.exit(1)

    # Explore Schema
    inspector = inspect(engine)
    table_names = inspector.get_table_names()


    # Write to Markdown file
    with open("db_report.md", "w") as f:
        f.write(f"# Database Schema Report: {db_name}\n\n")
        
        if not table_names:
            f.write("No tables found in the database.\n")
            return

        for table_name in table_names:
            f.write(f"## Table: `{table_name}`\n\n")
            
            # Columns
            f.write("### Columns\n")
            f.write("| Name | Type | Nullable | PK |\n")
            f.write("|------|------|----------|----|\n")
            
            columns = inspector.get_columns(table_name)
            for col in columns:
                pk_str = "✅" if col.get('primary_key') else ""
                nullable_str = "NULL" if col.get('nullable') else "NOT NULL"
                f.write(f"| `{col['name']}` | `{col['type']}` | {nullable_str} | {pk_str} |\n")
            
            f.write("\n")

            # Foreign Keys
            fks = inspector.get_foreign_keys(table_name)
            if fks:
                f.write("### Foreign Keys\n")
                for fk in fks:
                    source_cols = ", ".join(fk['constrained_columns'])
                    target_table = fk['referred_table']
                    target_cols = ", ".join(fk['referred_columns'])
                    f.write(f"- `{source_cols}` -> `{target_table}.{target_cols}`\n")
            f.write("\n")

    print("Schema report saved to db_report.md")

if __name__ == "__main__":
    explore_db()

