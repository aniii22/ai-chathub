from app.config import settings

class LLMError(RuntimeError):
    pass

async def generate_reply(message: str, history: list[dict]) -> tuple[str, str]:
    provider = settings.llm_provider.lower().strip()
    if provider == "demo":
        return (
            "I'm running in Demo Mode, so no external AI service is being called yet. "
            f"You asked: “{message}”\n\n"
            "To enable a real model, set LLM_PROVIDER=openai with OPENAI_API_KEY, "
            "or LLM_PROVIDER=ollama with Ollama running locally. "
            "Your message and this reply have still been saved to the chat history.",
            "demo"
        )
    try:
        if provider == "openai":
            if not settings.openai_api_key:
                raise LLMError("OPENAI_API_KEY is missing. Add it to your .env file.")
            from langchain_openai import ChatOpenAI
            from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
            model = ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key, temperature=0.4)
            messages = [SystemMessage(content="You are AI ChatHub, a helpful and concise assistant.")]
            for item in history[-20:]:
                messages.append(HumanMessage(content=item["content"]) if item["role"] == "user"
                                else AIMessage(content=item["content"]))
            messages.append(HumanMessage(content=message))
            result = await model.ainvoke(messages)
            return str(result.content), "openai"
        if provider == "ollama":
            from langchain_ollama import ChatOllama
            from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
            model = ChatOllama(model=settings.ollama_model, base_url=settings.ollama_base_url, temperature=0.4)
            messages = [SystemMessage(content="You are AI ChatHub, a helpful and concise assistant.")]
            for item in history[-20:]:
                messages.append(HumanMessage(content=item["content"]) if item["role"] == "user"
                                else AIMessage(content=item["content"]))
            messages.append(HumanMessage(content=message))
            result = await model.ainvoke(messages)
            return str(result.content), "ollama"
        raise LLMError("Unsupported LLM_PROVIDER. Choose demo, openai, or ollama.")
    except LLMError:
        raise
    except Exception as exc:
        raise LLMError(f"AI provider error: {exc}") from exc
