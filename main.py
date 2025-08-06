from fastapi import FastAPI, UploadFile, File
from app.langchain_server import app as lang_app
from mcp.client.stdio import stdio_client
from mcp import ClientSession
import uvicorn, asyncio

app = FastAPI(title="PocketInterviewer-Backend")
app.mount("/lang", lang_app)          # Day1 的 LangServe

@app.post("/ask")
async def ask_by_pdf(topic: str):
    """LangChain+MCP：根据主题检索 PDF 并生成题目"""
    async with stdio_client(["python", "mcp_server/interview_kb.py"]) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            pdfs = await session.call_tool("list_pdfs", {})
            # 这里可以进一步 read_pdf -> 构建 Prompt -> LLM 生成题目
            return {"pdfs": pdfs, "topic": topic}

# @app.post("/voice")
# async def voice_interview(file: UploadFile = File(...)):
#     """上传到 Coze 工作流进行语音对答"""
#     # 1. 把 file 上传到临时云存储得到 audio_url
#     audio_url = "https://tmp.xxx.com/audio.wav"
#     result = await coze_client.coze_workflow(audio_url)
#     return result

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)