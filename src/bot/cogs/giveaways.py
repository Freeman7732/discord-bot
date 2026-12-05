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
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class giveaways(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['giveaway','gw'])
    async def рулетка(self, ctx, timename=None, winners: int = None, name=None, channel: discord.TextChannel = None, role: discord.Role = None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data=json.load(f)
        author = ctx.author
        await ctx.send('Введите время в формате: Число | Единица измерения(сек,мин и т.д.)')
        try:
            message = await self.client.wait_for('message',timeout=30.0)
        except asyncio.TimeoutError:
            emb = discord.Embed(
                color=discord.Colour.red(),
                description='❌ **Вы не успели**'
            )
            await ctx.send(embed=emb)
        else:
            if len(re.findall(r'\d+', message.content))>0 and len(re.findall(r'[а-я, А-Я]+', message.content))>0:
                results=re.findall(r'[а-я, А-Я]+', message.content)
                if results in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s']]:
                    results2=re.findall(r'\d+', message.content)
                    time = ''
                    for i in results2:
                        time+=i
                elif results in [['min'],['мин'],['minute'],['minutes'],['минут']]:
                    results2=re.findall(r'\d+', message.content)
                    time = ''
                    for i in results2:
                        time+=i
                elif results in [['ч'],['час'],['hour'],['hours'],['часов']]:
                    results2=re.findall(r'\d+', message.content)
                    time = ''
                    for i in results2:
                        time+=i
                elif results in [['д'],['дней'],['день'],['day'],['days']]:
                    results2=re.findall(r'\d+', message.content)
                    time = ''
                    for i in results2:
                        time+=i
                elif results in [['нед'],['недель'],['weeks'],['week'],['неделя']]:
                    results2=re.findall(r'\d+', message.content)
                    time = ''
                    for i in results2:
                        time+=i
                elif results in [['мес'],['месяц'],['месяцев'],['month'],['months']]:
                    results2=re.findall(r'\d+', message.content)
                    time = ''
                    for i in results2:
                        time+=i
                else:
                    emb = discord.Embed(
                        color=discord.Colour.red(),
                        description=f'❌ **{author.mention} Вы не ввели один из аргументов (сек,мин,ч,д,нед,мес)**'
                    )
                    await ctx.send(embed=emb)
            else:
                emb = discord.Embed(
                    color=discord.Colour.red(),
                    description='❌ **Нам не удалось обнаружить число или единицу измерения**'
                )
                await ctx.send(embed=emb)
        with open(filename, mode='w') as f:
            try:
                json_data[0][str(ctx.guild.id)][1]['winners_count']=winners
            except:
                print('Ошибка №0 команда giveaway')
            else:
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        winners_count = json_data[0][str(ctx.guild.id)][1]['winners_count']
        if name != None:
            if chan_id != 0 and chan_id > 0:
                if role0 != 0 and role0 > 0:
                    if timename != None:
                        if winners != 0 and winners > 0:
                            results00 = re.findall(r'[а-я, А-Я]{3}', timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}', timename)
                            results11 = re.findall(r'\d', timename)
                            if results00 == ['сек']:
                                time1 = ''
                                for i in results11:
                                    time1 += i
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} секунд
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00 == ['мин']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*60
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} минут
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01 == ['ч']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(60**2)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.blue(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} часов
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01 == ['д']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((60**2)*24)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} дней
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00 == ['нед']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(((60**2)*24)*7)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} недель
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00 == ['мес']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((((60**2)*24)*7)*4)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} месяцев
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')
                else:
                    if timename != None:
                        if winners != 0 and winners > 0:
                            results00 = re.findall(r'[а-я, А-Я]{3}', timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}', timename)
                            results11 = re.findall(r'\d', timename)
                            if results00 == ['сек']:
                                time1 = ''
                                for i in results11:
                                    time1 += i
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} секунд
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00 == ['мин']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*60
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} минут
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01 == ['ч']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(60**2)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} часов
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01 == ['д']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((60**2)*24)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} дней
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00 == ['нед']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(((60**2)*24)*7)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} недель
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00 == ['мес']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((((60**2)*24)*7)*4)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} месяцев
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')
            else:
                if role0 != 0 and role0 > 0:
                    if timename != None:
                        if winners != 0 and winners > 0:
                            results00 = re.findall(r'[а-я, А-Я]{3}', timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}', timename)
                            results11 = re.findall(r'\d', timename)
                            if results00 == ['сек']:
                                time1 = ''
                                for i in results11:
                                    time1 += i
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} секунд
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results00 == ['мин']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*60
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} минут
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results01 == ['ч']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(60**2)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} часов
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results01 == ['д']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((60**2)*24)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} дней
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results00 == ['нед']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(((60**2)*24)*7)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} недель
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results00 == ['мес']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((((60**2)*24)*7)*4)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} месяцев
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')
                else:
                    if timename != None:
                        if winners != 0 and winners > 0:
                            results00 = re.findall(r'[а-я, А-Я]{3}', timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}', timename)
                            results11 = re.findall(r'\d', timename)
                            if results00 == ['сек']:
                                time1 = ''
                                for i in results11:
                                    time1 += i
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} секунд
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results00 == ['мин']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*60
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} минут
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results01 == ['ч']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(60**2)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} часов
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results01 == ['д']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((60**2)*24)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} дней
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results00 == ['нед']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(((60**2)*24)*7)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} недель
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results00 == ['мес']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((((60**2)*24)*7)*4)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} месяцев
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')
        else:
            if chan_id != 0 and chan_id > 0:
                if role0 != 0 and role0 > 0:
                    if timename != None:
                        if winners != 0 and winners > 0:
                            results00 = re.findall(r'[а-я, А-Я]{3}', timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}', timename)
                            results11 = re.findall(r'\d', timename)
                            if results00 == ['сек']:
                                time1 = ''
                                for i in results11:
                                    time1 += i
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} секунд
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00 == ['мин']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*60
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} минут
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01 == ['ч']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*(60**2)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} часов
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01 == ['д']:
                                time1 = ''
                                for i in results11:
                                    time1 += i*((60**2)*24)
                                winners_count = winners
                                if len(участники) != 0:
                                    участники.clear()
                                for lol in results11:
                                    i += lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**', colour=discord.Color.dark_purple(), description=f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} дней
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00==['нед']:
                                time1=''
                                for i in results11:
                                    time1+=i*(((60**2)*24)*7)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} недель
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:  
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00==['мес']:
                                time1=''
                                for i in results11:
                                    time1+=i*((((60**2)*24)*7)*4)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} месяцев
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    role = discord.utils.get(ctx.guild.roles, id=role0)
                                    if role in ctx.guild.roles:
                                        async def printer():
                                            now = time.time()
                                            endT = now+int(time1)
                                            endD = datetime.fromtimestamp(endT) 
                                            while datetime.today()<=endD:
                                                for reaction in message3.reactions:
                                                    async for user in reaction.users():
                                                        if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                            участники.append(user.mention)
                                                        else:
                                                            await message3.remove_reaction(emoji1, user)
                                                await asyncio.sleep(1.0)
                                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                            f'''
                                            {random.sample(участники, winners)}
                                            ''')
                                            await channel1.send(embed=emb2)
                                        await printer()
                                    else:
                                        await ctx.send(f'Роли под айди {role0} нет')
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')
                else:
                    if timename!=None:
                        if winners!=0 and winners>0:
                            results00 = re.findall(r'[а-я, А-Я]{3}',timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}',timename)
                            results11 = re.findall(r'\d',timename)
                            if results00==['сек']:
                                time1=''
                                for i in results11:
                                    time1+=i
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} секунд
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)   
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00==['мин']:
                                time1=''
                                for i in results11:
                                    time1+=i*60
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} минут
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)  
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01==['ч']:
                                time1=''
                                for i in results11:
                                    time1+=i*(60**2)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} часов
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)  
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results01==['д']:
                                time1=''
                                for i in results11:
                                    time1+=i*((60**2)*24)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} дней
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1) 
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00==['нед']:
                                time1=''
                                for i in results11:
                                    time1+=i*(((60**2)*24)*7)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} недель
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1)
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            elif results00==['мес']:
                                time1=''
                                for i in results11:
                                    time1+=i*((((60**2)*24)*7)*4)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                channel1 = self.client.get_channel(chan_id)
                                if channel1 in ctx.guild.channels:
                                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                                    f'''
                                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                    Время до окончания - {int(i)} месяцев
                                    Составил - {author.mention}
                                    ''')
                                    message3 = await channel1.send(embed=emb)
                                    await message3.add_reaction(emoji1) 
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT)
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Канала под айди {chan_id} нет')
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')
            else:
                if role0!=0 and role0>0:
                    if timename!=None:
                        if winners!=0 and winners>0:
                            results00 = re.findall(r'[а-я, А-Я]{3}',timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}',timename)
                            results11 = re.findall(r'\d',timename)
                            if results00==['сек']:
                                time1=''
                                for i in results11:
                                    time1+=i
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear() 
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} секунд
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results00==['мин']:
                                time1=''
                                for i in results11:
                                    time1+=i*60
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear() 
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} минут
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:  
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results01==['ч']:
                                time1=''
                                for i in results11:
                                    time1+=i*(60**2)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear() 
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} часов
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles: 
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results01==['д']:
                                time1=''
                                for i in results11:
                                    time1+=i*((60**2)*24)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear() 
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} дней
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:   
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results00==['нед']:
                                time1=''
                                for i in results11:
                                    time1+=i*(((60**2)*24)*7)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol 
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} недель
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles: 
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            elif results00==['мес']:
                                time1=''
                                for i in results11:
                                    time1+=i*((((60**2)*24)*7)*4)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear() 
                                for lol in results11:
                                    i+=lol
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} месяцев
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:  
                                    async def printer():
                                        now = time.time()
                                        endT = now+int(time1)
                                        endD = datetime.fromtimestamp(endT) 
                                        while datetime.today()<=endD:
                                            for reaction in message3.reactions:
                                                async for user in reaction.users():
                                                    if role in user.roles and reaction.emoji==emoji1 and not user.bot:
                                                        участники.append(user.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1, user)
                                            await asyncio.sleep(1.0)
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await ctx.send(embed=emb2)
                                    await printer()
                                else:
                                    await ctx.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')      
                else:
                    if timename!=None:
                        if winners!=0 and winners>0:
                            results00 = re.findall(r'[а-я, А-Я]{3}',timename)
                            results01 = re.findall(r'[а-я, А-Я]{1}',timename)
                            results11 = re.findall(r'\d',timename)
                            winners_count=winners
                            if results00==['сек']:
                                time1=''
                                for i in results11:
                                    time1+=i
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()  
                                for lol in results11:
                                    i+=lol   
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} секунд
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)  
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results00==['мин']:
                                time1=''
                                for i in results11:
                                    time1+=i*60
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()   
                                for lol in results11:
                                    i+=lol  
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} минут
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)  
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results01==['ч']:
                                time1=''
                                for i in results11:
                                    time1+=i*(60**2)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()  
                                for lol in results11:
                                    i+=lol   
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} часов
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results01==['д']:
                                time1=''
                                for i in results11:
                                    time1+=i*((60**2)*24)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()   
                                for lol in results11:
                                    i+=lol  
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} дней
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()
                            elif results00==['нед']:
                                time1=''
                                for i in results11:
                                    time1+=i*(((60**2)*24)*7)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()   
                                for lol in results11:
                                    i+=lol 
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} недель
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer() 
                            elif results00==['мес']:
                                time1=''
                                for i in results11:
                                    time1+=i*((((60**2)*24)*7)*4)
                                winners_count=winners
                                if len(участники)!=0:
                                    участники.clear()
                                for lol in results11:
                                    i+=lol   
                                emoji1 = '👌'
                                emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                                f'''
                                Нажмите реакцию {emoji1} ниже, чтобы участвовать
                                Время до окончания - {int(i)} месяцев
                                Составил - {author.mention}
                                ''')
                                message3 = await ctx.send(embed=emb)
                                await message3.add_reaction(emoji1)
                                async def printer():
                                    now = time.time()
                                    endT = now+int(time1)
                                    endD = datetime.fromtimestamp(endT)
                                    while datetime.today()<=endD:
                                        for reaction in message3.reactions:
                                            async for user in reaction.users():
                                                if reaction.emoji==emoji1 and not user.bot:
                                                    участники.append(user.mention)
                                        await asyncio.sleep(1.0)
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await ctx.send(embed=emb2)
                                await printer()     
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                        else:
                            await ctx.send(f'Нельзя установить кол-во победителей на {winners}')
                    else:
                        await ctx.send(f'Нельзя установить таймер на {time1} секунд')
    @commands.command(aliases=['reroll'])
    async def рерол(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data=json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['giveaway']=='on':
            if commands.has_permissions(manage_guild=True) or commands.has_role('Giveaways'):
                участники = json_data[0][str(ctx.guild.id)][1]['участники']
                winners_count = json_data[0][str(ctx.guild.id)][1]['winners_count']
                emb = discord.Embed(
                    title='**Победители**',
                    colour=discord.Color.red(),
                    description=f'{random.sample(участники, winners_count)}')
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент Giveaway в настройках!**')
def setup(client):
    client.add_cog(giveaways(client))