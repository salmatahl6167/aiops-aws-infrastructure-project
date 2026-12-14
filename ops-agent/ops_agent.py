
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen3.5:4b"


def analyze_cpu_issue(cpu_usage):
    print("\n================================")
    print("       AIOPS OPERATIONS AGENT")
    print("================================")

    print(f"\nDetected CPU utilization: {cpu_usage}%")

    if cpu_usage <= 70:
        print("\nSystem status: Normal")
        print("No operational issue detected.")
        return

    print("\nALERT: High CPU utilization detected!")

    prompt = f"""
    You are an AWS infrastructure operations assistant.

    An EC2 instance has reported CPU utilization of {cpu_usage}%.

    The CloudWatch alarm threshold is 70%.

    Analyze this operational issue and provide:

    1. Explanation of the problem.
    2. Potential impact on application performance.
    3. Possible causes.
    4. Recommended corrective actions.
    5. Whether increasing the EC2 instance size should be considered.

    Do not execute any infrastructure changes.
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

        print("========== QWEN AI ANALYSIS ==========\n")
        print(result.get("response", "No response received."))

    except requests.exceptions.RequestException as error:
        print(f"Error connecting to Ollama: {error}")


if __name__ == "__main__":
    analyze_cpu_issue(85)
