import boto3

session = boto3.Session(profile_name="aman-dev")

ec2 = session.client("ec2")

response = ec2.describe_instances()

instances = []

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        instances.append(instance)

if not instances:
    print("No EC2 instances found in this AWS region.")

else:
    print(f"Total EC2 instances found: {len(instances)}")

    for instance in instances:
        print("-" * 40)
        print("Instance ID:", instance["InstanceId"])
        print("Instance Type:", instance["InstanceType"])
        print("State:", instance["State"]["Name"])
        print("Availability Zone:",
              instance["Placement"]["AvailabilityZone"])