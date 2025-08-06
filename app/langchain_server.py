from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes
from fastapi import FastAPI
from app.xinghuo_model import get_answer

app = FastAPI(title="PocketInterviewer-LangServe")

@app.post("/ask")
async def ask_question(topic: str):
    return await get_spark_response(topic)

async def get_spark_response(topic: str):
    messages = [
        {"role": "system", "content": "你是资深技术面试官，请根据主题生成 5 道面试题。"},
        {"role": "user", "content": topic}
    ]
    async for chunk in get_answer(messages):
        yield chunk

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是资深技术面试官，请根据主题生成 5 道面试题。"),
    ("user", "{topic}")
])
chain = prompt | get_spark_response

add_routes(app, chain, path="/generate")
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)