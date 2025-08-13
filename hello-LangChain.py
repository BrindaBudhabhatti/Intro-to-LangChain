from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# 1. LLM Setup
llm = ChatOpenAI(model="gpt4", temperature=0)

# 2. Prompt
prompt = PromptTemplate(
    input_variables=["name"],
    template="Write a short poem about {name}"
)

# 3. Chain
chain = LLMChain(llm=llm, prompt=prompt)

# 4. Run
print(chain.run("Brinda"))