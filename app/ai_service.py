from langchain import OpenAI
from langchain import LLMChain
from langchain.prompts import PromptTemplate


prompt = PromptTemplate(
    input_variables=["topic"],
    template="Write about {topic}"
)

llm = OpenAI(temperature=0.7)

chain = LLMChain(
    llm=llm,
    prompt=prompt
)


def generate_article(topic):
    return chain.run(topic)