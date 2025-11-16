# Quick Start - Get Running in 2 Minutes!

## Option 1: Automated Setup (Recommended)

```bash
# 1. Run the setup wizard
python setup.py

# 2. Install dependencies
pip install -r requirements.txt

# 3. Try it out!
python export_cli.py --help
```

## Option 2: Manual Setup

```bash
# 1. Copy the example env file
cp .env.example .env

# 2. Edit .env and add your bot token
# (Use any text editor)

# 3. Install dependencies
pip install -r requirements.txt

# 4. Try it out!
python export_cli.py --help
```

---

## Your First Export

### CLI Mode (Quick One-Time Export)

```bash
# Get your channel ID:
# 1. Enable Developer Mode in Discord (Settings → Advanced)
# 2. Right-click any channel → Copy Channel ID

# Export the channel
python export_cli.py --channel YOUR_CHANNEL_ID

# Files will be in ./exports/ folder
```

### Bot Mode (Persistent with Slash Commands)

```bash
# 1. Start the bot
python export_bot.py

# 2. In Discord, type:
/export-channel

# 3. Select the channel and format
# 4. Bot will DM you the file!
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
/export-server      - Export all channels in server
/export-help        - Show help
```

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

### "DISCORD_BOT_TOKEN not found"
→ Run `python setup.py` or create `.env` file manually

### "Could not find channel"
→ Make sure bot is in the server and has permissions

### Bot doesn't respond
→ Check bot token is correct and "Message Content Intent" is enabled

### Slash commands not showing
→ Wait a few minutes, or restart Discord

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

