# encoding:UTF-8
import json
import requests


# 请替换XXXXXXXXXX为您的 APIpassword, 获取地址：https://console.xfyun.cn/services/bmx1
api_key = "Bearer CdPIIIMEHzmhMMroyLVf:ceBAhkTcpsCByIYAGnOY"
url = "https://spark-api-open.xf-yun.com/v1/chat/completions"

# 请求模型，并将结果输出
async def get_answer(message):
    #初始化请求体
    headers = {
        'Authorization':api_key,
        'content-type': "application/json"
    }
    body = {
        "model": "4.0Ultra",
        "user": "user_id",
        "messages": message,
        # 下面是可选参数
        "stream": True,
        "tools": [
            {
                "type": "web_search",
                "web_search": {
                    "enable": True,
                    "search_mode":"deep"
                }
            }
        ]
    }
    # Preprocess input
    if isinstance(body, dict) and 'messages' in body:
        for msg in body['messages']:
            if 'content' in msg:
                msg['content'] = str(msg['content']).strip()
                
    # Convert ChatPromptValue to dict if needed
    if hasattr(body, 'to_messages'):
        body = {'messages': [msg.dict() for msg in body.to_messages()]}
        
    # API call with retry
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = requests.post(url=url, json=body, headers=headers, stream=True)
            response.raise_for_status()
            break
        except Exception as e:
            if attempt == max_retries - 1:
                raise RuntimeError(f"API request failed after {max_retries} attempts: {str(e)}")
            continue

    # Stream response and extract content
    try:
        for line in response.iter_lines():
            if line:
                try:
                    data = line.decode('utf-8')
                    if data.startswith('data: '):
                        json_data = json.loads(data[6:])  # Remove 'data: ' prefix
                        if 'choices' in json_data and len(json_data['choices']) > 0:
                            content = json_data['choices'][0]['delta'].get('content', '')
                            if content:
                                yield content
                except (json.JSONDecodeError, UnicodeDecodeError):
                    continue
    finally:
        response.close()  # Ensure the response is closed properly
    # 移除 return 语句，改为通过 yield 返回数据


# 管理对话历史，按序编为列表
def getText(text,role, content):
    jsoncon = {}
    jsoncon["role"] = role
    jsoncon["content"] = content
    text.append(jsoncon)
    return text

# 获取对话中的所有角色的content长度
def getlength(text):
    length = 0
    for content in text:
        temp = content["content"]
        leng = len(temp)
        length += leng
    return length

# 判断长度是否超长，当前限制8K tokens
def checklen(text):
    while (getlength(text) > 11000):
        del text[0]
    return text


#主程序入口
if __name__ =='__main__':

    #对话历史存储列表
    chatHistory = []
    #循环对话轮次
    while (1):
        # 等待控制台输入
        Input = input("\n" + "我:")
        question = checklen(getText(chatHistory,"user", Input))
        # 开始输出模型内容
        print("星火:", end="")
        getText(chatHistory,"assistant", get_answer(question))