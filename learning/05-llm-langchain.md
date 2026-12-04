# LLMs and LangChain

A large language model (LLM) generates text from an input prompt and context. A prompt is the instruction and conversation content supplied to the model. Conversation history helps the model answer follow-up questions with context.

LangChain provides a common interface for calling model providers. This project supports ChatOpenAI and ChatOllama adapters. The provider is selected by `.env`. Demo mode is deliberately not an LLM: it confirms the application flow works without pretending that a model was called.

Never hard-code API keys or commit `.env`. Use `.env.example` to document required configuration without real secrets.
