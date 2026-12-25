from app.config import settings
def get_llm():
    """Return configured chat model. API key is required for live LLM calls."""
    if settings.llm_provider.lower() == "openai":
        if not settings.openai_api_key:
            raise RuntimeError("Set OPENAI_API_KEY in .env")
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=settings.llm_model, api_key=settings.openai_api_key)
    if not settings.gemini_api_key:
        raise RuntimeError("Set GEMINI_API_KEY in .env")
    from langchain_google_genai import ChatGoogleGenerativeAI
    return ChatGoogleGenerativeAI(model=settings.llm_model, google_api_key=settings.gemini_api_key)
