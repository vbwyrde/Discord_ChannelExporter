# Bot Commands Reference
## Discord Channel Exporter - Bot Mode

This guide covers deploying and using the Discord bot with slash commands.

---

## 🚀 Deploying the Bot

### Step 1: Ensure Bot is Properly Invited

Your bot needs the `applications.commands` scope to register slash commands.

**Check your invite URL includes:**
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your application → OAuth2 → URL Generator
3. Under **Scopes**, ensure BOTH are checked:
   - ✅ `bot`
   - ✅ `applications.commands` ← **REQUIRED for slash commands!**
4. Under **Bot Permissions**, select:
   - ✅ `Read Messages/View Channels`
   - ✅ `Read Message History`
   - ✅ `Send Messages`

**If you invited the bot BEFORE adding `applications.commands`:**
- You must **kick the bot** and **re-invite** with the new URL
- Or use the "Add to Server" button in the Developer Portal with the correct scopes

### Step 2: Start the Bot

```bash
python export_bot.py
```

You should see:
```
✓ Slash commands synced
✓ Logged in as YourBotName#1234 (ID: 1234567890)
✓ Bot is ready and listening for commands
✓ In 1 server(s)
```

### Step 3: Wait for Commands to Appear

**Important:** Command sync timing depends on the method:

- **Global sync** (default): Takes up to **1 hour** to appear in Discord
- **Guild sync** (testing): Appears **immediately** (see Fast Testing below)

---

## ⚡ Fast Testing (Guild Sync)

For immediate command availability during testing, sync to a specific server:

### Option 1: Temporary Guild Sync (Quick Test)

Edit `export_bot.py` and modify the `setup_hook` method:

<augment_code_snippet path="export_bot.py" mode="EXCERPT">
````python
async def setup_hook(self):
    """Called when bot is setting up"""
    # For testing: sync to specific guild (instant)
    guild = discord.Object(id=YOUR_SERVER_ID)  # Replace with your server ID
    self.tree.copy_global_to(guild=guild)
    await self.tree.sync(guild=guild)
    print("✓ Slash commands synced to test server")
    
    # For production: sync globally (takes up to 1 hour)
    # await self.tree.sync()
    # print("✓ Slash commands synced globally")
````
</augment_code_snippet>

**How to get your Server ID:**
1. Enable Developer Mode: Discord Settings → Advanced → Developer Mode (ON)
2. Right-click your server icon → "Copy Server ID"

### Option 2: Hybrid Approach (Best for Development)

Sync to both a test server (instant) and globally (for other servers):

<augment_code_snippet path="export_bot.py" mode="EXCERPT">
````python
async def setup_hook(self):
    """Called when bot is setting up"""
    # Sync to test server for instant updates
    TEST_GUILD_ID = 1234567890  # Replace with your server ID
    guild = discord.Object(id=TEST_GUILD_ID)
    self.tree.copy_global_to(guild=guild)
    await self.tree.sync(guild=guild)
    print(f"✓ Slash commands synced to test server (ID: {TEST_GUILD_ID})")
    
    # Also sync globally for other servers
    await self.tree.sync()
    print("✓ Slash commands synced globally (may take up to 1 hour)")
````
</augment_code_snippet>

---

## 📋 Available Commands

### `/export-channel`
Export a single channel's messages to a file.

**Parameters:**
- `channel` (required) - Select the channel to export from dropdown
- `format` (optional) - Choose "Plain Text" or "Markdown" (default: markdown)

**Example:**
1. Type `/export-channel` in Discord
2. Select a channel from the dropdown
3. Choose format (or leave default)
4. Press Enter

**Result:**
- Bot sends "⏳ Exporting channel #channel-name..."
- Export file is DM'd to you when complete
- Message shows: "✅ Exported #channel-name (X messages)"

**Notes:**
- Large channels may be split into multiple files (20MB limit)
- Files named: `ChannelName.md` or `ChannelName_2.md` for splits
- Single file exports are sent as-is
- You must have DMs enabled from server members

---

### `/export-channels`
Export multiple specific channels by their IDs.

**Parameters:**
- `channel_ids` (required) - Comma-separated channel IDs (e.g., `123456789,987654321`)
- `format` (optional) - Choose "Plain Text" or "Markdown" (default: markdown)

