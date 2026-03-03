# Serverless Document Processing API (AWS)

## Overview
This project implements an event-driven serverless document processing system using AWS Lambda, API Gateway, and Amazon S3.

The system accepts document upload requests through an API endpoint, stores files securely in S3, and triggers downstream processing using Lambda. Execution logs are monitored using CloudWatch.

## Architecture

Client → API Gateway → Upload Lambda → S3 → Processing Lambda → CloudWatch

## AWS Services Used

- AWS Lambda
- API Gateway
- Amazon S3
- IAM Roles
- CloudWatch Logs

## Tech Stack

- Python
- Boto3

## Status

Development in progress.