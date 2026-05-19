import os, glob
from typing import List
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader, UnstructuredHTMLLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from .settings import get_settings

settings = get_settings()

def load_docs(paths: List[str]):
    docs = []
    for p in paths:
        # 把路径拆分为（文件名，扩展名）这样的元组，获取拓展名
        ext = os.path.splitext(p)[1].lower()

        try:
            if ext == ".pdf":
                loader = PyPDFLoader(p)
                docs.extend(loader.load())
            elif ext in [".txt", ".md"]:
                loader = TextLoader(p, encoding="utf-8")
                docs.extend(loader.load())
            elif ext in [".html", ".htm"]:
                loader = UnstructuredHTMLLoader(p)
                docs.extend(loader.load())
            else:
                print(f"Skip unsupported: {p}")
        except Exception as e:
            print(f"Load error {p}: {e}")

    return docs

def chunk_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800, chunk_overlap=150, separators=["\n\n", "\n", "。", ".", "!", "?", "；", ";"]
    )
    return splitter.split_documents(docs)

def build_vectorstore(chunks):
    embeddings = OpenAIEmbeddings(
        model=settings.EMBED_MODEL,
        api_key=settings.OPENAI_API_KEY
    )

    vs = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=settings.CHROMA_DIR
    )
    vs.persist()
    return vs

if __name__ == "__main__":
    data_dir = "data"
    # 查找data_dir目录下的所有文件
    files = glob.glob(os.path.join(data_dir, "**", "*.*"), recursive=True)
    raw_docs = load_docs(files)

    for doc in raw_docs:
        # 记录来源，方便引用
        doc.metadata["source"] = doc.metadata.get("source") or doc.metadata.get("file_path") or doc.metadata.get("source") or doc.metadata.get("filename") or doc.metadata.get("path")
    
    chunks = chunk_docs(raw_docs)
    build_vectorstore(chunks)
    print(f"Ingested {len(chunks)} chunks into {settings.CHROMA_DIR}")

