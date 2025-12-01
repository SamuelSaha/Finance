import shutil
import datetime
import os

def backup_db():
    db_path = "data/fi.duckdb"
    if not os.path.exists(db_path):
        print("Database not found.")
        return

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = "data/backups"
    os.makedirs(backup_dir, exist_ok=True)
    
    backup_path = f"{backup_dir}/fi_backup_{timestamp}.duckdb"
    shutil.copy2(db_path, backup_path)
    print(f"Backup created at {backup_path}")

if __name__ == "__main__":
    backup_db()
