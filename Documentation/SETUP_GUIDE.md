# Quick Setup Guide

## First Time Setup (5 minutes)

### Step 1: Create `.env` file
```bash
# Copy the example file
cp .env.example .env
```

Then edit `.env` and add your bot token:
```env
DISCORD_BOT_TOKEN=MTQzODAwNjY4Nzg1OTYwNTcwNA.XXXXXX.XXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Test It!

#### Quick Test - CLI Mode
```bash
# Replace with your actual channel ID
python export_cli.py --channel 1342607451379204136 --format markdown
```

#### Or Try Bot Mode
```bash
python export_bot.py
```
Then use `/export-channel` in Discord!

---

## Getting Your Channel/Server IDs

### Enable Developer Mode in Discord
1. User Settings → Advanced → Enable "Developer Mode"

### Get Channel ID
1. Right-click any channel
2. Click "Copy Channel ID"

### Get Server ID
1. Right-click the server icon
2. Click "Copy Server ID"

---

## Migration from Old Script

If you were using the old `export_discord.py`:

### Old Way:
```python
# Hardcoded in script
BOT_TOKEN = 'your_token_here'
CHANNEL_ID = 1234567890
OUTPUT_FILE = 'output.txt'

# Run script
python export_discord.py
```

### New Way - CLI:
```bash
# Token in .env file (secure!)
# Channel ID as argument (flexible!)
python export_cli.py --channel 1234567890 --format text
```

### New Way - Bot:
```bash
# Start bot once
python export_bot.py

# Then use slash commands in Discord
/export-channel
```

---

## Common Use Cases

### Export for Backup
```bash
# Export entire server to markdown
python export_cli.py --server 9876543210 --format markdown --output ./backups
```

### Export Multiple Channels
```bash
# Export specific channels
python export_cli.py --channels 111,222,333 --format text
```

### Interactive Selection
```bash
# Choose channels from a menu
python export_cli.py --interactive
```

### On-Demand Exports (Bot Mode)
```bash
# Start bot and leave it running
python export_bot.py

# Use /export-channel whenever you need an export
# Files are DM'd to you automatically
```

---

## Troubleshooting

### "DISCORD_BOT_TOKEN not found"
- Make sure you created `.env` file (not `.env.example`)
- Check that the token is on the line: `DISCORD_BOT_TOKEN=your_token`
- No quotes needed around the token

### "Could not find channel"
- Verify the channel ID is correct
- Make sure the bot is in the server
- Check bot has "Read Message History" permission

### Bot doesn't start
- Check your token is valid
- Regenerate token in Discord Developer Portal if needed
- Make sure you enabled "Message Content Intent"

---

## Next Steps

1. ✅ Set up `.env` file
2. ✅ Test with a small channel first
3. ✅ Try both CLI and Bot modes
4. ✅ Read the full README.md for all features
5. ✅ Share with others (they'll need their own bot token!)

---

## Security Reminder

🔒 **Never commit `.env` to git!**
- It's already in `.gitignore`
- If you accidentally expose your token, regenerate it immediately
- Each user should have their own bot and token

---

## Need Help?

- Check `README.md` for full documentation
- Review `DiscordBotBuildInstructions.md` for bot creation steps
- Make sure bot has proper permissions in Discord