**Example:**
1. Enable Developer Mode: Discord Settings → Advanced → Developer Mode (ON)
2. Right-click each channel you want to export → "Copy Channel ID"
3. Type `/export-channels` in Discord
4. Paste the channel IDs separated by commas (e.g., `123456789,987654321,555555555`)
5. Choose format (or leave default)
6. Press Enter

**Result:**
- Bot sends "⏳ Exporting X channel(s)..."
- All channel exports are zipped together and DM'd to you
- Message shows: "✅ Exported X channel(s). Check your DMs!"

**Notes:**
- Multiple channels are automatically zipped into one archive
- Zip file named: `X_channels_export_TIMESTAMP.zip`
- Great for exporting specific channels without exporting the entire server
- You must have DMs enabled from server members

---

### `/export-server`
Export ALL text channels in the current server.

**Parameters:**
- `format` (optional) - Choose "Plain Text" or "Markdown" (default: markdown)

**Example:**
1. Type `/export-server` in any channel
2. Choose format (or leave default)
3. Press Enter

**Result:**
- Bot sends "⏳ Exporting entire server..."
- All channel exports are zipped together and DM'd to you as one archive
- Message shows: "✅ Exported X channels from ServerName"

**Warning:**
- This can take a LONG time for large servers
- All channels are automatically zipped into one file
- Zip file named: `ServerName_export_TIMESTAMP.zip`
- Make sure you have DMs enabled

---

### `/export-help`
Show help information for export commands.

**Parameters:** None

**Example:**
1. Type `/export-help` in Discord
2. Press Enter

**Result:**
- Shows help message (only visible to you)
- Lists all commands and their usage
- Shows required permissions

---

## 🔧 Troubleshooting

### Commands Don't Appear in Discord

**Possible causes and solutions:**

1. **Bot missing `applications.commands` scope**
   - Solution: Kick bot and re-invite with correct URL (see Step 1 above)

2. **Commands still syncing (global sync)**
   - Solution: Wait up to 1 hour, or use guild sync for instant testing

3. **Discord client cache**
   - Solution: Restart Discord completely (Ctrl+R or close and reopen)

4. **Bot not online**
   - Solution: Make sure `python export_bot.py` is running

5. **Commands not synced**
   - Solution: Check console output shows "✓ Slash commands synced"

### Commands Appear But Don't Work

1. **"Missing Access" error**
   - Bot needs "Read Message History" permission
   - Check channel permissions for the bot role

2. **"Could not send DM" error**
   - Enable DMs: Server Settings → Privacy & Safety → Allow DMs from server members

3. **Bot doesn't respond**
   - Check console for errors
   - Verify "Message Content Intent" is enabled in Developer Portal

---

## 🌐 Deploying to a Server (24/7 Operation)

To keep the bot running 24/7, you need to deploy it to a server or cloud platform.

### Option 1: Local Computer (Simple)

**Pros:** Free, easy to set up
**Cons:** Bot goes offline when computer sleeps/shuts down

```bash
# Run in background (Windows)
start /B python export_bot.py

# Run in background (Linux/Mac with nohup)
nohup python export_bot.py &

# Or use screen/tmux for persistent sessions
screen -S discord-bot
python export_bot.py
# Press Ctrl+A, then D to detach
```

### Option 2: Cloud VPS (Recommended)

**Popular options:**
- **DigitalOcean** ($4-6/month)
- **Linode** ($5/month)
- **AWS EC2** (Free tier available)
- **Google Cloud** (Free tier available)
- **Oracle Cloud** (Always free tier)

**Basic deployment steps:**

1. **Set up VPS** (Ubuntu/Debian recommended)
   ```bash
   # Update system
   sudo apt update && sudo apt upgrade -y

   # Install Python
   sudo apt install python3 python3-pip python3-venv -y
   ```

2. **Upload your bot**
   ```bash
   # Clone from git (if you're using version control)
   git clone YOUR_REPO_URL
   cd discord-exporter

   # Or upload files via SCP/SFTP
   ```

