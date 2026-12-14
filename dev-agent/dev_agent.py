
import os
import re
import requests
import subprocess
import shutil

# ==========================================
# AIOPS DEV SECURITY AGENT
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TEMPLATE_PATH = os.path.join(
    BASE_DIR, "prompts", "test_template.yaml"
)

PROMPT_PATH = os.path.join(
    BASE_DIR, "prompts", "security_review.txt"
)

FIXED_TEMPLATE_PATH = os.path.join(
    BASE_DIR, "prompts", "test_template_fixed.yaml"
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3.5:4b"


# ==========================================
# STEP 1: READ CLOUDFORMATION TEMPLATE
# ==========================================

def read_template():

    print("\nReading CloudFormation template...")

    if not os.path.exists(TEMPLATE_PATH):
        raise FileNotFoundError(
            f"Template not found: {TEMPLATE_PATH}"
        )

    with open(TEMPLATE_PATH, "r", encoding="utf-8") as file:
        template = file.read()

    print("Template loaded successfully.")

    return template


# ==========================================
# STEP 2: FIND SECURITY GROUP RULE
# ==========================================

def find_rule_start(lines, index):

    for previous in range(index, -1, -1):

        if re.match(
            r"^\s*-\s*IpProtocol:",
            lines[previous]
        ):
            return previous

    return index


# ==========================================
# STEP 3: SCAN FOR SSH VULNERABILITY
# ==========================================

def scan_for_ssh_issue(template):

    findings = []
    lines = template.splitlines()

    for index, line in enumerate(lines):

        if not re.search(
            r"CidrIp:\s*0\.0\.0\.0/0\b",
            line
        ):
            continue

        start = find_rule_start(lines, index)

        rule = "\n".join(
            lines[start:index + 1]
        )

        if (
            re.search(r"FromPort:\s*22\b", rule)
            and re.search(r"ToPort:\s*22\b", rule)
        ):

            findings.append(
                "SSH port 22 is open to all IP addresses "
                "(0.0.0.0/0). This creates a security risk "
                "because anyone can attempt to connect."
            )

    return findings


# ==========================================
# STEP 4: GENERATE CORRECTED TEMPLATE
# ==========================================

def generate_fixed_template(template):

    print("\nGenerating security remediation...")

    lines = template.splitlines()
    fixed_lines = []
    fixed_count = 0

    for index, line in enumerate(lines):

        if not re.search(
            r"CidrIp:\s*0\.0\.0\.0/0\b",
            line
        ):
            fixed_lines.append(line)
            continue

        start = find_rule_start(lines, index)

        rule = "\n".join(
            lines[start:index + 1]
        )

        is_ssh_rule = (
            re.search(r"FromPort:\s*22\b", rule)
            and re.search(r"ToPort:\s*22\b", rule)
        )

        if is_ssh_rule:

            line = re.sub(
                r"0\.0\.0\.0/0",
                "!Ref SSHLocation",
                line
            )

            fixed_count += 1

        fixed_lines.append(line)

    if fixed_count == 0:

        raise ValueError(
            "No matching public SSH rule was found."
        )

    resources_index = next(
        (
            i for i, line in enumerate(fixed_lines)
            if line.strip() == "Resources:"
        ),
        None
    )

    if resources_index is None:

        raise ValueError(
            "CloudFormation Resources section not found."
        )

    parameter_lines = [
        "Parameters:",
        "  SSHLocation:",
        "    Type: String",
        "    Description: Authorized IPv4 address in CIDR notation (use /32 for one IP).",
        ""
    ]

    existing_parameters = any(
        line.strip() == "Parameters:"
        for line in fixed_lines
    )

    if existing_parameters:

        fixed_lines[resources_index:resources_index] = (
            parameter_lines[1:]
        )

    else:

        fixed_lines[resources_index:resources_index] = (
            parameter_lines
        )

    corrected_template = "\n".join(fixed_lines) + "\n"

    with open(
        FIXED_TEMPLATE_PATH,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(corrected_template)

    print("\nCorrected template generated successfully.")

    print(f"Saved to: {FIXED_TEMPLATE_PATH}")

    return corrected_template


# ==========================================
# STEP 5: QWEN AI SECURITY ANALYSIS
# ==========================================

def ask_qwen(findings, template, corrected_template):

    print("\nSending findings to Qwen AI...")

    default_prompt = """
You are an AWS cloud security analyst.

Analyze the CloudFormation security findings.

Explain:

1. What the security issue is.
2. Why it creates a security risk.
3. How the proposed remediation fixes the issue.
4. Why restricting SSH to an authorized /32 IP is safer.
5. What a human should verify before deployment.

Compare the original and corrected templates.

Do not claim changes have been deployed.
Do not deploy changes automatically.

Provide practical recommendations.
"""

    if os.path.exists(PROMPT_PATH):

        with open(
            PROMPT_PATH,
            "r",
            encoding="utf-8"
        ) as file:

            system_prompt = file.read()

    else:

        system_prompt = default_prompt

    user_message = f"""
SECURITY FINDINGS:

{chr(10).join(findings)}

ORIGINAL CLOUDFORMATION TEMPLATE:

{template}

PROPOSED CORRECTED TEMPLATE:

{corrected_template}

Please analyze the findings and explain the proposed fix.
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

    result = response.json()

    return result["message"]["content"]


# ==========================================
# STEP 6: HUMAN APPROVAL
# ==========================================

def human_approval():

    print("\n================================")
    print("      HUMAN APPROVAL REQUIRED")
    print("================================")

    print("\nA security remediation has been generated.")

    print("\nReview the corrected YAML file:")

    print(FIXED_TEMPLATE_PATH)

    while True:

        decision = input(
            "\nDo you approve this remediation? (Y/N): "
        ).strip().lower()

        if decision in ("y", "yes"):

            print("\nAPPROVED: Remediation accepted.")

            return True

        elif decision in ("n", "no"):

            print("\nREJECTED: Remediation not approved.")

            return False

        else:

            print("\nInvalid response. Please enter Y or N.")


# ==========================================
# STEP 7: AWS CLOUDFORMATION VALIDATION
# ==========================================

def validate_with_aws():

    print("\n================================")
    print("    AWS TEMPLATE VALIDATION")
    print("================================")

    # Check that AWS CLI is installed.

    if not shutil.which("aws"):

        print("\nERROR: AWS CLI was not found.")

        print("Install AWS CLI before continuing.")

        return False

    # Identify the configured AWS region.

    region = (
        os.environ.get("AWS_REGION")
        or os.environ.get("AWS_DEFAULT_REGION")
    )

    if not region:

        result = subprocess.run(
            ["aws", "configure", "get", "region"],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:

            region = result.stdout.strip()

    if not region:

        region = input(
            "\nEnter your AWS region (example: us-east-1): "
        ).strip()

    if not region:

        print("\nERROR: AWS region is required.")

        return False

    print(f"\nUsing AWS region: {region}")

    print("\nValidating corrected CloudFormation template...")

    # Validate the corrected template without deploying it.

    command = [
        "aws",
        "cloudformation",
        "validate-template",
        "--template-body",
        f"file://{FIXED_TEMPLATE_PATH}",
        "--region",
        region,
        "--no-cli-pager"
    ]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:

            print("\nSUCCESS: AWS validation passed!")

            print("\nAWS VALIDATION OUTPUT:")

            print(result.stdout)

            return True

        else:

            print("\nAWS VALIDATION FAILED.")

            print("\nAWS ERROR MESSAGE:")

            print(result.stderr)

            return False

    except subprocess.TimeoutExpired:

        print("\nERROR: AWS validation timed out.")

        return False

    except OSError as error:

        print(f"\nAWS CLI error: {error}")

        return False


# ==========================================
# STEP 8: MAIN WORKFLOW
# ==========================================

def main():

    print("\n================================")
    print("      AIOPS DEV SECURITY AGENT")
    print("================================")

    try:

        # Step 1: Read original template.

        template = read_template()

        # Step 2: Scan for security vulnerabilities.

        print("\nScanning for security issues...")

        findings = scan_for_ssh_issue(template)

        if not findings:

            print("\nNo targeted SSH vulnerability detected.")

            return

        # Step 3: Display security findings.

        print("\nSECURITY ISSUE DETECTED")

        for finding in findings:

            print(f"\n- {finding}")

        # Step 4: Generate corrected template.

        corrected_template = generate_fixed_template(
            template
        )

        # Step 5: Ask Qwen AI for analysis.

        analysis = ask_qwen(
            findings,
            template,
            corrected_template
        )

        print("\n================================")
        print("          QWEN AI ANALYSIS")
        print("================================\n")

        print(analysis)

        # Step 6: Require human approval.

        approved = human_approval()

        if not approved:

            print("\n================================")
            print("          FINAL STATUS")
            print("================================")

            print("\nRemediation rejected.")

            print("AWS validation skipped.")

            print("No AWS resources were modified.")

            print("No deployment was performed.")

            return

        # Step 7: Validate only after approval.

        print("\nHuman approval received.")

        validation_passed = validate_with_aws()

        # Step 8: Display final results.

        print("\n================================")
        print("          FINAL STATUS")
        print("================================")

        print("\nHuman Approval: APPROVED")

        if validation_passed:

            print("AWS CloudFormation Validation: PASSED")

        else:

            print("AWS CloudFormation Validation: FAILED")

        print("\nNo AWS resources have been modified.")

        print("No deployment has been performed.")

    except requests.RequestException as error:

        print(f"\nOllama connection error: {error}")

    except (OSError, ValueError, KeyError) as error:

        print(f"\nProject error: {error}")


# ==========================================
# RUN AGENT
# ==========================================

if __name__ == "__main__":

    main()
