# Day 5 - Retrieval-Augmented Generation (RAG)

import os
from getpass import getpass

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


# 1. Set Groq API Key
if not os.environ.get("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ")


# 2. Create Knowledge Base
documents = [
    Document(page_content="""
    Artificial Intelligence (AI) is the simulation of human
    intelligence by machines. It helps computers learn,
    solve problems and make decisions.
    """),
    Document(page_content="""
    Machine Learning is a branch of Artificial Intelligence.
    It allows computers to learn from data and improve
    their performance without being explicitly programmed.
    """),
    Document(page_content="""
    Deep Learning is a subset of Machine Learning.
    It uses neural networks with multiple layers to learn
    complex patterns from large amounts of data.
    """),
    Document(page_content="""
    Natural Language Processing (NLP) helps computers
    understand, interpret and generate human language.
    """),
    Document(page_content="""
    RAG stands for Retrieval-Augmented Generation.
    It retrieves relevant information from a knowledge
    base and uses an LLM to generate answers.
    """),
    Document(page_content="""
    Python is a popular programming language used in
    Artificial Intelligence, Machine Learning and Data Science.
    """)
]


# 3. Split Documents into Chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)
chunks = text_splitter.split_documents(documents)
print("Documents split successfully!")


# 4. Create Hugging Face Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
print("Embeddings created successfully!")


# 5. Store Embeddings in ChromaDB
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="rag_knowledge_base"
)
print("Knowledge base created successfully!")


# 6. Create Retriever
retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)


# 7. Initialize Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.3
)


# 8. Create RAG Prompt
prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Answer the question using only the following context.

Context:
{context}

Question:
{question}

If the answer is not available in the context,
say "Information not found in the knowledge base."

Answer:
""")


# 9. Create RAG Chatbot Function
def rag_chatbot(question):
    retrieved_docs = retriever.invoke(question)
    context = "\n\n".join(
        doc.page_content for doc in retrieved_docs
    )

    chain = prompt | llm
    response = chain.invoke({
        "context": context,
        "question": question
    })
    return response.content


# 10. Ask Questions to Chatbot
if __name__ == "__main__":
    print("\n===== RAG CHATBOT =====")
    print("Ask questions about AI, ML, NLP, Python and RAG.")
    print("Type 'exit' to stop the chatbot.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Chatbot: Thank you!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            answer = rag_chatbot(question)
            print("\nChatbot:", answer)
        except Exception as error:
            print("An error occurred:", error)
