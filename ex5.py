import inspect
import pulumi
import pulumi_aws as aws

# Lambda handler - defined here, deployed below
def handler(event, context):
    import json
    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Hello from Pulumi Lambda!"})
    }

caller = aws.get_caller_identity()
role_arn = f"arn:aws:iam::{caller.account_id}:role/LabRole"


fn = aws.lambda_.Function("lab-function",
    code=pulumi.AssetArchive({
        "index.py": pulumi.StringAsset(inspect.getsource(handler))
    }),
    runtime=aws.lambda_.Runtime.PYTHON3D11,
    handler="index.handler",
    role=role_arn
)

pulumi.export("function_name", fn.name)
pulumi.export("function_arn", fn.arn)