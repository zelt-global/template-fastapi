from decouple import config

# General specifications
SERVICE_NAME = config("SERVICE_NAME", "")
ENVIRONMENT = config("ENVIRONMENT", "")
PROJECT_ID = config("PROJECT_ID", "")
COMMIT_SHA = config("COMMIT_SHA", "")


# Bucket 
GCS_BUCKET_NAME = config("GCS_BUCKET_NAME", "")
GCS_FOLDER_PATH = config("GCS_FOLDER_PATH", "")

# OpenAI
OPENAI_API_KEY = config("OPENAI_API_KEY", "")

# Database specifications
DB_USER = config("DB_USER")
DB_PASS = config("DB_PASS")
DB_HOST = config("DB_HOST")
DB_PORT = config("DB_PORT", default="5432")
DB_NAME = config("DB_NAME")

DB_POOL_SIZE = config("DB_POOL_SIZE", cast=int, default=10)
DB_MAX_OVERFLOW = config("DB_MAX_OVERFLOW", cast=int, default=5)
DB_ECHO = config("DB_ECHO", cast=bool, default=False)
DB_EXPIRE_ON_COMMIT = config("DB_EXPIRE_ON_COMMIT", cast=bool, default=False)
DB_AUTOCOMMIT = config("DB_AUTOCOMMIT", cast=bool, default=False)
DB_AUTOFLUSH = config("DB_AUTOFLUSH", cast=bool, default=False)
DB_POOL_PRE_PING = config("DB_POOL_PRE_PING", cast=bool, default=False)
DB_RESULTS_PER_PAGE = 10
DB_INSERT_DEBTS_BATCH_SIZE = config("DB_INSERT_DEBTS_BATCH_SIZE", cast=int, default=200)