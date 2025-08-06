from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("InterviewKB")

BASE_DIR = Path(__file__).parent.parent / "data"   # 放 PDF/MD 题库

@mcp.tool()
def list_pdfs() -> list[str]:
    """返回题库中所有 PDF 文件名"""
    print([p.name for p in BASE_DIR.glob("*.pdf")])
    return [p.name for p in BASE_DIR.glob("*.pdf")]

@mcp.tool()
def read_pdf(filename: str) -> str:
    """读取指定 PDF 文本内容（简单版，可用 PyPDF2 解析）"""
    from PyPDF2 import PdfReader
    text = "\n".join(page.extract_text() for page in PdfReader(BASE_DIR / filename).pages)
    return text[:4000]          # 截断避免超限

if __name__ == "__main__":
    print("Starting MCP service...")
    mcp.run(transport="stdio")