import os
import io
import json
import discord
import requests
import datetime
import googletrans
from typing import Optional
from discord.ext import commands
from googletrans import Translator
from PIL import Image, ImageDraw, ImageFont, ImageOps
from src.bot.paths import ASSETS_DIR, LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class useful(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['information','информация','инфо'])
    async def info(self,ctx):
        await ctx.message.delete()
        emb = discord.Embed(
            title='**Информация о боте**',
            colour=discord.Colour.orange(),
            description=(
                f'**Создатель бота:**\n{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}\n'
                f'**Язык на котором написан бот:**\n[Python 3.8.2](https://www.python.org/)\n'
                f'**Библиотека на которой написан бот:**\n[discord.py](https://pypi.org/project/discord.py/)\n'
                f'**Support Server:**\n[{self.client.get_guild(707664443558985848).name}](https://discord.gg/YhFA4E4)\n'
                f'**Invite Link:**\n[{self.client.user.name}](https://discord.com/api/oauth2/authorize?client_id=682484467272908809&permissions=8&scope=bot)'
            )
        )
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        await ctx.send(embed=emb)
    @commands.command(aliases=['сервер'])
    async def server(self,ctx):
        await ctx.message.delete()
        embed = discord.Embed(
            title=f"**{ctx.guild.name}**",
            colour=discord.Color.orange(),
            description=(
                f"⏲️ **Сервер создали:** {ctx.guild.created_at.strftime('%Y-%m-%d')}\n"
                f"🏳️ **Регион:** {Translator().translate(str(ctx.guild.region),src='en',dest='ru').text}\n"
                f"👑 **Глава сервера:** {ctx.guild.owner.name}\n"
                f"⚙️ **Ботов:** {len([m for m in ctx.guild.members if m.bot])}\n"
                f"🟢 **Онлайн:** {len(list(filter(lambda x: x.status == discord.Status.online, ctx.guild.members)))}\n"
                f"🟡 **Не активны:** {len(list(filter(lambda x: x.status == discord.Status.idle, ctx.guild.members)))}\n"
                f"🔴 **Не беспокоить:** {len(list(filter(lambda x: x.status == discord.Status.dnd, ctx.guild.members)))}\n"
                f"⚫ **Оффлайн:** {len(list(filter(lambda x: x.status == discord.Status.offline, ctx.guild.members)))}\n"
                f"🛡️ **Уровень верификации:** {ctx.guild.verification_level}\n"
                f"🎹 **Всего каналов:** {len(ctx.guild.channels)}\n"
                f"🔊 **Голосовых каналов:** {len(ctx.guild.voice_channels)}\n"
                f"⌨️ **Текстовых каналов:** {len(ctx.guild.text_channels)}\n"
                f"💼 **Всего ролей:** {len(ctx.guild.roles)}\n"
                f"🙂 **Людей на сервере:** {ctx.guild.member_count}\n"
            ),
            timestamp=ctx.message.created_at
        )
        embed.set_thumbnail(url=ctx.guild.icon_url)
        embed.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
        embed.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=embed)
    @commands.command(aliases=['user'])
    async def юзер(self,ctx,member:Optional[discord.Member]):
        await ctx.message.delete()
        if member!=None:
            if member.status==discord.Status.online:
                if len(member.activities)==0:
                    emb = discord.Embed(
                        title=f'**Информация о пользователе "{member.display_name}":**',
                        colour=discord.Colour.orange(),
                        description=(
                            '**Основная информация**\n'
                            f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                            f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                            f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                            f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                        )
                    )
                    emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                    emb.set_footer(text=f'ID: {member.id}')
                    await ctx.send(embed=emb)
                else:
                    if len(member.activities)==1:
                        if member.activity.type==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Играет в:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Стримит:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Слушает:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Смотрит:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.custom:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {member.activity.emoji} {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                    elif len(member.activities)==2:
                        if member.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Играет в:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Стримит:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Слушает:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Смотрит:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
            elif member.status==discord.Status.offline:
                emb = discord.Embed(
                    title=f'**Информация о пользователе "{member.display_name}":**',
                    colour=discord.Colour.orange(),
                    description=(
                        '**Основная информация**\n'
                        f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                        f'**Статус:** {self.client.get_emoji(735183392026656790)}Оффлайн\n'
                        f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                        f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                    )
                )
                emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                emb.set_footer(text=f'ID: {member.id}')
                await ctx.send(embed=emb)
            elif member.status==discord.Status.idle:
                if len(member.activities)==0:
                    emb = discord.Embed(
                        title=f'**Информация о пользователе "{member.display_name}":**',
                        colour=discord.Colour.orange(),
                        description=(
                            '**Основная информация**\n'
                            f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                            f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                            f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                            f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                        )
                    )
                    emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                    emb.set_footer(text=f'ID: {member.id}')
                    await ctx.send(embed=emb)
                else:
                    if len(member.activities)==1:
                        if member.activity.type==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Играет в:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Стримит:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Слушает:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Смотрит:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.custom:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {member.activity.emoji} {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                    elif len(member.activities)==2:
                        if member.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Играет в:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Стримит:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Слушает:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Смотрит:** {member.activities[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
            elif member.status==discord.Status.dnd or member.status==discord.Status.do_not_disturb:
                if len(member.activities)==0:
                    emb = discord.Embed(
                        title=f'**Информация о пользователе "{member.display_name}":**',
                        colour=discord.Colour.orange(),
                        description=(
                            '**Основная информация**\n'
                            f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                            f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                            f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                            f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                        )
                    )
                    emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                    emb.set_footer(text=f'ID: {member.id}')
                    await ctx.send(embed=emb)
                else:
                    if len(member.activities)==1:
                        if member.activity.type==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Играет в:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Стримит:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Слушает:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Смотрит:** {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.ActivityType.custom:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {member.activity.emoji} {member.activity.name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                    elif len(member.activities)==2:
                        if member.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Играет в:** {member.activites[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Стримит:** {member.activites[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Слушает:** {member.activites[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {member.activities[0].emoji} {member.activities[0].name}\n'
                                    f'**Смотрит:** {member.activites[1].name}\n'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
        elif member==None:
            author = ctx.author
            if author.status==discord.Status.online:
                if len(author.activities)==0:
                    emb = discord.Embed(
                        title=f'**Информация о пользователе "{author.display_name}":**',
                        colour=discord.Colour.orange(),
                        description=(
                            '**Основная информация**\n'
                            f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                            f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                            f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                            f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                        )
                    )
                    emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                    emb.set_footer(text=f'ID: {author.id}')
                    await ctx.send(embed=emb)
                else:
                    if len(author.activities)==1:
                        if author.activity.type==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Играет в:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Стримит:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Слушает:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Cмотрит:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.custom:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {author.activity.emoji} {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                    elif len(author.activities)==2:
                        if author.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Играет в:** {author.activities[1].name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Стримит:** {author.activities[1].name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Слушает:** {author.activities[1].name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Смотрит:** {author.activities[1].name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
            elif author.status==discord.Status.offline:
                emb = discord.Embed(
                    title=f'**Информация о пользователе "{author.display_name}":**',
                    colour=discord.Colour.orange(),
                    description=(
                        '**Основная информация**\n'
                        f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                        f'**Статус:** {self.client.get_emoji(735183392026656790)}Оффлайн\n'
                        f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                        f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                    )
                )
                emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                emb.set_footer(text=f'ID: {author.id}')
                await ctx.send(embed=emb)
            elif author.status==discord.Status.idle:
                if len(author.activities)==0:
                    emb = discord.Embed(
                        title=f'**Информация о пользователе "{author.display_name}":**',
                        colour=discord.Colour.orange(),
                        description=(
                            '**Основная информация**\n'
                            f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                            f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                            f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                            f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                        )
                    )
                    emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                    emb.set_footer(text=f'ID: {author.id}')
                    await ctx.send(embed=emb)
                else:
                    if len(author.activities)==1:
                        if author.activity.type==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Играет в:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Стримит:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Слушает:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Смотрит:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.custom:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {author.activity.emoji} {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                    elif len(author.activities)==2:
                        if author.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Играет в:** {author.activities[1].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Стримит:** {author.activities[1].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Слушает:** {author.activities[1].name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Смотрит:** {author.activities[1].name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
            elif author.status==discord.Status.dnd or author.status==discord.Status.do_not_disturb:
                if len(author.activities)==0:
                    emb = discord.Embed(
                        title=f'**Информация о пользователе "{author.display_name}":**',
                        colour=discord.Colour.orange(),
                        description=(
                            '**Основная информация**\n'
                            f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                            f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                            f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                            f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                        )
                    )
                    emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                    emb.set_footer(text=f'ID: {author.id}')
                    await ctx.send(embed=emb)
                else:
                    if len(author.activities)==1:
                        if author.activity.type==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Играет в:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Стримит:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Слушает:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Смотрит:** {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.ActivityType.custom:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {author.activity.emoji} {author.activity.name}\n'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                    elif len(author.activities)==2:
                        if author.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Играет в:** {author.activities[1].name}\n' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Cтримит:** {author.activities[1].name}\n' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Слушает:** {author.activities[1].name}\n' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**\n'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})\n'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить\n'
                                    f'**Пользовательский статус:** {author.activities[0].emoji} {author.activities[0].name}\n'
                                    f'**Смотрит:** {author.activities[1].name}\n' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}\n'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
    @commands.command(aliases=['avatar'])
    async def аватар(self,ctx,member:Optional[discord.Member]):
        await ctx.message.delete()
        if member!=None:
            emb = discord.Embed(title=f'Аватар **{member.display_name}**:',colour=discord.Color.orange())
            emb.set_image(url=member.avatar_url_as(static_format='png'))
            await ctx.send(embed=emb)
        elif member==None:
            emb = discord.Embed(title=f'Аватар **{ctx.author.display_name}**:',colour=discord.Color.orange())
            emb.set_image(url=ctx.author.avatar_url_as(static_format='png'))
            await ctx.send(embed=emb)
    '''
    @commands.command(aliases = ['balance','баланс','bal','бал','money','level','profile','я','lvl','уровень','ранг','rank','card'])
    async def _lvl_card(self,ctx,member:Optional[discord.Member]):
        await ctx.message.delete()
        if member==None:
            async with ctx.typing():
                url = Image.open(io.BytesIO(await ctx.author.avatar_url.read())).convert('RGBA').resize((227, 227), Image.ANTIALIAS)
                image = Image.new("RGBA", (917, 374), (0, 0, 0, 0))
                image.paste(url, (29, 22, 256, 249))
                banner = Image.open(ASSETS_DIR / 'main_banner2.png') #место куда мы сохранили баннер
                banner = banner.convert('RGBA')
                image.paste(banner, (0, 0, 917, 374), banner)
                idraw = ImageDraw.Draw(image)
                name = ctx.author.name
                tag = ctx.author.discriminator
                font_50 = ImageFont.truetype("bahnschrift.ttf", size = 50)
                font_25 = ImageFont.truetype("bahnschrift.ttf", size = 25)
                idraw.text((294, 72), f'{name}#{tag}', font = font_50)
                idraw.text((294, 137), f'О себе:', font = font_25)
                idraw.text((120, 263), f'Лвл', font = font_25)
                idraw.text((104, 293), f'Осталось XP', font = font_25)
                idraw.text((183, 322), f'Баланс', font = font_25)
                idraw.text((639, 263), f'Семейное положение', font = font_25)
                idraw.text((639, 293), f'Текущий бизнес',font=font_25)
                image.save(f'{ctx.author.name}.png') #место, куда сохраняем картинку
                await ctx.send(file = discord.File(fp = f'{ctx.author.name}.png'))
                os.remove(f'{ctx.author.name}.png')
        else:
            async with ctx.typing():
                url = Image.open(io.BytesIO(await member.avatar_url.read())).convert('RGBA').resize((227, 227), Image.ANTIALIAS)
                image = Image.new("RGBA", (917, 374), (0, 0, 0, 0))
                image.paste(url, (29, 22, 256, 249))
                banner = Image.open(ASSETS_DIR / 'main_banner2.png') #место куда мы сохранили баннер
                banner = banner.convert('RGBA')
                image.paste(banner, (0, 0, 917, 374), banner)
                idraw = ImageDraw.Draw(image)
                name = member.name
                tag = member.discriminator
                font_50 = ImageFont.truetype("bahnschrift.ttf", size = 50)
                font_25 = ImageFont.truetype("bahnschrift.ttf", size = 25)
                idraw.text((294, 72), f'{name}#{tag}', font = font_50)
                idraw.text((294, 137), f'О себе:', font = font_25)
                idraw.text((120, 263), f'Лвл', font = font_25)
                idraw.text((104, 293), f'Осталось XP', font = font_25)
                idraw.text((183, 322), f'Баланс', font = font_25)
                idraw.text((639, 263), f'Семейное положение', font = font_25)
                idraw.text((639, 293), f'Текущий бизнес',font=font_25)
                image.save(f'{member.name}.png') #место, куда сохраняем картинку
                await ctx.send(file = discord.File(fp = f'{member.name}.png'))
                os.remove(f'{member.name}.png')
    '''
    @commands.command(aliases=['covid'])
    async def ковид(self,ctx,country:str):
        await ctx.message.delete()
        result=Translator().detect(country).lang
        if result=='ru':
            translation=Translator().translate(country,src='ru',dest='en')
            for item in json.loads(requests.get("https://corona.lmao.ninja/v2/countries").text):
                if item['country'] == translation.text:
                    embed = discord.Embed(title=f'COVID-19 в {country}',colour = discord.Color.orange())
                    embed.add_field(name='Выздоровело:',          value=f'{item["recovered"]} человек')
                    embed.add_field(name='Заболело:',        value=f'{item["cases"]} человек')
                    embed.add_field(name='Летальных исходов:',        value=f'{item["deaths"]} человек')
                    embed.add_field(name='Проведено тестов:',    value=f'{item["tests"]} на человек')
                    embed.set_thumbnail(url=item["countryInfo"]['flag'])
                    await ctx.send(embed=embed)
        elif result=='en':
            for item in json.loads(requests.get("https://corona.lmao.ninja/v2/countries").text):
                if item['country'] == country:
                    embed = discord.Embed(title=f'COVID-19 в {country}',colour = discord.Color.orange())
                    embed.add_field(name='Выздоровело:',          value=f'{item["recovered"]} человек')
                    embed.add_field(name='Заболело:',        value=f'{item["cases"]} человек')
                    embed.add_field(name='Летальных исходов:',        value=f'{item["deaths"]} человек')
                    embed.add_field(name='Проведено тестов:',    value=f'{item["tests"]} на человек')
                    embed.set_thumbnail(url=item["countryInfo"]['flag'])
                    await ctx.send(embed=embed)
        else:
            emb=discord.Embed(
                colour=discord.Colour.red(),
                description='❌ **Используйте для названий стран только английский и русский**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png'))
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url_as(static_format='png'))
            await ctx.send(embed=emb,delete_after=10.0)
def setup(client):
    client.add_cog(useful(client))
