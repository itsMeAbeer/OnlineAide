from ollama import chat


class LLM:

    def __init__(self, model="llama3.2"):
        self.model = model

    def answer(self, question, documents):

        context = "\n\n".join(documents)

        prompt = f"""
You are an AI assistant that answers questions ONLY using the provided context.

If the answer is not contained in the context, say:
"I don't have enough information from the indexed website."

Context:
{context}

Question:
{question}

Answer:
"""

        response = chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]