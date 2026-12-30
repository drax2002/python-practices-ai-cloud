import boto3
from datetime import datetime, timedelta, timezone

session = boto3.Session(profile_name="aman-dev")

ec2 = session.client("ec2")
cloudwatch = session.client("cloudwatch")


def get_ec2_instances():

    response = ec2.describe_instances()

    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:

            if instance["State"]["Name"] == "running":
                instances.append({
                    "instance_id": instance["InstanceId"],
                    "instance_type": instance["InstanceType"],
                    "state": instance["State"]["Name"]
                })

    return instances


def get_cpu_usage(instance_id):

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(hours=1)

    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[
            {
                "Name": "InstanceId",
                "Value": instance_id
            }
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=300,
        Statistics=["Average"]
    )

    datapoints = response["Datapoints"]

    if not datapoints:
        return None

    latest = max(datapoints, key=lambda x: x["Timestamp"])

    return round(latest["Average"], 2)


def main():

    instances = get_ec2_instances()

    if not instances:
        print("No running EC2 instances found.")
        return

    for instance in instances:

        cpu = get_cpu_usage(instance["instance_id"])

        print("-" * 40)
        print("Instance:", instance["instance_id"])
        print("Type:", instance["instance_type"])
        print("CPU:", cpu)


if __name__ == "__main__":
    main()