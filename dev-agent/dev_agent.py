
import os
import re
import requests

# ==========================================
# AIOps DEV SECURITY AGENT
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TEMPLATE_PATH = os.path.join(
    BASE_DIR, "prompts", "test_template.yaml"
)

PROMPT_PATH = os.path.join(
    BASE_DIR, "prompts", "security_review.txt"
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"


def read_template():
    """Read the CloudFormation template."""

    print("\nReading CloudFormation template...")

    if not os.path.exists(TEMPLATE_PATH):
        raise FileNotFoundError(
            f"Template not found: {TEMPLATE_PATH}"
        )

    with open(TEMPLATE_PATH, "r") as file:
        template = file.read()

    print("Template loaded successfully.")

    return template


def scan_for_ssh_issue(template):
    """Check for SSH access open to the internet."""

    findings = []

    # Find security group ingress rules that allow
    # SSH (port 22) from anywhere.

    lines = template.splitlines()

    for i, line in enumerate(lines):
        if "CidrIp:" in line and "0.0.0.0/0" in line:

            # Inspect nearby lines for SSH port 22.
            nearby_lines = "\n".join(
                lines[max(0, i - 10):i + 11]
            )

            if re.search(
                r"(FromPort|ToPort):\s*22\b",
                nearby_lines
            ):
                findings.append(
                    "SSH port 22 is open to all IP "
                    "addresses (0.0.0.0/0). "
                    "This creates a security risk because "
                    "any IP address can attempt to connect."
                )

    return findings


def ask_qwen(findings, template):
    """Send security findings to the local Ollama model."""

    print("\nSending findings to Qwen AI...")

    default_prompt = """
You are an AWS cloud security analyst.

Review the CloudFormation security findings.

Explain:
1. What the security issue is.
2. Why it creates a risk.
3. How to fix the issue.
4. What a more secure AWS configuration looks like.

Provide clear and practical recommendations.
Do not claim that changes have been deployed.
"""

    if os.path.exists(PROMPT_PATH):
        with open(PROMPT_PATH, "r") as file:
            system_prompt = file.read()
    else:
        system_prompt = default_prompt

    user_message = f"""
SECURITY FINDINGS:

{chr(10).join(findings)}

CLOUDFORMATION TEMPLATE:

{template}

Please analyze these findings and recommend a fix.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


def main():

    print("\n================================")
    print("      AIOps DEV SECURITY AGENT")
    print("================================")

    try:

        # Step 1: Read template
        template = read_template()

        # Step 2: Scan for security issues
        print("\nScanning for security issues...")

        findings = scan_for_ssh_issue(template)

        if not findings:
            print("No targeted SSH vulnerability detected.")
            return

        # Step 3: Display findings
        print("\nSECURITY ISSUE DETECTED")

        for finding in findings:
            print(f"\n- {finding}")

        # Step 4: Ask local AI for analysis
        analysis = ask_qwen(findings, template)

        # Step 5: Display AI recommendations
        print("\n================================")
        print("          QWEN AI ANALYSIS")
        print("================================\n")

        print(analysis)

        print("\n================================")
        print("       DEV AGENT COMPLETED")
        print("================================")

    except requests.RequestException as error:
        print(f"\nOllama connection error: {error}")

    except (OSError, ValueError, KeyError) as error:
        print(f"\nProject error: {error}")


if __name__ == "__main__":
    main()
