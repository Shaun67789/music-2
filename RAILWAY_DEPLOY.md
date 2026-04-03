# Railway Deployment

1. **GitHub**: Push this repository to GitHub.
2. **Railway**: create a new project in Railway and select "Deploy from GitHub repo".
3. **Environment Variables**: Add the following to your Variables section in Railway:
   - `API_ID`
   - `API_HASH`
   - `SESSION_STRING` (Generated using @SessionBuilderbot on telegram or similar)
   - `BOT_TOKEN`
4. **Dependencies**: Railway should automatically identify Python and install from `requirements.txt`.
5. **Start Command**: Add `python main.py` as your custom start command if Railway doesn't pick it up automatically. (Also you will need ffmpeg installed in your railway environment for pytgcalls to work, consider using a Dockerfile.)
