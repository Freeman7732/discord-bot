
import re
import os
import discord
from datetime import date,datetime
from typing import Optional
from discord.ext import commands
PREFIX='-'
client = commands.Bot(command_prefix=PREFIX)
client.remove_command('help')
@client.event
async def on_ready():
    print('BOT launched')
@client.command()
async def role(ctx,role:discord.Role):
    await ctx.message.delete()
    print(role.mention)
"""
import random
i='ABCDEFGHIKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz123456789'
i2=''
for some in random.sample(i,9):
    i2+=some
print(i2)
"""
client.run(os.getenv("DISCORD_TOKEN"))