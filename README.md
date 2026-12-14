# AI-Driven AWS Infrastructure & Operations Project

## Project Overview

This project demonstrates how Artificial Intelligence (AI), Python automation, DevOps, and Infrastructure as Code (IaC) can support AWS infrastructure security and operations.

The project includes two AI-powered agents:

1. **AI Security Agent:** Scans AWS CloudFormation templates for security vulnerabilities, generates remediation recommendations, and uses human approval before AWS template validation.
2. **AIOps Operations Agent:** Analyzes high CPU utilization alerts and uses AI to generate troubleshooting and scaling recommendations.

Both agents use a locally hosted Qwen model through Ollama.

## Technologies Used

- Amazon Web Services (AWS)
- AWS CloudFormation
- Amazon EC2
- Amazon CloudWatch
- Python
- Ollama and Qwen 3.5 (4B)
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
aiops-aws-infrastructure-project/
|
|-- dev-agent/
|   |-- prompts/
|   |   |-- security_review.txt
|   |   |-- test_template.yaml
|   |   |-- test_template_fixed.yaml
|   |-- dev_agent.py
|
|-- infrastructure/
|   |-- infrastructure/
|       |-- aiops-demo.yaml
|
|-- monitoring/
|
|-- ops-agent/
|   |-- prompts/
|   |-- screenshots/
|   |-- ops_agent.py
|
|-- screenshots/
|
|-- .gitignore
|-- README.md
|-- requirements.txt
```

## 1. AI Security Agent

The AI Security Agent reviews CloudFormation templates and identifies potentially insecure configurations.

**Workflow:**
1. Reads and scans a CloudFormation YAML template.
2. Identifies security issues, including unrestricted SSH access (`0.0.0.0/0` on port 22).
3. Sends findings to the local Qwen model for risk analysis and recommendations.
4. Generates a corrected CloudFormation template.
5. Requests human approval before proceeding.
6. If approved, uses the AWS CLI to validate the corrected template.
7. If rejected, skips AWS validation.

**Example Security Finding**

- **Issue:** SSH access was open to all IP addresses.
- **Risk:** Unauthorized users could attempt to access the instance.
- **Remediation:** Restrict SSH access to trusted IP addresses using the `SSHLocation` parameter.

**Testing Results**

- **Approved (Y):** Remediation was accepted and AWS CloudFormation template validation passed.
- **Rejected (N):** Remediation was rejected, AWS validation was skipped, and no AWS resources were modified.

The agent demonstrates human oversight and AI-assisted security remediation without deploying infrastructure.

## 2. AWS Infrastructure and Monitoring

The project includes a CloudFormation template demonstrating AWS infrastructure and monitoring components.

**Infrastructure components:**
- EC2 instance for hosting a basic web application.
- Security group controlling network access.
- IAM role supporting AWS Systems Manager.
- CloudWatch alarm monitoring CPU utilization.
- CloudFormation outputs for infrastructure information.

The CloudWatch alarm is configured to trigger when average CPU utilization exceeds 70% over a five-minute monitoring period.

## 3. AIOps Operations Agent

The Operations Agent demonstrates how AI can support cloud troubleshooting and operational decision-making.

**Workflow:**
1. Receives a CPU utilization input.
2. Checks whether CPU utilization exceeds the configured 70% threshold.
3. Sends the alert information to Qwen through Ollama.
4. Analyzes potential causes and performance impacts.
5. Generates troubleshooting and scaling recommendations.

**Example Test**

The agent was tested using a sample CPU utilization value of 85%.

The AI-generated report included:
- High CPU utilization alert analysis.
- Potential causes and performance impacts.
- Troubleshooting recommendations.
- Evaluation of possible infrastructure scaling strategies.

**Note:** The current demonstration uses sample CPU utilization input rather than a live CloudWatch metrics connection.

## Screenshots and Results

Screenshots documenting the project implementation and testing are available in the `screenshots/` folder.

**AI Security Agent**
- `01_dev_agent_security_scan.png` – Initial security scan.
- `02_qwen_ai_risk_analysis.png` – AI security analysis.
- `03_recommended_cloudformation_fix.png` – Security remediation.
- `04_verification_and_completion.png` – Verification results.
- `07-human-approval-aws-validation.png` – Approved remediation and successful AWS validation.
- `08-human-rejection-workflow.png` – Rejected remediation and skipped AWS validation.

**AIOps Operations Agent**
- `05_ops_agent_cpu_alert.png` – High CPU utilization alert.
- `06_qwen_cpu_analysis_and_recommendations.png` – AI troubleshooting and scaling recommendations.

## Installation and Setup

**Prerequisites**
- Python 3
- Git
- Ollama
- Qwen 3.5 (4B)

**1. Clone the repository**

```bash
git clone https://github.com/salmatahl6167/aiops-aws-infrastructure-project.git
cd aiops-aws-infrastructure-project
```

**2. Create and activate a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Download the Qwen model**

```bash
ollama pull qwen3.5:4b
```

Make sure Ollama is running before executing the agents.

## Running the Agents

**AI Security Agent**

```bash
python3 dev-agent/dev_agent.py
```

**AIOps Operations Agent**

```bash
python3 ops-agent/ops_agent.py
```

## Conclusion

This project demonstrates how AI, Python automation, AWS infrastructure, and monitoring can support cloud security and operations. The two agents showcase AI-assisted vulnerability detection, human-approved remediation, AWS template validation, and operational troubleshooting recommendations.