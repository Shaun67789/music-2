from pyrogram import Client, filters
from pyrogram.types import Message
from pytgcalls import PyTgCalls
from pytgcalls.types import AudioPiped, MediaStream
import asyncio
import os
import sys

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

API_ID = config.API_ID
API_HASH = config.API_HASH
BOT_TOKEN = config.BOT_TOKEN
SESSION_STRING = config.SESSION_STRING

# The bot client for regular commands (if needed) and the user client for voice chat
bot_client = Client("music_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)
user_client = Client("user_session", api_id=API_ID, api_hash=API_HASH, session_string=SESSION_STRING)

# Initialize PyTgCalls
call_py = PyTgCalls(user_client)

@user_client.on_message(filters.command("play") & filters.me)
async def play_music(client: Client, message: Message):
    chat_id = message.chat.id
    
    # Path to our local test MP3 file (inside the project root folder)
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    mp3_path = os.path.join(base_dir, "test_music.mp3")
    
    # Check for accidental double extensions like .mp3.mp3
    if not os.path.exists(mp3_path):
        alt_path = os.path.join(base_dir, "test_music.mp3.mp3")
        if os.path.exists(alt_path):
            mp3_path = alt_path

    if not os.path.exists(mp3_path):
        await message.reply_text(f"File not found: {mp3_path}")
        return

    try:
        await message.reply_text("Joining voice chat and playing music...")
        # Join the voice chat and play the local audio file
        await call_py.join_group_call(
            chat_id,
            MediaStream(mp3_path)
        )
    except Exception as e:
        await message.reply_text(f"Error: {e}")

@user_client.on_message(filters.command("stop") & filters.me)
async def stop_music(client: Client, message: Message):
    chat_id = message.chat.id
    try:
        await call_py.leave_group_call(chat_id)
        await message.reply_text("Left voice chat.")
    except Exception as e:
        await message.reply_text(f"Error leaving VC: {e}")

# This async function will be called to start everything
async def start_bot():
    await user_client.start()
    await call_py.start()
    print("Bot and PyTgCalls are running!")
    # Keep the clients running
    while True:
        await asyncio.sleep(60)

