# simple orchestrator
from langgraph.nodes.classifier import classify_intent
from langgraph.nodes.rag_node import retrieve_docs
from langgraph.nodes.answer_node import generate_answer
from langgraph.nodes.billing_node import get_billing_for_user
from langgraph.nodes.usage_node import get_usage_for_user
from langgraph.nodes.dispute_node import create_dispute
from langgraph.nodes.memory import ConversationMemory


class LangGraphAgent:
    def __init__(self):
        self.memory = ConversationMemory()
    async def handle(self, user_id, message):
        # 1. classify intent
        intent = await classify_intent(message)
        # 2. optionally fetch user data
        user_billing = None
        user_usage = None
        if intent == "BILLING":
            user_billing = get_billing_for_user(user_id)
        elif intent == "USAGE":
            user_usage = get_usage_for_user(user_id)
        # 3. retrieve RAG docs
        docs = retrieve_docs(message)
        # 4. generate answer with answer_node - pass everything
        answer = await generate_answer(message, intent=intent, docs=docs, billing=user_billing, usage=user_usage, memory=self.memory.get(user_id))
        # 5. update memory
        self.memory.append(user_id, {"user": message, "assistant": answer})
        return {"intent":intent, "answer": answer}
    async def create_dispute(self, user_id, issue):
        ticket = create_dispute(user_id, issue)
        return ticket
