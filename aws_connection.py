import boto3

session = boto3.Session(profile_name="aman-dev")

sts = session.client("sts")

identity = sts.get_caller_identity()

print("AWS Connection Successful!")
print("Account:", identity["Account"])
print("ARN:", identity["Arn"])