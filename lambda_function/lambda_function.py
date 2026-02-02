"""
AWS Lambda: Restart EC2 instance on Sumo Logic alert, log action, notify SNS.
"""
import os
import json
import logging
import boto3
logger = logging.getLogger()
logger.setLevel(logging.INFO)
ec2 = boto3.client('ec2')
sns = boto3.client('sns')
EC2_INSTANCE_ID = os.environ['EC2_INSTANCE_ID']
SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']
def lambda_handler(event, context):
    logger.info(f"Alert received: {json.dumps(event)}")
    
    # Restart EC2 instance
    ec2.reboot_instances(InstanceIds=[EC2_INSTANCE_ID])
    logger.info(f"Rebooted EC2 instance: {EC2_INSTANCE_ID}")
    
    # Send SNS notification
    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Subject="EC2 Instance Restarted",
        Message=f"Instance {EC2_INSTANCE_ID} was restarted due to high response times on /api/data endpoint."
    )
    logger.info(f"Notification sent to {SNS_TOPIC_ARN}")
    
    return {"statusCode": 200, "body": "Instance restarted and notification sent"}