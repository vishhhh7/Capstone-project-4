import boto3
import random

print("Starting AWS Resource Provisioning...")

# =========================

# S3 Bucket Creation

# =========================

s3 = boto3.client('s3')

bucket_name = f"capstone-proj-4"

s3.create_bucket(
Bucket=bucket_name,
CreateBucketConfiguration={
'LocationConstraint': 'ap-south-1'
}
)

print(f"S3 Bucket Created: {bucket_name}")

# =========================

# IAM User Creation

# =========================

iam = boto3.client('iam')

user_name = f"demo-user"

iam.create_user(
UserName=user_name
)

print(f"IAM User Created: {user_name}")

# =========================

# Get Latest Amazon Linux AMI

# =========================

ec2_client = boto3.client(
'ec2',
region_name='ap-south-1'
)

images = ec2_client.describe_images(
Owners=['amazon'],
Filters=[
{
'Name': 'name',
'Values': ['al2023-ami-*']
}
]
)

latest_ami = sorted(
images['Images'],
key=lambda x: x['CreationDate'],
reverse=True
)[0]['ImageId']

print(f"Latest AMI Found: {latest_ami}")

# =========================

# Launch EC2 Instance

# =========================

response = ec2_client.run_instances(
ImageId=latest_ami,
InstanceType='t3.micro',
MinCount=1,
MaxCount=1
)

instance_id = response['Instances'][0]['InstanceId']

print(f"EC2 Instance Created: {instance_id}")

print("\nProvisioning Completed Successfully!")
