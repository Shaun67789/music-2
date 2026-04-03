import asyncio
import threading
from fastapi import FastAPI
import uvicorn
import models
from database import engine
from web.routes import router as web_router
from bot.bot_main import start_bot

# Create DB tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MelodyBot")

# Include the web router
app.include_router(web_router)

# Function to run FastAPI in a separate thread so it doesn't block Pyrogram
def run_fastapi():
    uvicorn.run(app, host="0.0.0.0", port=8000)

async def main():
    # Start the web server in a thread
    web_thread = threading.Thread(target=run_fastapi, daemon=True)
    web_thread.start()
    
    # Start the Pyrogram/PyTgCalls bot
    await start_bot()

if __name__ == "__main__":
    asyncio.run(main())
