#!/bin/bash

set -e

echo "Creating data engineering S3 buckets..."

awslocal s3 mb s3://de-raw-data
awslocal s3 mb s3://de-processed-data
awslocal s3 mb s3://de-analytics-data

echo "S3 buckets created successfully!"