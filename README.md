# Simple Strands Agent Example

A basic example of a Strands agent with tools for calculations, file operations, and shell commands.

## Prerequisites

- Python 3.10 or higher
- pip (Python package installer)
- AWS account with Bedrock access
- AWS credentials configured

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up AWS credentials:
   - Configure AWS CLI: `aws configure`
   - Or set environment variables:
     ```bash
     export AWS_ACCESS_KEY_ID=your_access_key
     export AWS_SECRET_ACCESS_KEY=your_secret_key
     export AWS_REGION=us-west-2
     ```
   - Ensure you have requested access to Claude models in the Bedrock console

3. Request Bedrock model access:
   - Go to AWS Bedrock console
   - Navigate to "Model access"
   - Request access to "Claude 4 Sonnet" model

## Usage

Run the agent:
```bash
python simple_agent.py
```

The script demonstrates three examples:
1. Math calculation using the calculator tool
2. File creation using file operations
3. Interactive mode where you can chat with the agent

## Features

- **Calculator**: Perform mathematical calculations
- **Interactive Mode**: Chat with the agent in real-time

## Customization

You can customize the agent by:
- Changing the `system_prompt` to modify the agent's behavior
- Adding or removing tools from the `tools` list
- Adjusting model parameters like `temperature` and `max_tokens`
- Using different Bedrock models (Nova, Llama, etc.)
- Switching to other model providers (Anthropic, Ollama, etc.)

## Available Bedrock Models

Some popular models you can use:
- `anthropic.claude-sonnet-4-20250514-v1:0` - Claude 4 Sonnet (default)
- `us.amazon.nova-premier-v1:0` - Amazon Nova Premier
- `us.meta.llama3-2-90b-instruct-v1:0` - Meta Llama 3.2

## Learn More

- [Strands Agents Documentation](https://strandsagents.com/)
- [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
- [Bedrock Model IDs](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html)
