from app.services.answer_generator import llm

def rewrite_question(question, history):

    if not history:
        return question

    conversation = ""

    for message in history[-6:]:
        conversation += (
            f"{message['role']}: {message['content']}\n"
        )

    prompt = f"""
You rewrite follow-up questions into standalone questions.

Use the conversation history to understand references
such as "it", "that", "second type", and "them".

Do not answer the question.
Do not add information that is not in the conversation.
Return only the rewritten question.

Conversation history:
{conversation}

Follow-up question:
{question}

Standalone question:
"""
    response = llm.invoke(prompt)

    if isinstance(response.content, str):
        return response.content.strip()

    return "\n".join(
        block["text"].strip()
        for block in response.content
        if isinstance(block, dict)
        and block.get("type") == "text"
    ).strip()
