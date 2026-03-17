import os

from fastapi import FastAPI
from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from transformers.data.metrics.squad_metrics import merge_eval

app = FastAPI()

def get_agent() -> str:
    llm = ChatTongyi(
        model="qwen3-max",
        api_key="sk-7a47752ca37c4e0aa1d59ce523d5312a"
    )
    message = []

    # 读取本地 agent.md
    agentmd = open("agent/Agent.md", "r", encoding="utf-8").read()
    message.append({"role":"system","content":agentmd})
    while True:
        # 消息列表
        user_message = input("Enter your message: ")
        message.append({"role": "user", "content": user_message})

        while True:
            response = llm.invoke(message)
            ai_message = response.content
            print(f"ai的消息：{ai_message}")
            if ai_message.strip().startswith("完成:"):
                break
            command = ai_message.strip().split("命令:")[1].strip()
            import subprocess

            command_result = subprocess.run(
                command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding="utf-8",
                errors="ignore"
            )

            # print(command_result.stdout)
            # print(f"执行结果：{command_result}")

            message.append({"role": "assistant", "content": f"执行结果：{command_result}"})
            print(response.content)

if __name__ == '__main__':
    get_agent()

@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}
