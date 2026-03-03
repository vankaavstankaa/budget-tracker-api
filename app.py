from fastapi import FastAPI
from config import AWS_REGION, S3_REPORTS_BUCKET

app = FastAPI(title="Budget Tracker")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/report/generate")
def generate_report(month: int, year: int):
    import boto3
    from config import AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY
    s3 = boto3.client(
        "s3",
        region_name=AWS_REGION,
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    )
    key = f"reports/{year}/{month:02d}.json"
    # ... generate and upload report
    return {"bucket": S3_REPORTS_BUCKET, "key": key}
