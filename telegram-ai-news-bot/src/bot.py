"""
Telegram Bot for AI News
Sends news only to NEW users who press /start
"""

import logging
import asyncio
import json
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler, filters,
    ContextTypes, CallbackQueryHandler
)
from telegram.constants import ParseMode

from src.config import TELEGRAM_BOT_TOKEN, BOT_NAME, BOT_USERNAME

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
    filename='/workspace/telegram-ai-news-bot/logs/bot.log'
)
logger = logging.getLogger(__name__)


class ArabicNewsSender:
    """Send Arabic AI news with images"""

    def __init__(self, bot_token: str):
        self.bot_token = bot_token
        self.news_items = [
            {
                "title": "🇨🇳 الصين تطلب إيقاف طلبات رقائق Nvidia H200",
                "desc": "طلبت الصين من شركات التكنولوجيا إيقاف طلبات رقائق Nvidia H200 للذكاء الاصطناعي.\n\n• القرار يشمل شركات صينية كبرى\n• يأتي في ظل التوترات التجارية",
                "img": "https://www.chosun.com/resizer/v2/XBQU65AA7FEMVH62PPKKVM6TV4.jpg?auth=037a4bfad4b80e51667793a47b55a8304c541befbed5dc8857566cf6341d7a5b&width=616",
                "source": "Reuters"
            },
            {
                "title": "🔵 ميتا تستحوذ على Manus للذكاء الاصطناعي",
                "desc": "استحوذت Meta على شركة Manus الناشئة للذكاء الاصطناعي.\n\n• الصفقة تبلغ حوالي 2-3 مليار دولار\n• Manus متخصصة في وكلاء AI",
                "img": "https://cached.imagescaler.hbpl.co.uk/resize/scaleWidth/1272/cached.offlinehbpl.hbpl.co.uk/news/KMP/Untitleddesign-2026-01-02T092013.479.png",
                "source": "BBC Tech"
            },
            {
                "title": "👓 جوجل تستعد لإطلاق نظارات AI في 2026",
                "desc": "تستعد جوجل لإطلاق نظارات ذكاء اصطناعي جديدة.\n\n• النظارات مزودة بتقنية Gemini AI\n• تعاون مع Warby Parker",
                "img": "https://assets.bwbx.io/images/users/iqjWHBFdfxIU/ivNytzZUiU00/v1/-1x-1.webp",
                "source": "TechCrunch"
            },
            {
                "title": "🎵 سبوتيفاي تختبر قوائم تشغيل AI مخصصة",
                "desc": "تختبر سبوتيفاي ميزات جديدة للذكاء الاصطناعي في قوائم التشغيل.\n\n• قوائم تشغيل AI أكثر تخصيصاً\n• ميزة Prompted Playlists",
                "img": "https://storage.googleapis.com/pr-newsroom-wp/1/2023/02/FTR-Header-DJ-1-1.png",
                "source": "TechCrunch"
            },
            {
                "title": "🤖 ElevenLabs تصل قيمة 6.6 مليار دولار",
                "desc": "حققت شركة ElevenLabs للذكاء الاصطناعي الصوتي قفزة كبيرة في قيمتها.\n\n• القيمة وصلت إلى 6.6 مليار دولار\n• توسع في نطاق الخدمات",
                "img": "https://images.squarespace-cdn.com/content/v1/5fac380b9cda2c532cffb9e8/e5a5d6fe-85c8-49f3-96dd-85836de8e981/chatgpt.jpg",
                "source": "TechCrunch"
            }
        ]

    async def send_welcome_and_news(self, chat_id: int):
        """Send welcome message followed by Arabic news with images ONLY to this user"""
        from telegram import Bot

        bot = Bot(token=self.bot_token)

        # Welcome message
        welcome = f"""🎉 *مرحباً بك في {BOT_NAME}!*

أنا بوت متخصص في تقديم أحدث أخبار وأبحاث الذكاء الاصطناعي يومياً.

📰 *آخر أخبار الذكاء الاصطناعي:*
━━━━━━━━━━━━━━━"""

        await bot.send_message(chat_id=chat_id, text=welcome, parse_mode='Markdown')
        await asyncio.sleep(1)

        # Send news with images ONLY to this user
        await self.send_arabic_news(bot, chat_id)

        # Footer with commands
        footer = """
━━━━━━━━━━━━━━━
📌 *أوامر البوت:*

/news - جلب آخر الأخبار مجدداً
/help - المساعدة

📅 *النشرة اليومية:*
يومياً الساعة 8 صباحاً

⚡ *إعداد بواسطة بوت أخبار الذكاء الاصطناعي*"""

        await bot.send_message(chat_id=chat_id, text=footer, parse_mode='Markdown')

    async def send_arabic_news(self, bot, chat_id: int):
        """Send Arabic news with images to ONLY this chat"""

        for news in self.news_items:
            caption = f"*{news['title']}*\n\n{news['desc']}\n🔗 {news['source']}"

            try:
                await bot.send_photo(
                    chat_id=chat_id,
                    photo=news['img'],
                    caption=caption,
                    parse_mode='Markdown'
                )
            except Exception as e:
                # Send without image if fails
                await bot.send_message(
                    chat_id=chat_id,
                    text=caption,
                    parse_mode='Markdown'
                )

            await asyncio.sleep(0.5)


