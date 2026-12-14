# AI-Driven AWS Infrastructure & Operations Project

## Project Overview

This project demonstrates how Artificial Intelligence and DevOps practices can be used to improve AWS infrastructure management, security monitoring, and operational processes.

The project incorporates Python-based automation, AWS CloudFormation, and a locally hosted AI model to identify infrastructure security issues and generate recommendations for remediation.

The primary focus is developing an AI-powered security agent that analyzes CloudFormation templates, identifies potential vulnerabilities, and uses Qwen AI to explain security risks and recommend improvements.

## Technologies Used

- **Amazon Web Services (AWS):** Cloud infrastructure and resource management.
- **AWS CloudFormation:** Infrastructure as Code (IaC) using YAML templates.
- **Python:** Automation and development of AI agents.
- **Ollama:** Local environment for running AI models.
- **Qwen 3.5 (4B):** Local language model used for security analysis.
- **Git & GitHub:** Version control and project management.
- **Visual Studio Code:** Development environment.

## Project Structure

```text
aiops-aws-infrastructure-project/
│
├── dev-agent/
│   ├── prompts/
│   │   ├── security_review.txt
│   │   └── test_template.yaml
│   │
│   └── dev_agent.py
│
├── infrastructure/
│
├── monitoring/
│
├── ops-agent/
│
├── screenshots/
│   ├── 01_dev_agent_security_scan.png
│   ├── 02_qwen_ai_risk_analysis.png
│   ├── 03_recommended_cloudformation_fix.png
│   └── 04_verification_and_completion.png
│
├── .gitignore
├── README.md
└── requirements.txt
```

## AI Security Agent

The AI security agent automates the review of AWS CloudFormation templates.

### How It Works

1. **Template Loading:** The Python agent reads a CloudFormation YAML template.
2. **Security Scanning:** The agent examines the template for potential security vulnerabilities.
3. **Vulnerability Detection:** The agent identifies unrestricted SSH access, specifically when port 22 is open to all IP addresses (0.0.0.0/0).
4. **AI Analysis:** Detected security findings are sent to the locally running Qwen model through Ollama.
5. **Recommendations:** Qwen analyzes the security issue, explains the associated risks, and suggests corrective actions.
6. **Results:** The agent displays the findings and AI-generated recommendations in the terminal.

### Example Security Finding

The agent identified an SSH security vulnerability:

- **Issue:** SSH port 22 was open to all IP addresses (0.0.0.0/0).
- **Risk:** Unauthorized users could attempt to access the infrastructure through SSH.
- **Recommended Fix:** Restrict SSH access to trusted IP addresses or use AWS Systems Manager Session Manager as an alternative.

## Screenshots and Results

The following screenshots demonstrate the AI security agent's execution and output.

### 1. Security Agent Scan

![Security Agent Scan](screenshots/01_dev_agent_security_scan.png)

### 2. Qwen AI Security Analysis

![Qwen AI Analysis](screenshots/02_qwen_ai_risk_analysis.png)

### 3. Recommended CloudFormation Fix

![CloudFormation Fix](screenshots/03_recommended_cloudformation_fix.png)

### 4. Verification and Completion

![Verification and Completion](screenshots/04_verification_and_completion.png)

## Installation and Setup

### Prerequisites

- Python 3
- Git
- Visual Studio Code
- Ollama
- Qwen 3.5 (4B) model

### Install Dependencies

Clone the repository:

```bash
git clone https://github.com/salmatahl6167/aiops-aws-infrastructure-project.git
```

Navigate into the project directory:

```bash
cd aiops-aws-infrastructure-project
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

Download the Qwen model through Ollama:

```bash
ollama pull qwen3.5:4b
```

Make sure Ollama is running before executing the agent.

### Run the AI Security Agent

From the project root directory:

```bash
python dev-agent/dev_agent.py
```

## Project Goals

- Explore AI-driven infrastructure automation.
- Improve AWS infrastructure security.
- Identify potential CloudFormation configuration vulnerabilities.
- Demonstrate how local AI models can assist with DevOps operations.
- Generate actionable security recommendations.
- Maintain project documentation and version control through GitHub.

## Conclusion

This project demonstrates how Python automation, Infrastructure as Code, and locally hosted AI models can work together to support cloud infrastructure security.

By combining automated security scanning with AI-generated analysis, the solution provides a practical example of how AI can assist DevOps engineers in identifying vulnerabilities and making informed infrastructure improvements.
