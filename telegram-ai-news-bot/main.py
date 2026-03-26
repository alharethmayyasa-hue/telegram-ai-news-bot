#!/usr/bin/env python3
"""
Telegram AI News Bot - Main Entry Point
"""

import asyncio
import logging
from src.bot import run_bot

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

if __name__ == "__main__":
    print("=" * 50)
    print("🤖 بوت أخبار الذكاء الاصطناعي")
    print("=" * 50)
    print("جاري تشغيل البوت...")
    print("للإيقاف: Ctrl+C")
    print("=" * 50)

    asyncio.run(run_bot())
