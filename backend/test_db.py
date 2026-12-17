import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    count = conn.execute("select count(*) from uploads").fetchone()[0]
    print("Connected. Uploads:", count)