import discord
from discord.ext import commands
import asyncio
import random

# --- KONFIGURASI ---
TOKEN = 'en-US,'
LIST_CHANNEL_SUMBER = [ID_571992648190263317] # Masukkan ID Channel Server Orang
ID_CHANNEL_RAHASIA = 1489489222514512004     # ID Channel Jembatan Anda

KEYWORDS = ["jar", "jar seed", "jarseed", "ghost jar", "ghost jar seed", "sell ghost jar"]

bot = commands.Bot(command_prefix="!", self_bot=True)

@bot.event
async def on_ready():
    print(f'✅ Mode Penyamaran Aktif: {bot.user}')

@bot.event
async def on_message(message):
    # Hindari membaca pesan dari diri sendiri
    if message.author.id == bot.user.id:
        return

    if message.channel.id in LIST_CHANNEL_SUMBER:
        content = message.content.lower()
        
        if any(key in content for key in KEYWORDS):
            channel_rahasia = bot.get_channel(ID_CHANNEL_RAHASIA)
            
            if channel_rahasia:
                # Tambahkan variasi teks agar tidak dianggap spam bot
                random_header = random.choice(["Ditemukan", "Info Baru", "Update Market"])
                info = f"[{random_header}] #{message.channel.name} | {message.author}: {message.content}"
                
                # JEDA ACAK (Crucial: 3 sampai 7 detik secara acak)
                # Ini meniru manusia yang butuh waktu untuk membaca/mengetik
                await asyncio.sleep(random.uniform(3.5, 7.2))
                
                await channel_rahasia.send(info)
                print(f"📌 Data diteruskan dari {message.author}")

    await bot.process_commands(message)

bot.run(TOKEN)
