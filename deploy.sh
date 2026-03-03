#!/usr/bin/env bash
set -euo pipefail
echo "Syncing static assets to S3..."
aws s3 sync ./static s3://budget-tracker-reports-prod/static --region eu-central-1
echo "Restarting service..."
ssh ubuntu@ec2-18-192-45-12.eu-central-1.compute.amazonaws.com "sudo systemctl restart budget-tracker"
