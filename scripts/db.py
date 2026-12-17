"""Shared database helpers for Contract-to-Cash scripts."""

from __future__ import annotations

import os
import sys

import psycopg2
import psycopg2.extensions
import psycopg2.extras
from pathlib import Path


def _load_dotenv(path=Path(__file__).resolve().parent.parent / ".env"):
    """Load the repo's gitignored .env; variables already set (CI, Fly) win."""
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            key, sep, val = line.strip().partition("=")
            if sep and key and not key.startswith("#"):
                os.environ.setdefault(key.strip(), val.strip().strip("'\""))


_load_dotenv()


DEC2FLOAT = psycopg2.extensions.new_type(
    psycopg2.extensions.DECIMAL.values,
    "DEC2FLOAT",
    lambda value, curs: float(value) if value is not None else None,
)
psycopg2.extensions.register_type(DEC2FLOAT)

ALLOWED_SCHEMAS = frozenset([
    "public", "public_marts", "public_staging", "raw",
])


def connect(search_path: str = "public_marts, public_staging, raw, public"):
    """Return a psycopg2 connection with RealDictCursor and search_path set."""
    url = os.environ.get("DATABASE_URL")
    if not url:
        print("ERROR: DATABASE_URL not set", file=sys.stderr)
        sys.exit(1)

    schemas = [s.strip() for s in search_path.split(",")]
    if not all(s in ALLOWED_SCHEMAS for s in schemas):
        raise ValueError(f"Invalid schema in search_path: {search_path}")

    conn = psycopg2.connect(url, cursor_factory=psycopg2.extras.RealDictCursor)
    with conn.cursor() as cur:
        cur.execute(f"SET search_path TO {search_path}")
    conn.commit()
    return conn
