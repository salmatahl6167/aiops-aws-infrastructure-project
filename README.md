
# AI-Driven AWS Infrastructure & Operations Project

## Project Overview

This project demonstrates how Artificial Intelligence (AI), DevOps, and Infrastructure as Code (IaC) can improve AWS infrastructure management, security, and operational monitoring.

The project combines Python automation, AWS CloudFormation, Amazon EC2, Amazon CloudWatch, and locally hosted AI models to identify infrastructure security risks, analyze operational issues, and generate recommendations.

The solution includes two AI-powered agents:

1. **AI Security Agent:** Reviews AWS CloudFormation templates, identifies potential security vulnerabilities, and uses Qwen AI to explain risks and recommend corrective actions.
2. **AIOps Operations Agent:** Analyzes high CPU utilization alerts and uses Qwen AI to generate troubleshooting recommendations and evaluate scaling strategies.

## Technologies Used

- **Amazon Web Services (AWS):** Cloud infrastructure and resource management.
- **AWS CloudFormation:** Infrastructure as Code using YAML templates.
- **Amazon EC2:** Cloud-based virtual server hosting.
- **Amazon CloudWatch:** CPU utilization monitoring and alarm configuration.
- **Python:** Automation and AI agent development.
- **Ollama:** Local environment for running AI models.
- **Qwen 3.5 (4B):** Local language model used for AI analysis.
- **Git and GitHub:** Version control and project documentation.
- **Visual Studio Code:** Development environment.

## Project Structure

```text
aiops-aws-infrastructure-project/
|
|-- dev-agent/
|   |-- prompts/
|   |   |-- security_review.txt
|   |   |-- test_template.yaml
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
|       |-- 05_ops_agent_cpu_alert.png
|       |-- 06_qwen_cpu_analysis_and_recommendations.png
|   |-- ops_agent.py
|
|-- screenshots/
|
|-- .gitignore
|-- README.md
|-- requirements.txt
```

## 1. AI Security Agent

The AI Security Agent automates the security review of AWS CloudFormation templates.

### How It Works

1. **Template Loading:** Python reads a CloudFormation YAML template.
2. **Security Scanning:** The agent examines the template for potential security vulnerabilities.
3. **Vulnerability Detection:** The agent identifies insecure configurations, such as unrestricted SSH access.
4. **AI Analysis:** Security findings are sent to the locally running Qwen model through Ollama.
5. **Recommendations:** Qwen explains the security risks and suggests corrective actions.
6. **Results:** The agent displays the security findings and AI-generated recommendations in the terminal.

### Example Security Finding

The agent identified an SSH security vulnerability:

- **Issue:** SSH port 22 was open to all IP addresses (0.0.0.0/0).
- **Risk:** Unauthorized users could attempt to access the infrastructure through SSH.
- **Recommended Fix:** Restrict SSH access to trusted IP addresses or use AWS Systems Manager Session Manager as an alternative.

### Security Improvements

The project demonstrates how AI can help identify infrastructure security risks and recommend safer CloudFormation configurations.

## 2. AWS Infrastructure and Monitoring

The project includes an AWS CloudFormation template that defines demonstration infrastructure.

### Infrastructure Components

- **EC2 Instance:** Hosts a basic web application.
- **Security Group:** Allows HTTP traffic and restricts SSH access.
- **IAM Role:** Provides the EC2 instance with permissions for Systems Manager.
- **CloudWatch Alarm:** Monitors EC2 CPU utilization.
- **CloudFormation Outputs:** Provide the instance ID, public IP address, website URL, security group ID, and CPU alarm name.

### Monitoring Configuration

The CloudWatch alarm is configured to trigger when average EC2 CPU utilization exceeds 70% over a five-minute monitoring period.

This provides an example of how AWS monitoring can identify potential performance issues.

## 3. AIOps Operations Agent

The Operations Agent demonstrates how AI can assist with operational troubleshooting and infrastructure decision-making.

### How It Works

1. **CPU Utilization Input:** The agent receives a CPU utilization value for analysis.
2. **Alert Detection:** The agent identifies high CPU utilization when the value exceeds the configured threshold.
3. **AI Analysis:** The operational issue is sent to Qwen through Ollama.
4. **Troubleshooting:** Qwen evaluates potential causes and performance impacts.
5. **Recommendations:** The AI suggests corrective actions and evaluates whether scaling should be considered.
6. **Results:** The agent displays an operational analysis report in the terminal.

### Example Operational Scenario

The Operations Agent was tested using a CPU utilization value of 85%.

The agent identified that CPU utilization exceeded the 70% monitoring threshold and generated an AI analysis.

The report included:

- Explanation of the high CPU utilization alert.
- Potential impact on application performance.
- Possible causes of increased CPU usage.
- Recommended troubleshooting actions.
- Evaluation of infrastructure scaling strategies.

The AI recommended investigating the workload and considering an instance size increase if sustained CPU usage is confirmed.

**Note:** The current Operations Agent demonstration uses a sample CPU utilization input. It demonstrates AI-driven operational analysis rather than a live connection to CloudWatch metrics.

## Screenshots and Results

Screenshots documenting the implementation and execution of the project are included in the repository.

### AI Security Agent

1. `01_dev_agent_security_scan.png` – Initial security scan.
2. `02_qwen_ai_risk_analysis.png` – Qwen AI security analysis.
3. `03_recommended_cloudformation_fix.png` – Recommended CloudFormation security improvements.
4. `04_verification_and_completion.png` – Verification and completion.

### AIOps Operations Agent

5. `05_ops_agent_cpu_alert.png` – Operations Agent detecting high CPU utilization.
6. `06_qwen_cpu_analysis_and_recommendations.png` – Qwen AI operational analysis and scaling recommendations.

## Installation and Setup

### Prerequisites

- Python 3
- Git
- Visual Studio Code
- Ollama
- Qwen 3.5 (4B) model

### 1. Clone the Repository

```bash
git clone https://github.com/salmatahl6167/aiops-aws-infrastructure-project.git
```

Navigate into the project directory:

```bash
cd aiops-aws-infrastructure-project
```

### 2. Create and Activate a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install the Qwen Model

Download the model through Ollama:

```bash
ollama pull qwen3.5:4b
```

Make sure Ollama is running before executing either agent.

## Running the Project

### Run the AI Security Agent

From the project root directory:

```bash
python dev-agent/dev_agent.py
```

The agent will scan the CloudFormation test template, identify potential security issues, and request AI analysis from Qwen.

### Run the AIOps Operations Agent

From the project root directory:

```bash
python ops-agent/ops_agent.py
```

The agent will analyze the demonstration CPU utilization input and generate an operational report using Qwen.

## Project Goals

- Explore AI-driven infrastructure automation.
- Improve AWS infrastructure security.
- Identify potential CloudFormation configuration vulnerabilities.
- Demonstrate AWS infrastructure monitoring.
- Explore AI-assisted operational troubleshooting.
- Demonstrate how locally hosted AI models can support DevOps operations.
- Generate actionable security and operational recommendations.
- Maintain project documentation and version control through GitHub.

## Conclusion

This project demonstrates how AI, Python automation, Infrastructure as Code, and AWS monitoring can work together to support modern cloud infrastructure management.

By combining automated security scanning with AI-powered operational analysis, the solution provides an example of how AI can assist DevOps engineers in identifying vulnerabilities, understanding infrastructure issues, and making informed recommendations for improving security and performance.
