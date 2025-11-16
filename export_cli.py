"""
CLI Mode for Discord Channel Exporter
One-time script execution with command-line arguments
"""
import discord
import argparse
import sys
from pathlib import Path
from typing import List

from config import Config
from exporter_core import ChannelExporter


class CLIExporter:
    """Command-line interface for Discord exporter"""

    def __init__(self):
        self.client: discord.Client
        self.exporter: ChannelExporter
        self.args: argparse.Namespace
    
    def parse_arguments(self) -> argparse.Namespace:
        """Parse command-line arguments"""
        parser = argparse.ArgumentParser(
            description='Export Discord channel messages to files',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  # Export single channel
  python export_cli.py --channel 1234567890
  
  # Export multiple channels
  python export_cli.py --channels 111,222,333
  
  # Export entire server
  python export_cli.py --server 9876543210
  
  # Export with markdown format
  python export_cli.py --channel 1234567890 --format markdown
  
  # Interactive mode
  python export_cli.py --interactive
            """
        )
        
        # Mode selection (mutually exclusive)
        mode_group = parser.add_mutually_exclusive_group(required=True)
        mode_group.add_argument(
            '--channel',
            type=int,
            help='Export a single channel by ID'
        )
        mode_group.add_argument(
            '--channels',
            type=str,
            help='Export multiple channels (comma-separated IDs)'
        )
        mode_group.add_argument(
            '--server',
            type=int,
            help='Export all text channels in a server by server ID'
        )
        mode_group.add_argument(
            '--interactive',
            action='store_true',
            help='Interactive mode: select channels from a list'
        )
        
        # Options
        parser.add_argument(
            '--format',
            choices=['text', 'txt', 'markdown', 'md'],
            default=Config.DEFAULT_FORMAT,
            help=f'Export format (default: {Config.DEFAULT_FORMAT})'
        )
        parser.add_argument(
            '--output',
            type=Path,
            default=Config.DEFAULT_OUTPUT_DIR,
            help=f'Output directory (default: {Config.DEFAULT_OUTPUT_DIR})'
        )
        
        return parser.parse_args()
    
    async def run_interactive(self):
        """Interactive mode: let user select channels"""
        print("\n=== Interactive Channel Selection ===\n")
        
        # Get all guilds the bot has access to
        guilds = self.client.guilds
        
        if not guilds:
            print("❌ Bot is not in any servers!")
            return
        
        # Select guild
        print("Available servers:")
        for i, guild in enumerate(guilds, 1):
            print(f"  {i}. {guild.name} (ID: {guild.id})")
        
        guild_choice = int(input("\nSelect server number: ")) - 1
        selected_guild = guilds[guild_choice]
        
        # Get text channels
        text_channels = [ch for ch in selected_guild.channels if isinstance(ch, discord.TextChannel)]
        
        print(f"\nAvailable channels in {selected_guild.name}:")
        for i, channel in enumerate(text_channels, 1):
            print(f"  {i}. #{channel.name} (ID: {channel.id})")
        
        print("\nEnter channel numbers to export (comma-separated, or 'all'):")
        selection = input("> ").strip()
        
        if selection.lower() == 'all':
            channel_ids = [ch.id for ch in text_channels]
        else:
            indices = [int(x.strip()) - 1 for x in selection.split(',')]
            channel_ids = [text_channels[i].id for i in indices]
        
        # Export selected channels
        await self.export_channels(channel_ids)
    
    async def export_channels(self, channel_ids: List[int]):
        """Export multiple channels"""
        files = await self.exporter.export_multiple_channels(
            channel_ids=channel_ids,
            output_dir=self.args.output,
            format_type=self.args.format,
            progress_callback=print
        )
        
        print(f"\n✓ Export complete!")
        print(f"✓ Created {len(files)} file(s):")
        for file_path in files:
            print(f"  - {file_path}")
    
    async def on_ready(self):
        """Called when bot is ready"""
        print(f'✓ Logged in as {self.client.user}')
        
        try:
            if self.args.interactive:
                await self.run_interactive()
            
            elif self.args.channel:
                print(f'✓ Exporting channel ID: {self.args.channel}')
                files = await self.exporter.export_channel(
                    channel_id=self.args.channel,
                    output_dir=self.args.output,
                    format_type=self.args.format,
                    progress_callback=print
                )
                print(f"\n✓ Export complete! Created {len(files)} file(s):")
                for file_path in files:
                    print(f"  - {file_path}")
            
            elif self.args.channels:
                channel_ids = [int(x.strip()) for x in self.args.channels.split(',')]
                print(f'✓ Exporting {len(channel_ids)} channels')
                await self.export_channels(channel_ids)
            
            elif self.args.server:
                print(f'✓ Exporting server ID: {self.args.server}')
                files = await self.exporter.export_server(
                    guild_id=self.args.server,
                    output_dir=self.args.output,
                    format_type=self.args.format,
                    progress_callback=print
                )
                print(f"\n✓ Export complete! Created {len(files)} file(s):")
                for file_path in files:
                    print(f"  - {file_path}")
        
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()
        
        finally:
            await self.client.close()
    
    def run(self):
        """Main entry point"""
        # Validate configuration
        try:
            Config.validate()
        except ValueError as e:
            print(f"❌ Configuration Error: {e}")
            sys.exit(1)
        
        # Parse arguments
        self.args = self.parse_arguments()
        
        # Ensure output directory exists
        self.args.output.mkdir(parents=True, exist_ok=True)
        
        # Create Discord client
        intents = discord.Intents.default()
        intents.message_content = True
        intents.messages = True
        intents.guilds = True
        
        self.client = discord.Client(intents=intents)
        self.exporter = ChannelExporter(self.client)

        # Set up event handler - this wraps our on_ready method
        cli_instance = self

        @self.client.event
        async def on_ready():
            await cli_instance.on_ready()

        # Run the bot
        print("🚀 Starting Discord Exporter (CLI Mode)...")

        # Ensure token is available
        if not Config.BOT_TOKEN:
            print("❌ Bot token is not configured!")
            sys.exit(1)

        self.client.run(Config.BOT_TOKEN)


if __name__ == '__main__':
    cli = CLIExporter()
    cli.run()

