from model import get_llm
from load_documents import get_vectore_db
def gen_ans(question,history):
    collection = get_vectore_db()
    llm = get_llm()
    search_result = collection.query(query_texts=[question], n_results=1)
    prompt = f'''You are an assistant for question-answering tasks. 
    Use the following pieces of retrieved context to answer the question. 
    If you don't know the answer, just say that you don't know. 
    Use two sentences maximum and keep the answer concise.
    Question: {question} 
    Context: {search_result['documents'][0]} 
    History: {history} '''
    response =  llm.invoke(prompt)
    return response.content
