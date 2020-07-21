#!/usr/local/bin/python
# coding: utf-8
import discord
import re
import json
import asyncio
from typing import Optional
from discord.ext import commands
filename='all_data.json'

class Moderation(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['м','mute','m'])
    async def мут(self,ctx,member:discord.Member,time_name:str,*,reason:Optional[str]):
        author = ctx.author
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if member!=author:
            if author.top_role>member.top_role:
                if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                        if ctx.author.guild_permissions.kick_members==True:
                            role=discord.utils.get(ctx.guild.roles,name='HC_Muted')
                            if role not in member.roles and member.id not in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                await member.add_roles(role)
                                with open(filename,mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].append(member.id)
                                    except:
                                        print('Ошибка №0 команда mute')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red())
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb0.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red())
                                emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                emb2 = discord.Embed(
                                    colour=discord.Color.green(),
                                    description=(
                                        f'**Юзер:** {member.name} ({member.id})\n'
                                        '**Действие:** Анмут\n'
                                        '**Причина:** Автоматический анмут'
                                    )
                                )
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                emb3 = discord.Embed(
                                    colour=discord.Color.green(),
                                    description=(
                                        f'**Сервер:** {ctx.guild.name}\n'
                                        f'**Автор:** {author.mention}\n'
                                        '**Действие:** Анмут\n'
                                        '**Причина:** Автоматический анмут'
                                    )
                                )
                                emb3.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                results00 = re.findall(r'[a-z,A-Z,а-я, А-Я]+',time_name.lower())
                                results11 = re.findall(r'\d+',time_name)
                                if time_name in ['inf','навсегда','беск']:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №1 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №2 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №3 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №4 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №5 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №6 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №7 команда mute')
                                            else:
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                        await ctx.send(embed=emb2)
                                        await member.send(embed=emb3)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ **{ctx.author.mention} в введенном вами {time_name} не удалось распознать время**'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **{member.mention} уже замьючен**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
                            role=discord.utils.get(ctx.guild.roles,name='HC_Muted')
                            if role not in member.roles and member.id not in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                await member.add_roles(role)
                                with open(filename,mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].append(member.id)
                                    except:
                                        print('Ошибка №0 команда mute')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red())
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb0.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red())
                                emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                emb2 = discord.Embed(
                                    colour=discord.Color.green(),
                                    description=(
                                        f'**Юзер:** {member.name} ({member.id})\n'
                                        '**Действие:** Анмут\n'
                                        '**Причина:** Автоматический анмут'
                                    )
                                )
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb2.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                emb3 = discord.Embed(
                                    colour=discord.Color.green(),
                                    description=(
                                        f'**Сервер:** {ctx.guild.name}\n'
                                        f'**Автор:** {author.mention}\n'
                                        '**Действие:** Анмут\n'
                                        '**Причина:** Автоматический анмут'
                                    )
                                )
                                emb3.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                results00 = re.findall(r'[a-z,A-Z,а-я, А-Я]+',time_name.lower())
                                results11 = re.findall(r'\d+',time_name)
                                if time_name in ['inf','навсегда','беск']:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №1 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №2 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №3 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №4 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №5 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №6 команда mute')
                                            else:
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
                                    if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                            except:
                                                print('Ошибка №7 команда mute')
                                            else:
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                        await ctx.send(embed=emb2)
                                        await member.send(embed=emb3)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Colour.red(),
                                        description=f'❌ **{ctx.author.mention} в введенном вами {time_name} не удалось распознать время**'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **{member.mention} уже замьючен**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Ваша роль недостаточно высока для мута данного человека**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            emb=discord.Embed(
                colour=discord.Colour.red(),
                description=f'❌ **Не пытайтесь замутить самого себя**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
            await ctx.send(embed=emb,delete_after=10.0)
    @commands.command(aliases=['unmute'])
    async def анмут(self,ctx,member:discord.Member,reason:Optional[str]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.kick_members==True:
                    role=discord.utils.get(ctx.guild.roles,name='HC_Muted')
                    if role in member.roles:
                        await member.remove_roles(role)
                        with open(filename,mode='w') as f:
                            if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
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
                        emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await member.send(embed=emb)
                        await ctx.send(embed=emb1)
                    else:
                        if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                            with open(filename,mode='w') as f:
                                if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                    json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **У {member.mention} нет роли {role.mention}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **У {member.mention} нет роли {role.mention}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников или {json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
                    role=discord.utils.get(ctx.guild.roles,name='HC_Muted')
                    if role in member.roles:
                        await member.remove_roles(role)
                        with open(filename,mode='w') as f:
                            if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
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
                        emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await member.send(embed=emb)
                        await ctx.send(embed=emb1)
                    else:
                        if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                            with open(filename,mode='w') as f:
                                if member.id in json_data[0][str(ctx.guild.id)][1]['moderation']['muted']:
                                    json_data[0][str(ctx.guild.id)][1]['moderation']['muted'].remove(member.id)
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **У {member.mention} нет роли {role.mention}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **У {member.mention} нет роли {role.mention}'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)  
    @commands.command(aliases=['в','warn','w'])
    async def варн(self,ctx,member:discord.Member,*,reason:Optional[str]):
        await ctx.message.delete()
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
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            await ctx.send(embed=emb1)      
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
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
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await member.send(embed=emb)
                            await ctx.send(embed=emb1)      
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Ваша роль недостаточно высока для варна данного человека**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь предупредить самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=10.0)
    @commands.command(aliases=['ban','b','б'])
    async def бан(self,ctx,member:discord.Member,*,reason:Optional[str]):
        await ctx.message.delete()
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
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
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
                            try:
                                await member.send(embed=emb1)
                                await member.ban(reason=reason,delete_message_days=0)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право банить участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
                            emb = discord.Embed(
                                colour=discord.Colour.red(),
                                description=(
                                    f'**Юзер:** {member.name}#{member.discriminator} ({member.id})\n'
                                    '**Действие:** Бан\n'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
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
                            try:
                                await member.send(embed=emb1)
                                await member.ban(reason=reason,delete_message_days=0)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Не пытайтесь забанить того, чья роль выше вашей**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь забанить самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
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
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.green(),
                            description=(
                                f'**Юзер:** {user.name}#{user.discriminator} ({user.id})\n'
                                '**Действие:** Анбан'
                            )
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.guild.unban(user)
                        await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право банить участников**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
                    try:
                        await ctx.guild.fetch_ban(user)
                    except discord.NotFound:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **{user.name}#{user.discriminator} не забанен**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.green(),
                            description=(
                                f'**Юзер:** {user.name}#{user.discriminator} ({user.id})\n'
                                '**Действие:** Анбан'
                            )
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.guild.unban(user)
                        await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('❌ **Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['кик'])
    async def kick(self,ctx,member:discord.Member,reason:str):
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
                                    '**Действие:** Кик'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            try:
                                await member.send(embed=emb)
                                await member.kick(reason=reason)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                await ctx.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право кикать участников**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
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
                                    '**Действие:** Кик'
                                    f'**Причина:** {reason}'
                                )
                            )
                            emb1.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb1.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            try:
                                await member.send(embed=emb)
                                await member.kick(reason=reason)
                            except:
                                emb=discord.Embed(
                                    colour=discord.Colour.red(),
                                    description=f'❌ **Не удалось забанить {member.mention} попробуйте сделать это вручную**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                await ctx.send(embed=emb1)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Ваша роль недостаточно высока для мута данного человека**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Не пытайтесь кикнуть самого себя**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('❌ **Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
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
                        await ctx.channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=False)
                            }
                        )
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await ctx.send(embed=emb)
                    else:
                        role = ctx.guild.default_role
                        await channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=False)
                            }
                        )
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
                    if channel==None:
                        role = ctx.guild.default_role
                        await ctx.channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=False)
                            }
                        )
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await ctx.send(embed=emb)
                    else:
                        role = ctx.guild.default_role
                        await channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=False)
                            }
                        )
                        emb = discord.Embed(
                            title = '🚨**БЛОКИРОВКА**🚨',
                            colour = discord.Colour.red(),
                            description =f"✅ Чат закрыт, используйте {json_data[0][str(ctx.guild.id)][0]['prefix']}анблок, чтобы его открыть"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await channel.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['unblock'])
    async def анблок(self,ctx,channel:Optional[discord.TextChannel]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.manage_channels==True:
                    if channel==None:
                        role = ctx.guild.default_role
                        await ctx.channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=None)
                            }
                        )
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        role = ctx.guild.default_role
                        await channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=None)
                            }
                        )
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await channel.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
                    if channel==None:
                        role = ctx.guild.default_role
                        await ctx.channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=None)
                            }
                        )
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        role = ctx.guild.default_role
                        await channel.edit(
                            overwrites={
                                role:discord.PermissionOverwrite(send_messages=None)
                            }
                        )
                        emb = discord.Embed(
                            title = '✅**Чат Разблокирован**✅',
                            colour = discord.Colour.green(),
                            description = "✅ Чат открыт"
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f"{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}")
                        await channel.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['clear','очистить','клир','purge'])
    async def очисть(self,ctx,number:int,member:Optional[discord.Member]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                if ctx.author.guild_permissions.manage_messages==True:
                    if member!=None:
                        count=0
                        async for message in member.history(limit=number):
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
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        await ctx.channel.purge(limit=number)
                        emb = discord.Embed(
                            colour=discord.Colour.green(),
                            description=f'✅ **{number} сообщений успешно удалено**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлять каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']) in ctx.author.roles:
                    if member!=None:
                        count=0
                        async for message in member.history(limit=number):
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
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        await ctx.channel.purge(limit=number)
                        emb = discord.Embed(
                            colour=discord.Colour.green(),
                            description=f'✅ **{number} сообщений успешно удалено**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).name}"**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['mass_role','масс_роль','mass-role','масс-роль'])
    @commands.has_permissions(manage_roles=True)
    async def массроль(self,ctx,add_remove:str,first_role:discord.Role,second_role:discord.Role):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if add_remove.lower() in ['добавить','add','доб']:
                count=0
                for member in ctx.guild.members:
                    if first_role in member.roles:
                        await member.add_roles(second_role)
                        count+=1
                emb = discord.Embed(
                    colour=discord.Colour.green(),
                    description=f'✅ **{count} людей успешно получили роль {second_role.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            elif add_remove.lower() in ['убрать','rm','remove','уб']:
                count=0
                for member in ctx.guild.members:
                    if first_role in member.roles:
                        await member.remove_roles(second_role)
                        count+=1
                emb = discord.Embed(
                    colour=discord.Colour.green(),
                    description=f'✅ **У {count} людей успешно удалена роль {second_role.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Введённый вами параметр "{add_remove.lower()}" не подходит, попробуйте Add,Remove**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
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
                if ctx.author.guild.permissions.administrator==True:
                    try:
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=await member.dm_channel.history().flatten()[-1]:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})\n'
                                    else:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'```{all_messages}```'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                    except AttributeError:
                        await member.create_dm()
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=await member.dm_channel.history().flatten()[-1]:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})\n'
                                    else:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'```{all_messages}```'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь права администратора**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles:
                    try:
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=await member.dm_channel.history().flatten()[-1]:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})\n'
                                    else:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'```{all_messages}```'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    except AttributeError:
                        await member.create_dm()
                        messages = await member.dm_channel.history().flatten()
                        all_messages=''
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    if message!=await member.dm_channel.history().flatten()[-1]:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})\n'
                                    else:
                                        all_messages+=f'{member.name}: \n{message.content} \n({message.created_at})'
                            emb=discord.Embed(
                                colour=discord.Colour.orange(),
                                description=f'```{all_messages}```'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Лс {member.name}#{member.discriminator} пустое**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.descriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).name}"**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**')
    @commands.command(aliases=['report'])
    async def репорт(self,ctx,*,arg:str):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][ctx.guid.id][1]['moderation']=='on':
            if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']!=0:
                role = discord.utils.get(ctx.guild.roles,id=json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role'])
                filtered=list(filter(lambda x: role in x.roles, ctx.guild.members))
                for member in filtered:
                    emb = discord.Embed(
                        title='**Репорт**',
                        colour=discord.Color.red(),
                        description=f'{author.mention} **Отправил вам репорт - {arg}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await member.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Роль модерации не задана, невозможно отправить репорт'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url_as(static_format='png',size=1024))
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
def setup(client):
    client.add_cog(Moderation(client))
