import shutil
import datetime


def backup_data():

    today = datetime.date.today()

    backup_file= f"data/backup_{today}.csv"

    shutil.copy("data/expenses.csv", backup_file)

    print(f"✅ Backup created → {backup_file}\n")

