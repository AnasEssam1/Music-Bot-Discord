# music_bot.py
import asyncio
from typing import List
import discord
from discord.ext import commands
import yt_dlp

# -------- CONFIG -----------
TOKEN = "Add TOKEN of your bot here - in developer portal discord"  # غيرها بتوكن البوت بتاعك
INTENTS = discord.Intents.default()
INTENTS.message_content = True
bot = commands.Bot(command_prefix="!", intents=INTENTS)
# ---------------------------

ytdl_opts = {
    "format": "bestaudio/best",
    "noplaylist": False,
    "quiet": True,
    "default_search": "auto",
    "extract_flat": False,
    "skip_download": True,
}
ffmpeg_options = {
    "options": "-vn",
    # reconnect options help when streaming from YouTube
    "before_options": "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5"
}

ytdl = yt_dlp.YoutubeDL(ytdl_opts)

class Song:
    def __init__(self, info):
        self.title = info.get("title")
        self.url = info.get("url")  # direct media url (may be stream)
        self.webpage_url = info.get("webpage_url")

class MusicPlayer:
    def __init__(self, guild: discord.Guild):
        self.guild = guild
        self.queue: asyncio.Queue[Song] = asyncio.Queue()
        self.next = asyncio.Event()
        self.current = None
        self.play_task = bot.loop.create_task(self.player_loop())

    async def player_loop(self):
        while True:
            self.next.clear()
            song: Song = await self.queue.get()  # waits until a song is queued
            self.current = song
            vc: discord.VoiceClient = discord.utils.get(bot.voice_clients, guild=self.guild)
            if not vc or not vc.is_connected():
                # if disconnected, skip playback until re-join
                continue
            source = discord.FFmpegPCMAudio(song.url, **ffmpeg_options)
            vc.play(source, after=lambda e: bot.loop.call_soon_threadsafe(self.next.set))
            await self.next.wait()
            self.current = None

players = {}  # guild.id -> MusicPlayer

def get_player(ctx):
    player = players.get(ctx.guild.id)
    if not player:
        player = MusicPlayer(ctx.guild)
        players[ctx.guild.id] = player
    return player

@bot.command(name="join")
async def join(ctx):
    if ctx.author.voice is None:
        return await ctx.send("ادخل صوتيا عشان البوت يدخل معاك.")
    channel = ctx.author.voice.channel
    await channel.connect()
    await ctx.send(f"دخلت الـ Voice: **{channel.name}**")

@bot.command(name="leave")
async def leave(ctx):
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc:
        await vc.disconnect()
        await ctx.send("تم الخروج من القناة الصوتية.")
    else:
        await ctx.send("البوت مش في أي قناة صوتية.")

@bot.command(name="play")
async def play(ctx, *, query: str):
    # ensure bot is in voice channel
    if ctx.author.voice is None:
        return await ctx.send("لازم تكون في قناة صوتية الأول.")
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if not vc:
        await ctx.author.voice.channel.connect()
        vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)

    # extract info with yt-dlp
    loop = asyncio.get_event_loop()
    try:
        data = await loop.run_in_executor(None, lambda: ytdl.extract_info(query, download=False))
    except Exception as e:
        return await ctx.send(f"خطأ في الحصول على الميديا: {e}")

    # if playlist, pick first entry
    if "entries" in data:
        entry = data["entries"][0]
    else:
        entry = data

    # to support streaming urls we may need to re-run to get direct url
    # sometimes the 'url' field is the stream url already (bestaudio)
    if not entry.get("url") and entry.get("webpage_url"):
        info = await loop.run_in_executor(None, lambda: ytdl.extract_info(entry["webpage_url"], download=False))
        entry = info if info else entry

    # try to find direct media url (yt-dlp might put stream in 'url' or 'formats')
    media_url = entry.get("url")
    if not media_url:
        formats = entry.get("formats", [])
        if formats:
            # pick best audio format with a url
            for f in reversed(formats):
                if f.get("acodec") != "none" and f.get("url"):
                    media_url = f["url"]
                    break

    if not media_url:
        return await ctx.send("مش قادر ألاقي رابط تشغيل مباشر للمقطع.")

    song = Song({ "title": entry.get("title"), "url": media_url, "webpage_url": entry.get("webpage_url") })
    player = get_player(ctx)
    await player.queue.put(song)
    await ctx.send(f"**تمت إضافة:** {song.title}")

@bot.command(name="skip")
async def skip(ctx):
    vc = discord.utils.get(bot.voice_clients, guild=ctx.guild)
    if vc and vc.is_playing():
        vc.stop()
        await ctx.send("تم التخطي.")
    else:
        await ctx.send("مفيش حاجة بتتلعب دلوقتي.")

@bot.command(name="now")
async def now(ctx):
    player = players.get(ctx.guild.id)
    if player and player.current:
        await ctx.send(f"شغال دلوقتي: **{player.current.title}**")
    else:
        await ctx.send("مش شغال حاجة دلوقتي.")

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")

bot.run(TOKEN)

### End of music_bot.py
## This script is developed by AnasEssam
# This script is customizable and free to use :) 
