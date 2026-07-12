import os
import psycopg

DATABASE_URL = "postgresql://insightuser:1AiE4yZFiyWTtS4AXmpLVqL06dRlLTOp@dpg-d99kp5a8qa3s73d6ou90-a.singapore-postgres.render.com/insightsurvey"

try:
    conn = psycopg.connect(DATABASE_URL)

    print("✅ PostgreSQL Connected Successfully")

    conn.close()

except Exception as e:
    print("❌ Connection Failed")
    print(e)