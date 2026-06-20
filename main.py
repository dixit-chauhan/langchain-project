from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

def main():
    print("Hello from langchain-project!")
    prompt_template = PromptTemplate(
        template="What is the capital of {country}?", input_variables=["country"]
    )
    llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = prompt_template | llm
    response = chain.invoke(input={"country": "India"})
    print(response.content)


if __name__ == "__main__":
    main()
