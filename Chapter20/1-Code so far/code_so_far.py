import os
from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

load_dotenv()

llm = init_chat_model(
    "gpt-6.1-terra",
    model_provider='openai'
)

def list_directory(path: str=".") -> str:
    """List all files and folders in the given directory path. Default is current directory."""

    result = ""
    items = os.listdir(path)

    files = []
    folders = []

    for item in items:
        if os.path.isdir(os.path.join(path, item)):
            folders.append(item)
        else:
            files.append(item)

    if folders:
        result = result + "Folders:\n" + "\n".join(folders) + "\n\n"
    if files:
        result = result + "Files:\n" + "\n".join(files)

    return result

agent = create_agent(
    model=llm,
    tools=[list_directory]
)

user_input = "Give me the list of files in the current dir"
messages = [{"role":"user", "content":user_input}]

chunks = agent.stream({"messages": messages}, stream_mode='updates')
for chunk in chunks:
    for step, data in chunk.items():
        if step == 'model':
            msg = data['messages'][-1]
            if msg.tool_calls:
                tool = msg.tool_calls[0]['name']
                message = f"🔧 Using tool: {tool}"
                print(message)
            else:
                ai_message = msg.text
        elif step == 'tools':
            result = data['messages'][-1].content
            result = result if len(result) < 50 else result[:50] + "..."
            print(f"🗒️ Tool result:\n {result}")



print(30*"-", "\n")
print(ai_message)