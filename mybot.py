import telebot
import warnings
import os

warnings.filterwarnings("ignore")

# --- CONFIGURATION ---
BOT_TOKEN = '7892444060:AAEociGeW_0OD8e-aow4ixafvoN8c_ZX50U'
MY_ID = 5589533060 
bot = telebot.TeleBot(BOT_TOKEN)
USER_FILE = "users.txt"

WELCOME_TEXT = """
🚀 **Welcome to Professionals Experts Agency** 👋

We help businesses scale using AI-driven automation and high-level growth strategies.

🔥 **Our Core Expertise:**
• **Ads Management:** Google Ads, Facebook Ads, & TikTok Ads
• **Advanced SEO:** Black Hat SEO & Parasite Indexing
• **Growth Systems:** AI-Based Lead Generation Funnels
• **Development:** High-converting Websites & Landing Pages

📊 We manage communities with **160,000+ active members**.

🔗 **Join Our Communities:**
📢 [Facebook Community](https://www.facebook.com/groups/IloveAllahOnly)
🚀 [Official Telegram Group](https://t.me/websiteseoandads)

📞 **Direct Contact:**
• WhatsApp: [+1913-735-7607](https://wa.me/19137357607)
• Admin: @websiteseodev

📌 **Action Required:** Please share your WhatsApp number below.
"""

def save_user(user_id):
    if not os.path.exists(USER_FILE): open(USER_FILE, "w").close()
    with open(USER_FILE, "r") as f:
        users = f.read().splitlines()
    if str(user_id) not in users:
        with open(USER_FILE, "a") as f:
            f.write(str(user_id) + "\n")
        return True
    return False

# 1. /stats Command (ONLY FOR YOU)
@bot.message_handler(commands=['stats'])
def show_stats(message):
    if message.chat.id == MY_ID:
        with open(USER_FILE, "r") as f:
            count = len(f.read().splitlines())
        bot.send_message(MY_ID, f"📊 **Total Leads in Database:** {count}")

# 2. START Logic + New User Alert
@bot.message_handler(commands=['start'])
def handle_start(message):
    # Send Marketing Message
    try:
        with open('/home/danish138921/funnel.jpg', 'rb') as photo:
            bot.send_photo(message.chat.id, photo, caption=WELCOME_TEXT, parse_mode='Markdown')
    except:
        bot.send_message(message.chat.id, WELCOME_TEXT, parse_mode='Markdown')

    # Log User & Notify Admin
    is_new = save_user(message.chat.id)
    if message.chat.id != MY_ID:
        status = "🆕 NEW USER" if is_new else "🔄 RETURNING USER"
        admin_alert = (
            f"👤 **{status} Started Bot!**\n"
            f"Name: {message.from_user.first_name}\n"
            f"User ID: `{message.chat.id}`\n"
            f"Profile: @{message.from_user.username if message.from_user.username else 'N/A'}"
        )
        bot.send_message(MY_ID, admin_alert, parse_mode='Markdown')

# 3. Message Forwarding (Live Chat)
@bot.message_handler(func=lambda message: message.chat.id != MY_ID)
def forward_to_admin(message):
    log_text = f"💬 **Message from Lead**\nUser ID: `{message.chat.id}`\nName: {message.from_user.first_name}\n\n{message.text}"
    bot.send_message(MY_ID, log_text, parse_mode='Markdown')

# 4. Reply System
@bot.message_handler(func=lambda message: message.chat.id == MY_ID and message.reply_to_message)
def reply_to_user(message):
    try:
        original_msg = message.reply_to_message.text
        target_id = original_msg.split("User ID: ")[1].split("\n")[0].strip('`')
        bot.send_message(target_id, message.text)
        bot.send_message(MY_ID, "✅ Sent!")
    except:
        bot.send_message(MY_ID, "❌ Error: Reply to a notification message.")

bot.infinity_polling()