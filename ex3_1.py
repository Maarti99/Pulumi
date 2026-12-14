import json
import pulumi
import pulumi_aws as aws

regions = ["us-east-1", "us-west-2"]
buckets = []

for region in regions:
    provider = aws.Provider(f"provider-{region}", region=region)
    opts = pulumi.ResourceOptions(provider=provider)

    bucket_stack = aws.cloudformation.Stack(f"bucket-{region}",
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
        opts=opts
    )

    bucket_id = bucket_stack.outputs["BucketName"]
    bucket_arn = bucket_stack.outputs["BucketArn"]

    aws.s3.BucketVersioning(f"versioning-{region}",
        bucket=bucket_id,
        versioning_configuration=aws.s3.BucketVersioningVersioningConfigurationArgs(
            status="Enabled"
        ),
        opts=opts
    )

    aws.s3.BucketLifecycleConfiguration(f"lifecycle-{region}",
        bucket=bucket_id,
        rules=[
            aws.s3.BucketLifecycleConfigurationRuleArgs(
                id="transition-to-glacier",
                status="Enabled",
                filter=aws.s3.BucketLifecycleConfigurationRuleFilterArgs(),
                transitions=[
                    aws.s3.BucketLifecycleConfigurationRuleTransitionArgs(
                        days=90,
                        storage_class="GLACIER"
                    )
                ]
            )
        ],
        opts=opts
    )

    buckets.append((bucket_id, bucket_arn))

pulumi.export("bucket_names", [b[0] for b in buckets])
pulumi.export("bucket_arns", {r: b[1] for r, b in zip(regions, buckets)})