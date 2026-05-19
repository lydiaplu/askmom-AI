
from typing import List, Dict
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from .settings import get_settings
from .prompts import ANSWER_PROMPT
import os

settings = get_settings()

# 向量库获取
def get_vectorstore():
    # 通过OpenAI的embedding模型，把文本变成向量
    # Initialize OpenAI embeddings model to convert text into vectors
    embeddings = OpenAIEmbeddings(
        model=settings.EMBED_MODEL, 
        api_key=settings.OPENAI_API_KEY
    )
    # 使用Chroma向量库保存或加载数据
    vs = Chroma(
        persist_directory=settings.CHROMA_DIR,
        embedding_function=embeddings
    )
    return vs

# 文档检索
def retrieve(query: str, k: int = 4) -> List[Document]:
    vs = get_vectorstore()
    # 给定一个问题query，在向量库用 “相似度搜索” 找出最相关的K个文档
    docs = vs.similarity_search(query, k=k)
    return docs

# 格式化上下文
def format_context(docs: List[Document]) -> str:
    lines = []
    # 把检索到的文档，整理成字符串
    for i, d in enumerate(docs, 1):
        # 每个文档显示 编号、来源、内容(最多1200字符)
        src = d.metadata.get("source") or d.metadata.get("title") or "unknown"
        lines.append(f"[{i}] {src}\n{d.page_content[:1200]}")
    return "\n\n".join(lines)

# 核心问答逻辑
def answer(question: str) -> Dict:
    # 检索：先用 retrieve 找到相关文档
    docs = retrieve(question)
    # 构造上下文：把这些文档格式化
    context = format_context(docs)

    # 调用LLM：把问题和上下文丢进大模型
    llm = ChatOpenAI(
        model=settings.OPENAI_MODEL, 
        temperature=0, 
        api_key=settings.OPENAI_API_KEY
    )
    msg = ANSWER_PROMPT.format_messages(question=question, context=context)
    resp = llm.invoke(msg)

    sources = []
    for i, d in enumerate(docs, 1):
        s = d.metadata.get("source") or d.metadata.get("title") or "unknown"
        sources.append({"index": i, "source": s})

    # 返回结果包括两部分：answer、sources
    return {
        "answer": resp.content,
        "sources": sources
    }