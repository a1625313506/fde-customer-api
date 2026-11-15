import sqlite3
from pathlib import Path

db_path = Path("database_test/customer.db")

conn = sqlite3.connect(db_path)

rows = conn.execute(
    "SELECT * FROM customers"
).fetchall()

print("正式数据库客户数量：", len(rows))

for row in rows:
    print(row)

conn.close()