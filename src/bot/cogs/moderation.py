#!/usr/local/bin/python
# coding: utf-8
import discord
import re
import json
import asyncio
from typing import Optional
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class Moderation(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['м','mute','m'])
    async def мут(self,ctx,member:discord.Member,duration:str,*,reason:Optional[str]):
        author = ctx.author
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if member!=author:
            if author.top_role>member.top_role:
                if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']!=0:
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                            if author.guild_permissions.kick_members==True:
                                muted_role_id=json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']
                                role=discord.utils.get(ctx.guild.roles,id=muted_role_id)
                                if role not in member.roles:
                                    emb=discord.Embed(colour=discord.Color.red())
                                    emb.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    emb1=discord.Embed(colour=discord.Color.red())
                                    emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    emb2=discord.Embed(
                                        colour=discord.Color.green(),
                                        description=(
                                            f'**Юзер:** {member.name} ({member.id})\n'
                                            '**Действие:** Анмут\n'
                                            '**Причина:** Автоматический анмут'
                                        )
                                    )
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    emb3=discord.Embed(
                                        colour=discord.Color.green(),
                                        description=(
                                            f'**Сервер:** {ctx.guild.name}\n'
                                            f'**Автор:** {author.mention}\n'
                                            '**Действие:** Анмут\n'
                                            '**Причина:** Автоматический анмут'
                                        )
                                    )
                                    emb3.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    results = re.findall(r'[a-z,A-Z,а-я, А-Я]+',duration.lower())
                                    results1 = re.findall(r'\d+',duration)
                                    if results in ['inf','навсегда','беск','infinity','infinite']:
                                        await member.add_roles(role)
                                        emb.description=(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                        emb1.description=(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                        await member.send(embed=emb1)
                                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                            await ctx.send(content=f'✅ {member.name} замутили навсегда',embed=emb)
                                        else:
                                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                            await channel.send(content=f'✅ {member.name} замутили навсегда',embed=emb)
                                    else:
                                        showing_time=1
                                        doing_time=1
                                        if results in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(content=f'✅ {member.name} замутили на {showing_time} секунд(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(content=f'✅ {member.name} замутили на {showing_time} секунд(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*60
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(content=f'✅ {member.name} замутили на {showing_time} минут(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(content=f'✅ {member.name} замутили на {showing_time} минут(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*3600
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                'Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(content=f'✅ {member.name} замутили на {showing_time} час(-а)(-ов)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(content=f'✅ {member.name} замутили на {showing_time} час(-а)(-ов)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['д'],['дней'],['день'],['day'],['days'],['d']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*86400
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} день/дня(-ей)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} день/дня(-ей)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['нед'],['недель'],['weeks'],['week'],['неделя'],['w']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*604800
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} недель(-ю)(-и)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} недель(-ю)(-и)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['мес'],['месяц'],['месяцев'],['month'],['months'],['mon'],['mth']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*2419200
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} месяц(-а)(-ев)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} месяц(-а)(-ев)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['лет'],['год'],['year'],['years'],['y'],['г']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*29030400
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} год(-а)(-лет)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} год(-а)(-лет)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        else:
                                            emb=discord.Embed(
                                                colour=discord.Colour.red(),
                                                description=f'❌ **{duration.lower()} не имеет единиц измерения времени**'
                                            )
                                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                            await ctx.send(embed=emb,delete_after=10.0)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ **{member.mention} уже замьючен**'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or author.guild_permissions.kick_members==True:
                                muted_role_id=json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']
                                role=discord.utils.get(ctx.guild.roles,id=muted_role_id)
                                if role not in member.roles:
                                    emb=discord.Embed(colour=discord.Color.red())
                                    emb.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    emb1=discord.Embed(colour=discord.Color.red())
                                    emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    emb2=discord.Embed(
                                        colour=discord.Color.green(),
                                        description=(
                                            f'**Юзер:** {member.name} ({member.id})\n'
                                            '**Действие:** Анмут\n'
                                            '**Причина:** Автоматический анмут'
                                        )
                                    )
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    emb3=discord.Embed(
                                        colour=discord.Color.green(),
                                        description=(
                                            f'**Сервер:** {ctx.guild.name}\n'
                                            f'**Автор:** {author.mention}\n'
                                            '**Действие:** Анмут\n'
                                            '**Причина:** Автоматический анмут'
                                        )
                                    )
                                    emb3.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    results = re.findall(r'[a-z,A-Z,а-я, А-Я]+',duration.lower())
                                    results1 = re.findall(r'\d+',duration)
                                    if results in ['inf','навсегда','беск','infinity','infinite']:
                                        await member.add_roles(role)
                                        emb.description=(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                        emb1.description=(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                        await member.send(embed=emb1)
                                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                            await ctx.send(content=f'✅ {member.name} замутили навсегда',embed=emb)
                                        else:
                                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                            await channel.send(content=f'✅ {member.name} замутили навсегда',embed=emb)
                                    else:
                                        showing_time=1
                                        doing_time=1
                                        if results in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(content=f'✅ {member.name} замутили на {showing_time} секунд(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(content=f'✅ {member.name} замутили на {showing_time} секунд(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*60
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(content=f'✅ {member.name} замутили на {showing_time} минут(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(content=f'✅ {member.name} замутили на {showing_time} минут(-у)(-ы)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*3600
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                'Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(content=f'✅ {member.name} замутили на {showing_time} час(-а)(-ов)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(content=f'✅ {member.name} замутили на {showing_time} час(-а)(-ов)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['д'],['дней'],['день'],['day'],['days'],['d']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*86400
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} день/дня(-ей)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} день/дня(-ей)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['нед'],['недель'],['weeks'],['week'],['неделя'],['w']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*604800
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} недель(-ю)(-и)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} недель(-ю)(-и)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['мес'],['месяц'],['месяцев'],['month'],['months'],['mon'],['mth']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*2419200
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} месяц(-а)(-ев)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} месяц(-а)(-ев)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                        elif results in [['лет'],['год'],['year'],['years'],['y'],['г']]:
                                            await member.add_roles(role)
                                            for i in results1:
                                                showing_time*=int(i)
                                                doing_time*=int(i)*29030400
                                            emb.description=(
                                                f'**Юзер:** {member.name} ({member.id})\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            emb1.description=(
                                                f'**Сервер:** {ctx.guild.name}\n'
                                                f'**Автор:** {author.mention}\n'
                                                '**Действие:** Мут\n'
                                                f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                                f'**Причина:** {reason}'
                                            )
                                            await member.send(embed=emb1)
                                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                                await ctx.send(f'✅ {member.name} замутили на {showing_time} год(-а)(-лет)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    await ctx.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await ctx.send(embed=emb,delete_after=10.0)
                                            else:
                                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                await channel.send(f'✅ {member.name} замутили на {showing_time} год(-а)(-лет)',embed=emb)
                                                await asyncio.sleep(int(doing_time))
                                                if role in member.roles:
                                                    await member.remove_roles(role)
                                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                                    await channel.send(embed=emb2)
                                                    await member.send(embed=emb3)
                                                else:
                                                    emb=discord.Embed(
                                                        colour=discord.Colour.red(),
                                                        description=f'❌ {member.mention} **не замьючен**'
                                                    )
                                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                                    await channel.send(embed=emb,delete_after=10.0)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ **{member.mention} уже замьючен**'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право кикать участников**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **Роль мута не установлена**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Ваша роль недостаточно высока для мута данного человека**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            emb=discord.Embed(
                colour=discord.Colour.red(),
                description=f'❌ **Не пытайтесь замутить самого себя**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            await ctx.send(embed=emb,delete_after=10.0)
    @commands.command(aliases=['unmute'])
    async def анмут(self,ctx,member:discord.Member,reason:Optional[str]):
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']!=0:
                if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                    if ctx.author.guild_permissions.kick_members==True:
                        muted_role_id=json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']
                        role=discord.utils.get(ctx.guild.roles,id=muted_role_id)
                        if role in member.roles:
                            await member.remove_roles(role)
                            emb=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Анмут\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Анмут\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb1)
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                await channel.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **У {member.mention} нет роли {role.mention}**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.kick_members==True:
                        muted_role_id=json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']
                        role=discord.utils.get(ctx.guild.roles,id=muted_role_id)
                        if role in member.roles:
                            await member.remove_roles(role)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            emb=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Анмут\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Анмут\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb1)
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                await channel.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **У {member.mention} нет роли {role.mention}**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право кикать участников**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Роль мута не задана**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)  
    @commands.command(aliases=['в','warn','w'])
    async def варн(self,ctx,member:discord.Member,*,reason:Optional[str]):
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if member!=ctx.author:
                if member.top_role<ctx.author.top_role:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                        if ctx.author.guild_permissions.kick_members==True:
                            emb = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Предупреждение\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1 = discord.Embed(
                                colour=discord.Colour.from_rgb(255,255,0),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Предупреждение\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb1)  
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                await channel.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.kick_members==True:
                            emb = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Предупреждение\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1 = discord.Embed(
                                colour=discord.Colour.from_rgb(255,255,0),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Предупреждение\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb1)      
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                await channel.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Ваша роль недостаточно высока для варна данного человека**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь предупредить самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=10.0)
    @commands.command(aliases=['ban','b','б'])
    async def бан(self,ctx,member:discord.Member,*,reason:Optional[str]):
        author = ctx.author
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if member!=author:
                if ctx.author.top_role>member.top_role:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                        if ctx.author.guild_permissions.ban_members==True:
                            emb = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1 = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {author.mention}\n'
                                    '**Действие:** Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb1)
                            try:
                                await member.ban(reason=reason,delete_message_days=0)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                    await ctx.send(embed=emb)    
                                else:
                                    channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                    await channel.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право банить участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.ban_members==True:
                            emb = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1 = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {author.mention}\n'
                                    '**Действие:** Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb1)
                            try:
                                await member.ban(reason=reason,delete_message_days=0)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                    await ctx.send(embed=emb)    
                                else:
                                    channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                    await channel.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право банить участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Не пытайтесь забанить того, чья роль выше вашей**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь забанить самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['soft-ban','softban','софт-бан','софт_бан','софтбан'])
    async def soft_ban(self,ctx,member:discord.Member,reason:Optional[str]):
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if member!=ctx.author:
                if ctx.author.top_role>member.top_role:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                        if ctx.author.guild_permissions.kick_members==True:
                            emb = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Софт-Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1 = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Софт-Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb1)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb) 
                                await member.ban(delete_message_days=7,reason=reason)
                                await member.unban()
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                await channel.send(embed=emb) 
                                await member.ban(delete_message_days=7,reason=reason)
                                await member.unban()
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.kick_members==True:
                            emb = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Софт-Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1 = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Софт-Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb1)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb) 
                                await member.ban(delete_message_days=7,reason=reason)
                                await member.unban()
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                await channel.send(embed=emb) 
                                await member.ban(delete_message_days=7,reason=reason)
                                await member.unban()
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право банить участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Не пытайтесь забанить того, чья роль выше вашей**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь забанить самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['temp-ban','tempban','темп-бан','темпбан'])
    async def temp_ban(self,ctx,member:discord.Member,duration:str,reason:Optional[str]):
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.ban_members==True:
                    emb = discord.Embed(colour=discord.Colour.red())
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    emb1 = discord.Embed(colour=discord.Colour.red())
                    emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    results=re.findall(r'[a-z,A-Z,а-я,А-Я]+',duration.lower())
                    results1=re.findall(r'\d+',duration)
                    showing_time=1
                    doing_time=1
                    if results in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} секунд(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} секунд(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*60
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} минут(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} минут(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*3600
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} час(-а)(-ов)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} час(-а)(-ов)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['д'],['дней'],['день'],['day'],['days'],['d']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*86400
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} день/дня(-ей)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} день/дня(-ей)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['нед'],['недель'],['weeks'],['week'],['неделя'],['w']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*604800
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} недель(-и)(-я)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} недель(-и)(-я)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['мес'],['месяц'],['месяцев'],['month'],['months'],['mon'],['mth']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*2419200
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} месяц(-а)(-ев)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} месяц(-а)(-ев)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['лет'],['год'],['year'],['years'],['y'],['г']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*29030400
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} год(-а)(-лет)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} год(-а)(-лет)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право банить участников**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.ban_members==True:
                    emb = discord.Embed(colour=discord.Colour.red())
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    emb1 = discord.Embed(colour=discord.Colour.red())
                    emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    results=re.findall(r'[a-z,A-Z,а-я,А-Я]+',duration.lower())
                    results1=re.findall(r'\d+',duration)
                    showing_time=1
                    doing_time=1
                    if results in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} секунд(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} секунд(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*60
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} минут(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} минут(-а)(-ы)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*3600
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} час(-а)(-ов)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} час(-а)(-ов)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['д'],['дней'],['день'],['day'],['days'],['d']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*86400
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} день/дня(-ей)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} день/дня(-ей)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['нед'],['недель'],['weeks'],['week'],['неделя'],['w']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*604800
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} недель(-и)(-я)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} недель(-и)(-я)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['мес'],['месяц'],['месяцев'],['month'],['months'],['mon'],['mth']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*2419200
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} месяц(-а)(-ев)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} месяц(-а)(-ев)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                    elif results in [['лет'],['год'],['year'],['years'],['y'],['г']]:
                        for i in results1:
                            showing_time*=int(i)
                            doing_time*=int(i)*29030400
                        emb.description=(
                            f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} год(-а)(-лет)\n'
                            f'**Причина:** {reason}'
                        )
                        emb1.description=(
                            f'**Сервер:** {ctx.guild.name}\n'
                            f'**Автор:** {ctx.author.mention}\n'
                            '**Действие:** Темп-Бан\n'
                            f'**Длительность:** {showing_time} год(-а)(-лет)\n'
                            f'**Причина:** {reason}'
                        )
                        await member.send(embed=emb1)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb2)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            await channel.send(embed=emb)
                            await member.ban(reason=reason,delete_message_days=0)
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await asyncio.sleep(int(doing_time))
                            await member.unban()
                            emb2=discord.Embed(
                                colour=discord.Colour.green(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Автоматический Анбан'
                                )
                            )
                            emb2.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await channel.send(embed=emb2)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право банить участников**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['разбан','анбан'])
    async def unban(self,ctx,user:discord.abc.User):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.ban_members==True:
                    try:
                        await ctx.guild.fetch_ban(user)
                    except discord.NotFound:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **{user.name}#{user.discriminator} не забанен**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.green(),
                            description=(
                                f'**Юзер:** {user.name}#{user.discriminator} ({user.id})\n'
                                '**Действие:** Анбан'
                            )
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.guild.unban(user)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право банить участников**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.ban_members==True:
                    try:
                        await ctx.guild.fetch_ban(user)
                    except discord.NotFound:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **{user.name}#{user.discriminator} не забанен**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.green(),
                            description=(
                                f'**Юзер:** {user.name}#{user.discriminator} ({user.id})\n'
                                '**Действие:** Анбан'
                            )
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.guild.unban(user)
                        if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                            await ctx.send(embed=emb)
                        else:
                            channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                            if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                            await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право банить участников**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('❌ **Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['кик'])
    async def kick(self,ctx,member:discord.Member,reason:Optional[str]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if member!=ctx.author:
                if ctx.author.top_role>member.top_role:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                        if ctx.author.guild_permissions.kick_members==True:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            emb1=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            try:
                                await member.kick(reason=reason)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                    await ctx.send(embed=emb1)
                                else:
                                    channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                    await channel.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.kick_members==True:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            emb1=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            try:
                                await member.kick(reason=reason)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                    await ctx.send(embed=emb1)
                                else:
                                    channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                    if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                    await channel.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Ваша роль недостаточно высока для кика данного человека**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь кикнуть самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('❌ **Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['voice-kick','kick-voice','войс-кик','кик-войс','kick_voice','войс_кик','кик_войс'])
    async def voice_kick(self,ctx,member:discord.Member,reason:Optional[str]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if member!=ctx.author:
                if ctx.author.top_role>member.top_role:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                        if ctx.author.guild_permissions.move_members==True:
                            emb0=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Войс-Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb0.set_author(name=f'{ctx.author.name}#{ctx.author.discirminator}',icon_url=ctx.author.avatar_url)
                            emb0.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Войс-Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.edit(voice_channel=None,reason=reason)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb0)
                                await member.send(embed=emb1)
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                await channel.send(embed=emb0)
                                await member.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право перемещать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.move_members==True:
                            emb0=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Войс-Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb0.set_author(name=f'{ctx.author.name}#{ctx.author.discirminator}',icon_url=ctx.author.avatar_url)
                            emb0.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                            emb1=discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Войс-Кик\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.edit(voice_channel=None,reason=reason)
                            if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']==0:
                                await ctx.send(embed=emb0)
                                await member.send(embed=emb1)
                            else:
                                channel = self.client.get_channel(json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel'])
                                if ctx.channel!=channel: await ctx.message.add_reaction("✅")
                                await channel.send(embed=emb0)
                                await member.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право перемещать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Ваша роль недостаточно высока для войс-кика данного человека**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь кикнуть из войса самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['lockdown','block'])
    async def блок(self,ctx,channel:Optional[discord.TextChannel]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.manage_channels==True:
                    if channel==None:
                        role = ctx.guild.default_role
                        overwrites=ctx.channel.overwrites_for(role)
                        overwrites.update(send_messages=False)
                        await ctx.channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        role = ctx.guild.default_role
                        overwrites=channel.overwrites_for(role)
                        overwrites.update(send_messages=False)
                        await channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.manage_channels==True:
                    if channel==None:
                        role = ctx.guild.default_role
                        overwrites=ctx.channel.overwrites_for(role)
                        overwrites.update(send_messages=False)
                        await ctx.channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        role = ctx.guild.default_role
                        overwrites=channel.overwrites_for(role)
                        overwrites.update(send_messages=False)
                        await channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['unblock','unlock'])
    async def анблок(self,ctx,channel:Optional[discord.TextChannel]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.manage_channels==True:
                    if channel==None:
                        role = ctx.guild.default_role
                        overwrites=ctx.channel.overwrites_for(role)
                        overwrites.update(send_messages=None)
                        await ctx.channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        role = ctx.guild.default_role
                        overwrites=channel.overwrites_for(role)
                        overwrites.update(send_messages=None)
                        await channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.manage_channels==True:
                    if channel==None:
                        role = ctx.guild.default_role
                        overwrites=ctx.channel.overwrites_for(role)
                        overwrites.update(send_messages=None)
                        await ctx.channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        role = ctx.guild.default_role
                        overwrites=channel.overwrites_for(role)
                        overwrites.update(send_messages=None)
                        await channel.set_permissions(role,overwrite=overwrites)
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}",icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['slow-mode','slowmode','слоу-мод','слоумод','задержка'])
    async def slow_mode(self,ctx,duration:str,channel:Optional[discord.TextChannel]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.manage_channels==True:
                    if channel==None:
                        results0=re.findall(r'[a-z,A-Z,а-я,А-Я]+',duration.lower())
                        results1=re.findall(r'\d+',duration)
                        time=1
                        if results0 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                            if int(results1[0])!=21600 and int(results1[0])<=21600:
                                for i in results1:
                                    time*=int(i)
                                await ctx.channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {ctx.channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                            if int(results1[0])!=360 and int(results1[0])<=360:
                                for i in results1:
                                    time*=int(i)*60
                                await ctx.channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {ctx.channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in  [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                            if int(results1[0])!=6 and int(results1[0])<=6:
                                for i in results1:
                                    time*=int(i)*360
                                await ctx.channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {ctx.channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                    else:
                        results0=re.findall(r'[a-z,A-Z,а-я,А-Я]+',duration.lower())
                        results1=re.findall(r'\d+',duration)
                        time=1
                        if results0 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                            if int(results1[0])!=21600 and int(results1[0])<=21600:
                                for i in results1:
                                    time*=int(i)
                                await channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await channel.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                            if int(results1[0])!=360 and int(results1[0])<=360:
                                for i in results1:
                                    time*=int(i)*60
                                await channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await channel.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in  [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                            if int(results1[0])!=6 and int(results1[0])<=6:
                                for i in results1:
                                    time*=int(i)*360
                                await channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await channel.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.manage_channels==True:
                    if channel==None:
                        results0=re.findall(r'[a-z,A-Z,а-я,А-Я]+',duration.lower())
                        results1=re.findall(r'\d+',duration)
                        time=1
                        if results0 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                            if int(results1[0])!=21600 and int(results1[0])<=21600:
                                for i in results1:
                                    time*=int(i)
                                await ctx.channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {ctx.channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                            if int(results1[0])!=360 and int(results1[0])<=360:
                                for i in results1:
                                    time*=int(i)*60
                                await ctx.channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {ctx.channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in  [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                            if int(results1[0])!=6 and int(results1[0])<=6:
                                for i in results1:
                                    time*=int(i)*360
                                await ctx.channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {ctx.channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                    else:
                        results0=re.findall(r'[a-z,A-Z,а-я,А-Я]+',duration.lower())
                        results1=re.findall(r'\d+',duration)
                        time=1
                        if results0 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                            if int(results1[0])!=21600 and int(results1[0])<=21600:
                                for i in results1:
                                    time*=int(i)
                                await channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await channel.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                            if int(results1[0])!=360 and int(results1[0])<=360:
                                for i in results1:
                                    time*=int(i)*60
                                await channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await channel.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                        elif results0 in  [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                            if int(results1[0])!=6 and int(results1[0])<=6:
                                for i in results1:
                                    time*=int(i)*360
                                await channel.edit(slowmode_delay=int(time))
                                emb=discord.Embed(
                                    colour=discord.Colour.green(),
                                    description=f'✅ **Задержка `{duration.lower()}` установлена на {channel.mention}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await channel.send(embed=emb)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Нельзя установить задержку больше 6 часов**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['clear','очистить','клир','purge','clean'])
    async def очисть(self,ctx,amount:int,member:Optional[discord.Member]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if amount<=1000:
                if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                    if ctx.author.guild_permissions.manage_messages==True:
                        if member!=None:
                            count=0
                            async for message in member.history(limit=amount):
                                try:
                                    await message.delete()
                                except:
                                    pass
                                else:
                                    count+=1
                            emb = discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **{count} сообщений успешно удалено**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            count=0
                            async for message in ctx.channel.history(limit=amount):
                                try:
                                    await message.delete()
                                except:
                                    pass
                                else:
                                    count+=1
                            emb = discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **{count} сообщений успешно удалено**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **Недостаточно прав, необходимо иметь право управлять сообщениями**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.manage_messages==True:
                        if member!=None:
                            count=0
                            async for message in member.history(limit=amount):
                                try:
                                    await message.delete()
                                except:
                                    pass
                                else:
                                    count+=1
                            emb = discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **{count} сообщений успешно удалено**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            await ctx.channel.purge(limit=amount)
                            emb = discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **{amount} сообщений успешно удалено**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право управлять сообщениями**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Укажите число меньше 1000**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['mass_role','масс_роль','mass-role','масс-роль'])
    @commands.has_permissions(manage_roles=True)
    async def массроль(self,ctx,add_or_remove:str,role_1:discord.Role,role_2:discord.Role):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if add_or_remove.lower() in ['добавить','add','доб']:
                count=0
                for member in ctx.guild.members:
                    if role_1 in member.roles:
                        await member.add_roles(role_2)
                        count+=1
                emb = discord.Embed(
                    colour=discord.Colour.green(),
                    description=f'✅ **{count} людей успешно получили роль {role_2.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            elif add_or_remove.lower() in ['убрать','rm','remove','уб']:
                count=0
                for member in ctx.guild.members:
                    if role_1 in member.roles:
                        await member.remove_roles(role_2)
                        count+=1
                emb = discord.Embed(
                    colour=discord.Colour.green(),
                    description=f'✅ **У {count} людей успешно удалена роль {role_2.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Введённый вами параметр "{add_or_remove.lower()}" не подходит, попробуйте Add,Remove**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['dm'])
    async def лс(self,ctx,member: discord.Member):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                if ctx.author.guild_permissions.administrator==True:
                    try:
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=messages[-1]:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```\n'
                                    else:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'{all_messages}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                    except AttributeError:
                        await member.create_dm()
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=messages[-1]:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```\n'
                                    else:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'{all_messages}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь права администратора**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.administrator==True:
                    try:
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=messages[-1]:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```\n'
                                    else:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'{all_messages}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    except AttributeError:
                        await member.create_dm()
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=messages[-1]:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```\n'
                                    else:
                                        all_messages+=f'```{member.name}: \n{message.content} \n({message.created_at.strftime("%Yг. %d %a %H:%M")})```'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'{all_messages}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).name}" или право администартора**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['report'])
    async def репорт(self,ctx,*,text:str):
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']!=0:
                role = discord.utils.get(ctx.guild.roles,id=json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role'])
                filtered=list(filter(lambda x: role in x.roles, ctx.guild.members))
                for member in filtered:
                    emb = discord.Embed(
                        title='**Репорт**',
                        colour=discord.Color.red(),
                        description=f'{author.mention} **Отправил вам репорт - {text}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await member.send(embed=emb)
                await ctx.message.add_reaction("✅")
            else:
                filtered=list(filter(lambda member: member.guild_permissions.kick_members==True,ctx.guild.members))
                if len(filtered)!=0:
                    for member in filtered:
                        emb = discord.Embed(
                            title='**Репорт**',
                            colour=discord.Color.red(),
                            description=f'{author.mention} **Отправил вам репорт - {text}**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await member.send(embed=emb)
                    await ctx.message.add_reaction("✅")
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Не удалось обнаружить людей, которым можно отправить репорт, задайте роль модерации**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['temp-role','timed-role','врем-роль','времроль'])
    async def temprole(self,ctx,member:discord.Member,role:discord.Role,duration:str):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.kick_members==True:
                    if role not in member.roles:
                        emb=discord.Embed(colour=discord.Color.green())
                        emb.set_author(name=ctx.author.name,icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        emb1=discord.Embed(colour=discord.Color.green())
                        emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        results = re.findall(r'[a-z,A-Z,а-я, А-Я]+',duration.lower())
                        results1 = re.findall(r'\d+',duration)
                        if results in ['inf','навсегда','беск','infinity','infinite']:
                            await member.add_roles(role)
                            emb.description=(
                                f'**Юзер:** {member.name} ({member.id})\n'
                                '**Действие:** Выдача роли\n'
                                '**Длительность:** Навсегда\n'
                                f'**Роль:** {role.mention}'
                            )
                            emb1.description=(
                                f'**Сервер:** {ctx.guild.name}\n'
                                f'**Автор:** {ctx.author.mention}\n'
                                '**Действие:** Выдача роли\n'
                                '**Длительность:** Навсегда\n'
                                f'**Роль:** {role.mention}'
                            )
                            await member.send(embed=emb1)
                            await ctx.send(embed=emb)
                        else:
                            showing_time=1
                            doing_time=1
                            if results in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} получил роль {role.mention} на {showing_time} секунд(-у)(-ы)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*60
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} получил роль {role.mention} на {showing_time} минут(-у)(-ы)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*3600
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    'Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} получил роль {role.mention} на {showing_time} час(-а)(-ов)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['д'],['дней'],['день'],['day'],['days'],['d']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*86400
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} день/дня(-ей)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['нед'],['недель'],['weeks'],['week'],['неделя'],['w']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*604800
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} недель(-ю)(-и)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['мес'],['месяц'],['месяцев'],['month'],['months'],['mon'],['mth']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*2419200
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} месяц(-а)(-ев)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['лет'],['год'],['year'],['years'],['y'],['г']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*29030400
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} год(-а)(-лет)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **{duration.lower()} не имеет единиц измерения времени**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **{member.mention} уже имеет роль "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлять сообщениями**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles or ctx.author.guild_permissions.kick_members==True:
                    if role not in member.roles:
                        emb=discord.Embed(colour=discord.Color.green())
                        emb.set_author(name=ctx.author.name,icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        emb1=discord.Embed(colour=discord.Color.green())
                        emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        results = re.findall(r'[a-z,A-Z,а-я, А-Я]+',duration.lower())
                        results1 = re.findall(r'\d+',duration)
                        if results in ['inf','навсегда','беск','infinity','infinite']:
                            await member.add_roles(role)
                            emb.description=(
                                f'**Юзер:** {member.name} ({member.id})\n'
                                '**Действие:** Выдача роли\n'
                                '**Длительность:** Навсегда\n'
                                f'**Роль:** {role.mention}'
                            )
                            emb1.description=(
                                f'**Сервер:** {ctx.guild.name}\n'
                                f'**Автор:** {ctx.author.mention}\n'
                                '**Длительность:** Навсегда\n'
                                f'**Роль:** {role.mention}'
                            )
                            await member.send(embed=emb1)
                            await ctx.send(embed=emb)
                        else:
                            showing_time=1
                            doing_time=1
                            if results in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s'],['с']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} секунд(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} получил роль {role.mention} на {showing_time} секунд(-у)(-ы)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['min'],['мин'],['minute'],['minutes'],['минут'],['m'],['м']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*60
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} минут(-а)(-ы)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} получил роль {role.mention} на {showing_time} минут(-у)(-ы)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['ч'],['час'],['hour'],['hours'],['часов'],['h']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*3600
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    'Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} час(-а)(-ов)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} получил роль {role.mention} на {showing_time} час(-а)(-ов)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['д'],['дней'],['день'],['day'],['days'],['d']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*86400
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} день/дня(-ей)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} день/дня(-ей)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['нед'],['недель'],['weeks'],['week'],['неделя'],['w']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*604800
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} недель(-и)(-я)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} недель(-ю)(-и)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['мес'],['месяц'],['месяцев'],['month'],['months'],['mon'],['mth']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*2419200
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} месяц(-а)(-ев)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} месяц(-а)(-ев)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            elif results in [['лет'],['год'],['year'],['years'],['y'],['г']]:
                                await member.add_roles(role)
                                for i in results1:
                                    showing_time*=int(i)
                                    doing_time*=int(i)*29030400
                                emb.description=(
                                    f'**Юзер:** {member.name} ({member.id})\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                emb1.description=(
                                    f'**Сервер:** {ctx.guild.name}\n'
                                    f'**Автор:** {ctx.author.mention}\n'
                                    '**Действие:** Выдача роли\n'
                                    f'**Длительность:**{showing_time} год(-а)(-лет)\n'
                                    f'**Роль:** {role.mention}'
                                )
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} получил роль {role.mention} на {showing_time} год(-а)(-лет)',embed=emb)
                                await asyncio.sleep(int(doing_time))
                                if role in member.roles:
                                    await member.remove_roles(role)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ {member.mention} **не имеет роли** {role.mention}'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **{duration.lower()} не имеет единиц измерения времени**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **{member.mention} уже имеет роль "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}" или право кикать участников**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
def setup(client):
    client.add_cog(Moderation(client))
