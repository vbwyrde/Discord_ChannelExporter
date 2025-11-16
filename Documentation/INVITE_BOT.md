# How to Invite the Bot to Servers
## Adding Discord Channel Exporter to Your Servers

This guide shows you how to invite your Discord Channel Exporter bot to servers.

---

## 🔑 **Important Concept**

**One bot, multiple servers!** Once you create your bot and run the Python script, you can invite it to as many servers as you want. The same bot instance will work in all of them.

- ✅ **Same bot token** - Works for all servers
- ✅ **Same Python script** - One `export_bot.py` running serves all servers
- ✅ **Same invite URL** - Use the same URL for every server

---

## 🚀 **Quick Steps**

### **Step 1: Get Your Invite URL**

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Select your application (the bot you created)
3. Click **"OAuth2"** → **"URL Generator"** in the left sidebar
4. Under **"Scopes"**, select:
   - ✅ `bot`
   - ✅ `applications.commands`
5. Under **"Bot Permissions"**, select:
   - ✅ `Read Messages/View Channels`
   - ✅ `Read Message History`
   - ✅ `Send Messages`
6. **Copy the generated URL** at the bottom

**Your URL will look like:**
```
https://discord.com/oauth2/authorize?client_id=1234567890&permissions=68608&scope=bot%20applications.commands
```

### **Step 2: Invite to a Server**

1. **Paste the URL** in your browser
2. **Select a server** from the dropdown
   - You must have "Manage Server" permission in that server
3. Click **"Authorize"**
4. Complete the CAPTCHA if prompted
5. Done! The bot will appear in the server's member list

### **Step 3: Verify Bot is Online**

- Check the server's member list
- Your bot should show as **online** (green dot) if `export_bot.py` is running
- If offline, start the bot: `python export_bot.py`

---

## 🔄 **Adding to Multiple Servers**

### **Method 1: Use the Same URL (Recommended)**

**Save your invite URL!** You can use the same URL to invite the bot to any server.

1. Copy the URL from Step 1 above
2. Save it somewhere safe (e.g., a text file, password manager)
3. Whenever you want to add the bot to a new server:
   - Paste the URL in your browser
   - Select the new server
   - Click "Authorize"

**That's it!** The bot will appear in the new server immediately.

### **Method 2: Generate URL Each Time**

If you didn't save the URL, you can generate it again:

1. Go to Discord Developer Portal
2. OAuth2 → URL Generator
3. Select the same scopes and permissions
4. Copy the new URL (it will be the same as before)
5. Use it to invite to a new server

---

## 📋 **Important Notes**

### **One Bot Instance Serves All Servers**

- ✅ You only need to run `python export_bot.py` **once**
- ✅ That one running instance will work in **all servers** the bot is invited to
- ✅ You don't need separate bot tokens or scripts for each server

**Example:**
```
Your bot is invited to:
- Server A
- Server B  
- Server C

You run: python export_bot.py (once)

Result: Bot is online in all three servers!
```

### **Bot Must Be Running**

- The bot only appears "online" when `export_bot.py` is running
- If you stop the script, the bot goes offline in **all servers**
- See [RESTART_GUIDE.md](RESTART_GUIDE.md) for 24/7 operation

### **Permissions Are Per-Server**

- The invite URL sets **default permissions**
- Server admins can change permissions after the bot joins
- If the bot can't read a channel, it won't be able to export it

---

## 🔧 **Troubleshooting**

### **"You need Manage Server permission"**

**Problem:** You can't invite the bot to a server.

**Solution:** You must have "Manage Server" permission in that server. Ask a server admin to:
- Give you "Manage Server" permission, OR
- Invite the bot themselves using your invite URL

### **Bot Appears Offline**

**Problem:** Bot shows as offline in the server.

**Solution:**
1. Make sure `export_bot.py` is running
2. Check console for errors
3. Verify bot token is correct in `.env` file

### **Slash Commands Don't Appear**

**Problem:** `/export-channel` and other commands don't show up.

**Solution:**
1. Make sure you invited with `applications.commands` scope
2. If not, kick the bot and re-invite with the correct URL
3. Wait a few minutes (or use guild sync for instant - see [BOT_COMMANDS.md](BOT_COMMANDS.md))
4. Restart Discord client

### **Bot Can't Read Channels**

**Problem:** Bot says "Missing Access" when trying to export.

**Solution:**
1. Check channel permissions
2. Make sure the bot role has:
   - ✅ View Channel
   - ✅ Read Message History
3. Check if the channel is private and the bot role is allowed

---

## 🎯 **Common Scenarios**

### **Scenario 1: Adding to Your Own Server**

1. Get invite URL (Step 1 above)
2. Open URL in browser
3. Select your server
4. Click "Authorize"
5. Done!

### **Scenario 2: Adding to Someone Else's Server**

1. Get invite URL (Step 1 above)
2. **Send the URL** to a server admin
3. They open the URL and select their server
4. They click "Authorize"
5. Done! Your bot is now in their server

**Important:** They're inviting **your bot** to **their server**. Your bot will work there, but you control it (since you run the Python script).

### **Scenario 3: Sharing Your Bot Publicly**

If you want others to use your bot:

1. **Option A: Share the invite URL**
   - Anyone with "Manage Server" can add it to their server
   - Your bot will work in all servers
   - You must keep `export_bot.py` running 24/7

2. **Option B: Share the source code**
   - They create their own bot (their own token)
   - They run their own `export_bot.py`
   - Completely independent from yours

**Recommendation:** For personal use, share the source code (Option B). For public bot, use Option A with proper hosting.

---

## 🔐 **Security Considerations**

### **When Sharing Your Bot (Invite URL)**

**Pros:**
- ✅ Easy for others to use
- ✅ You control the bot

**Cons:**
- ❌ You're responsible for keeping it running
- ❌ Bot has access to all servers it's invited to
- ❌ You pay for hosting (if using VPS)

**Best for:** Small group of trusted servers

### **When Sharing Source Code**

**Pros:**
- ✅ Each person runs their own bot
- ✅ No hosting costs for you
- ✅ Complete privacy (they control their own bot)

**Cons:**
- ❌ Each person needs to create their own bot
- ❌ Each person needs to set up and run the script

**Best for:** Public distribution, privacy-conscious users

---

## 📝 **Quick Checklist**

Before inviting to a new server:

- [ ] Bot is created in Discord Developer Portal
- [ ] "Message Content Intent" is enabled
- [ ] Invite URL includes `bot` and `applications.commands` scopes
- [ ] Invite URL includes correct permissions
- [ ] `export_bot.py` is running (or will be started)
- [ ] You have "Manage Server" permission in target server

---

## 📚 **Related Documentation**

- **[DiscordBotBuildInstructions.md](DiscordBotBuildInstructions.md)** - Creating the bot initially
- **[BOT_COMMANDS.md](BOT_COMMANDS.md)** - Using slash commands
- **[RESTART_GUIDE.md](RESTART_GUIDE.md)** - Keeping bot running 24/7
- **[README.md](../README.md)** - Full documentation

---

## ✅ **Summary**

**To invite your bot to a server:**
1. Get invite URL from Discord Developer Portal (OAuth2 → URL Generator)
2. Open URL in browser
3. Select server
4. Click "Authorize"

**Remember:**
- ✅ Same URL works for all servers
- ✅ One bot instance serves all servers
- ✅ Bot must be running to appear online
- ✅ Save your invite URL for future use!

**That's it!** Your bot can now be used in multiple servers! 🎉

