import json

from app.agents.orchestrator import (
    process_user_message
)

from app.agents.tools import (
    execute_tool
)

response = process_user_message(
    "Book cardiologist appointment tomorrow"
)

intent_data = json.loads(response)

tool_result = execute_tool(intent_data)

print(tool_result)