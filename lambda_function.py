import json
import os
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb")
TABLE_NAME = os.environ.get("TABLE_NAME", "cloud-resume-counter")
table = dynamodb.Table(TABLE_NAME)


def lambda_handler(event, context):
    try:
        # Increment the visitor count atomically
        response = table.update_item(
            Key = {"id": "visitors"},
            UpdateExpression = "SET #count = #count + :increment",
            ExpressionAttributeNames = {"#count": "count"},
            ExpressionAttributeValues = {":increment": 1},
            ReturnValues = "UPDATED_NEW"
        )

        # Extract the updated count
        visitor_count = response["Attributes"]["count"]

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
            },
            "body": json.dumps({"count": int(visitor_count)}),
        }
    except Exception as error:
        print(f"Error updating visitor count: {error}")

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json",
            },
            "body": json.dumps({"error": "Unable to update visitor count"}),
        }