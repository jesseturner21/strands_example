# Strands Agent Example

A simple Strands agent using AWS Bedrock with Claude 4 Sonnet.

## Quick Start

```bash
# Clone and setup
git clone https://github.com/jesseturner21/strands_example.git
cd strands_example
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Configure AWS (if not already done)
aws configure

# Run the agent
python simple_agent.py
```

## Prerequisites

- Python 3.10+
- AWS account with Bedrock access to Claude 4 Sonnet
- AWS credentials configured

## What It Does

- Math calculations using the calculator tool
- Interactive chat mode

## Learn More

- [Strands Agents Docs](https://strandsagents.com/)
- [AWS Bedrock Docs](https://docs.aws.amazon.com/bedrock/)
