# AI-Driven AWS Infrastructure & AIOps Project

## Project Overview

This project demonstrates how Artificial Intelligence (AI), Python automation, Infrastructure as Code (IaC), and AWS monitoring services can support secure cloud infrastructure development and operations.

The system includes two AI agents:

1. **AI Development Security Agent:** Reviews CloudFormation templates for security vulnerabilities and recommends corrections before deployment.
2. **AIOps Operations Agent:** Retrieves EC2 monitoring metrics from Amazon CloudWatch, identifies potential operational issues, and uses AI to provide recommendations.

The project demonstrates both proactive security review during development and AI-assisted analysis of issues during infrastructure operation.

## Project Architecture

The project follows two main workflows:

### 1. AI Development Security Agent

The development agent reviews CloudFormation templates before deployment.

Workflow:

1. Reads a CloudFormation YAML template.
2. Scans for SSH access on port 22 that allows traffic from `0.0.0.0/0`.
3. Identifies the security vulnerability.
4. Generates a corrected CloudFormation template that restricts SSH access through an approved IP address parameter.
5. Sends the original template, findings, and proposed correction to the local Qwen AI model for analysis.
6. Requests human approval before continuing.
7. If approved, uses the AWS CLI to validate the corrected CloudFormation template.
8. Does not automatically deploy or modify AWS resources.

This workflow demonstrates human oversight and security review before infrastructure changes.

### 2. AIOps Operations Agent

The operations agent monitors an EC2 instance using Amazon CloudWatch metrics.

Workflow:

1. Connects to AWS using the configured AWS CLI credentials.
2. Retrieves the EC2 instance information from CloudFormation.
3. Retrieves CPU utilization metrics from Amazon CloudWatch.
4. Evaluates CPU utilization against a 70% threshold.
5. Identifies whether the system is operating normally or requires investigation.
6. Sends high CPU utilization findings to the local Qwen AI model.
7. Generates recommendations for human review.

The agent does not automatically resize instances or make infrastructure changes.

## AWS Infrastructure

The infrastructure is deployed using AWS CloudFormation.

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the demonstration web server |
| AWS CloudFormation | Provisions and manages infrastructure |
| Amazon CloudWatch | Collects EC2 CPU utilization metrics and evaluates alarms |
| AWS IAM | Controls permissions for AWS operations |
| AWS Systems Manager | Supports secure instance management through the EC2 instance role |

The CloudFormation template creates:

- An EC2 web server using Amazon Linux 2023.
- A security group allowing HTTP traffic.
- Restricted SSH access through an approved IP address parameter.
- An IAM role and instance profile for the EC2 instance.
- A CloudWatch CPU utilization alarm with a 70% threshold.
- CloudFormation outputs containing the instance ID, public IP, website URL, security group ID, and alarm name.

The demonstration uses a `t3.micro` instance.

## AI Models and Development Environment

The project uses a locally hosted Large Language Model (LLM) through Ollama.

| Component | Configuration |
|---|---|
| Operating System | macOS |
| Programming Language | Python 3.14.2 |
| AI Runtime | Ollama 0.40.22 |
| AI Model | Qwen 3.5 4B (`qwen3.5:4b`) |
| Python HTTP Library | Requests |
| AWS CLI | AWS CLI 2.43.7 |
| Infrastructure as Code | AWS CloudFormation |
| Monitoring | Amazon CloudWatch |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

The Qwen model is used by both agents for security analysis and operational recommendations.

No Amazon Bedrock model, MCP server, or external agent framework is used in this implementation. The agents are custom Python applications.

## Prompts Used

### Security Review Agent Prompt

The security agent uses the following system prompt:

> You are an AWS cloud security analyst.
>
> Analyze the CloudFormation security findings.
>
> Explain:
> 1. What the security issue is.
> 2. Why it creates a security risk.
> 3. How the proposed remediation fixes the issue.
> 4. Why restricting SSH to an authorized /32 IP is safer.
> 5. What a human should verify before deployment.
>
> Compare the original and corrected templates.
>
> Do not claim changes have been deployed.
> Do not deploy changes automatically.
>
> Provide practical recommendations.

### AIOps Operations Agent Prompt

The operations agent uses the following prompt when high CPU utilization is detected:

> You are an AWS infrastructure operations assistant.
>
> An EC2 instance has reported CPU utilization above the CloudWatch alarm threshold of 70%.
>
> Analyze this operational issue and provide:
>
> 1. Explanation of the problem.
> 2. Potential impact on application performance.
> 3. Possible causes.
> 4. Recommended corrective actions.
> 5. Whether increasing the EC2 instance size should be considered.
>
> Do not execute any infrastructure changes.
> Only provide recommendations for human review.

