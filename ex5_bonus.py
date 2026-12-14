import inspect
import pulumi
import pulumi_aws as aws

# Lambda handler - defined here, deployed below
def handler(event, context):
    import json
    import logging
    import os

    log_level = os.environ.get("LOG_LEVEL", "INFO").upper()
    logger = logging.getLogger()
    logger.setLevel(getattr(logging, log_level, logging.INFO))

    body = event.get("body", event) if isinstance(event, dict) else {}
    if isinstance(body, str):
        body = json.loads(body)
    name = body.get("name", "World") if isinstance(body, dict) else "World"

    logger.info("Invoked Lambda with name=%s (LOG_LEVEL=%s)", name, log_level)

    return {
        "statusCode": 200,
        "body": json.dumps({"message": f"Hello, {name}!"})
    }

caller = aws.get_caller_identity()
role_arn = f"arn:aws:iam::{caller.account_id}:role/LabRole"

fn = aws.lambda_.Function("lab-function",
    code=pulumi.AssetArchive({
        "index.py": pulumi.StringAsset(inspect.getsource(handler))
    }),
    runtime=aws.lambda_.Runtime.PYTHON3D11,
    handler="index.handler",
    role=role_arn,
    environment=aws.lambda_.FunctionEnvironmentArgs(
        variables={
            "LOG_LEVEL": "INFO"
        }
    )
)

pulumi.export("function_name", fn.name)
pulumi.export("function_arn", fn.arn)