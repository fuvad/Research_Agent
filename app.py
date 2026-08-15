import json
from langchain.agents import create_agent
from config import llm
from prompts import SYSTEM_PROMPT
from schemas import Comparison
from tools import web_search, pricing_calculator


agent = create_agent(
    model=llm,
    tools=[
        web_search,
        pricing_calculator,
    ],
    system_prompt=SYSTEM_PROMPT,
    response_format=Comparison,
)


def main():
    print("=" * 60)
    print("Sales Research & Pricing Assistant")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:
        query = input("\nResearch Query: ")
        if query.lower() == "exit":
            break
        
        log_file = open("logs/execution_trace.txt", "w", encoding="utf-8")

        print("\nRunning agent...\n")
        log_file.write("Running agent...\n\n")

        # This is for event-streaming, to get execution trace logs
        for event in agent.stream(     # stream() lets you watch the agent while it's working. Used instead of invoke()
            {
                "messages": [
                    {
                        "role": "user",
                        "content": query,
                    }
                ]
            },
            stream_mode="updates",   # Tells Send me updates whenever something interesting happens
        ):
            if "model" in event:
                message = event["model"]["messages"][-1]
                
                if message.tool_calls:
                    print("\n" + "=" * 60)
                    print("TOOL SELECTION")
                    print("=" * 60)
                    
                    log_file.write("\n" + "=" * 60 + "\n")
                    log_file.write("TOOL SELECTION\n")
                    log_file.write("=" * 60 + "\n")
                    
                    print("The agent decided to call the following tool(s):")
                    log_file.write("The agent decided to call the following tool(s):\n")
                    
                    for tool in message.tool_calls:
                        print(f"Tool Selected : {tool['name']}")
                        print(f"Arguments     : {tool['args']}")
                        
                        log_file.write(f"\nTool      : {tool['name']}\n")
                        log_file.write(f"Arguments : {tool['args']}\n")
                        
            if "tools" in event:
                tool_message = event["tools"]["messages"][-1]

                print("\n" + "=" * 60)
                print("OBSERVATION")
                print("=" * 60)
                print(tool_message.content)
                
                log_file.write("\n" + "=" * 60 + "\n")
                log_file.write("OBSERVATION\n")
                log_file.write("=" * 60 + "\n")
                log_file.write(tool_message.content + "\n")                     
            

        print("\n" + "=" * 60)
        print("Final Structured Output")
        print("=" * 60)
        
        log_file.write("\n")
        log_file.write("=" * 60 + "\n")
        log_file.write("Final Structured Output\n")
        log_file.write("=" * 60 + "\n")

        # For final output
        result = agent.invoke(      # result is a dict
            {
                "messages": [
                    {
                        "role": "user",
                        "content": query,
                    }
                ]
            }
        )

        structured = result["structured_response"]      # structured_response is a key created by langchain for us. It contains a Comparison object

        json_string = structured.model_dump_json(indent=4)   # Takes Pydantic object and converts it into a JSON string
        
        print(json_string)
        
        log_file.write(json_string)
        log_file.close()


if __name__ == "__main__":
    main()      # Only execute main() if this file is run directly