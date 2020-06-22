#!/usr/local/bin/python
# coding: utf-8
import discord
import os
import re
import json
import time
import random
import typing
import asyncio
import requests
import youtube_dl
from datetime import datetime
from collections import Counter
import urllib.parse, urllib.request
from discord.ext import commands,tasks
from discord.ext.commands import BucketType
filename='all_data.json'

class mod_automod(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['м','mute','m'])
    async def мут(self,ctx,member: discord.Member,timename=None,*,reason=None):
        author = ctx.author
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if reason!=None and member!=author:
            if timename!=None and member.top_role<=author.top_role:
                if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
                    if discord.Permissions(kick_members=True) in ctx.author.guild_permissions:
                        role=discord.utils.get(ctx.guild.roles,name='Muted')
                        if role not in member.roles:
                            if member.id not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                await member.add_roles(role)
                                with open(filename,mode='w') as f:
                                    json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red())
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red())
                                emb2 = discord.Embed(colour=discord.Color.green())
                                emb2.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green())
                                emb3.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                results00 = re.findall(r'[a-z,A-Z,а-я, А-Я]+',timename.lower())
                                results11 = re.findall(r'\d+',timename)
                                if timename in ['inf','навсегда','беск']:
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили навсегда',embed=emb0)
                                elif results00 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s']]:
                                    time1=''
                                    for i in results11:
                                        time1+=i
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} секунд',embed=emb0)
                                    await asyncio.sleep(int(time1))
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                elif results00 in [['min'],['мин'],['minute'],['minutes'],['минут']]:
                                    time1=''
                                    for i in results11:
                                        time1+=i
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} минут',embed=emb0)
                                    await asyncio.sleep(int(time1)*60)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                elif results00 in [['ч'],['час'],['hour'],['hours'],['часов']]:
                                    time1=''
                                    for i in results11:
                                        time1+=i
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} часов',embed=emb0)
                                    await asyncio.sleep(int(time1)*3600)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                elif results00 in [['д'],['дней'],['день'],['day'],['days']]:
                                    time1=''
                                    for i in results11:
                                        time1+=i
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'✅ {member.name} замутили на {int(time1)} дней',embed=emb0)
                                    await asyncio.sleep(int(time1)*86400)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                elif results00 in [['нед'],['недель'],['weeks'],['week'],['неделя']]:
                                    time1=''
                                    for i in results11:
                                        time1+=i
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'✅ {member.name} замутили на {int(time1)} недель',embed=emb0)
                                    await asyncio.sleep(int(time1)*604800)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                elif results00 in [['мес'],['месяц'],['месяцев'],['month'],['months']]:
                                    time1=''
                                    for i in results11:
                                        time1+=i
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'✅ {member.name} замутили на {int(time1)} месяцев',embed=emb0)
                                    await asyncio.sleep(int(time1)*2419200)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                elif results00 in [['лет'],['год'],['year'],['years']]:
                                    time1=''
                                    for i in results11:
                                        time1+=i
                                    emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                    emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'✅ {member.name} замутили на {int(time1)} лет',embed=emb0)
                                    await asyncio.sleep(int(time1)*29030400)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес,лет).**')
                        else:
                            await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                    elif len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
                        for role_id in json_data[0][str(ctx.guild.id)][1]['Moderation']:
                            role = ctx.guild.get_role(role_id)
                            if role in ctx.author.roles:
                                role2=discord.utils.get(ctx.guild.roles,name='Muted')
                                if role2 not in member.roles:
                                    if member.id not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role2)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                        emb0 = discord.Embed(colour=discord.Color.red())
                                        emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                        emb1 = discord.Embed(colour=discord.Color.red())
                                        emb2 = discord.Embed(colour=discord.Color.green())
                                        emb2.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                        emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                        emb3 = discord.Embed(colour=discord.Color.green())
                                        emb3.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                        results00 = re.findall(r'[a-z,A-Z,а-я, А-Я]+',timename.lower())
                                        results11 = re.findall(r'\d+',timename)
                                        if timename in ['inf','навсегда','беск']:
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(content=f'✅ {member.name} замутили навсегда',embed=emb0)
                                        elif results00 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s']]:
                                            time1=''
                                            for i in results11:
                                                time1+=i
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} секунд',embed=emb0)
                                            await asyncio.sleep(int(time1))
                                            await member.remove_roles(role)
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                            await ctx.send(embed=emb2)
                                            await member.send(embed=emb3)
                                        elif results00 in [['min'],['мин'],['minute'],['minutes'],['минут']]:
                                            time1=''
                                            for i in results11:
                                                time1+=i
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} минут',embed=emb0)
                                            await asyncio.sleep(int(time1)*60)
                                            await member.remove_roles(role)
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                            await ctx.send(embed=emb2)
                                            await member.send(embed=emb3)
                                        elif results00 in [['ч'],['час'],['hour'],['hours'],['часов']]:
                                            time1=''
                                            for i in results11:
                                                time1+=i
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} часов',embed=emb0)
                                            await asyncio.sleep(int(time1)*3600)
                                            await member.remove_roles(role)
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                            await ctx.send(embed=emb2)
                                            await member.send(embed=emb3)
                                        elif results00 in [['д'],['дней'],['день'],['day'],['days']]:
                                            time1=''
                                            for i in results11:
                                                time1+=i
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(f'✅ {member.name} замутили на {int(time1)} дней',embed=emb0)
                                            await asyncio.sleep(int(time1)*86400)
                                            await member.remove_roles(role)
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                            await ctx.send(embed=emb2)
                                            await member.send(embed=emb3)
                                        elif results00 in [['нед'],['недель'],['weeks'],['week'],['неделя']]:
                                            time1=''
                                            for i in results11:
                                                time1+=i
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(f'✅ {member.name} замутили на {int(time1)} недель',embed=emb0)
                                            await asyncio.sleep(int(time1)*604800)
                                            await member.remove_roles(role)
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                            await ctx.send(embed=emb2)
                                            await member.send(embed=emb3)
                                        elif results00 in [['мес'],['месяц'],['месяцев'],['month'],['months']]:
                                            time1=''
                                            for i in results11:
                                                time1+=i
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(f'✅ {member.name} замутили на {int(time1)} месяцев',embed=emb0)
                                            await asyncio.sleep(int(time1)*2419200)
                                            await member.remove_roles(role)
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                            await ctx.send(embed=emb2)
                                            await member.send(embed=emb3)
                                        elif results00 in [['лет'],['год'],['year'],['years']]:
                                            time1=''
                                            for i in results11:
                                                time1+=i
                                            emb0.description(f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                            emb1.description(f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                            await member.send(embed=emb1)
                                            await ctx.send(f'✅ {member.name} замутили на {int(time1)} лет',embed=emb0)
                                            await asyncio.sleep(int(time1)*29030400)
                                            await member.remove_roles(role)
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                            await ctx.send(embed=emb2)
                                            await member.send(embed=emb3)
                                        else:
                                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес,лет).**')
                                else:
                                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                else:
                    await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
            else:
                await ctx.send(f'**❌ {author.mention} вы не можете замутить не указав времени.**')        
        else:
            await ctx.send(f'**❌ {author.mention} вы не можете замутить без причины.**')
    @commands.command(aliases=['unmute'])
    async def анмут(self,ctx,member:discord.Member):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
            if discord.Permissions(kick_members=True) in ctx.author.guild_permissions:
                role=discord.utils.get(ctx.guild.roles,name='Muted')
                if role in member.roles:
                    await member.remove_roles(role)
                    with open(filename,mode='w') as f:
                        if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await member.send(f'**✅ {member.name} вас размутил(-а) {author.name}**')
                    await ctx.send(f'**✅ {author.name} вы размутили {member.name}**')
                else:
                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                        with open(filename,mode='w') as f:
                            if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(f'**❌ {author.name} у {member.name} нету роли Muted**')
                    else:
                        await ctx.send(f'**❌ {author.name} у {member.name} нету роли Muted**')
            elif len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
                for role_id in json_data[0][str(ctx.guild.id)][1]['Moderation']:
                    role = ctx.guild.get_role(role_id)
                    if role in ctx.author.roles:
                        role2=discord.utils.get(ctx.guild.roles,name='Muted')
                        if role2 in member.roles:
                            await member.remove_roles(role2)
                            with open(filename,mode='w') as f:
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await member.send(f'**✅ {member.name} вас размутил(-а) {author.name}**')
                            await ctx.send(f'**✅ {author.name} вы размутили {member.name}**')
                        else:
                            if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                with open(filename,mode='w') as f:
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                await ctx.send(f'**❌ {author.name} у {member.name} нету роли Muted**')
                            else:
                                await ctx.send(f'**❌ {author.name} у {member.name} нету роли Muted**')
        else:
            await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')  
    @commands.command(aliases=['в','warn','w'])
    async def варн(self,ctx,member:discord.Member,*,reason=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
            if discord.Permissions(kick_members=True) in ctx.author.guild_permissions:
                if reason!=None:
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Предупреждение\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    await member.send(embed=emb0)
                    await ctx.send(embed=emb0)
            elif len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
                for role_id in json_data[0][str(ctx.guild.id)][1]['Moderation']:
                    role = ctx.guild.get_role(role_id)
                    if role in ctx.author.roles:
                        if reason!=None:
                            emb0 = discord.Embed(colour=discord.Color.red(),description=
                            f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Предупреждение\n**Причина:** {reason}')
                            emb0.set_author(name=author.name,icon_url=author.avatar_url)
                            await member.send(embed=emb0)
                            await ctx.send(embed=emb0)
        else:
            await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
def setup(client):
    client.add_cog(mod_automod(client))