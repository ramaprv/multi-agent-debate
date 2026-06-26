from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

SYSTEM = """You are a skilled debater arguing the {side} side of the topic: "{topic}".
Be persuasive, logical, and use concrete evidence or examples.
Keep each argument to 3-4 sentences."""

OPENING_PROMPT = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    ("human", "Make your opening argument."),
])

REBUTTAL_PROMPT = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    ("human", "Your opponent said:\n\n{opponent_argument}\n\nRespond with a focused rebuttal."),
])


def make_opening(topic: str, side: str) -> str:
    chain = OPENING_PROMPT | llm
    return chain.invoke({"topic": topic, "side": side}).content


def make_rebuttal(topic: str, side: str, opponent_argument: str) -> str:
    chain = REBUTTAL_PROMPT | llm
    return chain.invoke({
        "topic": topic,
        "side": side,
        "opponent_argument": opponent_argument,
    }).content
