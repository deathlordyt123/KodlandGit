
import sys
import types


if 'audioop' not in sys.modules:
    audioop_mock = types.ModuleType('audioop')

    audioop_mock.error = type('error', (Exception,), {})
    sys.modules['audioop'] = audioop_mock


import discord
from discord.ext import commands
import asyncio
from config import token  


if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

intents = discord.Intents.default()
intents.members = True 
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Sistem Aktif: {bot.user.name} korumaya başladı!')


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return


    if "https://" in message.content.lower() or "http://" in message.content.lower():
        try:

            await message.channel.send(f"⚠️ Reklam yasaktır! {message.author.mention} sunucudan banlanıyor...")
            await message.guild.ban(message.author, reason="Otomatik Reklam Engeli")
            print(f"Banlandı: {message.author.name} (Link Paylaşımı)")
        except discord.Forbidden:
            print("HATA: Botun ban yetkisi yok!")
        except Exception as e:
            print(f"Hata: {e}")


    await bot.process_commands(message)

@bot.command()
async def start(ctx):
    await ctx.send("Bot aktif! Link paylaşanları otomatik banlayacağım.")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member = None):
    if member:
        await ctx.guild.ban(member)
        await ctx.send(f"{member.name} manuel olarak banlandı.")
    else:
        await ctx.send("Kimi banlayayım? Örn: `!ban @kullanıcı`")

bot.run(token)
