import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TELEGRAM_TOKEN = "8305230467:AAEnrFdM4DE_IDS_gZQFn63DnsXbg1ao5Kk"

LEETCODE_API_URL = "https://leetcode.com/graphql"

def get_leetcode_stats(username: str):
    query = """
    query getUserProfile($username: String!) {
      matchedUser(username: $username) {
        username
        submitStats {
          acSubmissionNum {
            difficulty
            count
          }
        }
      }
    }
    """

    variables = {"username": username}

    response = requests.post(
        LEETCODE_API_URL,
        json={"query": query, "variables": variables}
    )

    data = response.json()

    if not data.get("data") or not data["data"].get("matchedUser"):
        return None

    stats = data["data"]["matchedUser"]["submitStats"]["acSubmissionNum"]

    result = {}
    for item in stats:
        result[item["difficulty"]] = item["count"]

    return result


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Отправьте команду:\n"
        "/stats username\n\n"
        "Например:\n"
        "/stats saideminborz"
    )


async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Укажите никнейм: /stats username")
        return

    username = context.args[0]

    await update.message.reply_text("Получаю данные...")

    stats_data = get_leetcode_stats(username)

    if not stats_data:
        await update.message.reply_text("Пользователь не найден.")
        return

    total = stats_data.get("All", 0)
    easy = stats_data.get("Easy", 0)
    medium = stats_data.get("Medium", 0)
    hard = stats_data.get("Hard", 0)

    message = (
        f"📊 Статистика LeetCode для {username}\n\n"
        f"Всего решено: {total}\n"
        f"🟢 Easy: {easy}\n"
        f"🟡 Medium: {medium}\n"
        f"🔴 Hard: {hard}"
    )

    await update.message.reply_text(message)


def main():
    print("Сайд-Эмин хьар хьун гуш даллахь, бот болх беш юн. 😊")
    
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stats", stats))

    app.run_polling()


if __name__ == "__main__":
    main()