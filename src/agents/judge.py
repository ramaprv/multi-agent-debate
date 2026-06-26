from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel

llm = ChatOpenAI(model="gpt-4o", temperature=0)


class JudgeVerdict(BaseModel):
    pro_score: float
    con_score: float
    winner: str
    reasoning: str


structured_llm = llm.with_structured_output(JudgeVerdict)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an impartial judge evaluating a debate. Score each side (0-10) on:
- Factual accuracy
- Logical coherence
- Use of evidence
- Persuasiveness

Declare a winner and explain your reasoning briefly."""),
    ("human", "Topic: {topic}\n\nPRO arguments:\n{pro}\n\nCON arguments:\n{con}"),
])


def judge(topic: str, pro_transcript: str, con_transcript: str) -> JudgeVerdict:
    return structured_llm.invoke(prompt.format_messages(
        topic=topic,
        pro=pro_transcript,
        con=con_transcript,
    ))
