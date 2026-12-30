import boto3

session = boto3.Session(profile_name="aman-dev")

cloudwatch = session.client("cloudwatch")

response = cloudwatch.list_metrics(
    Namespace="AWS/EC2",
    MetricName="CPUUtilization"
)

metrics = response["Metrics"]

if not metrics:
    print("No EC2 CPU metrics found in this region.")

else:
    print(f"Found {len(metrics)} EC2 CPU metric(s).")

    for metric in metrics:
        print("-" * 40)
        print("Namespace:", metric["Namespace"])
        print("Metric:", metric["MetricName"])
        print("Dimensions:", metric["Dimensions"])