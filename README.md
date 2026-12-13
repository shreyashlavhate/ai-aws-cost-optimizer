# AI AWS Cost Optimizer

An intelligent cost-optimization tool that uses Anthropic's Claude API to analyze AWS resource data and generate actionable FinOps reports.

## How it works
1. Reads raw AWS resource data (mocked Boto3 JSON output) for unattached EBS volumes and idle EC2 instances.
2. Sends the JSON payload to Claude with a specialized FinOps prompt.
3. Claude returns an executive summary, actionable steps, estimated savings, and the exact AWS CLI commands to remediate the waste.

## Why mock data?
To demonstrate the capability without requiring a live AWS account or risking real infrastructure. The script is designed so that `boto3` API calls can be easily swapped in where the JSON loader is.

## Setup
1. Clone the repo.
2. Install dependencies: `pip install -r requirements.txt`
3. Add your API key to `.env`: `ANTHROPIC_API_KEY=your_key_here`
4. Run the script: `py main.py`

## Sample Output (Mock Mode)
```text
==================================================
AI COST OPTIMIZATION REPORT
==================================================

1. Executive Summary:
Your AWS environment has significant cost-saving opportunities, primarily in unattached storage and underutilized compute resources.

2. Top 3 Actions to Take:
- Action 1: Delete Unattached EBS Volumes. You have two volumes (500GB gp3 and 1000GB io1) in the 'available' state.
- Action 2: Terminate Idle EC2 Instances. You have an m5.4xlarge and c5.2xlarge running at <2% CPU utilization.
- Action 3: Implement Automated Snapshots. Before deleting the EBS volumes, ensure you take a final snapshot for compliance.

3. Estimated Monthly Savings:
- Unattached EBS: ~$180/month
- Idle EC2: ~$850/month
- Total Estimated Savings: ~$1,030/month.