import discord
import os
import re
import json
import asyncio
from datetime import datetime
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)
ROLES={
    '🐍':661254521393250363,
    '🤔':670337311602638914,
    '🤠':690187973878349899,
    '👍':692671316532265030,
    '📰':703845094922649661,
    '🐸':707666344816148501
}

class private(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command()
    @commands.has_role(702847035153317918)
    async def reaction_checker(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        if ctx.guild.id==655019462080069642:
            emb = discord.Embed(
                colour=discord.Color.purple(),
                description=(
                    '🐍 - Лесная возня\n\n'
                    '🤔 - Угадай-ка\n\n'
                    '🤠 - Крестики-нолики'
                )
            )
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
            channel=self.client.get_channel(661255191051501568)
            message=await channel.send(embed=emb)
            emb1 = discord.Embed(
                title='📰**Для ивентов!**',
                colour=discord.Color.red(),
                description=(
                    '**Чтобы не отвлекать людей, которые не хотят участвовать в ивентах. Мы \n'
                    'сделали вот такую штучку. Нажмите на реакцию и вы будете получать пинг \n'
                    'на ивент, а если не хотите, тогда не нажимайте. В ивентах различные призы.\n'
                    'Также и рулетки.**\n\n\n'
                    f'**Нажмите, чтобы получить роль -** {ctx.guild.get_role(692671316532265030).mention}'
                )
            )
            emb1.set_footer(text='Администрация ХК',icon_url=ctx.guild.icon_url)
            channel1=self.client.get_channel(655085980201648168)
            message1 = await channel1.send(embed=emb1)
            await message.add_reaction('🐍')
            await message.add_reaction('🤔')
            await message.add_reaction('🤠')
            await message1.add_reaction('👍')
            @commands.Cog.listener()
            async def on_raw_reaction_add(payload):
                user = self.client.get_user(payload.user_id)
                guild = self.client.get_guild(payload.guild_id)
                if payload.message_id == message.id and not user.bot and str(payload.emoji) in ['🐍','🤔','🤠']:
                    emoji = str(payload.emoji)
                    role = guild.get_role(ROLES[emoji])
                    await user.add_roles(role)
                elif payload.message_id == message1.id and not user.bot and str(payload.emoji) == '👍':
                    emoji = str(payload.emoji)
                    role = guild.get_role(ROLES[emoji])
                    await user.add_roles(role)
            @commands.Cog.listener()
            async def on_raw_reaction_remove(payload):
                user = self.client.get_user(payload.user_id)
                guild = self.client.get_guild(payload.guild_id)
                if payload.message_id == message.id and not user.bot and str(payload.emoji) in ['🐍','🤔','🤠']:
                    emoji = str(payload.emoji)
                    role = guild.get_role(ROLES[emoji])
                    await user.remove_roles(role)      
                elif payload.message_id == message1.id and not user.bot and str(payload.emoji) == '👍':
                    emoji = str(payload.emoji)
                    role = guild.get_role(ROLES[emoji])
                    await user.remove_roles(role)
    @commands.command()
    @commands.has_role(707668253895557121)
    async def reaction_checker_2(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        if ctx.guild.id==707664443558985848:
            emb = discord.Embed(
                title=f'**Добро пожаловать на сервер {ctx.guild.name}**',
                colour=discord.Color.green(),
                description=(
                    '**Для того, чтобы начать, нажмите на реакцию ниже, чтобы выбрать вашу категорию.\n'
                    '🐸 - RU(вы русский)\n'
                    '??? - EU(you speak english)(coming soon)**'
                )
            )
            channel = self.client.get_channel(707665878967124110)
            message = await channel.send(content=f'{ctx.guild.default_role.mention}',embed=emb)
            await message.add_reaction('🐸')
            @commands.Cog.listener()
            async def on_raw_reaction_add(payload):
                user = self.client.get_user(payload.user_id)
                guild = self.client.get_guild(payload.guild_id)
                if payload.message_id == message.id and not user.bot and str(payload.emoji)=='🐸':
                    emoji = str(payload.emoji)
                    role = guild.get_role(ROLES[emoji])
                    await user.add_roles(role)
            @commands.Cog.listener()
            async def on_raw_reaction_remove(payload):
                user = self.client.get_user(payload.user_id)
                guild = self.client.get_guild(payload.guild_id)
                if payload.message_id == message.id and not user.bot and str(payload.emoji)=='🐸':
                    emoji = str(payload.emoji)
                    role = guild.get_role(ROLES[emoji])
                    await user.remove_roles(role)
def setup(client):
    client.add_cog(private(client))