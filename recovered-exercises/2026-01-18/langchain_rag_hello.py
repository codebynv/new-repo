from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_anthropic import ChatAnthropic
from langchain_chroma import Chroma
from langchain.memory import MemorySaver
from langchain.chains import ConversationalRetrievalChain

# ---- LLM Provider ----
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Agar Claude use karna ho:
# llm = ChatAnthropic(model="claude-3-sonnet")

# ---- Memory ----
memory = MemorySaver()

# ---- Embeddings ----
embedding = OpenAIEmbeddings()

# ---- Vector Database ----
db = Chroma(
    collection_name="techcorp_docs",
    embedding_function=embedding
)

# ---- Conversational RAG Chain ----
qa_chain = ConversationalRetrievalChain.from_llm(
    llm=llm,
    retriever=db.as_retriever(),
    memory=memory
)

# ---- Ask Question ----
response = qa_chain.run("What is TechCorp's customer data policy?")
print(response)
