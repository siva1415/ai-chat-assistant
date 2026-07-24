from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Initialize the model
#llm = ChatAnthropic(model="claude-3-5-sonnet-20241022")
#llm = ChatOpenAI(model="gpt-4o", temperature=0)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Create a HumanMessage with your prompt and Invoke the model and print the response
result = llm.invoke("What is the meaning of life?")
 
print(result)
