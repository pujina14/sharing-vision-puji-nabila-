"""
Migration script — buat tabel 'posts' di database MySQL.
Jalankan: python migrate.py
"""

import pymysql
from dotenv import load_dotenv
import os

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "article")

CREATE_DB_SQL = f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS `posts` (
    `id`           INT          NOT NULL AUTO_INCREMENT,
    `title`        VARCHAR(200) NOT NULL,
    `content`      TEXT         NOT NULL,
    `category`     VARCHAR(100) NOT NULL,
    `created_date` TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    `updated_date` TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    `status`       VARCHAR(100) NOT NULL COMMENT 'publish | draft | thrash',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
"""


def run_migration():
    print("🔌 Connecting ke MySQL...")
    conn = pymysql.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        charset="utf8mb4",
    )
    cursor = conn.cursor()

    print(f"📦 Membuat database '{DB_NAME}' jika belum ada...")
    cursor.execute(CREATE_DB_SQL)

    print(f"🔁 Switching ke database '{DB_NAME}'...")
    cursor.execute(f"USE `{DB_NAME}`;")

    print("📋 Membuat tabel 'posts' jika belum ada...")
    cursor.execute(CREATE_TABLE_SQL)

    conn.commit()
    cursor.close()
    conn.close()
    print("✅ Migration selesai! Tabel 'posts' sudah siap.")


if __name__ == "__main__":
    run_migration()
