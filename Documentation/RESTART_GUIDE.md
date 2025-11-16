# Bot Restart Guide
## How to Restart and Keep Your Discord Bot Running

This guide explains how to restart your Discord bot and keep it running 24/7.

---

## 🔑 **Key Concept**

**Your Discord bot is just a Python script.** When the script is running, Discord shows your bot as "online." When the script stops, your bot goes "offline."

- ✅ **No Discord-side actions needed** - Just run the Python script
- ✅ **Computer reboot = bot goes offline** - Unless you set up auto-start
- ✅ **Restart = Stop script + Start script** - That's it!

---

## 🔄 **How to Restart the Bot**

### **Manual Restart (Simple)**

**To stop the bot:**
```bash
# Press Ctrl+C in the terminal where the bot is running
```

**To start the bot:**
```bash
python export_bot.py
```

**That's it!** The bot will reconnect to Discord and show as "online" again.

---

## 💻 **Keeping the Bot Running 24/7**

Choose the method that fits your situation:

### **Option 1: Manual Run (Development/Testing)**

**Best for:** Testing, occasional use, development

**How it works:**
- You manually run `python export_bot.py` when needed
- Bot stays online until you close the terminal or press Ctrl+C
- Bot goes offline when computer reboots

**Pros:**
- ✅ Simple
- ✅ Full control
- ✅ Easy to stop/start

**Cons:**
- ❌ Bot goes offline when terminal closes
- ❌ Bot goes offline when computer reboots
- ❌ Must manually restart after crashes

---

### **Option 2: Windows Auto-Start (24/7 on Your PC)**

**Best for:** Running bot 24/7 on your Windows computer

#### **Step 1: Create a Startup Script**

Create a file called `start_bot.bat` in your project folder:

```batch
@echo off
cd C:\Users\mabramsR\source\Augment_Workspaces\Discord_ChannelExporter
call discord\Scripts\activate
python export_bot.py
pause
```

**Note:** Adjust the path if your project is in a different location.

#### **Step 2: Set Up Auto-Start with Task Scheduler**

1. **Open Task Scheduler**
   - Press `Win+R`, type `taskschd.msc`, press Enter

2. **Create a New Task**
   - Click "Create Basic Task" in the right panel
   - Name: "Discord Bot Auto-Start"
   - Description: "Starts Discord Channel Exporter bot on system startup"

3. **Set Trigger**
   - Choose "When the computer starts"
   - Click Next

4. **Set Action**
   - Choose "Start a program"
   - Click Browse and select your `start_bot.bat` file
   - Click Next, then Finish

5. **Test It**
   - Right-click the task → "Run"
   - Check if bot starts successfully

**Now your bot will automatically start when Windows boots!**

#### **Step 3: Auto-Restart on Crash (Optional)**

To make the bot restart if it crashes, modify `start_bot.bat`:

```batch
@echo off
cd C:\Users\mabramsR\source\Augment_Workspaces\Discord_ChannelExporter
call discord\Scripts\activate

:restart
echo Starting Discord bot...
python export_bot.py
echo Bot stopped. Restarting in 5 seconds...
timeout /t 5
goto restart
```

**This will automatically restart the bot if it crashes!**

---

### **Option 3: Linux/VPS Auto-Start (Production)**

**Best for:** Running bot on a Linux server or VPS

#### **Step 1: Create systemd Service**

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

**Replace:**
- `YOUR_USERNAME` with your Linux username
- `/home/YOUR_USERNAME/discord-exporter` with your actual path

#### **Step 2: Enable and Start Service**

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable auto-start on boot
sudo systemctl enable discord-bot

# Start the bot now
sudo systemctl start discord-bot

# Check status
sudo systemctl status discord-bot

# View logs
sudo journalctl -u discord-bot -f
```

**Useful commands:**
```bash
# Stop the bot
sudo systemctl stop discord-bot

# Restart the bot
sudo systemctl restart discord-bot

# Disable auto-start
sudo systemctl disable discord-bot
```

**Now your bot will:**
- ✅ Auto-start on system boot
- ✅ Auto-restart if it crashes
- ✅ Run in the background
- ✅ Log all output

---

### **Option 4: Background Process (Linux/Mac - Simple)**

**Best for:** Quick background running without full setup

#### **Using nohup:**
```bash
# Start bot in background
nohup python export_bot.py > bot.log 2>&1 &

# Check if running
ps aux | grep export_bot.py

# Stop bot (find PID from ps command)
kill <PID>
```

#### **Using screen:**
```bash
# Start a screen session
screen -S discord-bot

# Run bot
python export_bot.py

# Detach from screen (bot keeps running)
# Press: Ctrl+A, then D

# Reattach to see output
screen -r discord-bot

