"""Shared, non-secret settings for AutoIntel AI."""

# Project details
PROJECT_NAME = "AutoIntel AI"
ENVIRONMENT = "dev"
PROJECT_VERSION = "0.1.0"

# Unity Catalog names
CATALOG_NAME = "autointel_ai"
RAW_SCHEMA = "raw"
BRONZE_SCHEMA = "bronze"
SILVER_SCHEMA = "silver"
GOLD_SCHEMA = "gold"
GENAI_SCHEMA = "genai"

# Source file storage
RAW_VOLUME = "source_files"
RAW_DATA_PATH = f"/Volumes/{CATALOG_NAME}/{RAW_SCHEMA}/{RAW_VOLUME}"