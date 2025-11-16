# Discord Bot Setup Guide
## For Discord Channel Exporter

This guide walks you through creating a Discord bot application and configuring it for the Discord Channel Exporter.

---

## 1) Create a Discord Application and Bot

### Step 1: Create the Application
1. Go to the [Discord Developer Portal](https://discord.com/developers/applications) and sign in
2. Click **"New Application"**
3. Give it a name (e.g., "Channel Exporter" or "My Exporter Bot")
4. Click **"Create"**

### Step 2: Create the Bot
1. In the left sidebar, click **"Bot"**
2. Click **"Add Bot"** → Confirm
3. Under the **"Bot"** section:
   - **Copy the bot token** (click "Reset Token" if needed, then copy)
   - ⚠️ **Save this token** - you'll need it for the `.env` file
   - **Enable "Message Content Intent"** under "Privileged Gateway Intents"
     - This is **REQUIRED** for the bot to read message history
     - Toggle it ON (it should be blue/enabled)

### Step 3: Generate Invite URL
1. In the left sidebar, go to **"OAuth2"** → **"URL Generator"**
2. Under **"Scopes"**, select:
   - ✅ `bot`
   - ✅ `applications.commands` (for slash commands in bot mode)
3. Under **"Bot Permissions"**, select:
   - ✅ `Read Messages/View Channels`
   - ✅ `Read Message History` (REQUIRED for exporting)
   - ✅ `Send Messages` (for bot mode DM delivery)
4. **Copy the generated URL** at the bottom
5. **Open the URL** in your browser and select a server to invite the bot to

### Important Security Notes:
- 🔒 **Never share your bot token** - treat it like a password
- 🔒 **Never commit your token to git** - use `.env` file (already in `.gitignore`)
- 🔄 **If you regenerate the token**, update it in your `.env` file immediately
- 🔒 **If your token is exposed**, regenerate it immediately in the Developer Portal

---

## 2) Configure the Discord Channel Exporter

### Step 1: Run the Setup Wizard
The easiest way to configure the exporter is to use the setup wizard:

```bash
python setup.py
```

This will:
- Prompt you for your bot token
- Create the `.env` file automatically
- Set default configuration options

### Step 2: Manual Configuration (Alternative)
If you prefer to configure manually:

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your bot token:
   ```env
   DISCORD_BOT_TOKEN=YOUR_TOKEN_HERE
   ```

3. (Optional) Customize other settings:
   ```env
   DEFAULT_OUTPUT_DIR=exports
   DEFAULT_FORMAT=markdown
   ```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- `discord.py>=2.6.0` - Discord API library
- `python-dotenv>=1.0.0` - Environment variable management

---

## 3) Test Your Bot

### Test CLI Mode
```bash
# Get help
python export_cli.py --help

# Export a channel (replace with your channel ID)
python export_cli.py --channel YOUR_CHANNEL_ID
```

**How to get a Channel ID:**
1. Enable Developer Mode in Discord: Settings → Advanced → Developer Mode (toggle ON)
2. Right-click any channel → "Copy Channel ID"

### Test Bot Mode
```bash
# Start the bot
python export_bot.py
```

You should see:
```
✓ Logged in as YourBotName#1234
✓ Slash commands synced successfully!
```

Then in Discord:
- Type `/export-channel` and select a channel
- The bot will DM you the exported file

---

## 4) Common Issues and Solutions

### Issue: "Missing Access" Error
**Cause:** Bot doesn't have permission to read the channel

**Solution:**
1. Make sure the bot is in the server
2. Check channel permissions - bot needs "Read Message History"
3. Try re-inviting the bot with the correct permissions URL

### Issue: "Message Content Intent" Error
**Cause:** Intent not enabled in Developer Portal

**Solution:**
1. Go to Discord Developer Portal → Your Application → Bot
2. Scroll to "Privileged Gateway Intents"
3. Enable "Message Content Intent"
4. Restart your bot

### Issue: Slash Commands Not Appearing
**Cause:** Commands not synced or bot missing `applications.commands` scope

**Solution:**
1. Wait a few minutes (global sync can take time)
2. Try kicking and re-inviting the bot
3. Make sure you invited with `applications.commands` scope
4. Restart Discord client

### Issue: "Could not send DM" Error
**Cause:** User has DMs from server members disabled

**Solution:**
1. Go to Server Settings → Privacy & Safety
2. Enable "Allow direct messages from server members"
3. Try the export again

### Issue: Bot Shows Online But Doesn't Respond
**Checklist:**
- ✅ Bot token is correct in `.env`
- ✅ "Message Content Intent" is enabled in Developer Portal
- ✅ Bot has proper permissions in the server/channel
- ✅ No errors in the console where bot is running

---

## 5) Required Permissions Summary

### Minimum Permissions for CLI Mode:
- `Read Messages/View Channels`
- `Read Message History`

### Minimum Permissions for Bot Mode:
- `Read Messages/View Channels`
- `Read Message History`
- `Send Messages` (for DM delivery)

### Required Intents (in Developer Portal):
- ✅ **Message Content Intent** (REQUIRED - must be enabled!)
- ✅ Guilds (automatically enabled)
- ✅ Guild Messages (automatically enabled)

---

## 6) Quick Reference

### Getting IDs in Discord
1. **Enable Developer Mode**: User Settings → Advanced → Developer Mode (ON)
2. **Get Channel ID**: Right-click channel → "Copy Channel ID"
3. **Get Server ID**: Right-click server icon → "Copy Server ID"

### File Locations
- **Bot Token**: Stored in `.env` file (never commit this!)
- **Exports**: Saved to `exports/` folder by default
- **Configuration**: Edit `.env` or use command-line arguments

### Command Examples
```bash
# CLI Mode
python export_cli.py --channel 1234567890
python export_cli.py --server 9876543210 --format markdown
python export_cli.py --interactive

# Bot Mode
python export_bot.py
# Then use /export-channel or /export-server in Discord
```

---

## 7) Next Steps

After setup is complete:
1. ✅ Read [QUICK_START.md](QUICK_START.md) for usage examples
2. ✅ Read [README.md](../README.md) for full documentation
3. ✅ Try both CLI and Bot modes
4. ✅ Share with others (they'll need their own bot token!)

---

## Need Help?

- **Setup issues**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **All features**: See [README.md](../README.md)
- **What's new**: See [IMPROVEMENTS.md](IMPROVEMENTS.md)

---

**Security Reminder:** 🔒 Never share your bot token! If exposed, regenerate immediately!
