import json
import boto3
import os

TABLE_NAME = os.environ["TABLE_NAME"]

dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
table = dynamodb.Table(TABLE_NAME)

COUNTER_ID = 1


def handler(event, context):
    # Log the event to CloudWatch to see what's triggering it
    print(json.dumps(event))

    request = event["Records"][0]["cf"]["request"]
    uri = request["uri"]

    # Only increment for the actual /lambda path
    if uri != "/lambda":
        return request

    response = table.update_item(
        Key={"id": COUNTER_ID},
        UpdateExpression="ADD #count :increment",
        ExpressionAttributeNames={"#count": "count"},
        ExpressionAttributeValues={":increment": 1},
        ReturnValues="UPDATED_NEW"
    )

    count = int(response["Attributes"]["count"])

    return {
        "status": "200",
        "statusDescription": "OK",
        "headers": {
            "content-type": [{"key": "Content-Type", "value": "application/json"}]
        },
        "body": json.dumps({"count": count})
    }