# Stop bot
# Reattach and press Ctrl+C
```

**Pros:**
- ✅ Bot runs in background
- ✅ Survives terminal close
- ✅ Can reconnect to see output (screen)

**Cons:**
- ❌ Doesn't auto-restart on crash
- ❌ Doesn't auto-start on reboot

---

## 🆘 **Troubleshooting**

### **Bot Won't Start**

**Check these:**
1. ✅ Is Python installed? Run `python --version`
2. ✅ Are dependencies installed? Run `pip install -r requirements.txt`
3. ✅ Is `.env` file present with bot token?
4. ✅ Is the bot token correct? Check Discord Developer Portal
5. ✅ Are you in the correct directory? Run `dir` (Windows) or `ls` (Linux)

### **Bot Starts But Goes Offline Immediately**

**Possible causes:**
- ❌ Invalid bot token → Check `.env` file
- ❌ Network issues → Check internet connection
- ❌ Discord API issues → Check Discord status page
- ❌ Python error → Look at error message in console

### **Bot Goes Offline After Closing Terminal**

**This is normal!** The bot only runs while the terminal is open.

**Solutions:**
- Use **Task Scheduler** (Windows) for auto-start
- Use **systemd** (Linux) for background service
- Use **screen/nohup** (Linux/Mac) for background process

### **Bot Doesn't Auto-Start After Reboot**

**Check:**
1. ✅ Is Task Scheduler task enabled? (Windows)
2. ✅ Is systemd service enabled? Run `sudo systemctl is-enabled discord-bot` (Linux)
3. ✅ Is the path in the startup script correct?
4. ✅ Does the script have execute permissions? (Linux)

### **Bot Keeps Crashing**

**Check the error message:**
- Look at console output or log files
- Common issues:
  - Missing permissions in Discord
  - Network connectivity problems
  - Python errors in code

**Enable auto-restart:**
- Use the loop in `start_bot.bat` (Windows)
- Use `Restart=always` in systemd (Linux)

---

## 📊 **Comparison Table**

| Method | Auto-Start | Auto-Restart | Platform | Difficulty |
|--------|------------|--------------|----------|------------|
| **Manual Run** | ❌ | ❌ | All | ⭐ Easy |
| **Task Scheduler** | ✅ | ✅ (with loop) | Windows | ⭐⭐ Medium |
| **systemd** | ✅ | ✅ | Linux | ⭐⭐ Medium |
| **nohup** | ❌ | ❌ | Linux/Mac | ⭐ Easy |
| **screen** | ❌ | ❌ | Linux/Mac | ⭐ Easy |

---

## 🎯 **Quick Decision Guide**

**Choose based on your needs:**

### **"I just want to test the bot occasionally"**
→ Use **Manual Run** (Option 1)

### **"I want the bot running 24/7 on my Windows PC"**
→ Use **Windows Task Scheduler** (Option 2)

### **"I want the bot running 24/7 on a Linux server"**
→ Use **systemd** (Option 3)

### **"I want to run it in the background temporarily"**
→ Use **screen or nohup** (Option 4)

---

## 📝 **Quick Commands Reference**

### **Windows**
```batch
# Start bot manually
python export_bot.py

# Stop bot
Ctrl+C

# Run startup script
start_bot.bat
```

### **Linux (systemd)**
```bash
# Start bot
sudo systemctl start discord-bot

# Stop bot
sudo systemctl stop discord-bot

# Restart bot
sudo systemctl restart discord-bot

# Check status
sudo systemctl status discord-bot

# View logs
sudo journalctl -u discord-bot -f
```

### **Linux (screen)**
```bash
# Start in screen
screen -S discord-bot
python export_bot.py
# Ctrl+A, then D to detach

# Reattach
screen -r discord-bot

# List sessions
screen -ls
```

---

## 🔐 **Important Reminders**

1. **The bot is just a Python script** - When it runs, bot is online. When it stops, bot is offline.
2. **No Discord actions needed** - You never need to do anything on Discord's website to restart the bot.
3. **Computer reboot = bot offline** - Unless you set up auto-start (Task Scheduler or systemd).
4. **Keep `.env` secure** - Never share your bot token!
5. **Check logs for errors** - If bot crashes, check console output or log files.

---

## 📚 **Related Documentation**

- **[BOT_COMMANDS.md](BOT_COMMANDS.md)** - Bot commands and deployment
- **[DiscordBotBuildInstructions.md](DiscordBotBuildInstructions.md)** - Creating the bot
- **[QUICK_START.md](QUICK_START.md)** - Quick start guide
- **[README.md](../README.md)** - Full documentation

---

## ✅ **Summary**

**To restart your bot:**
1. Stop it: `Ctrl+C`
2. Start it: `python export_bot.py`

**To keep it running 24/7:**
- **Windows:** Use Task Scheduler
- **Linux:** Use systemd
- **Temporary:** Use screen or nohup

**Remember:** The bot is just a Python script. No magic, no Discord-side restarts needed. Just run the script! 🚀

