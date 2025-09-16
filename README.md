***Discord Music Bot***

**👀 Overview**
This is a simple Discord music bot built with Python.
The bot can join voice channels, play audio from YouTube, and handle basic music commands.

_____________________________
_____________________________
**⚙️ Tools & Dependencies**
Python 3.13 → [Download](https://www.python.org/downloads/?utm_source=chatgpt.com)

Discord.py (Discord API wrapper for Python) → [Docs](https://discordpy.readthedocs.io/en/stable/?utm_source=chatgpt.com) 

yt-dlp (extracts audio/video from YouTube) → [GitHub](https://github.com/yt-dlp/yt-dlp?utm_source=chatgpt.com)

FFmpeg (audio/video processing) → [Download](https://ffmpeg.org/download.html)

_____________________________
_____________________________
**📝 Setup Instructions**
1) Install Python from the official website.

2) Install required libraries:
    pip install discord.py yt-dlp pynacl

3) Download and extract FFmpeg to:
    C:\ffmpeg\bin
    >>>*Then add it to the PATH environment variable.*

4) Create a bot application on the [Discord Developer Portal](https://discord.com/developers/applications)
, then copy the Bot Token.

5) Run the bot:
    python MusicBot.py
___________________________
___________________________
**🎵 Available Commands**  -- sorry, The chatting of the bot in arabic
                                sorry for foreigns :(

!join → "Bot joins the voice channel."

!play <url or name> → "Plays a song from YouTube."

!skip → "Skipped the current music, !!Stopped!!"

!help → "help"

!now → "Bot tells you the status of the audio if it skipped or it on play"

!leave → "Bot leaves the voice channel."

__________________________________
__________________________________
**🐞 Common Issues & Fixes**

1) pip not recognized → Use python -m pip install ... instead of pip install ....

2) Privileged Intents error → Enable Gateway Intents in the Developer Portal under your bot's settings.

3) PyNaCl library needed → Install PyNaCl:
    pip install pynacl


4) yt-dlp extraction error (nsig failed) → Update yt-dlp:
    python -m pip install -U yt-dlp

5) No audio output from bot → Ensure FFmpeg is installed and added to PATH.

6) ffmpeg not recognized → Add:
    C:\ffmpeg\bin
    *to the User or System PATH environment variable.*
________________________________
________________________________
*** Developed by Anas Essam ***
*** Thank you :) !! ***
