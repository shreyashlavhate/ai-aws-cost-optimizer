import json
import os
from dotenv import load_dotenv

# Try to import Anthropic, but don't crash if it's not configured yet
try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None

load_dotenv()

def load_aws_data(filepath):
    with open(filepath, 'r') as file:
        return json.load(file)

def generate_cost_report(aws_data):
    api_key = os.getenv("ANTHROPIC_API_KEY")
    
    # MOCK MODE: If no API key is found, return this realistic sample
    if not api_key or api_key.strip() == "":
        print("⚠️ No API key found in .env. Running in Mock Mode...\n")
        return """1. Executive Summary:
Your AWS environment has significant cost-saving opportunities, primarily in unattached storage and underutilized compute resources.

2. Top 3 Actions to Take:
- Action 1: Delete Unattached EBS Volumes. You have two volumes (500GB gp3 and 1000GB io1) in the 'available' state. You are paying for these without them being attached to any EC2 instance.
- Action 2: Terminate Idle EC2 Instances. You have an m5.4xlarge and c5.2xlarge running at <2% CPU utilization. These are massive compute instances doing almost nothing.
- Action 3: Implement Automated Snapshots. Before deleting the EBS volumes, ensure you take a final snapshot for compliance, then delete the volumes to stop the hourly charges.

3. Estimated Monthly Savings:
- Unattached EBS: ~$180/month (High cost due to the 1000GB io1 volume).
- Idle EC2: ~$850/month (m5.4xlarge + c5.2xlarge).
- Total Estimated Savings: ~$1,030/month.

4. AWS CLI Command to Fix Top Issue:
To delete the unused volumes and start saving immediately, run:
aws ec2 delete-volume --volume-id vol-0abcdef1234567890
aws ec2 delete-volume --volume-id vol-0123456789abcdef0"""

    # REAL API MODE: If key exists, call the real Claude API
    print("Analyzing AWS data with Claude AI...\n")
    client = Anthropic(api_key=api_key)
    
    prompt = f"""
    You are a Senior AWS Cloud Engineer. I have scanned my AWS account and found the following resources that might be wasting money.
    
    Here is the data:
    {json.dumps(aws_data, indent=2)}
    
    Please provide a cost-optimization report with the following structure:
    1. Executive Summary (1 sentence).
    2. Top 3 Actions to take (explain WHY, based on the data).
    3. Estimated Monthly Savings (make a reasonable guess based on typical AWS pricing).
    4. A Bash script or AWS CLI command to fix the top issue.
    """

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=1000,
        temperature=0.5,
        system="You are an expert AWS Cloud Architect specializing in FinOps and cost reduction.",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.content[0].text

if __name__ == "__main__":
    print("="*50)
    print("AI COST OPTIMIZATION REPORT")
    print("="*50 + "\n")
    
    # 1. Load the mock data
    data = load_aws_data("data/mock_aws_data.json")
    
    # 2. Get the report (Mock or Real)
    report = generate_cost_report(data)
    
    # 3. Print the result
    print(report)
    print("\n" + "="*50)