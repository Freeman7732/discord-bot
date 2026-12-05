#!/usr/local/bin/python
# coding: utf-8
import discord
import os
import re
import json
import asyncio
from datetime import datetime
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class logs(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.Cog.listener()
    async def on_message_edit(self,before, after):
        try:
            with open(filename, mode='r') as f:
                json_data = json.load(f)
        except json.JSONDecodeError:
            print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
        else:
            if json_data[0][str(after.guild.id)][0]['logs']=='on':
                if len(json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs'])>0:
                    if before.author.bot:
                        return
                    if before.content==None:
                        return
                    elif after.content==None:
                        return
                    embemb = discord.Embed(colour=discord.Color.blue(),description=
                    f"**{before.author.name} изменил своё сообщение в {before.channel.name}**\n**Канал:** {before.channel.mention}\n**До:** ```{before.content}```\n**После:** ```{after.content}```\n**Айди:**\n ```Юзер: {after.author.id}\nСообщение: {after.id}```")
                    embemb.set_author(name=f"{before.author.name}({before.author.id})",icon_url=before.author.avatar_url)
                    embemb.set_footer(text=f"{self.client.user.name}",icon_url=self.client.user.avatar_url)
                    for channel_id in json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs']:
                        channel = self.client.get_channel(channel_id)
                        await channel.send(embed=embemb)
    @commands.Cog.listener()
    async def on_raw_message_delete(self,payload):
        try:
            with open(filename, mode='r') as f:
                json_data = json.load(f)
        except json.JSONDecodeError:
            print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
        else:
            if json_data[0][str(payload.guild_id)][0]['logs']=='on':
                if len(json_data[0][str(payload.guild_id)][1]['log_channels']['basic-logs'])>0:
                    if payload.cached_message.content == None:
                        return
                    the_channel=self.client.get_channel(payload.channel_id)
                    embemb = discord.Embed(colour=discord.Color.red(), description=
                    f"**Удалил сообщение в:** {the_channel}\n**Содержание:** ```{payload.cached_message.content}```\n**Айди:**\n```Юзер: {payload.cached_message.author.id}\nСообщение: {payload.message_id}```")
                    embemb.set_author(name=f"{payload.cached_message.author.name}({payload.cached_message.author.id})", icon_url=payload.cached_message.author.avatar_url)
                    embemb.set_footer(text=f"{self.client.user.name}",icon_url=self.client.user.avatar_url)
                    for channel_id in json_data[0][str(payload.guild_id)][1]['log_channels']['basic-logs']:
                        channel = self.client.get_channel(channel_id)
                        await channel.send(embed=embemb)
    @commands.Cog.listener()
    async def on_member_join(self,member):
        try:
            with open(filename, mode='r') as f:
                json_data = json.load(f)
        except json.JSONDecodeError:
            print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
        else:
            if str(member.guild.id) in json_data[0]:
                if json_data[0][str(member.guild.id)][0]['mod-automod']=='on' and str(member.id) in json_data[0][str(member.guild.id)][1]['muted']:
                    role =  discord.utils.get(member.guild.roles,name='Muted')
                    await member.add_roles(role)
                if json_data[0][str(member.guild.id)][0]['economy']=='on' and str(member.id) not in json_data[0][str(member.guild.id)][1]['balance'] and str(member.id) not in json_data[0][str(member.guild.id)][1]['marry'] and str(member.id) not in json_data[0][str(member.guild.id)][1]['business_owners']:
                    with open(filename,mode='w') as f:
                        json_data[0][str(member.guild.id)][1]['balance'][str(member.id)]=0
                        json_data[0][str(member.guild.id)][1]['marry'][str(member.id)]=None
                        json_data[0][str(member.guild.id)][1]['business_owners'][str(member.id)]=None
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                if json_data[0][str(member.guild.id)][0]['lvl']=='on' and str(member.id) not in json_data[0][str(member.guild.id)][1]['lvl'] and str(member.id) not in json_data[0][str(member.guild.id)][1]['exp']:
                    with open(filename,mode='w') as f:
                        json_data[0][str(member.guild.id)][1]['lvl'][str(member.id)]=0
                        json_data[0][str(member.guild.id)][1]['exp'][str(member.id)]=0
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                if json_data[0][str(member.guild.id)][0]['logs']=='on':
                    if len(json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs'])>0 and len(json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye'])>0:
                        embemb = discord.Embed(colour=discord.Color.green(), description=
                        f"**{member.mention} вошёл:**\n**Имя:** {member.mention}```({member.id})```\n**Дата захода:** ```{member.joined_at}```\n**Возраст аккаунта:** ```{(datetime.today()-member.created_at)}```\n**Кол-во людей:** {len(member.guild.members)}\n**Айди:** ```Юзер: {member.id}\n Сервер: {str(member.guild.id)}```")
                        embemb.set_author(name=f"{member.name}", icon_url=member.avatar_url)
                        embemb.set_footer(text=f"{self.client.user.name}",icon_url=self.client.user.avatar_url)
                        for channel_id in json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs']:
                            channel=self.client.get_channel(int(channel_id))
                            await channel.send(embed=embemb)
                        for channel2_id in json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye']:
                            channel2=self.client.get_channel(int(channel2_id))
                            await channel2.send(f"Привет, {member.mention}, добро пожаловать на {member.guild.name}!")
    @commands.Cog.listener()
    async def on_member_remove(self,member):
        try:
            with open(filename, mode='r') as f:
                json_data = json.load(f)
        except json.JSONDecodeError:
            print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
        else:
            if str(member.guild.id) in json_data[0]:
                if json_data[0][str(member.guild.id)][0]['economy']=='on' and str(member.id) in json_data[0][str(member.guild.id)][1]['balance'] and str(member.id) in json_data[0][str(member.guild.id)][1]['marry'] and str(member.id) in json_data[0][str(member.guild.id)][1]['business_owners']:
                    with open(filename,mode='w') as f:
                        json_data[0][str(member.guild.id)][1]['balance'].pop(str(member.id))
                        json_data[0][str(member.guild.id)][1]['marry'].pop(str(member.id))
                        json_data[0][str(member.guild.id)][1]['business_owners'].pop(str(member.id))
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                if json_data[0][str(member.guild.id)][0]['lvl']=='on' and str(member.id) in json_data[0][str(member.guild.id)][1]['lvl'] and str(member.id) in json_data[0][str(member.guild.id)][1]['exp']:
                    with open(filename,mode='w') as f:
                        json_data[0][str(member.guild.id)][1]['lvl'].pop(str(member.id))
                        json_data[0][str(member.guild.id)][1]['exp'].pop(str(member.id))
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                if json_data[0][str(member.guild.id)][0]['logs']=='on':
                    if len(json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs'])>0 and len(json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye'])>0:
                        listofroles=[]
                        for role in member.roles:
                            listofroles.append(str(role.name))
                        embemb = discord.Embed(colour=discord.Color.red(), description=
                        f"**{member.name} вышел:**\n**Имя:** **{member.name}({member.id}){member.mention}**\n**Роли:** {listofroles}\n**Айди:** ```Юзер: {member.id}```")
                        listofroles.clear()
                        embemb.set_author(name=f"{member.name}", icon_url=member.avatar_url)
                        embemb.set_footer(text=f"{self.client.user.name}",icon_url=self.client.user.avatar_url)
                        for channel_id in json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs']:
                            channel = self.client.get_channel(int(channel_id))
                            await channel.send(embed=embemb)
                        for channel2_id in json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye']:
                            channel2 = self.client.get_channel(int(channel2_id))
                            await channel2.send(f"**{member.name} покинул нас!**")
    @commands.Cog.listener()
    async def on_member_update(self,before,after):
        try:
            with open(filename, mode='r') as f:
                json_data = json.load(f)
        except json.JSONDecodeError:
            print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
        else:
            if str(after.guild.id) in json_data[0]:
                if json_data[0][str(after.guild.id)][0]['logs']=='on':
                    if len(json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs'])>0:
                        list_of_roles = []
                        async for entry in after.guild.audit_logs(limit=1,user=after.id,action=discord.AuditLogAction.member_role_update):
                            for role in entry.target.roles:
                                list_of_roles.append(role.name)
                            embemb = discord.Embed(colour=discord.Color.red(), description=f'**У {entry.target.name} обновились роли**\n{list_of_roles}')
                            list_of_roles.clear()
                            embemb.set_author(name=f"{before.name}", icon_url=before.avatar_url)
                            embemb.set_footer(text=f"{self.client.user.name}",icon_url=self.client.user.avatar_url)
                            for channel_id in json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs']:
                                channel = self.client.get_channel(int(channel_id))
                                await channel.send(embed=embemb)
def setup(client):
    client.add_cog(logs(client))