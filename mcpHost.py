import os
import json
from groq import Groq
from dotenv import load_dotenv
from mcpClient import MCPClient

# Load environment variables
load_dotenv()

# Initialize Groq client
groq = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Initialize MCP client
client = MCPClient()

# System Prompt
SYSTEM_PROMPT = """
You are a Hospital Management Assistant.

You have the following tools available:

1. getPatientDetails(patientId)
2. getLabResults(patientId)
3. scheduleAppointment(patientId, doctor)
4. cancelAppointment(patientId)
5. searchDoctor(specialization)
6. checkMedicineStock(medicine)

If any tool is required, respond ONLY in JSON format.

Example:
{
    "tool": "getLabResults",
    "arguments": {
        "patientId": "101"
    }
}

Otherwise, answer normally.
"""

# Get user input
question = input("User/You: ")

# Send question to Groq
response = groq.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": question
        }
    ]
)

reply = response.choices[0].message.content

print("\nLLM Decision Making:")
print(reply)

# Check whether LLM returned a tool call
try:
    tool_call = json.loads(reply)

    # Execute MCP tool
    result = client.invokeTheServerAndTool(
        tool_call["tool"],
        tool_call["arguments"]
    )

    print("\nMCP Tool Result:")
    print(result)

    # Send tool result back to LLM
    final_response = groq.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "Generate a user-friendly response based on the tool result."
            },
            {
                "role": "user",
                "content": f"User Question: {question}\nTool Result: {result}"
            }
        ]
    )

    final_reply = final_response.choices[0].message.content

    print("\nBot Response:")
    print(final_reply)

except json.JSONDecodeError:
    # If the response is normal text, display it directly
    print("\nBot Response:")
    print(reply)

except Exception as e:
    print("\nBOT Error:", e)
