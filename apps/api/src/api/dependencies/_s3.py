from typing import TYPE_CHECKING

import boto3
from botocore.client import Config

if TYPE_CHECKING:
    from types_boto3_s3 import S3Client

S3_CLIENT: S3Client = boto3.client(  # pyright: ignore[reportUnknownMemberType] Dumb botocore types
    "s3",
    endpoint_url="https://t3.storage.dev",
    config=Config(s3={"addressing_style": "virtual"}),
)
