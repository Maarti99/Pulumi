import pulumi
from components import RegionalBucket

regions = ["us-east-1", "us-west-2"]
lifecycle_overrides = {
    "us-east-1": 30,
    "us-west-2": 60,
}

buckets = [
    RegionalBucket(
        f"lab-{r}",
        region=r,
        lifecycle_days=lifecycle_overrides.get(r, 90),
        bucket_name_prefix="mlops",
    )
    for r in regions
]

pulumi.export("bucket_names", [b.bucket.id for b in buckets])
pulumi.export("bucket_arns", {r: b.bucket.arn for r, b in zip(regions, buckets)})