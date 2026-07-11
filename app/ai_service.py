class PromptTemplate:
    def __init__(self, input_variables, template):
        self.input_variables = input_variables
        self.template = template

    def format(self, **kwargs):
        return self.template.format(**kwargs)


class OpenAI:
    def __init__(self, temperature=0.7):
        self.temperature = temperature


class LLMChain:
    def __init__(self, llm, prompt):
        self.llm = llm
        self.prompt = prompt

    def run(self, topic):
        return f"Generated article about {topic}"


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