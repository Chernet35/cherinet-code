# EC2 Auto-Restart on Slow API

Monitors slow `/api/data` responses and restarts an EC2 instance with SNS notification. **Author:** Cherinet Moloro

## Tasks

- **Sumo Logic** — Query in `sumo_logic_query.txt`: filters `/api/data` where `response_time_ms` > 3s, 10-min windows, alert when count > 5. Scheduled Search → webhook to Lambda URL.
- **Lambda (Python)** — Webhook-triggered; reboots EC2, sends SNS, logs to CloudWatch. See `lambda_function/`.
- **Terraform** — EC2 (t3.micro), SNS, Lambda + IAM (least privilege), Lambda Function URL. See `terraform/`.

## Repo tree

```
ec2-auto-restart/
├── README.md
├── sumo_logic_query.txt
├── lambda_function/
│   ├── lambda_function.py
│   └── requirements.txt
└── terraform/
    ├── main.tf
    ├── variables.tf
    ├── outputs.tf
    └── .terraform.lock.hcl
```

## Deploy

```bash
cd terraform && terraform init && terraform plan && terraform apply
```

Then point Sumo Logic webhook at the Lambda Function URL from outputs.

## Test Lambda

```bash
aws lambda invoke --function-name restart-ec2-on-alert --payload '{}' response.json
```

## Assumptions

Logs have `endpoint` and `response_time_ms`. Lambda URL used (no API Gateway). EC2/SNS from Terraform vars and Lambda env.
