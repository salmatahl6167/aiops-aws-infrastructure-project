
import argparse
import requests
import boto3
from datetime import datetime, timedelta, timezone
from botocore.exceptions import BotoCoreError, ClientError

# ==========================================
# AIOPS OPERATIONS AGENT
# ==========================================

AWS_REGION = "us-east-1"
STACK_NAME = "AIOps-Demo-Stack"
ALARM_THRESHOLD = 70

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen3.5:4b"

# ==========================================
# STEP 1: CONNECT TO AWS CLOUDFORMATION
# ==========================================

def get_instance_id():

    print("\nConnecting to AWS CloudFormation...")

    try:
        cloudformation = boto3.client(
            "cloudformation",
            region_name=AWS_REGION
        )

        response = cloudformation.describe_stacks(
            StackName=STACK_NAME
        )

        outputs = response["Stacks"][0].get("Outputs", [])

        for output in outputs:
            if output["OutputKey"] == "InstanceId":
                instance_id = output["OutputValue"]
                print(f"EC2 Instance found: {instance_id}")
                return instance_id

        print("ERROR: InstanceId output was not found.")
        return None

    except (BotoCoreError, ClientError) as error:
        print(f"CloudFormation connection error: {error}")
        return None


# ==========================================
# STEP 2: RETRIEVE CLOUDWATCH CPU METRICS
# ==========================================

def get_cloudwatch_metrics(instance_id):

    print("\nConnecting to AWS CloudWatch...")

    try:
        cloudwatch = boto3.client(
            "cloudwatch",
            region_name=AWS_REGION
        )

        end_time = datetime.now(timezone.utc)
        start_time = end_time - timedelta(minutes=30)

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
            Statistics=["Average", "Maximum"]
        )

        datapoints = response.get("Datapoints", [])

        if not datapoints:
            print("No recent CPU metrics were returned.")
            return None

        latest = max(
            datapoints,
            key=lambda point: point["Timestamp"]
        )

        average_cpu = latest["Average"]
        maximum_cpu = latest["Maximum"]

        print("\nCloudWatch metrics retrieved successfully.")
        print(f"Instance ID: {instance_id}")
        print(f"Average CPU: {average_cpu:.2f}%")
        print(f"Maximum CPU: {maximum_cpu:.2f}%")
        print(f"Metric timestamp: {latest['Timestamp']}")

        return {
            "average": average_cpu,
            "maximum": maximum_cpu,
            "timestamp": latest["Timestamp"]
        }

    except (BotoCoreError, ClientError) as error:
        print(f"CloudWatch error: {error}")
        return None


# ==========================================
# STEP 3: AI ANALYSIS WITH QWEN
# ==========================================

def analyze_cpu_issue(cpu_usage):

    print("\n================================")
    print("       AIOPS OPERATIONS AGENT")
    print("================================")

    print(f"\nDetected CPU utilization: {cpu_usage:.2f}%")

    if cpu_usage <= ALARM_THRESHOLD:
        print("\nSystem status: Normal")
        print("No high CPU issue detected.")
        return

    print("\nALERT: High CPU utilization detected!")

    prompt = f"""
You are an AWS infrastructure operations assistant.

An EC2 instance has reported CPU utilization of {cpu_usage:.2f}%.

The CloudWatch alarm threshold is {ALARM_THRESHOLD}%.

Analyze this operational issue and provide:

1. Explanation of the problem.
2. Potential impact on application performance.
3. Possible causes of high CPU utilization.
4. Recommended corrective actions.
5. Whether increasing the EC2 instance size should be considered.

Prioritize investigation before recommending a larger instance.

Do not execute infrastructure changes.
Only provide recommendations for human review.
"""

    print("\nSending operational issue to Qwen AI...\n")

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        print("\n========== QWEN AI ANALYSIS ==========\n")
        print(result.get("response", "No response received."))

    except requests.exceptions.RequestException as error:
        print(f"Error connecting to Ollama: {error}")


# ==========================================
# STEP 4: MAIN WORKFLOW
# ==========================================

def main():

    parser = argparse.ArgumentParser(
        description="AIOps AWS Operations Agent"
    )

    parser.add_argument(
        "--simulate",
        type=float,
        help="Simulate CPU utilization for testing, e.g. --simulate 85"
    )

    args = parser.parse_args()

    print("\n================================")
    print("       AIOPS OPERATIONS AGENT")
    print("================================")

    # Simulated mode: does not call AWS or modify resources.

    if args.simulate is not None:

        if not 0 <= args.simulate <= 100:
            print("ERROR: CPU utilization must be between 0 and 100.")
            return

        print("\nSIMULATION MODE ENABLED")
        print("No AWS resources will be accessed or modified.")

        analyze_cpu_issue(args.simulate)

        return

    # Live mode: retrieve actual AWS metrics.

    instance_id = get_instance_id()

    if not instance_id:
        print("\nUnable to retrieve EC2 instance ID.")
        return

    metrics = get_cloudwatch_metrics(instance_id)

    if metrics is None:
        print("\nUnable to retrieve CloudWatch CPU metrics.")
        return

    # Use the maximum observed CPU value for alert evaluation.

    analyze_cpu_issue(metrics["maximum"])


# ==========================================
# RUN AGENT
# ==========================================

if __name__ == "__main__":
    main()
