"""
Bot Mode for Discord Channel Exporter
Persistent bot with slash commands for on-demand exports
"""
import discord
from discord import app_commands
from discord.ext import commands
import sys
from pathlib import Path
from typing import Optional, List
import io
import zipfile
from datetime import datetime

from config import Config
from exporter_core import ChannelExporter


class ExporterBot(commands.Bot):
    """Discord bot for exporting channels via slash commands"""
    
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.messages = True
        intents.guilds = True
        
        super().__init__(
            command_prefix='!',  # Prefix commands (not used, but required)
            intents=intents,
            help_command=None
        )
        
        self.exporter = ChannelExporter(self)
    
    async def setup_hook(self):
        """Called when bot is setting up"""
        # For testing: sync to specific guild for instant command availability
        # Replace YOUR_SERVER_ID with your actual server ID (right-click server → Copy Server ID)
        TEST_GUILD_ID = None  # Set to your server ID for instant testing, e.g., 1234567890

        if TEST_GUILD_ID:
            # Guild sync - commands appear instantly in the specified server
            guild = discord.Object(id=TEST_GUILD_ID)
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            print(f"✓ Slash commands synced to test server (ID: {TEST_GUILD_ID}) - commands available immediately!")
        else:
            # Global sync - commands appear in all servers but takes up to 1 hour
            await self.tree.sync()
            print("✓ Slash commands synced globally - may take up to 1 hour to appear")
    
    async def on_ready(self):
        """Called when bot is ready"""
        print(f'✓ Logged in as {self.user} (ID: {self.user.id})')
        print(f'✓ Bot is ready and listening for commands')
        print(f'✓ In {len(self.guilds)} server(s)')


# Create bot instance
bot = ExporterBot()


@bot.tree.command(name="export-channel", description="Export a single channel's messages")
@app_commands.describe(
    channel="The channel to export",
    format="Export format (text or markdown)"
)
@app_commands.choices(format=[
    app_commands.Choice(name="Plain Text", value="text"),
    app_commands.Choice(name="Markdown", value="markdown")
])
async def export_channel(
    interaction: discord.Interaction,
    channel: discord.TextChannel,
    format: app_commands.Choice[str] = None
):
    """Export a single channel"""
    await interaction.response.defer(ephemeral=True, thinking=True)
    
    format_type = format.value if format else 'markdown'
    
    try:
        # Create temporary output directory
        output_dir = Config.DEFAULT_OUTPUT_DIR / f"temp_{interaction.user.id}"
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Progress updates
        status_msg = await interaction.followup.send(
            f"⏳ Exporting #{channel.name}...",
            ephemeral=True
        )
        
        # Export the channel
        files = await bot.exporter.export_channel(
            channel_id=channel.id,
            output_dir=output_dir,
            format_type=format_type,
            progress_callback=None  # Can't easily update in slash commands
        )
        
        # Send files via DM
        await send_files_to_user(interaction.user, files, channel.name)
        
        # Clean up temp files
        for file_path in files:
            file_path.unlink()
        output_dir.rmdir()
        
        await interaction.followup.send(
            f"✓ Export complete! Check your DMs for the file(s).",
            ephemeral=True
        )
    
    except Exception as e:
        await interaction.followup.send(
            f"❌ Error: {str(e)}",
            ephemeral=True
        )


@bot.tree.command(name="export-channels", description="Export multiple specific channels")
@app_commands.describe(
    channel_ids="Comma-separated channel IDs (e.g., 123456789,987654321)",
    format="Export format (text or markdown)"
)
@app_commands.choices(format=[
    app_commands.Choice(name="Plain Text", value="text"),
    app_commands.Choice(name="Markdown", value="markdown")
])
async def export_channels(
    interaction: discord.Interaction,
    channel_ids: str,
    format: app_commands.Choice[str] = None
):
    """Export multiple specific channels"""
    await interaction.response.defer(ephemeral=True, thinking=True)

    format_type = format.value if format else 'markdown'

    try:
        # Parse channel IDs
        try:
            parsed_ids = [int(x.strip()) for x in channel_ids.split(',')]
        except ValueError:
            await interaction.followup.send(
                "❌ Invalid channel IDs. Please provide comma-separated numbers (e.g., 123456789,987654321)",
                ephemeral=True
            )
            return

        if not parsed_ids:
            await interaction.followup.send(
                "❌ No channel IDs provided.",
                ephemeral=True
            )
            return

        # Create temporary output directory
        output_dir = Config.DEFAULT_OUTPUT_DIR / f"temp_{interaction.user.id}"
        output_dir.mkdir(parents=True, exist_ok=True)

        await interaction.followup.send(
            f"⏳ Exporting {len(parsed_ids)} channel(s)...\nThis may take a while!",
            ephemeral=True
        )

        # Export the channels
        files = await bot.exporter.export_multiple_channels(
            channel_ids=parsed_ids,
            output_dir=output_dir,
            format_type=format_type,
            progress_callback=None
        )

        # Send files via DM
        await send_files_to_user(interaction.user, files, f"{len(parsed_ids)}_channels")

        # Clean up temp files
        for file_path in files:
            file_path.unlink()
        output_dir.rmdir()

        await interaction.followup.send(
            f"✓ Export complete! Exported {len(parsed_ids)} channel(s). Check your DMs!",
            ephemeral=True
        )

    except Exception as e:
        await interaction.followup.send(
            f"❌ Error: {str(e)}",
            ephemeral=True
        )


