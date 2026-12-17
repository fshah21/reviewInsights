import os

import psycopg
from dotenv import load_dotenv
from psycopg.types.json import Jsonb

load_dotenv()

def connect():
    return psycopg.connect(os.environ["DATABASE_URL"])


def save_upload(upload_id: str, reviews: list[dict], file_hash: str) -> None:
    with connect() as conn:
        conn.execute(
            "insert into uploads (id, total, file_hash) values (%s, %s, %s)",
            (upload_id, len(reviews), file_hash),
        )
        with conn.cursor() as cur:
            cur.executemany(
                """insert into reviews (upload_id, review_id, rating, date, review)
                   values (%s, %s, %s, %s, %s)""",
                [(upload_id, r["review_id"], r["rating"], r["date"], r["text"]) for r in reviews],
            )

def save_tags(upload_id: str, review_id: str, tags: list[dict]) -> None:
    with connect() as conn:
        with conn.cursor() as cur:
            cur.executemany(
                """insert into tags (review_row_id, theme, sentiment, evidence)
                   select id, %s, %s, %s from reviews
                   where upload_id = %s and review_id = %s""",
                [(t["theme"], t["sentiment"], t["evidence"], upload_id, review_id) for t in tags],
            )
        conn.execute("update uploads set done = done + 1 where id = %s", (upload_id,))


def finish_upload(upload_id: str, status: str, actions: list[dict], error: str = None) -> None:
    with connect() as conn:
        conn.execute(
            "update uploads set status = %s, actions = %s, error = %s where id = %s",
            (status, Jsonb(actions), error, upload_id),
        )