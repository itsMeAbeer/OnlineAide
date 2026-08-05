from app.ai.llm import LLM

llm = LLM()

answer = llm.answer(
    "What is Python used for?",
    [
        """
Python is widely used for web development,
scientific computing,
artificial intelligence,
automation,
and data analysis.
"""
    ]
)

print(answer)