@bot.tree.command(name="export-server", description="Export all channels in this server")
@app_commands.describe(
    format="Export format (text or markdown)"
)
@app_commands.choices(format=[
    app_commands.Choice(name="Plain Text", value="text"),
    app_commands.Choice(name="Markdown", value="markdown")
])
async def export_server(
    interaction: discord.Interaction,
    format: app_commands.Choice[str] = None
):
    """Export entire server"""
    await interaction.response.defer(ephemeral=True, thinking=True)

    format_type = format.value if format else 'markdown'

    try:
        # Create temporary output directory
        output_dir = Config.DEFAULT_OUTPUT_DIR / f"temp_{interaction.user.id}"
        output_dir.mkdir(parents=True, exist_ok=True)

        await interaction.followup.send(
            f"⏳ Exporting all channels in {interaction.guild.name}...\nThis may take a while!",
            ephemeral=True
        )

        # Export the server
        files = await bot.exporter.export_server(
            guild_id=interaction.guild.id,
            output_dir=output_dir,
            format_type=format_type,
            progress_callback=None
        )

        # Send files via DM
        await send_files_to_user(interaction.user, files, interaction.guild.name)

        # Clean up temp files
        for file_path in files:
            file_path.unlink()
        output_dir.rmdir()

        await interaction.followup.send(
            f"✓ Export complete! Exported {len(files)} channel(s). Check your DMs!",
            ephemeral=True
        )

    except Exception as e:
        await interaction.followup.send(
            f"❌ Error: {str(e)}",
            ephemeral=True
        )


async def send_files_to_user(user: discord.User, file_paths: List[Path], context_name: str):
    """Send export files to user via DM

    If multiple files are provided, they will be zipped together.
    If only one file is provided, it will be sent as-is.
    """
    try:
        # Try to send DM
        dm_channel = await user.create_dm()

        await dm_channel.send(
            f"📦 **Export Complete: {context_name}**\n"
            f"Here are your exported file(s):"
        )

        # If multiple files, zip them together
        if len(file_paths) > 1:
            # Create a safe filename for the zip
            safe_name = "".join(c for c in context_name if c.isalnum() or c in (' ', '-', '_')).strip()
            safe_name = safe_name.replace(' ', '_')
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            zip_filename = f"{safe_name}_export_{timestamp}.zip"
            zip_path = file_paths[0].parent / zip_filename

            # Create zip file
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for file_path in file_paths:
                    zipf.write(file_path, file_path.name)

            # Send the zip file
            with open(zip_path, 'rb') as f:
                discord_file = discord.File(f, filename=zip_filename)
                await dm_channel.send(
                    f"📁 Sending {len(file_paths)} file(s) as a zip archive...",
                    file=discord_file
                )

            # Clean up zip file
            zip_path.unlink()
        else:
            # Single file - send as-is
            for file_path in file_paths:
                with open(file_path, 'rb') as f:
                    discord_file = discord.File(f, filename=file_path.name)
                    await dm_channel.send(file=discord_file)

        await dm_channel.send("✓ All files sent!")

    except discord.Forbidden:
        raise Exception(
            "Could not send DM. Please enable DMs from server members in your privacy settings."
        )


@bot.tree.command(name="export-help", description="Show help for export commands")
async def export_help(interaction: discord.Interaction):
    """Show help information"""
    help_text = """
# Discord Channel Exporter - Help

## Available Commands

### `/export-channel`
Export a single channel's messages to a file.
- **channel**: Select the channel to export
- **format**: Choose text or markdown format

### `/export-channels`
Export multiple specific channels by their IDs.
- **channel_ids**: Comma-separated channel IDs (e.g., 123456789,987654321)
- **format**: Choose text or markdown format
- **Tip**: Right-click a channel → Copy Channel ID (requires Developer Mode)

### `/export-server`
Export all text channels in the current server.
- **format**: Choose text or markdown format

### `/export-help`
Show this help message.

## Notes
- Exports are sent to you via DM
- Large channels may be split into multiple files (20MB limit)
- Files are named: `ChannelName.txt` or `ChannelName_2.txt` for split files
- **Single file exports**: Sent as individual files
- **Multiple file exports**: Automatically zipped for convenience
- Make sure you have DMs enabled from server members

## How to Get Channel IDs
1. Enable Developer Mode: User Settings → Advanced → Developer Mode
2. Right-click any channel → Copy Channel ID
3. Paste IDs into `/export-channels` command (comma-separated)

## Permissions Required
The bot needs:
- Read Message History
- View Channels
- Send Messages (for DMs)
    """
    
    await interaction.response.send_message(help_text, ephemeral=True)


def main():
    """Main entry point"""
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        sys.exit(1)
    
    # Ensure output directory exists
    Config.ensure_output_dir()
    
    print("🚀 Starting Discord Exporter (Bot Mode)...")
    print("📝 Use /export-channel or /export-server in Discord")
    print("💡 Use /export-help for more information")
    print()
    
    # Run the bot
    bot.run(Config.BOT_TOKEN)


if __name__ == '__main__':
    main()

