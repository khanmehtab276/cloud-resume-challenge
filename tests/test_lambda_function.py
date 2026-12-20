import json
from unittest.mock import Mock

import lambda_function


def test_lambda_returns_200(monkeypatch):
    mock_update = Mock(
        return_value={
            "Attributes": {"count": 10}
        }
    )

    monkeypatch.setattr(
        lambda_function.table,
        "update_item",
        mock_update
    )

    response = lambda_function.lambda_handler({}, None)

    assert response["statusCode"] == 200


def test_lambda_returns_updated_count(monkeypatch):
    mock_update = Mock(
        return_value={
            "Attributes": {"count": 25}
        }
    )

    monkeypatch.setattr(
        lambda_function.table,
        "update_item",
        mock_update
    )

    response = lambda_function.lambda_handler({}, None)

    body = json.loads(response["body"])

    assert body["count"] == 25


def test_lambda_calls_dynamodb_correctly(monkeypatch):
    mock_update = Mock(
        return_value={
            "Attributes": {"count": 1}
        }
    )

    monkeypatch.setattr(
        lambda_function.table,
        "update_item",
        mock_update
    )

    lambda_function.lambda_handler({}, None)

    mock_update.assert_called_once_with(
        Key={"id": "visitors"},
        UpdateExpression="SET #count = #count + :increment",
        ExpressionAttributeNames={"#count": "count"},
        ExpressionAttributeValues={":increment": 1},
        ReturnValues="UPDATED_NEW"
    )


def test_lambda_returns_500_on_dynamodb_error(monkeypatch):
    mock_update = Mock(
        side_effect=Exception("DynamoDB connection failed")
    )

    monkeypatch.setattr(
        lambda_function.table,
        "update_item",
        mock_update
    )

    response = lambda_function.lambda_handler({}, None)

    body = json.loads(response["body"])

    assert response["statusCode"] == 500
    assert body["error"] == "Unable to update visitor count"