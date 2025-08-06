import requests

# 配置 mcp 服务的代理地址和认证 token
MCP_PROXY_URL = "http://localhost:6277"
MCP_AUTH_TOKEN = "d0a9dd8a47ebe97b04423da1c639ab13a2b526ea58ddfc8020130ea39709cb2a"

# 调用 mcp 服务的 list_pdfs 功能
headers = {
    "Authorization": f"Bearer {MCP_AUTH_TOKEN}"
}
response = requests.get(f"{MCP_PROXY_URL}/list_pdfs", headers=headers)
print("Available PDFs:", response.json())