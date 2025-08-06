import requests

def ask_interview(topic: str, base_url: str = "http://localhost:8001"):
    """
    topic: 面试主题，如 "Python 异步编程"
    return: dict，FastAPI 返回的 JSON
    """
    url = f"{base_url}/ask"
    payload = {"topic": topic}          # 与 FastAPI 中形参同名即可
    r = requests.post(url, json=payload, timeout=15)
    print(r.text)
    r.raise_for_status()                # 网络层异常直接抛
    return r.json()

if __name__ == "__main__":
    result = ask_interview("Java 并发")
    print(result)