3. **Install dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   # Create .env file
   nano .env
   # Add your bot token, save (Ctrl+X, Y, Enter)
   ```

5. **Run with systemd (auto-restart)**

   Create `/etc/systemd/system/discord-bot.service`:
   ```ini
   [Unit]
   Description=Discord Channel Exporter Bot
   After=network.target

   [Service]
   Type=simple
   User=YOUR_USERNAME
   WorkingDirectory=/home/YOUR_USERNAME/discord-exporter
   Environment="PATH=/home/YOUR_USERNAME/discord-exporter/venv/bin"
   ExecStart=/home/YOUR_USERNAME/discord-exporter/venv/bin/python export_bot.py
   Restart=always
   RestartSec=10

   [Install]
   WantedBy=multi-user.target
   ```

   Enable and start:
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable discord-bot
   sudo systemctl start discord-bot

   # Check status
   sudo systemctl status discord-bot

   # View logs
   sudo journalctl -u discord-bot -f
   ```

### Option 3: Docker (Advanced)

Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "export_bot.py"]
```

Run:
```bash
docker build -t discord-exporter .
docker run -d --name discord-bot --env-file .env discord-exporter
```

### Option 4: Free Hosting Platforms

**Note:** Most free platforms have limitations (sleep after inactivity, limited hours, etc.)

- **Railway.app** - Easy deployment, free tier available
- **Render.com** - Free tier with auto-sleep
- **Fly.io** - Free tier available
- **Replit** - Easy but may sleep

---

## 📊 Command Usage Examples

### Example 1: Export a Single Channel
```
User: /export-channel
Discord: [Shows dropdown to select channel]
User: [Selects #general]
Discord: [Shows format dropdown]
User: [Selects "Markdown"]

Bot: ⏳ Exporting channel #general...
Bot: [DMs you] ✅ Exported #general (1,234 messages)
     [Attached: general.md]
```

### Example 2: Export Entire Server
```
User: /export-server
Discord: [Shows format dropdown]
User: [Selects "Plain Text"]

Bot: ⏳ Exporting entire server...
Bot: [DMs you] ✅ Exported 15 channels from My Server
     [Attached: general.txt]
     [Attached: announcements.txt]
     [Attached: random.txt]
     ... (12 more files)
```

### Example 3: Large Channel (Split Files)
```
User: /export-channel #huge-channel

Bot: ⏳ Exporting channel #huge-channel...
Bot: [DMs you] ✅ Exported #huge-channel (50,000 messages)
     [Attached: huge-channel_1.md]
     [Attached: huge-channel_2.md]
     [Attached: huge-channel_3.md]
```

---

## 🔐 Security Best Practices

1. **Never commit `.env` file** - Already in `.gitignore`
2. **Regenerate token if exposed** - Do this immediately
3. **Use minimal permissions** - Only what the bot needs
4. **Keep bot updated** - Run `pip install -U discord.py` periodically
5. **Monitor bot usage** - Check logs for suspicious activity
6. **Limit bot to trusted servers** - Don't make it public unless ready

---

## 📚 Related Documentation

- **[README.md](../README.md)** - Full project documentation
- **[QUICK_START.md](QUICK_START.md)** - Quick start guide
- **[DiscordBotBuildInstructions.md](DiscordBotBuildInstructions.md)** - Creating the bot
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Initial setup

---

## 🆘 Quick Command Reference

| Command | What It Does | Parameters |
|---------|--------------|------------|
| `/export-channel` | Export one channel | channel, format |
| `/export-server` | Export all channels | format |
| `/export-help` | Show help | none |

**All exports are sent via DM!**

---

## ✅ Deployment Checklist

Before deploying to production:

- [ ] Bot token is in `.env` file (not hardcoded)
- [ ] `.env` is in `.gitignore`
- [ ] Bot has correct permissions in Discord
- [ ] "Message Content Intent" enabled in Developer Portal
- [ ] Bot invited with `applications.commands` scope
- [ ] Commands synced (check console output)
- [ ] Tested `/export-channel` command
- [ ] Tested `/export-server` command
- [ ] DMs working (privacy settings correct)
- [ ] Bot auto-restarts on crash (if using systemd/docker)
- [ ] Logs are being captured
- [ ] Backup of `.env` file stored securely

---

**Need help?** Check the troubleshooting section above or review the other documentation files!

