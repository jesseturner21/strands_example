#!/usr/bin/env python3
"""
A simple Strands agent example that demonstrates basic agent setup
with tools and AWS Bedrock model configuration.
"""

from strands import Agent
from strands.models import BedrockModel
from strands_tools import calculator


def main():
    # Configure the Bedrock model
    # Note: AWS credentials should be configured via AWS CLI or environment variables
    model = BedrockModel(
        model_id="us.anthropic.claude-sonnet-4-20250514-v1:0",  # Using inference profile
        region_name="us-west-2",  # Change to your preferred region
        temperature=0.7,
        max_tokens=2048,
    )

    # Create the agent with tools
    agent = Agent(
        model=model,
        system_prompt="You are a helpful AI assistant with access to a calculator tool. Be concise and accurate in your responses.",
        tools=[calculator]
    )

    # Example interactions
    print("=== Simple Strands Agent Demo ===\n")
    
    # Example 1: Math calculation
    print("Example 1: Math calculation")
    response = agent("What is the square root of 144 plus 25?")
    print(f"Response: {response}\n")
    
    # Example 2: Interactive mode
    print("Example 2: Interactive mode")
    print("Type 'exit' to quit\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
        
        response = agent(user_input)
        print(f"Agent: {response}\n")


if __name__ == "__main__":
    main()
