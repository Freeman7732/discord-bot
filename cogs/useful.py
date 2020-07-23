import discord
import json
import requests
import googletrans
import datetime
from typing import Optional
from googletrans import Translator
from discord.ext import commands
filename='all_data.json'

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
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url_as(static_format='png'))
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
        embed.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png'))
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
                            '**Основная информация**'
                            f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                            f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                            f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Играет в:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Стримит:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Слушает:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Смотрит:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.CustomActivity:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {member.activity.emoji} {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                    elif len(member.activities)==2:
                        if member.activities[0]==discord.ActivityType.playing or member.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Играет в:** {member.activities[member.activities.index(discord.ActivityType.playing)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.streaming or member.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Стримит:** {member.activities[member.activities.index(discord.ActivityType.streaming)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.listening or member.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Слушает:** {member.activities[member.activities.index(discord.ActivityType.listening)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.watching or member.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Смотрит:** {member.activities[member.activities.index(discord.ActivityType.watching)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                        '**Основная информация**'
                        f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                        f'**Статус:** {self.client.get_emoji(735183392026656790)}Оффлайн'
                        f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                            '**Основная информация**'
                            f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                            f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                            f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Играет в:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Стримит:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Слушает:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Смотрит:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.CustomActivity:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {member.activity.emoji} {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                    elif len(member.activities)==2:
                        if member.activities[0]==discord.ActivityType.playing or member.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Играет в:** {member.activities[member.activities.index(discord.ActivityType.playing)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.streaming or member.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Стримит:** {member.activities[member.activities.index(discord.ActivityType.streaming)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.listening or member.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Слушает:** {member.activities[member.activities.index(discord.ActivityType.listening)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.watching or member.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Смотрит:** {member.activities[member.activities.index(discord.ActivityType.watching)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                            '**Основная информация**'
                            f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                            f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                            f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Играет в:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Стримит:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Слушает:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Смотрит:** {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activity.type==discord.CustomActivity:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {member.activity.emoji} {member.activity.name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                    elif len(member.activities)==2:
                        if member.activities[0]==discord.ActivityType.playing or member.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Играет в:** {member.activites[member.activities.index(discord.ActivityType.playing)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.streaming or member.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Стримит:** {member.activites[member.activities.index(discord.ActivityType.streaming)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.listening or member.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Слушает:** {member.activites[member.activities.index(discord.ActivityType.listening)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {member.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=member.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {member.id}')
                            await ctx.send(embed=emb)
                        elif member.activities[0]==discord.ActivityType.watching or member.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{member.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {member.name}#{member.discriminator} ({member.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {member.activities[member.activities.index(discord.CustomActivity)].emoji} {member.activities[member.activities.index(discord.CustomActivity)].name}'
                                    f'**Смотрит:** {member.activites[member.activities.index(discord.ActivityType.watching)].name}'
                                    f'**Присоединился:** {member.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                            '**Основная информация**'
                            f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                            f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                            f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Играет в:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Стримит:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Слушает:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Cмотрит:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.CustomActivity:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {author.activity.emoji} {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                    elif len(author.activities)==2:
                        if author.activities[0]==discord.ActivityType.playing or author.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Играет в:** {author.activities[author.activites.index(discord.ActivityType.playing)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.streaming or author.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Стримит:** {author.activities[author.activites.index(discord.ActivityType.streaming)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.listening or author.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Слушает:** {author.activities[author.activites.index(discord.ActivityType.listening)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.watching or author.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391963742228)}Онлайн'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Смотрит:** {author.activities[author.activites.index(discord.ActivityType.watching)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                        '**Основная информация**'
                        f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                        f'**Статус:** {self.client.get_emoji(735183392026656790)}Оффлайн'
                        f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                            '**Основная информация**'
                            f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                            f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                            f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Играет в:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Стримит:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Слушает:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Смотрит:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.CustomActivity:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {author.activity.emoji} {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                    elif len(author.activities)==2:
                        if author.activities[0]==discord.ActivityType.playing or author.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Играет в:** {author.activities[author.activities.index(discord.ActivityType.playing)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.streaming or author.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Стримит:** {author.activities[author.activities.index(discord.ActivityType.streaming)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.listening or author.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Слушает:** {author.activities[author.activities.index(discord.ActivityType.listening)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.watching or author.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735183391695306763)}Не активен'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Смотрит:** {author.activities[author.activities.index(discord.ActivityType.watching)].name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                            '**Основная информация**'
                            f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                            f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                            f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Играет в:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Стримит:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Слушает:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Смотрит:** {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activity.type==discord.CustomActivity:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {author.activity.emoji} {author.activity.name}'
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                    elif len(author.activities)==2:
                        if author.activities[0]==discord.ActivityType.playing or author.activities[1]==discord.ActivityType.playing:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Играет в:** {author.activities[author.activities.index(discord.ActivityType.playing)].name}' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.streaming or author.activities[1]==discord.ActivityType.streaming:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Cтримит:** {author.activities[author.activities.index(discord.ActivityType.streaming)].name}' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.listening or author.activities[1]==discord.ActivityType.listening:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Слушает:** {author.activities[author.activities.index(discord.ActivityType.listening)].name}' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                    f'**Дата регистрации:** {author.created_at.strftime("%d %b %Yг., %H:%M:%S")}'
                                )
                            )
                            emb.set_thumbnail(url=author.avatar_url_as(static_format='png'))
                            emb.set_footer(text=f'ID: {author.id}')
                            await ctx.send(embed=emb)
                        elif author.activities[0]==discord.ActivityType.watching or author.activities[1]==discord.ActivityType.watching:
                            emb = discord.Embed(
                                title=f'**Информация о пользователе "{author.display_name}":**',
                                colour=discord.Colour.orange(),
                                description=(
                                    '**Основная информация**'
                                    f'**Имя пользователя:** {author.name}#{author.discriminator} ({author.display_name})'
                                    f'**Статус:** {self.client.get_emoji(735180578394996846)}Не беспокоить'
                                    f'**Пользовательский статус:** {author.activities[author.activities.index(discord.CustomActivity)].emoji} {author.activities[author.activities.index(discord.CustomActivity)].name}'
                                    f'**Смотрит:** {author.activities[author.activities.index(discord.ActivityType.watching)].name}' 
                                    f'**Присоединился:** {author.joined_at.strftime("%d %b %Yг., %H:%M:%S")}'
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
    @commands.command(aliases=['covid'])
    async def ковид(self,ctx,country:str):
        await ctx.message.delete()
        if Translator().detect(country).lang=='ru':
            for item in json.loads(requests.get("https://corona.lmao.ninja/v2/countries").text):
                if item['country'] == Translator().translate(country,src='ru',dest='en'):
                    embed = discord.Embed(title=f'COVID-19 в {country}',colour = discord.Color.orange())
                    embed.add_field(name='Выздоровело:',          value=f'{item["recovered"]} человек')
                    embed.add_field(name='Заболело:',        value=f'{item["cases"]} человек')
                    embed.add_field(name='Летальных исходов:',        value=f'{item["deaths"]} человек')
                    embed.add_field(name='Проведено тестов:',    value=f'{item["tests"]} на человек')
                    embed.set_thumbnail(url=item["countryInfo"]['flag'])
                    await ctx.send(embed=embed)
        elif Translator().detect(country).lang=='en':
            for item in json.loads(requests.get("https://corona.lmao.ninja/v2/countries").text):
                if item['country'] == country:
                    embed = discord.Embed(title=f'COVID-19 в {country}',colour = discord.Color.orange())
                    embed.add_field(name='Выздоровело:',          value=f'{item["recovered"]} человек')
                    embed.add_field(name='Заболело:',        value=f'{item["cases"]} человек')
                    embed.add_field(name='Летальных исходов:',        value=f'{item["deaths"]} человек')
                    embed.add_field(name='Проведено тестов:',    value=f'{item["tests"]} на человек')
                    embed.set_thumbnail(url=item["countryInfo"]['flag'])
                    await ctx.send(embed=embed)
def setup(client):
    client.add_cog(useful(client))
