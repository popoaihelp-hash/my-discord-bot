import os
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

# 렌더가 봇을 재우지 않게 깨워주는 가짜 웹서버야
app = Flask('')

@app.route('/')
def home():
    return "I am alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()

# 디스코드 봇 설정
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'로그인 완료: {bot.user}')

@bot.command()
async def 안녕(ctx):
    await ctx.send('안녕! 마크 봇이야!')

if __name__ == '__main__':
    keep_alive()
    bot.run(os.environ.get('DISCORD_BOT_TOKEN'))