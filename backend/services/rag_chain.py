from langchain.chains import RetrievalQA
from langchain_community.chat_models import ChatOpenAI
from services.vector_store import get_vector_store

def ask_question(file_name: str, question: str) -> str:
    db = get_vector_store(file_name)
    retriever = db.as_retriever(search_kwargs={"k": 3})

    llm = ChatOpenAI(model="gpt-4", temperature=0)
    qa_chain = RetrievalQA.from_chain_type(llm, retriever=retriever)

    result = qa_chain.run(question)
    return result
