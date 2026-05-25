"""
你的第一个 AI 脚本 - 调用本地 Ollama 模型
不需要联网、不需要 API key、完全免费
"""
import urllib.request
import json

def ask_ai(question):
    """向本地 Ollama 模型提问，返回 AI 的回答"""
    url = "http://localhost:11434/api/chat"
    headers = {"Content-Type": "application/json"}
    data = {
        "model": "qwen:1.8b",
        "messages": [{"role": "user", "content": question}],
        "stream": False
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    with urllib.request.urlopen(req) as response:
        result = json.loads(response.read())
        return result["message"]["content"]


if __name__ == "__main__":
    print("=" * 50)
    print("  本地 AI 已就绪，正在回答问题...")
    print("=" * 50)

    answer = ask_ai("普通人在这个AI爆发的时代应该怎么做")

    print(answer)
    print("=" * 50)
    print("  完成！这是你的第一个 AI 脚本产出。")
    input("\n按回车键退出...")
