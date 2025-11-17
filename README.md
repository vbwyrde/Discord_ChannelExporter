# Discord Channel Exporter

A flexible Discord bot that exports channel messages to text or markdown files. Supports both CLI (one-time script) and Bot (persistent with slash commands) modes.

## Features

✅ **Dual Mode Operation**
- **CLI Mode**: Run as a one-time script with command-line arguments
- **Bot Mode**: Persistent bot with Discord slash commands

✅ **Flexible Export Scope**
- Single channel
- Multiple channels
- Entire server
- Interactive channel selection

✅ **Multiple Export Formats**
- Plain text (`.txt`)
- Markdown (`.md`)

✅ **Smart File Handling**
- Automatic file splitting for large exports (20MB limit)
- Naming convention: `ChannelName.txt`, `ChannelName_2.txt`, etc.
- **Bot Mode**: Multiple files automatically zipped for convenience

✅ **User-Friendly**
- Progress indicators
- DM delivery in bot mode (with automatic zipping for multiple files)
- Error handling

## Installation

### 1. Prerequisites
- Python 3.10 or higher
- A Discord bot token ([How to create a bot](#creating-a-discord-bot))

### 2. Clone or Download
```bash
git clone <your-repo-url>
cd discord-exporter
```

### 3. Install Dependencies
```bash
# If using virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 4. Configure Bot Token
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your bot token
# DISCORD_BOT_TOKEN=your_actual_token_here
```

## Usage

### CLI Mode (One-Time Script)

#### Export a Single Channel
```bash
python export_cli.py --channel 1234567890
```

#### Export Multiple Channels
```bash
python export_cli.py --channels 111,222,333
```

#### Export Entire Server
```bash
python export_cli.py --server 9876543210
```

#### Interactive Mode
```bash
python export_cli.py --interactive
```

#### Specify Format
```bash
python export_cli.py --channel 1234567890 --format markdown
python export_cli.py --channel 1234567890 --format text
```

#### Custom Output Directory
```bash
python export_cli.py --channel 1234567890 --output ./my_exports
```

### Bot Mode (Persistent with Slash Commands)

#### Start the Bot
```bash
python export_bot.py
```

#### Use in Discord
Once the bot is running and invited to your server:

- `/export-channel` - Export a single channel
  - Select the channel from dropdown
  - Choose format (text or markdown)
  - Files sent via DM

- `/export-channels` - Export multiple specific channels
  - Provide comma-separated channel IDs
  - Choose format (text or markdown)
  - All files zipped and sent via DM

- `/export-server` - Export all channels in the server
  - Choose format
  - All channel files zipped and sent via DM

- `/export-help` - Show help information

## Creating a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" → Name it → Create
3. Go to "Bot" section → "Add Bot"
4. Under "Bot":
   - Click "Reset Token" and copy it (save to `.env` file)
   - Enable "Message Content Intent" under Privileged Gateway Intents
5. Go to "OAuth2" → "URL Generator":
   - **Scopes**: Select `bot` and `applications.commands`
   - **Bot Permissions**: Select:
     - Read Messages/View Channels
     - Read Message History
     - Send Messages
   - Copy the generated URL and open it to invite the bot to your server

**Need to add the bot to more servers?** See [INVITE_BOT.md](Documentation/INVITE_BOT.md)

## File Structure

```
discord-exporter/
├── .env                    # Your bot token (create from .env.example)
├── .env.example            # Template for environment variables
├── .gitignore              # Prevents committing secrets
├── config.py               # Configuration management
├── exporter_core.py        # Core export logic (shared)
├── formatters.py           # Text & Markdown formatters
├── export_cli.py           # CLI mode script
├── export_bot.py           # Bot mode script
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## Configuration

Edit `.env` file:

```env
# Required
DISCORD_BOT_TOKEN=your_bot_token_here

# Optional
DEFAULT_OUTPUT_DIR=exports
DEFAULT_FORMAT=markdown
```

## Security & Privacy

⚠️ **IMPORTANT**:
- **Never share your bot token** - treat it like a password
- **Never commit `.env` to git** - it's in `.gitignore` for safety
- **Respect privacy** - only export channels you have permission to export
- **Discord ToS** - ensure your usage complies with Discord's Terms of Service

## Sharing This Bot

If you want to share this bot with others:

✅ **Recommended**: Share the source code
- Users create their own Discord bot application
- Each user gets their own bot token
- No shared infrastructure or liability

❌ **Not Recommended**: Host a public bot
- Privacy concerns (you'd handle others' data)
- Legal liability
- Server costs

## Troubleshooting

### Bot doesn't respond
- Ensure bot token is correct in `.env`
- Check bot has proper permissions in Discord
- Verify "Message Content Intent" is enabled in Developer Portal

### Slash commands not appearing
- Wait a few minutes after starting bot (global sync takes time)
- Try kicking and re-inviting the bot
- Ensure bot has `applications.commands` scope

### "Could not send DM" error
- Enable DMs from server members in Discord privacy settings
- Server Settings → Privacy & Safety → Allow DMs

### File size issues
- Large channels are automatically split into 20MB chunks
- Files named: `ChannelName_1.txt`, `ChannelName_2.txt`, etc.

## License

[Your chosen license]

## Contributing

Contributions welcome! Please open an issue or pull request.

