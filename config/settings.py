import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    # AI Provider: gemini, openai, claude
    AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini").lower()

    # Gemini
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    # OpenAI
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # Claude (Anthropic)
    CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY", "")
    CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")

    # Self Healing
    SELF_HEALING_ENABLED = os.getenv("SELF_HEALING_ENABLED", "true").lower() == "true"
    SELF_HEALING_REPLACE_LOCATOR = os.getenv("SELF_HEALING_REPLACE_LOCATOR", "false").lower() == "true"

    # Browser
    BROWSER = os.getenv("BROWSER", "chromium")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

    # URLs
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")


settings = Settings()
