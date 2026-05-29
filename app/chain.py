from typing import AsyncIterator

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from app.config import settings


def build_chain():
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", settings.SYSTEM_PROMPT),
            ("user", "{input}"),
        ]
    )

    llm = ChatOpenAI(
        model=settings.LLM_MODEL,
        temperature=settings.LLM_TEMPERATURE,
        api_key=settings.OPENAI_API_KEY,
    )

    return prompt | llm | StrOutputParser()


chain = build_chain()


async def stream_response(user_input: str) -> AsyncIterator[str]:
    async for token in chain.astream({"input": user_input}):
        yield token
