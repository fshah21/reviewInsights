import os

import psycopg
from dotenv import load_dotenv
from psycopg.types.json import Jsonb
from uuid import UUID
from psycopg.rows import dict_row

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

def load_upload(upload_id: str):
    try:
        UUID(upload_id)
    except ValueError:
        return None

    with connect() as conn:
        conn.row_factory = dict_row
        upload = conn.execute(
            "select status, total, done, error, actions from uploads where id = %s",
            (upload_id,),
        ).fetchone()
        if upload is None:
            return None

        upload["reviews"] = conn.execute(
            """select r.review_id, r.rating, r.date, r.review as text,
                      coalesce(
                          json_agg(json_build_object(
                              'theme', t.theme, 'sentiment', t.sentiment, 'evidence', t.evidence
                          ) order by t.id) filter (where t.id is not null),
                          '[]'
                      ) as tags
               from reviews r
               left join tags t on t.review_row_id = r.id
               where r.upload_id = %s
               group by r.id
               order by r.id""",
            (upload_id,),
        ).fetchall()
    return upload

def find_upload(file_hash: str):
    with connect() as conn:
        row = conn.execute(
            """select id from uploads
               where file_hash = %s
                 and (status = 'done'
                      or (status = 'processing' and created_at > now() - interval '10 minutes'))
               order by created_at desc limit 1""",
            (file_hash,),
        ).fetchone()
    return str(row[0]) if row else None

def uploads_today() -> int:
    with connect() as conn:
        return conn.execute(
            "select count(*) from uploads where created_at > now() - interval '1 day'"
        ).fetchone()[0]