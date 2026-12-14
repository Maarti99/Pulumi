import json
import pulumi
import pulumi_aws as aws

class RegionalBucket(pulumi.ComponentResource):
    def __init__(
        self,
        name: str,
        region: str,
        lifecycle_days: int = 90,
        bucket_name_prefix: str = "",
        opts=None,
    ):
        super().__init__("lab:index:RegionalBucket", name, {}, opts)

        child_opts = pulumi.ResourceOptions(parent=self)

        provider = aws.Provider(f"{name}-provider",
            region=region,
            opts=child_opts
        )

        resource_opts = pulumi.ResourceOptions(parent=self, provider=provider)

        stack_name = f"{bucket_name_prefix}-{name}-bucket" if bucket_name_prefix else f"{name}-bucket"

        bucket_stack = aws.cloudformation.Stack(stack_name,
            template_body=json.dumps({
                "AWSTemplateFormatVersion": "2010-09-09",
                "Resources": {
                    "Bucket": {
                        "Type": "AWS::S3::Bucket",
                        "Properties": {
                            "Tags": [{"Key": "Region", "Value": region}]
                        }
                    }
                },
                "Outputs": {
                    "BucketName": {"Value": {"Ref": "Bucket"}},
                    "BucketArn": {"Value": {"Fn::GetAtt": ["Bucket", "Arn"]}}
                }
            }),
            opts=resource_opts
        )

        self.bucket_id = bucket_stack.outputs["BucketName"]
        self.bucket_arn = bucket_stack.outputs["BucketArn"]

        aws.s3.BucketVersioning(f"{name}-versioning",
            bucket=self.bucket_id,
            versioning_configuration=aws.s3.BucketVersioningVersioningConfigurationArgs(
                status="Enabled"
            ),
            opts=resource_opts
        )

        aws.s3.BucketLifecycleConfiguration(f"{name}-lifecycle",
            bucket=self.bucket_id,
            rules=[aws.s3.BucketLifecycleConfigurationRuleArgs(
                id="glacier-transition",
                status="Enabled",
                filter=aws.s3.BucketLifecycleConfigurationRuleFilterArgs(),
                transitions=[aws.s3.BucketLifecycleConfigurationRuleTransitionArgs(
                    days=lifecycle_days,
                    storage_class="GLACIER"
                )]
            )],
            opts=resource_opts
        )

        self.register_outputs({
            "bucket_id": self.bucket_id,
            "bucket_arn": self.bucket_arn
        })