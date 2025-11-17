"""
Puns Cog - Main feature for delivering puns
"""

import discord
from discord import app_commands as slash_commands
from discord.ext import commands, tasks
import random
import os
from openai import AsyncOpenAI
from datetime import time
from typing import Any, Optional
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config_manager import ConfigManager


class Puns(commands.Cog):
    """Cog for pun-related commands"""
    
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.config = ConfigManager()
        self.openai_client = AsyncOpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        # Load from persistent config first, fallback to env vars
        config_channel = self.config.get('daily_pun_channel_id')
        if config_channel:
            self.daily_pun_channel_id = int(config_channel)
        else:
            self.daily_pun_channel_id = int(os.getenv('DAILY_PUN_CHANNEL_ID', 0))
        
        self.daily_pun_time = self.config.get('daily_pun_time', os.getenv('DAILY_PUN_TIME', '09:00'))
        self.puns = [
            "I'm reading a book about anti-gravity. It's impossible to put down!",
            "Why don't scientists trust atoms? Because they make up everything!",
            "I used to be a banker, but I lost interest.",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "I'm on a seafood diet. I see food and I eat it!",
            "What do you call a fake noodle? An impasta!",
            "Why don't eggs tell jokes? They'd crack up!",
            "I would avoid the sushi if I was you. It's a little fishy!",
            "Want to hear a joke about construction? I'm still working on it!",
            "Did you hear about the mathematician who's afraid of negative numbers? He'll stop at nothing to avoid them!",
        ]
        
        # Start daily pun task if channel ID is configured
        if self.daily_pun_channel_id:
            self.daily_pun_task.start()
    
    async def cog_unload(self):
        """Stop tasks when cog is unloaded"""
        self.daily_pun_task.cancel()
    
    async def generate_pun_with_ai(self, prompt: str) -> Optional[str]:
        """Generate a pun using OpenAI based on user prompt"""
        try:
            response = await self.openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a witty pun master. Generate clever, family-friendly puns based on the user's prompt. Keep puns concise (1-2 sentences)."},
                    {"role": "user", "content": f"Create a pun about: {prompt}"}
                ],
                max_tokens=150,
                temperature=0.9
            )
            content = response.choices[0].message.content
            return content.strip() if content else None
        except Exception as e:
            print(f"Error generating pun: {e}")
            return None
    
    @commands.command(name='pun')
    async def pun(self, ctx: Any):
        """Get a random pun"""
        pun = await self.generate_pun_with_ai("Generate a clever, family-friendly pun.")
        embed = discord.Embed(
            title="🎭 Here's a pun for you!",
            description=pun,
            color=discord.Color.blue()
        )
        await ctx.send(embed=embed)
    
    @slash_commands.command(name='pun', description='Get a random pun')
    async def pun_slash(self, interaction: discord.Interaction):
        """Slash command version of pun"""
        pun = await self.generate_pun_with_ai("Generate a clever, family-friendly pun.")
        embed = discord.Embed(
            title="🎭 Here's a pun for you!",
            description=pun,
            color=discord.Color.blue()
        )
        await interaction.response.send_message(embed=embed)
    
    @commands.command(name='makepun')
    async def make_pun(self, ctx: Any, *, prompt: str):
        """Generate a custom pun using AI based on your prompt"""
        async with ctx.typing():
            pun = await self.generate_pun_with_ai(prompt)
            
            if pun:
                embed = discord.Embed(
                    title="🎭 Custom Pun Generated!",
                    description=pun,
                    color=discord.Color.green()
                )
                embed.set_footer(text=f"Requested by {ctx.author.display_name}")
                await ctx.send(embed=embed)
            else:
                await ctx.send("❌ Sorry, I couldn't generate a pun right now. Please try again later!")
    
    @slash_commands.command(name='makepun', description='Generate a custom pun with AI')
    @slash_commands.describe(prompt='What should the pun be about?')
    async def make_pun_slash(self, interaction: discord.Interaction, prompt: str):
        """Slash command to generate custom pun"""
        await interaction.response.defer()
        
        pun = await self.generate_pun_with_ai(prompt)
        
        if pun:
            embed = discord.Embed(
                title="🎭 Custom Pun Generated!",
                description=pun,
                color=discord.Color.green()
            )
            embed.set_footer(text=f"Requested by {interaction.user.display_name}")
            await interaction.followup.send(embed=embed)
        else:
            await interaction.followup.send("❌ Sorry, I couldn't generate a pun right now. Please try again later!")
    
    @tasks.loop(time=time(hour=9, minute=0))
    async def daily_pun_task(self):
        """Post a daily pun at the configured time"""
        if not self.daily_pun_channel_id:
            return
        
        channel = self.bot.get_channel(self.daily_pun_channel_id)
        if not channel:
            print(f"Daily pun channel {self.daily_pun_channel_id} not found")
            return
        
        # Generate a random daily pun topic
        topics = [
            "coffee", "Monday", "work", "programming", "cats", "dogs", 
            "weather", "food", "technology", "books", "music", "sports"
        ]
        topic = random.choice(topics)
        
        pun = await self.generate_pun_with_ai(f"daily {topic}")
        
        if pun:
            embed = discord.Embed(
                title="☀️ Daily Pun of the Day!",
                description=pun,
                color=discord.Color.gold()
            )
            embed.set_footer(text="Have a pun-derful day!")
            if isinstance(channel, discord.TextChannel):
                await channel.send(embed=embed)
        else:
            # Fallback to random preset pun
            pun = random.choice(self.puns)
            embed = discord.Embed(
                title="☀️ Daily Pun of the Day!",
                description=pun,
                color=discord.Color.gold()
            )
            embed.set_footer(text="Have a pun-derful day!")
            if isinstance(channel, discord.TextChannel):
                await channel.send(embed=embed)
    
    @daily_pun_task.before_loop
    async def before_daily_pun(self):
        """Wait until bot is ready before starting daily pun task"""
        await self.bot.wait_until_ready()
    
    @commands.command(name='setpunchannel')
    @commands.has_permissions(administrator=True)
    async def set_pun_channel(self, ctx: Any, channel: discord.TextChannel):
        """Set the channel for daily puns (Admin only)"""
        self.daily_pun_channel_id = channel.id
        self.config.set('daily_pun_channel_id', channel.id)
        
        # Start the task if it's not already running
        if not self.daily_pun_task.is_running():
            self.daily_pun_task.start()
        
        embed = discord.Embed(
            title="✅ Daily Pun Channel Set!",
            description=f"Daily puns will now be posted to {channel.mention} at {self.daily_pun_time}",
            color=discord.Color.green()
        )
        await ctx.send(embed=embed)
    
    @set_pun_channel.error
    async def set_pun_channel_error(self, ctx: Any, error: Any):
        """Handle errors for set_pun_channel command"""
        if isinstance(error, commands.MissingPermissions):
            await ctx.send("❌ You need Administrator permissions to set the daily pun channel!")
        elif isinstance(error, commands.BadArgument):
            await ctx.send("❌ Please mention a valid text channel. Example: `;setpunchannel #general`")
    
    @slash_commands.command(name='setpunchannel', description='Set the channel for daily puns (Admin only)')
    @slash_commands.describe(channel='The text channel where daily puns will be posted')
    @slash_commands.default_permissions(administrator=True)
    async def set_pun_channel_slash(self, interaction: discord.Interaction, channel: discord.TextChannel):
        """Slash command to set daily pun channel"""
        self.daily_pun_channel_id = channel.id
        self.config.set('daily_pun_channel_id', channel.id)
        
        # Start the task if it's not already running
        if not self.daily_pun_task.is_running():
            self.daily_pun_task.start()
        
        embed = discord.Embed(
            title="✅ Daily Pun Channel Set!",
            description=f"Daily puns will now be posted to {channel.mention} at {self.daily_pun_time}",
            color=discord.Color.green()
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot):
    """Setup function to add this cog to the bot"""
    await bot.add_cog(Puns(bot))
