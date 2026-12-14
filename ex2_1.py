import json
import pulumi
import pulumi_aws as aws

bucket_stack = aws.cloudformation.Stack(
    "lab-bucket-stack",
    template_body=json.dumps({
        "AWSTemplateFormatVersion": "2010-09-09",
        "Resources": {
            "LabBucket": {
                "Type": "AWS::S3::Bucket",
                "Properties": {
                    "Tags": [{"Key": "Name", "Value": "pulumi-lab"}]
                },
            }
        },
        "Outputs": {
            "BucketName": {"Value": {"Ref": "LabBucket"}},
            "BucketArn": {"Value": {"Fn::GetAtt": ["LabBucket", "Arn"]}},
        },
    }),
)

bucket_name = bucket_stack.outputs["BucketName"]
bucket_arn = bucket_stack.outputs["BucketArn"]

website = aws.s3.BucketWebsiteConfiguration(
    "website",
    bucket=bucket_name,
    index_document=aws.s3.BucketWebsiteConfigurationIndexDocumentArgs(
        suffix="index.html"
    ),
)

pab = aws.s3.BucketPublicAccessBlock(
    "public-access-block",
    bucket=bucket_name,
    block_public_acls=False,
    block_public_policy=False,
    ignore_public_acls=False,
    restrict_public_buckets=False,
)

policy_document = pulumi.Output.format(
    '{{"Version":"2012-10-17","Statement":[{{"Effect":"Allow","Principal":"*","Action":"s3:GetObject","Resource":"{0}/*"}}]}}',
    bucket_arn,
)

bucket_policy = aws.s3.BucketPolicy(
    "bucket-policy",
    bucket=bucket_name,
    policy=policy_document,
    opts=pulumi.ResourceOptions(depends_on=[pab]),
)

aws.s3.BucketObject("index-html",
    bucket=bucket_name,
    key="index.html",
    content="<h1>Hello from Pulumi!</h1>",
    content_type="text/html",
    opts=pulumi.ResourceOptions(depends_on=[bucket_policy]),
)

pulumi.export("website_url", website.website_endpoint)
pulumi.export("bucket_name", bucket_name)
pulumi.export("bucket_arn", bucket_arn)