## Project Demonstration and Verification

The following scenarios were implemented and tested.

### Development Agent Testing

- Tested a CloudFormation template containing SSH access open to `0.0.0.0/0`.
- Verified that the agent detected the public SSH rule.
- Generated a corrected template using the `SSHLocation` parameter.
- Reviewed Qwen's security analysis.
- Tested the human approval workflow.
- Tested the rejection workflow.
- Verified that AWS CloudFormation validation was only performed after approval.
- Confirmed that the security review workflow did not deploy infrastructure.

### AIOps Operations Testing

- Deployed the demonstration infrastructure using CloudFormation.
- Verified that the CloudFormation stack reached `CREATE_COMPLETE`.
- Retrieved the EC2 instance ID and public IP address from stack outputs.
- Opened the web server in a browser to verify that the application was accessible.
- Verified that the CloudWatch CPU alarm was created.
- Retrieved CPU utilization metrics from CloudWatch using the AWS CLI.
- Connected the Python operations agent to AWS CloudWatch.
- Verified that the agent retrieved live CPU metrics and identified normal operating conditions.
- Tested the high CPU analysis workflow using a simulated CPU utilization value of 85%.
- Verified that Qwen generated operational recommendations without making infrastructure changes.

### Safety and Limitations

The project separates AI recommendations from actual infrastructure changes.

- The development agent requires human approval before AWS template validation.
- The operations agent provides recommendations rather than automatically changing infrastructure.
- The CloudWatch alarm is configured with a 70% CPU threshold.
- The operations agent retrieves metrics when executed; it is not configured as an automatic CloudWatch alarm-event trigger.
- CloudFormation validation checks template validity but does not deploy the corrected security template.
- No automatic EC2 resizing or remediation is performed.

## AWS Well-Architected Framework

This project demonstrates several principles from the AWS Well-Architected Framework:

- **Security:** Restricting SSH access to an approved IP address instead of allowing access from the entire internet.
- **Operational Excellence:** Using automation and AI-assisted analysis to identify and investigate operational issues.
- **Reliability:** Monitoring EC2 CPU utilization to identify potential resource constraints.
- **Cost Optimization:** Evaluating existing resource utilization before recommending a larger EC2 instance.

## Repository Structure

```text
aiops-aws-infrastructure-project/
│
├── dev-agent/
│   ├── prompts/
│   │   ├── security_review.txt
│   │   ├── test_template.yaml
│   │   └── test_template_fixed.yaml
│   └── dev_agent.py
│
├── infrastructure/
│   └── infrastructure/
│       └── aiops-demo.yaml
│
├── ops-agent/
│   ├── prompts/
│   └── ops_agent.py
│
├── screenshots/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## References and Resources

1. Amazon Web Services. (n.d.). *AWS Well-Architected Framework.* https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html

2. Amazon Web Services. (n.d.). *AWS CloudFormation User Guide.* https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html

3. Amazon Web Services. (n.d.). *Amazon CloudWatch User Guide.* https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html

4. Amazon Web Services. (n.d.). *Amazon EC2 User Guide.* https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html

5. Amazon Web Services. (n.d.). *AWS Identity and Access Management User Guide.* https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html

6. Ollama. (n.d.). *Ollama Documentation.* https://docs.ollama.com/

7. Ollama. (n.d.). *Qwen 3.5 Model Library.* https://ollama.com/library/qwen3.5

8. OpenAI. (n.d.). *ChatGPT.* https://openai.com/chatgpt/ — Used as a development and learning assistant to help with implementation, troubleshooting, documentation, and project preparation. ChatGPT is not a runtime component of the deployed system.

9. Python Software Foundation. (n.d.). *Python Documentation.* https://docs.python.org/3/

10. GitHub. (n.d.). *GitHub Documentation.* https://docs.github.com/

## Conclusion

This project demonstrates how AI can support both cloud infrastructure development and ongoing operations. The development security agent identifies a security misconfiguration and proposes a correction before deployment, while the AIOps operations agent retrieves CloudWatch metrics and uses AI to analyze potential operational issues.

By combining AWS services, Python automation, CloudFormation, CloudWatch, and a locally hosted Qwen model, the project demonstrates a practical approach to AI-assisted infrastructure security and operations while maintaining human oversight.