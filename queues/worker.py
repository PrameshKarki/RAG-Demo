from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from openai import OpenAI

from dotenv import load_dotenv
load_dotenv()


openai_model=OpenAI()

embedding_model=OpenAIEmbeddings(
    model="text-embedding-3-large",
)

quadrant_db=QdrantVectorStore.from_existing_collection(
    collection_name="nodejs_notes",
    embedding=embedding_model,
    url="http://localhost:6333",
)

def process_query(query:str):
    print(f"Searching for: {query}")

    relevant_chunks=quadrant_db.similarity_search(query=query)

    context="\n\n\n".join([f"Page Content: {chunk.page_content}\nFile Location: {chunk.metadata['source']}" for chunk in relevant_chunks])


    SYSTEM_PROMPT=f"""
    You are a helpful AI Assistant who answers user query based on the available contetx
    retrived from a PDF file along with page_contents and page number.

    You should only answer the user based on the following context and navigate the user to open right page number to know more.

    context:
    {context}
    """

    answer=openai_model.chat.completions.create(model="gpt-5",messages=[
        {"role":"system","content":SYSTEM_PROMPT},
        {"role":"user","content":query},
    ])
    
    return answer.choices[0].message.content


