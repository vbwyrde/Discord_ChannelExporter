# Quick Start - Get Running in 2 Minutes!

## 🚀 Just Want to Start the Bot?

**If you've already set everything up and just need to start the bot:**

**Windows:**
```bash
# Double-click StartBot.bat
# OR from PowerShell/Command Prompt:
.\StartBot.bat
```

**Linux/Mac:**
```bash
./envDiscord/bin/python export_bot.py
```

That's it! The bot will start and be ready to use in Discord.

---

## Prerequisites: Virtual Environment

**IMPORTANT:** This project uses a virtual environment called `envDiscord` to manage dependencies.

### Quick Start - Easiest Method

**Windows:**
```bash
# Simply double-click StartBot.bat
# OR run from PowerShell/Command Prompt:
.\StartBot.bat
```
This automatically uses the correct Python from the virtual environment!

**Linux/Mac:**
```bash
# Use the virtual environment's Python directly
./envDiscord/bin/python export_bot.py
```

### Manual Method - For CLI or Development

If you want to run commands manually or use the CLI:

**Windows (PowerShell):**
```powershell
# Activate the virtual environment
.\envDiscord\Scripts\Activate.ps1

# You should see (envDiscord) at the start of your prompt
# Now you can run any Python commands
python export_cli.py --help
```

**Windows (Command Prompt):**
```cmd
# Activate the virtual environment
envDiscord\Scripts\activate.bat

# You should see (envDiscord) at the start of your prompt
```

**Linux/Mac:**
```bash
# Activate the virtual environment
source envDiscord/bin/activate

# You should see (envDiscord) at the start of your prompt
```

### First Time Setup

**If you don't have a virtual environment yet**, create one first:
```bash
# Windows
python -m venv envDiscord

# Linux/Mac
python3 -m venv envDiscord

# Then install dependencies
envDiscord\Scripts\pip install -r requirements.txt  # Windows
./envDiscord/bin/pip install -r requirements.txt    # Linux/Mac
```

---

## Option 1: Automated Setup (Recommended)

```bash
# 1. Activate virtual environment (see above)
envDiscord\Scripts\activate

# 2. Run the setup wizard
python setup.py

# 3. Install dependencies
pip install -r requirements.txt

# 4. Try it out!
python export_cli.py --help
```

## Option 2: Manual Setup

```bash
# 1. Activate virtual environment (see above)
envDiscord\Scripts\activate

# 2. Copy the example env file
cp .env.example .env

# 3. Edit .env and add your bot token
# (Use any text editor)

# 4. Install dependencies
pip install -r requirements.txt

# 5. Try it out!
python export_cli.py --help
```

---

## Your First Export

### Bot Mode (Easiest - Persistent with Slash Commands)

**Windows:**
```bash
# Simply double-click StartBot.bat or run:
.\StartBot.bat
```

**Linux/Mac:**
```bash
./envDiscord/bin/python export_bot.py
```

**Then in Discord:**
1. Type `/export-channel`
2. Select the channel and format
3. Bot will DM you the file!

### CLI Mode (Quick One-Time Export)

**First, activate the virtual environment:**
```bash
# Windows PowerShell
.\envDiscord\Scripts\Activate.ps1

# Windows Command Prompt
envDiscord\Scripts\activate.bat

# Linux/Mac
source envDiscord/bin/activate
```

**Then export:**
```bash
# Get your channel ID:
# 1. Enable Developer Mode in Discord (Settings → Advanced)
# 2. Right-click any channel → Copy Channel ID

# Export the channel
python export_cli.py --channel YOUR_CHANNEL_ID

# Files will be in ./exports/ folder
```

---

## Common Commands

### CLI Mode Examples

```bash
# Single channel (markdown)
python export_cli.py --channel 1234567890 --format markdown

# Single channel (text)
python export_cli.py --channel 1234567890 --format text

# Multiple channels
python export_cli.py --channels 111,222,333

# Entire server
python export_cli.py --server 9876543210

# Interactive selection
python export_cli.py --interactive

# Custom output directory
python export_cli.py --channel 123 --output ./my_backups
```

### Bot Mode Commands (in Discord)

```
/export-channel     - Export a single channel
/export-channels    - Export multiple specific channels (comma-separated IDs)
/export-server      - Export all channels in server
/export-help        - Show help
```

**Note:** Multiple files are automatically zipped in Bot Mode!

---

## File Locations

```
discord-exporter/
├── exports/                    # Your exported files go here
│   ├── general.md
│   ├── announcements.md
│   └── general_2.md           # Split files if >20MB
│
├── .env                        # Your bot token (keep secret!)
└── [other files...]
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'discord'"
→ **The virtual environment isn't being used!**

**Solution 1 (Easiest):** Use StartBot.bat which handles this automatically:
```bash
.\StartBot.bat
```

**Solution 2 (Manual):** Activate the virtual environment first:
```bash
# Windows PowerShell
.\envDiscord\Scripts\Activate.ps1

# Windows Command Prompt
envDiscord\Scripts\activate.bat

# Linux/Mac
source envDiscord/bin/activate
```

**Solution 3 (Direct):** Use the virtual environment's Python directly:
```bash
# Windows
envDiscord\Scripts\python.exe export_bot.py

# Linux/Mac
./envDiscord/bin/python export_bot.py
```

### "DISCORD_BOT_TOKEN not found"
→ Run `python setup.py` or create `.env` file manually

### "Could not find channel"
→ Make sure bot is in the server and has permissions

### Bot doesn't respond
→ Check bot token is correct and "Message Content Intent" is enabled

### Slash commands not showing
→ Wait a few minutes, or restart Discord

### Virtual environment not found
→ Create it first:
```bash
python -m venv envDiscord
envDiscord\Scripts\activate
pip install -r requirements.txt
```

---

## Next Steps

1. ✅ **Read SETUP_GUIDE.md** for detailed setup
2. ✅ **Read README.md** for all features
3. ✅ **Read IMPROVEMENTS.md** to see what's new
4. ✅ **Try both CLI and Bot modes**
5. ✅ **Share with others** (they'll need their own bot token!)

---

## Need Help?

- **Setup issues**: See SETUP_GUIDE.md
- **Bot creation**: See DiscordBotBuildInstructions.md
- **All features**: See README.md
- **What's new**: See IMPROVEMENTS.md

---

## Security Reminder

🔒 **NEVER share your bot token!**
- It's in `.env` file (which is gitignored)
- If you accidentally expose it, regenerate immediately
- Each user needs their own bot and token

---

## That's It!

You're ready to export Discord channels! 🚀

**Quick test:**
```bash
python export_cli.py --interactive
```

This will let you select channels from a menu. Easy!

---

## 📚 Next Steps

- **Add bot to more servers?** → [INVITE_BOT.md](INVITE_BOT.md)
- **Use bot mode with slash commands?** → [BOT_COMMANDS.md](BOT_COMMANDS.md)
- **Keep bot running 24/7?** → [RESTART_GUIDE.md](RESTART_GUIDE.md)
- **Full documentation** → [README.md](../README.md)

