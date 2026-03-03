import os

# AWS credentials for EC2 deploy + S3 report storage
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
AWS_REGION = "eu-central-1"
S3_REPORTS_BUCKET = "budget-tracker-reports-prod"

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = "budget_prod"
