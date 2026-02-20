import boto3
import uuid
from botocore.exceptions import ClientError

def create_secure_bucket(region="ap-southeast-2"):
    s3 = boto3.client("s3", region_name=region)

    # S3 bucket names must be lowercase
    unique_id = uuid.uuid4().hex[:8]
    bucket_name = f"km2026-{unique_id}"

    try:
        # Create bucket
        if region == "us-east-1":
            s3.create_bucket(Bucket=bucket_name)
        else:
            s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={
                    "LocationConstraint": region
                }
            )

        print(f"Bucket '{bucket_name}' created successfully.")

        # Block all public access
        s3.put_public_access_block(
            Bucket=bucket_name,
            PublicAccessBlockConfiguration={
                "BlockPublicAcls": True,
                "IgnorePublicAcls": True,
                "BlockPublicPolicy": True,
                "RestrictPublicBuckets": True
            }
        )

        print("Public access blocked successfully.")

        return bucket_name

    except ClientError as e:
        print(f"Error creating bucket: {e}")
        return None


if __name__ == "__main__":
    create_secure_bucket()
