"""
Configuration for Telegram AI News Bot
"""

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = "8635581048:AAGiLzGvaEImVr_QRZpvszGxt9XqLA1KJB0"

# Google Custom Search API
GOOGLE_API_KEY = "AIzaSyBInPABMKvLGMc6LY_ui0BseGL1KlZD6VI"
GOOGLE_SEARCH_ENGINE_ID = "c0a5e7a89f96a1f0e"

# Bot Settings
BOT_NAME = "أخبار الذكاء الاصطناعي"
BOT_USERNAME = "@Alharethmayyasa380_bot"

# News Search Configuration
NEWS_TIME_WINDOW_HOURS = 24
MIN_NEWS_COUNT = 5
MAX_NEWS_COUNT = 10

# Search Keywords for AI-focused news
AI_KEYWORDS = [
    "artificial intelligence",
    "machine learning",
    "deep learning",
    "neural network",
    "large language model",
    "LLM",
    "AI model",
    "AI research",
    "generative AI",
    "AI breakthrough"
]

# Trusted AI News Sources
TRUSTED_SOURCES = [
    "arxiv.org",
    "techcrunch.com",
    "theverge.com",
    "wired.com",
    "mit.edu",
    "nature.com",
    "science.org",
    "deepmind.com",
    "openai.com",
    "anthropic.com"
]

# File Paths
DATA_DIR = "/workspace/telegram-ai-news-bot/data"
LOGS_DIR = "/workspace/telegram-ai-news-bot/logs"
CACHE_FILE = f"{DATA_DIR}/news_cache.json"
PROCESSED_IDS_FILE = f"{DATA_DIR}/processed_news.json"
