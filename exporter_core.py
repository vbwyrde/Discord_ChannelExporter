"""
Core Discord message exporter functionality
Shared between CLI and Bot modes
"""
import discord
from datetime import datetime
from typing import List, Optional, Callable
from pathlib import Path
from config import Config


class MessageData:
    """Container for message data"""
    def __init__(self, message: discord.Message):
        self.timestamp = message.created_at
        self.author = message.author.display_name
        self.author_id = message.author.id
        self.content = message.content.strip()
        self.attachments = [att.filename for att in message.attachments]
        self.embeds = len(message.embeds)
        self.message_id = message.id
        
        # Handle empty messages
        if not self.content:
            if self.attachments:
                self.content = f"[Attachment: {self.attachments[0]}]"
            elif self.embeds:
                self.content = "[Embed]"
            else:
                self.content = "[Empty message]"


class ChannelExporter:
    """Handles exporting messages from Discord channels"""
    
    def __init__(self, client: discord.Client):
        self.client = client
        self.config = Config
    
    async def fetch_channel_messages(
        self, 
        channel: discord.TextChannel,
        progress_callback: Optional[Callable[[int], None]] = None
    ) -> List[MessageData]:
        """
        Fetch all messages from a channel
        
        Args:
            channel: Discord channel to export
            progress_callback: Optional callback function called with message count
            
        Returns:
            List of MessageData objects
        """
        messages = []
        count = 0
        
        async for message in channel.history(limit=None, oldest_first=True):
            count += 1
            messages.append(MessageData(message))
            
            if progress_callback and count % self.config.MESSAGES_PER_PROGRESS_UPDATE == 0:
                progress_callback(count)
        
        return messages
    
    async def export_channel(
        self,
        channel_id: int,
        output_dir: Path,
        format_type: str = 'markdown',
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> List[Path]:
        """
        Export a single channel to file(s)
        
        Args:
            channel_id: Discord channel ID
            output_dir: Directory to save exports
            format_type: Export format ('text' or 'markdown')
            progress_callback: Optional callback for progress updates
            
        Returns:
            List of file paths created
        """
        def log(msg: str):
            if progress_callback:
                progress_callback(msg)
        
        # Get channel
        channel = self.client.get_channel(channel_id)
        if not channel:
            raise ValueError(f"Could not find channel with ID {channel_id}")
        
        if not isinstance(channel, discord.TextChannel):
            raise ValueError(f"Channel {channel_id} is not a text channel")
        
        log(f"✓ Found channel: #{channel.name}")
        log("⏳ Fetching messages...")
        
        # Fetch messages
        messages = await self.fetch_channel_messages(
            channel,
            progress_callback=lambda count: log(f"   Fetched {count} messages...")
        )
        
        log(f"✓ Fetched {len(messages)} total messages")
        
        # Format and write
        from formatters import get_formatter
        formatter = get_formatter(format_type)
        
        files_created = formatter.write_export(
            channel_name=channel.name,
            messages=messages,
            output_dir=output_dir,
            max_file_size=self.config.MAX_FILE_SIZE
        )
        
        return files_created
    
    async def export_multiple_channels(
        self,
        channel_ids: List[int],
        output_dir: Path,
        format_type: str = 'markdown',
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> List[Path]:
        """Export multiple channels"""
        all_files = []
        
        for i, channel_id in enumerate(channel_ids, 1):
            if progress_callback:
                progress_callback(f"\n=== Exporting channel {i}/{len(channel_ids)} ===")
            
            files = await self.export_channel(
                channel_id, output_dir, format_type, progress_callback
            )
            all_files.extend(files)
        
        return all_files
    
    async def export_server(
        self,
        guild_id: int,
        output_dir: Path,
        format_type: str = 'markdown',
        progress_callback: Optional[Callable[[str], None]] = None
    ) -> List[Path]:
        """Export all text channels in a server"""
        guild = self.client.get_guild(guild_id)
        if not guild:
            raise ValueError(f"Could not find server with ID {guild_id}")
        
        # Get all text channels
        text_channels = [ch for ch in guild.channels if isinstance(ch, discord.TextChannel)]
        channel_ids = [ch.id for ch in text_channels]
        
        if progress_callback:
            progress_callback(f"✓ Found {len(channel_ids)} text channels in server: {guild.name}")
        
        return await self.export_multiple_channels(
            channel_ids, output_dir, format_type, progress_callback
        )