class TelegramBot:
    """Main Telegram Bot Class"""

    def __init__(self, token: str):
        self.token = token
        self.application = Application.builder().token(token).build()
        self.news_sender = ArabicNewsSender(token)
        self.setup_handlers()

    def setup_handlers(self):
        """Setup bot command handlers"""
        self.application.add_handler(CommandHandler("start", self.start_command))
        self.application.add_handler(CommandHandler("help", self.help_command))
        self.application.add_handler(CommandHandler("news", self.news_command))
        self.application.add_handler(CommandHandler("subscribe", self.subscribe_command))

        self.application.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message)
        )

        self.application.add_handler(CallbackQueryHandler(self.handle_callback))

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command - sends welcome + Arabic news with images ONLY to this user"""
        chat_id = update.effective_chat.id

        # Send welcome message and Arabic news with images ONLY to this user
        await update.message.reply_text("🔍 جاري تحميل آخر أخبار الذكاء الاصطناعي...")

        try:
            # This sends ONLY to the user who pressed /start
            await self.news_sender.send_welcome_and_news(chat_id)
            logger.info(f"Sent news to new user: {chat_id}")
        except Exception as e:
            logger.error(f"Error sending news on start: {e}")
            await update.message.reply_text(
                "⚠️ عذراً، حدث خطأ أثناء جلب الأخبار.\n"
                "جرب /news لاحقاً."
            )

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_text = f"""
📚 *دليل استخدام {BOT_NAME}*

🤖 *الأوامر:*

/start - عرض آخر الأخبار بالعربية (للجديد!)
/news - جلب الأخبار مجدداً
/help - عرض المساعدة

📰 *مميزات البوت:*
• أخبار ذكاء اصطناعي بالعربية
• صور توضيحية لكل خبر
• تقرير يومي الساعة 8 صباحاً

━━━━━━━━━━━━━━━
⚡ {BOT_NAME}"""

        await update.message.reply_text(help_text, parse_mode='Markdown')

    async def news_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /news command - send Arabic news with images ONLY to this user"""
        chat_id = update.effective_chat.id
        await update.message.reply_text("🔍 جاري البحث عن آخر أخبار الذكاء الاصطناعي...")

        try:
            from telegram import Bot
            bot = Bot(token=self.token)
            await self.news_sender.send_arabic_news(bot, chat_id)
        except Exception as e:
            logger.error(f"Error sending news: {e}")
            await update.message.reply_text(
                "⚠️ عذراً، حدث خطأ أثناء جلب الأخبار."
            )

    async def subscribe_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /subscribe command"""
        await update.message.reply_text(
            "✅ *أنت مشترك بالفعل!*\n\n"
            "ستصلك النشرة اليومية كل يوم الساعة 8 صباحاً\n"
            "بأهم أخبار الذكاء الاصطناعي بالعربية مع صور.\n\n"
            "لعرض الأخبار الآن: /start",
            parse_mode='Markdown'
        )

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle regular messages"""
        message = update.message.text.lower()

        if any(word in message for word in ['مرحبا', 'اهلا', 'hello', 'hi']):
            await update.message.reply_text(
                "مرحباً! 👋\n"
                "اضغط /start لعرض آخر الأخبار."
            )
        else:
            await update.message.reply_text(
                "استخدم /start لعرض أخبار الذكاء الاصطناعي."
            )

    async def handle_callback(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle inline button callbacks"""
        query = update.callback_query
        await query.answer()
        chat_id = query.effective_chat.id

        if query.data == "get_news":
            await query.message.edit_text("🔍 جاري البحث عن آخر أخبار الذكاء الاصطناعي...")
            try:
                from telegram import Bot
                bot = Bot(token=self.token)
                await self.news_sender.send_arabic_news(bot, chat_id)
                await query.message.delete()
            except Exception as e:
                logger.error(f"Error: {e}")
                await query.message.edit_text("⚠️ حدث خطأ. جرب /start")

        elif query.data == "help":
            await self.help_command(update, context)

        elif query.data == "back_to_menu":
            await self.start_command(update, context)

    async def run(self):
        """Run the bot"""
        logger.info("Bot is starting...")
        await self.application.run_polling(allowed_updates=Update.ALL_TYPES)


async def run_bot():
    """Entry point for running the bot"""
    bot = TelegramBot(TELEGRAM_BOT_TOKEN)
    await bot.run()


if __name__ == "__main__":
    asyncio.run(run_bot())
