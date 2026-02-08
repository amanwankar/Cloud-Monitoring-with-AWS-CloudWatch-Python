import boto3
from datetime import datetime, timedelta, timezone

INSTANCE_ID = "i-02957f20c28428d6f"   # your instance id
CPU_THRESHOLD = 70

cloudwatch = boto3.client('cloudwatch')

def check_cpu():
    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(minutes=10)

    response = cloudwatch.get_metric_statistics(
        Namespace='AWS/EC2',
        MetricName='CPUUtilization',
        Dimensions=[
            {
                'Name': 'InstanceId',
                'Value': INSTANCE_ID
            }
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=300,
        Statistics=['Average']
    )

    datapoints = response['Datapoints']

    if not datapoints:
        print("No CPU data available yet")
        return

    cpu_usage = datapoints[-1]['Average']
    print(f"CPU Usage: {cpu_usage:.2f}%")

    if cpu_usage > CPU_THRESHOLD:
        print("⚠️ ALERT: CPU usage is HIGH!")
    else:
        print("✅ CPU usage is normal")

check_cpu()
