"""
Export formatters for different output formats
Supports: plain text, markdown
"""
from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path
from typing import List
import os


class ExportFormatter(ABC):
    """Base class for export formatters"""
    
    @abstractmethod
    def format_message(self, msg) -> str:
        """Format a single message"""
        pass
    
    @abstractmethod
    def format_header(self, channel_name: str, message_count: int, file_number: int = 1) -> str:
        """Format the file header"""
        pass
    
    @abstractmethod
    def get_file_extension(self) -> str:
        """Get the file extension for this format"""
        pass
    
    def write_export(
        self,
        channel_name: str,
        messages: List,
        output_dir: Path,
        max_file_size: int
    ) -> List[Path]:
        """
        Write messages to file(s), splitting if necessary
        
        Args:
            channel_name: Name of the channel
            messages: List of MessageData objects
            output_dir: Directory to save files
            max_file_size: Maximum file size in bytes
            
        Returns:
            List of created file paths
        """
        output_dir.mkdir(parents=True, exist_ok=True)
        
        files_created = []
        current_file_number = 1
        current_content = []
        current_size = 0
        
        # Format all messages first
        formatted_messages = [self.format_message(msg) for msg in messages]
        
        for formatted_msg in formatted_messages:
            msg_size = len(formatted_msg.encode('utf-8'))
            
            # Check if adding this message would exceed the limit
            if current_size + msg_size > max_file_size and current_content:
                # Write current file
                file_path = self._write_file(
                    channel_name, current_content, output_dir,
                    len(messages), current_file_number
                )
                files_created.append(file_path)
                
                # Start new file
                current_file_number += 1
                current_content = []
                current_size = 0
            
            current_content.append(formatted_msg)
            current_size += msg_size
        
        # Write remaining content
        if current_content:
            file_path = self._write_file(
                channel_name, current_content, output_dir,
                len(messages), current_file_number
            )
            files_created.append(file_path)
        
        return files_created
    
    def _write_file(
        self,
        channel_name: str,
        messages: List[str],
        output_dir: Path,
        total_message_count: int,
        file_number: int
    ) -> Path:
        """Write a single file"""
        # Generate filename
        safe_channel_name = "".join(c for c in channel_name if c.isalnum() or c in (' ', '-', '_')).strip()
        safe_channel_name = safe_channel_name.replace(' ', '_')
        
        if file_number == 1:
            filename = f"{safe_channel_name}.{self.get_file_extension()}"
        else:
            filename = f"{safe_channel_name}_{file_number}.{self.get_file_extension()}"
        
        file_path = output_dir / filename
        
        # Write file
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(self.format_header(channel_name, total_message_count, file_number))
            f.write('\n'.join(messages))
        
        return file_path


class TextFormatter(ExportFormatter):
    """Plain text formatter"""
    
    def format_message(self, msg) -> str:
        timestamp = msg.timestamp.strftime('%A, %B %d, %Y at %I:%M %p')
        return f"{timestamp} - {msg.author}:\n{msg.content}\n"
    
    def format_header(self, channel_name: str, message_count: int, file_number: int = 1) -> str:
        header = f"Discord Channel Export: #{channel_name}\n"
        header += f"Exported on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        header += f"Total messages: {message_count}\n"
        
        if file_number > 1:
            header += f"File part: {file_number}\n"
        
        header += "=" * 80 + "\n\n"
        return header
    
    def get_file_extension(self) -> str:
        return "txt"


class MarkdownFormatter(ExportFormatter):
    """Markdown formatter"""
    
    def format_message(self, msg) -> str:
        timestamp = msg.timestamp.strftime('%A, %B %d, %Y at %I:%M %p')
        
        # Escape markdown special characters in content
        content = msg.content
        
        # Format as markdown
        output = f"### {timestamp}\n"
        output += f"**{msg.author}**\n\n"
        output += f"{content}\n\n"
        output += "---\n\n"
        
        return output
    
    def format_header(self, channel_name: str, message_count: int, file_number: int = 1) -> str:
        header = f"# Discord Channel Export: #{channel_name}\n\n"
        header += f"**Exported on:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  \n"
        header += f"**Total messages:** {message_count}  \n"
        
        if file_number > 1:
            header += f"**File part:** {file_number}  \n"
        
        header += "\n---\n\n"
        return header
    
    def get_file_extension(self) -> str:
        return "md"


def get_formatter(format_type: str) -> ExportFormatter:
    """Factory function to get the appropriate formatter"""
    formatters = {
        'text': TextFormatter(),
        'txt': TextFormatter(),
        'markdown': MarkdownFormatter(),
        'md': MarkdownFormatter(),
    }
    
    formatter = formatters.get(format_type.lower())
    if not formatter:
        raise ValueError(f"Unknown format type: {format_type}. Supported: {list(formatters.keys())}")
    
    return formatter

