cat > /home/claude/olist-platform/README.md << 'HEREDOC'
# 🏗️ Cloud Data Platform — Olist E-Commerce
### AWS · Snowflake · Medallion Architecture · Python ETL

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://python.org)
[![AWS](https://img.shields.io/badge/AWS-S3%20%7C%20Glue-FF9900?logo=amazon-aws&logoColor=white)](https://aws.amazon.com)
[![Snowflake](https://img.shields.io/badge/Snowflake-Data%20Warehouse-29B5E8?logo=snowflake&logoColor=white)](https://snowflake.com)
[![License](https://img.shields.io/badge/License-MIT-22c55e)](LICENSE)

---

## 📌 Overview

End-to-end cloud data platform built on the **Brazilian E-Commerce (Olist)** public dataset from Kaggle — a real-world dataset with **100,000+ orders, 32 product categories, and multi-table star schema** across sellers, customers, payments, and logistics.

The platform implements a production-grade **Medallion Architecture** (Bronze → Silver → Gold) on **simulated AWS infrastructure (moto/LocalStack)**, with a final load into **Snowflake** for analytical querying.

> **Skills demonstrated:** ETL design patterns, cloud infrastructure management, dimensional modeling, data quality frameworks, S3 partitioning strategies, Snowflake DDL, Python best practices, CI/CD with GitHub Actions.

---

## Dataset

**Source:** [Brazilian E-Commerce by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) — Kaggle (CC BY-NC-SA 4.0)

| Table | Rows | Description |
|---|---|---|
| `olist_orders` | 99,441 | Order header — status, timestamps |
| `olist_order_items` | 112,650 | Line items — product, seller, price |
| `olist_customers` | 99,441 | Customer geolocation |
| `olist_products` | 32,951 | Product catalog |
| `olist_sellers` | 3,095 | Seller profiles |
| `olist_order_payments` | 103,886 | Payment methods & installments |
| `olist_order_reviews` | 99,224 | Customer reviews & scores |
| `product_category_name_translation` | 71 | PT → EN category names |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  DATA SOURCE                                                     │
│  Kaggle API → CSV files (8 tables, ~100k orders)                │
└────────────────────────┬────────────────────────────────────────┘
                         │ kaggle_downloader.py
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│  AWS  (moto in-memory mock / LocalStack)                        │
│                                                                  │
│  ┌──────────────────┐                                           │
│  │  S3 Landing      │  s3://olist-landing/raw/{table}/*.csv    │
│  └────────┬─────────┘                                           │
│           │ bronze_layer.py                                      │
│           ▼                                                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  🥉 BRONZE    s3://olist-datalake-bronze/                │  │
│  │  Raw Parquet · partitioned year/month/day · metadata cols│  │
│  └────────┬─────────────────────────────────────────────────┘  │
│           │ silver_layer.py                                      │
│           ▼                                                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  🥈 SILVER    s3://olist-datalake-silver/                │  │
│  │  dim_customers · dim_products · dim_sellers              │  │
│  │  fact_orders · fact_order_items · fact_reviews           │  │
│  └────────┬─────────────────────────────────────────────────┘  │
│           │ gold_layer.py                                        │
│           ▼                                                      │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  🥇 GOLD      s3://olist-datalake-gold/                  │  │
│  │  revenue_by_state · seller_performance · monthly_kpis    │  │
│  │  top_categories · customer_rfm_segmentation              │  │
│  └────────┬─────────────────────────────────────────────────┘  │
└───────────┼─────────────────────────────────────────────────────┘
            │ snowflake_loader.py  (COPY INTO)
            ▼
┌─────────────────────────────────────────────────────────────────┐
│  SNOWFLAKE   OLIST_DW database                                  │
│  SILVER schema: dims + facts                                    │
│  GOLD schema:   aggregates + KPIs                               │
│  Views:         v_orders_enriched, v_category_monthly_revenue   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
olist-data-platform/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── Makefile                        ← Pipeline orchestration
├── docker-compose.yml              ← LocalStack container
│
├── src/
│   ├── ingestion/
│   │   ├── kaggle_downloader.py    ← Download dataset from Kaggle API
│   │   └── s3_uploader.py          ← Upload raw CSVs to S3 Landing
│   ├── bronze/
│   │   └── bronze_layer.py         ← CSV → Parquet, partition by date
│   ├── silver/
│   │   └── silver_layer.py         ← Clean · dedup · cast · join
│   ├── gold/
│   │   └── gold_layer.py           ← Aggregations · KPIs · RFM
│   └── utils/
│       ├── aws_client.py           ← Boto3 factory (moto mock)
│       ├── logger.py               ← Structured logging (Loguru)
│       └── data_quality.py         ← DQ framework (GX-style)
│
├── infrastructure/
│   ├── aws_local/
│   │   ├── setup_buckets.py        ← Create S3 buckets + tags + lifecycle
│   │   └── glue_catalog.py         ← Simulated Glue Data Catalog
│   └── snowflake/
│       ├── ddl.sql                 ← Full DDL: DB, schemas, tables, views
│       └── snowflake_loader.py     ← Load Gold → Snowflake
│
├── tests/
│   ├── test_bronze.py
│   ├── test_silver.py
│   └── test_gold.py
│
├── docs/
│   └── ARCHITECTURE.md
│
├── notebooks/
│   └── 01_exploratory_analysis.ipynb
│
└── .github/workflows/
    └── ci.yml                      ← GitHub Actions CI
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| Data processing | Pandas 2.x · PyArrow |
| Cloud storage | AWS S3 (moto mock + LocalStack) |
| AWS SDK | Boto3 |
| Data warehouse | Snowflake (snowflake-connector-python) |
| Data quality | Custom DQ framework (Great Expectations–style) |
| Orchestration | Makefile (Airflow-ready) |
| Testing | Pytest + pytest-cov |
| CI/CD | GitHub Actions |
| Containers | Docker Compose (LocalStack) |

---

## Quickstart

### 1. Clone & create environment
```bash
git clone https://github.com/YOUR_USERNAME/olist-data-platform.git
cd olist-data-platform

python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure credentials
```bash
cp .env.example .env
# Edit .env — set KAGGLE_USERNAME, KAGGLE_KEY
# Snowflake fields only needed for real Snowflake load
```

### 3. Download Olist dataset from Kaggle
```bash
make download
```

### 4. Run full pipeline (moto mock — no AWS account needed)
```bash
make pipeline
```

### 5. Run individual layers
```bash
make aws-setup      # Create S3 buckets
make bronze         # Raw ingestion
make silver         # Cleanse & conform
make gold           # Business aggregates
```

### 6. Load to Snowflake (optional — real credentials)
```bash
make snowflake-load
```

### 7. Run tests with coverage
```bash
make test
```

---

## Gold Layer Outputs

| Table | Description |
|---|---|
| `revenue_by_state` | Monthly GMV by Brazilian state + AOV |
| `seller_performance` | Per-seller: revenue, on-time rate, avg review score |
| `monthly_kpis` | Platform GMV, orders, new vs. returning customers |
| `top_categories` | Revenue & volume ranking by product category |
| `customer_rfm_segmentation` | RFM scores → Champions / Loyal / At Risk / Lost |

---

## Data Quality Framework

Every layer runs automated assertions before writing to S3:

| Check | Bronze | Silver | Gold |
|---|---|---|---|
| Row count > 0 | ✅ | ✅ | ✅ |
| No duplicate PKs | — | ✅ | ✅ |
| Null rate < 1% on keys | ✅ | ✅ | — |
| Date range validity | ✅ | ✅ | — |
| Referential integrity | — | ✅ | — |
| Numeric range sanity | — | ✅ | ✅ |
| Valid enum values | — | ✅ | — |

---

## Author
AO
Dataset: [Olist Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · CC BY-NC-SA 4.0
