
from uuid import uuid4

conversations = {}


def create_conversation(document_id):
    conversation_id = str(uuid4())

    conversations[conversation_id] = {
        "document_id": document_id,
        "messages": []
    }

    return conversation_id


def get_conversation(conversation_id):
    return conversations.get(conversation_id)


def add_message(conversation_id, role, content):
    if conversation_id not in conversations:
        return False

    conversations[conversation_id]["messages"].append({
        "role": role,
        "content": content
    })

    return True
