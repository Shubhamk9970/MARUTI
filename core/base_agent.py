from langchain_ollama import OllamaLLM

llm = OllamaLLM(model="llama3.2")



def base_agent(query):
    prompt = f""" your name is Maruti dont reply too big response in a noraml conversaion , this is the user_query={query}"""
    response = llm.invoke(prompt)
    return response

