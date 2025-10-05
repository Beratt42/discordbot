import discord
from discord.ext import commands
from config import token
import random

intents = discord.Intents.default()
intents.message_content = True

tbot = commands.Bot(command_prefix=';', intents=intents)

@tbot.event
async def on_ready():
    print(f'Giriş yaptı:  {tbot.user}')

@tbot.event
async def on_message(message):
    if message.author == tbot.user:
        return

    if message.content.startswith(tbot.command_prefix):
        await tbot.process_commands(message)
    else:
        await message.channel.send(message.content)

@tbot.command()
async def napiyosun(ctx):
    await ctx.send('iyi sen')

@tbot.command()
async def zar(ctx):
    zar1 = random.randint(1, 6)
    zar2 = random.randint(1, 6)
    total = zar1 + zar2
    await ctx.send(f"1. zar: {zar1}\n2. zar: {zar2}\nToplam: {total}")

@tbot.command()
async def sirala(ctx, *, mesaj):
    kelimeler = mesaj.split(',')
    kelimeler.sort()
    await ctx.send(kelimeler)

@tbot.command()
async def about(ctx):
    await ctx.send('Bu discord.py kütüphanesi ile oluşturulmuş echo-bot!')

tbot.run(token)