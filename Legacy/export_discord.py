"""
⚠️  DEPRECATED - This script has been replaced with a better version!

Please use the new modular system instead:

CLI Mode (one-time script):
    python export_cli.py --channel 1342607451379204136 --format text

Bot Mode (persistent with slash commands):
    python export_bot.py

See SETUP_GUIDE.md for quick setup instructions.
See README.md for full documentation.

This old script will still work but is no longer maintained.
"""

import discord
import asyncio
from datetime import datetime
import sys

# Print deprecation warning
print("=" * 80)
print("⚠️  WARNING: This script is DEPRECATED!")
print("=" * 80)
print("\nPlease use the new version instead:")
print("  CLI Mode: python export_cli.py --channel CHANNEL_ID")
print("  Bot Mode: python export_bot.py")
print("\nSee SETUP_GUIDE.md for instructions.")
print("=" * 80)
print("\nContinuing with old script in 5 seconds...")
print("Press Ctrl+C to cancel")
print()

try:
    import time
    time.sleep(5)
except KeyboardInterrupt:
    print("\n\nCancelled. Please use the new scripts!")
    sys.exit(0)

# ===== CONFIGURATION =====
BOT_TOKEN = 'MTQzODAwNjY4Nzg1OTYwNTcwNA.GL3fbo.CsTY3NWjx5hEteIldpZtvXa1Lq7gHwKB_aVXEI'  # Paste your bot token here
CHANNEL_ID = 1342607451379204136    # Replace with your channel ID (as a number, no quotes)
OUTPUT_FILE = 'discord_estate_full_export.txt'
# =========================

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'✓ Logged in as {client.user}')
    print(f'✓ Starting export of channel ID: {CHANNEL_ID}')
    
    channel = client.get_channel(CHANNEL_ID)
    if not channel:
        print(f'✗ Error: Could not find channel with ID {CHANNEL_ID}')
        await client.close()
        return
    
    print(f'✓ Found channel: #{channel.name}') # pyright: ignore[reportAttributeAccessIssue]
    print('⏳ Fetching messages (this may take a while for large channels)...\n')
    
    messages = []
    count = 0
    
    # Fetch all messages using pagination
    async for message in channel.history(limit=None, oldest_first=True): # pyright: ignore[reportAttributeAccessIssue]
        count += 1
        if count % 100 == 0:
            print(f'   Fetched {count} messages...')
        
        # Format timestamp
        timestamp = message.created_at.strftime('%A, %B %d, %Y at %I:%M %p')
        
        # Get author name (username or nickname)
        author = message.author.display_name
        
        # Get message content (strip extra whitespace)
        content = message.content.strip()
        
        # Handle empty messages (e.g., only attachments/embeds)
        if not content:
            if message.attachments:
                content = f"[Attachment: {message.attachments[0].filename}]"
            elif message.embeds:
                content = "[Embed]"
            else:
                content = "[Empty message]"
        
        messages.append(f"{timestamp} - {author}:\n{content}\n")
    
    print(f'\n✓ Fetched {count} total messages')
    print(f'⏳ Writing to {OUTPUT_FILE}...')
    
    # Write to file
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(f"Discord Channel Export: #{channel.name}\n") # type: ignore
        f.write(f"Exported on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total messages: {count}\n")
        f.write("=" * 80 + "\n\n")
        
        for msg in messages:
            f.write(msg + "\n")
    
    print(f'✓ Export complete!')
    print(f'✓ File saved: {OUTPUT_FILE}')
    print(f'✓ Total messages exported: {count}')
    
    await client.close()

# Run the bot
client.run(BOT_TOKEN)