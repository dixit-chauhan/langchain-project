- install python
    - download it from official website https://www.python.org/downloads/

- install uv (package manager for python)
    - pip3 install uv
    - Set enviorment variable in Path for windows to run uv command

- setting ollama on local machine
    - install ollama using powershell command - irm https://ollama.com/install.ps1 | iex 
    - ollama pull gemma3:270m 
    - ollam list 
    - ollama run gemma3:270m 
    
- Creating our first LangChain with ollama 
    - uv add langchain langchain-ollama 

- setting up LangSmith
    - signup to LangSmith and Generate API Key
    - add configuration to .env file
    LANGSMITH_TRACING=true
    LANGSMITH_ENDPOINT=<API_ENDPOINT>
    LANGSMITH_API_KEY=<API_KEY>
    LANGSMITH_PROJECT=<PROJECT_NAME>
    - uv add python-dotenv
    - load_dotenv()