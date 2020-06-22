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
if os.path.exists(r'/root/botcool/all_data.json')==False:
    with open(filename, mode='w') as f:
        mydata=[{}]
        json.dump(mydata,f,indent=2,ensure_ascii=False)
guess = {}
TheBoard = {}
player1 = {}
player2 = {}
promo = {}
usage_count = []
def something0():
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        for guild in client.guilds:
            if guild.id not in json_data[0]:
                with open(filename, mode='w') as f:
                    json_data[0][str(guild.id)]=[{
                        'prefix':'=',
                        'premium':'off',
                        'lvl':'off',
                        'economy':'off',
                        'mod-automod':'off',
                        'giveaway':'off',
                        'DJ':'off',
                        'logs':'off',
                        'games':'off'},
                        {
                            'bot-commander-role':0,
                            'member-agree':[]
                        }]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
def get_prefix(client, message):
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        return json_data[0][str(message.guild.id)][0]['prefix']
client = commands.Bot(command_prefix=get_prefix)
client.remove_command('help')
@client.event
async def on_ready():
    something0()
    print('BOT launched')
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей"))
@client.command(aliases=['настройки','set','настрой'])
@commands.has_permissions(manage_server=True)
async def settings(ctx,element=str,elements=str):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if element.lower() in ['prefix','префикс','преф','pref']:
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][0]['prefix']=element
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title=f"**Бот изменил префикс на {elements}!**")
            await ctx.send(embed=emb)
        elif element.lower()==discord.Guild:
            if ctx.author.id==275246622022303754:
                if elements.lower() in ['on','он','вкл']:
                    with open(filename,mode='w') as f:
                        json_data[0][element.id][0]['premium']='on'
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
        elif element.lower() in ['lvl','лвл','levels','level','левел']:
            if json_data[0][str(ctx.guild.id)][0]['lvl']=='off':
                if elements.lower() in ['on','он','вкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['lvl']='on'
                        json_data[0][str(ctx.guild.id)][1]['lvl']={}
                        json_data[0][str(ctx.guild.id)][1]['lvl']['user_data']={}
                        json_data[0][str(ctx.guild.id)][1]['lvl']['limit0']=[]
                        json_data[0][str(ctx.guild.id)][1]['lvl']['exp_on_channels']=[]
                        json_data[0][str(ctx.guild.id)][1]['lvl']['exp_off_channels']=[]
                        json_data[0][str(ctx.guild.id)][1]['lvl']['lvl_roles']={}
                        for user in ctx.guild.members:
                            if not user.bot:
                                json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id]=[]
                                json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id].insert(0,0)
                                json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id].insert(1,0)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно включили лвл в {ctx.guild.name}!')
            elif json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
                if elements.lower() in ['off','офф','выкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['lvl']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('lvl')
                        json_data[0][str(ctx.guild.id)][1].pop('exp')
                        json_data[0][str(ctx.guild.id)][1].pop('limit0')
                        json_data[0][str(ctx.guild.id)][1].pop('exp_on_channels')
                        json_data[0][str(ctx.guild.id)][1].pop('exp_off_channels')
                        json_data[0][str(ctx.guild.id)][1].pop('lvl_roles')
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно выключили левел в {ctx.guild.name}!')
        elif element.lower() in ['economy','экономика','экономи','economics']:
            if json_data[0][str(ctx.guild.id)][0]['economy']=='off':
                if elements.lower() in ['on','он','вкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['economy']='on'
                        json_data[0][str(ctx.guild.id)][1]['economy']={}
                        json_data[0][str(ctx.guild.id)][1]['economy']['value']='HC coins'
                        json_data[0][str(ctx.guild.id)][1]['economy']['start-balance']=0
                        json_data[0][str(ctx.guild.id)][1]['economy']['user_data']={}
                        json_data[0][str(ctx.guild.id)][1]['economy']['business']={}
                        json_data[0][str(ctx.guild.id)][1]['economy']['shop']={}
                        json_data[0][str(ctx.guild.id)][1]['economy']['limit1']=[]
                        json_data[0][str(ctx.guild.id)][1]['economy']['warnings']=[]
                        json_data[0][str(ctx.guild.id)][1]['economy']['money_on_channnels']=[]
                        json_data[0][str(ctx.guild.id)][1]['economy']['money_off_channels']=[]
                        for user in ctx.guild.members:
                            if not user.bot:
                                json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][user.id]=[]
                                json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][user.id].insert(0,0)
                                json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][user.id].insert(1,None)
                                json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][user.id].insert(2,None)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно включили экономику в {ctx.guild.name}!')
            elif json_data[0][str(ctx.guild.id)][0]['economy']=='on':
                if elements.lower() in ['off','офф','выкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['economy']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('economy')
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно выключили экономику в {ctx.guild.name}!')
        elif element.lower() in ['mod-automod','мод-автомод','mod','automod','мод','автомод']:
            if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='off':
                if elements.lower() in ['on','он','вкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['mod-automod']='on'
                        json_data[0][str(ctx.guild.id)][1]['bad_words']=[]
                        json_data[0][str(ctx.guild.id)][1]['muted']=[]
                        json_data[0][str(ctx.guild.id)][1]['Administration']=[702847035153317918]
                        json_data[0][str(ctx.guild.id)][1]['Moderation']=[655752102148177941]
                        json_data[0][str(ctx.guild.id)][1]['Head-Mod']=[703974710832267284]
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    if 'Muted' not in ctx.guild.roles:
                        await ctx.guild.create_role(name='Muted',permissions=discord.Permissions(send_messages=False),hoist=False,mentionable=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно включили авто-мод в {ctx.guild.name}!')
                    await ctx.send(f'{ctx.author.mention} а теперь укажите список плохих слов прописав команду снова!')
            elif json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
                if elements.lower() in ['off','офф','выкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['mod-automod']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('bad_words')
                        json_data[0][str(ctx.guild.id)][1].pop('muted')
                        json_data[0][str(ctx.guild.id)][1].pop('Administration')
                        json_data[0][str(ctx.guild.id)][1].pop('Moderation')
                        json_data[0][str(ctx.guild.id)][1].pop('Head-Mod')
                    if 'Muted' in ctx.guild.roles:
                        role = discord.utils.get(ctx.guild.roles,name='Muted')
                        try:
                            await role.delete()
                        except:
                            pass
                    await ctx.send(f'{ctx.author.mention} вы успешно выключили mod-automod в {ctx.guild.name}!')
        elif element.lower() in ['giveaway','гивэвей','раздачи']:
            if json_data[0][str(ctx.guild.id)][0]['giveaway']=='off':
                if elements.lower() in ['on','он','вкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['giveaway']='on'
                        json_data[0][str(ctx.guild.id)][1]['участники']=[]
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно включили розыгрыши в {ctx.guild.name}!')
            elif json_data[0][str(ctx.guild.id)][0]['giveaway']=='on':
                if elements.lower() in ['off','офф','выкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['giveaway']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('участники')
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно выключили розыгрыши в {ctx.guild.name}!')
        elif element.lower() in ['dj','дж','диджей']:
            if json_data[0][str(ctx.guild.id)][0]['DJ']=='off':
                if elements.lower() in ['on','он','вкл']:
                    if json_data[0][str(ctx.guild.id)][0]['premium']=='on':
                        with open(filename, mode='w') as f:
                            json_data[0][str(ctx.guild.id)][0]['DJ']='on'
                            json_data[0][str(ctx.guild.id)][1]['musics']=[]
                            json_data[0][str(ctx.guild.id)][1]['DJ']=[655078028975669248]
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(f'{ctx.author.mention} вы успешно включили диджея в {ctx.guild.name}!')
                    else:
                        await ctx.send(f'{ctx.author.mention} для начала преобретите премиум')
            elif json_data[0][str(ctx.guild.id)][0]['DJ']=='on':
                if elements.lower() in ['off','офф','выкл']:
                    if json_data[0][str(ctx.guild.id)][0]['premium']=='on':
                        with open(filename, mode='w') as f:
                            json_data[0][str(ctx.guild.id)][0]['DJ']='off'
                            json_data[0][str(ctx.guild.id)][1].pop('musics')
                            json_data[0][str(ctx.guild.id)][1].pop('DJ')
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(f'{ctx.author.mention} вы успешно выключили диджея в {ctx.guild.name}!')
                    else:
                        await ctx.send(f'{ctx.author.mention} для начала преобретите премиум')
        elif element.lower() in ['logs','логи','log','лог']:
            if json_data[0][str(ctx.guild.id)][0]['logs']=='off':
                if elements.lower() in ['on','он','вкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['logs']='on'
                        json_data[0][str(ctx.guild.id)][0]['log_channels']={}
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['hello-goodbye']=[655077252853399592]
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['basic-logs']=[655071977815408640]
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно включили логи в {ctx.guild.name}!')
                    await ctx.send(f'{ctx.author.mention} укажите канал логов приветствий и обычных логов')
            elif json_data[0][str(ctx.guild.id)][0]['logs']=='on':
                if elements.lower() in ['off','офф','выкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['logs']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('log_channels')
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно выключили логи в {ctx.guild.name}!')
        elif element.lower() in ['games','игры','game','game']:
            if json_data[0][str(ctx.guild.id)][0]['games']=='off':
                if elements.lower() in ['on','он','вкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['games']='on'
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    guess[str(ctx.guild.id)]=[]
                    player1[str(ctx.guild.id)]=''
                    player2[str(ctx.guild.id)]=''
                    TheBoard[str(ctx.guild.id)]={
                        'topL':' ', 'topM':' ', 'topR':' ',
                        'midL':' ', 'midM':' ', 'midR':' ',
                        'lowL':' ', 'lowM':' ', 'lowR':' '
                    }
                    if '🤔Ведущий "Угадай-ка"' not in ctx.guild.roles and '👱🏿Ведущий "Крестики-нолики"' not in ctx.guild.roles:
                        await ctx.guild.create_role(name='🤔Ведущий "Угадай-ка"',colour=discord.Color.blue(),hoist=False,mentionable=False,reason='Необходимо для игры')
                        await ctx.guild.create_role(name='👱🏿Ведущий "Крестики-нолики"',colour=discord.Color.red(),hoist=False,mentionable=False,reason='Необходимо для игры') 
                    await ctx.send(f'{ctx.author.mention} вы успешно включили игры в {ctx.guild.name}')
            elif json_data[0][str(ctx.guild.id)][0]['games']=='on':
                if elements.lower() in ['off','офф','выкл']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][0]['games']='off'
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно выключили игры в {ctx.guild.name}!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступны ["Prefix","LVL","Economy","Mod-Automod","Giveaway","DJ","Logs","Games"] основные опции, ["Off","On"] доп. опции')
@client.command(aliases=['экономи_сеттингс','настройки_экономики','настроить_экономику'])
@commands.has_permissions(manage_server=True)
async def economy_settings(ctx,element=str,*,elements=str):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        if element.lower() in ['value','валюта','курс']:
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['value']=elements
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно изменили валюту на {elements}!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "Value"!')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command(aliases=['лог_сеттингс','настройки_логов','настроить_логи'])
@commands.has_permissions(manage_server=True)
async def logs_settings(ctx,element:str,channel:discord.TextChannel):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['logs']=='on':
        if element.lower() in ['hello-goodbye','привет-пока']:
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['log_channels']['hello-goodbye'].append(channel.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно изменили канал логов привет-пока!')
        elif element.lower in ['basic-logs','обычные-логи']:
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['log_channels']['basic-logs'].append(channel.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно изменили канал обычных логов!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступны опции "BASIC-LOGS","HELLO-GOODBYE" и значение "CHANNEL"!')
    else:
        await ctx.send('**❌ Для начала включите элемент LOGS в настройках!**')
@client.command(aliases=['automod_settings','мод_настройки','настроить_мод','автомод_настройки','настроить_автомод'])
@commands.has_permissions(manage_server=True)
async def mod_settings(ctx,element=str,element2=str):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if element.lower() in ['bad_words','плохие_слова','нецензурщина','obscene']:
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['bad_words'].append(element2)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно изменили валюту на {element2}!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "BAD_WORDS" и значение "WORD"!')
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
@client.command(aliases=['custom_roles','настроить_роли','настройка_ролей','set_roles'])
@commands.has_permissions(manage_server=True)
async def roles_settings(ctx,role:discord.Role,element2=str,number=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if element2.lower() in ['administration','admin','администрация','админ']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['Administration'].append(role.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили роль {role.name} как администраторскую!')
        elif element2.lower() in ['moderation','moderator','модерация','модер','модератор']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['Moderation'].append(role.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили роль {role.name} как модераторскую!')
        elif element2.lower() in ['head-mod','гл.модер','главный-модератор','head-moderator']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['Head-Mod'].append(role.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили роль {role.name} как гл.модераторскую!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "ROLE" и значения "Administration","Moderation","Head-Mod"!')
    elif json_data[0][str(ctx.guild.id)][0]['DJ']=='on':
        if element2.lower() in ['dj','диджей','дж']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['DJ'].append(role.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили роль {role.name} как диджейскую!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "ROLE" и значение "DJ"!')
    elif json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
        if element2.lower() in ['lvl_roles','roles_lvl','лвл_роли','роли_лвл']:
            if int(number)<=100 and int(number)>0:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['lvl_roles'][int(number)]=role.id
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно добавили роль {role.name} как роль за {number} лвл!')
            else:
                await ctx.send(f'{ctx.author.mention} укажите доп.значение больше нуля и не больше ста')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "ROLE", значения "LVL_ROLES" и "number" доп.значение!')
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD или DJ в настройках!**')
@client.command(aliases=['custom_channels','настроить_каналы','настройка_каналов','set_channels'])
@commands.has_permissions(manage_server=True)
async def channel_settings(ctx,element:str,channel:discord.TextChannel):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
        if element.lower() in ['nonexp_channels','noexp_channels']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['exp_off_channels'].append(channel.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал не дающий exp!')
        elif element.lower() in ['exp_channels','expon_channels']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['exp_on_channels'].append(channel.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал дающий exp!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "CHANNEL" и значения "NONexp_channels","exp_channels"!')
    elif json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        if element.lower() in ['nonmoney_channels','nomoney_channels']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['money_off_channels'].append(channel.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал не дающий деньги!')
        elif element.lower() in ['money_channels','moneypon_channels']:
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['money_on_channels'].append(channel.id)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал дающий деньги!')
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "CHANNEL" и значения "NONmoney_channels","money_channels"!')
    else:
        await ctx.send('**❌ Для начала включите элемент LVL или ECONOMY в настройках!**')
@client.event
async def on_guild_join(guild):
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей!"))
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if guild.id not in json_data[0]:
            with open(filename, mode='w') as f:
                json_data[0][str(guild.id)]=[{
                    'prefix':'=',
                    'premium':'off',
                    'lvl':'off',
                    'economy':'off',
                    'mod-automod':'off',
                    'giveaway':'off',
                    'DJ':'off',
                    'logs':'off',
                    'games':'off'},
                    {}]
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            if guild.id not in guess and json_data[0][str(guild.id)][0]['games']=='on':
                guess[str(guild.id)]=[]
            if guild.id not in player1 and json_data[0][str(guild.id)][0]['games']=='on':
                player1[str(guild.id)]=''
            if guild.id not in player2 and json_data[0][str(guild.id)][0]['games']=='on':
                player2[str(guild.id)]=''
            if guild.id not in TheBoard and json_data[0][str(guild.id)][0]['games']=='on':
                TheBoard[str(guild.id)]={
                    'topL':' ', 'topM':' ', 'topR':' ',
                    'midL':' ', 'midM':' ', 'midR':' ',
                    'lowL':' ', 'lowM':' ', 'lowR':' '
                }
@client.event
async def on_guild_remove(guild):
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей"))
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if guild.id in json_data[0]:
            with open(filename, mode='w') as f:
                json_data[0].pop(str(guild.id))
                json.dump(json_data,f,indent=2,ensure_ascii=False)
@client.command()
@commands.is_owner()
async def load(ctx, extensions):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    commands.Bot.load_extension(client,name=f'cogs.{extensions}')
    await ctx.send('loaded')
@client.command()
@commands.is_owner()
async def unload(ctx, extensions):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    commands.Bot.unload_extension(client,name=f'cogs.{extensions}')
    await ctx.send('unloaded')
@client.command()
@commands.is_owner()
async def reloading(ctx, extensions):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    commands.Bot.unload_extension(client,name=f'cogs.{extensions}')
    commands.Bot.load_extension(client,name=f'cogs.{extensions}')
    await ctx.send('reloaded')
@client.command(aliases=['help'])
async def помощь(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data=json.load(f)
    PREFIX=json_data[0][str(ctx.guild.id)][0]['prefix']
    message0 = await ctx.send('Подождите...')
    await message0.add_reaction('⚙️')
    await message0.add_reaction('💲')
    await message0.add_reaction('📝')
    await message0.add_reaction('🤐')
    await message0.add_reaction('🎵')
    await message0.add_reaction('🔍')
    emb = discord.Embed(title='**Помощь по разделам**',colour=discord.Color.red(),description=
    '''**
    Узнать подробнее о настройке:
    ➥ ⚙️ настройки

    Узнать подробнее об экономике:
    ➥ 💲 экономика
    
    Узнать подробнее об лвлах:
    ➥ 📝 лвлы

    Узнать подробнее об модераторских командах:
    ➥ 🤐 мод

    Узнать подробнее об диджейских командах:
    ➥ 🎵 DJ

    Узнать подробнее о других командах:
    ➥ 🔍 команды
    **''')
    await message0.edit(content=None,embed=emb,delete_after=20.0)
    @client.event
    async def on_raw_reaction_add(payload):
        user = client.get_user(payload.user_id)
        if payload.message_id==message0.id and str(payload.emoji)=='⚙️' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по экономике',colour=discord.Color.blue(),
            description=f'''**
            {PREFIX}state - текущее состояние опций на сервере
            {PREFIX}invite - пригласить бота на сервер
            {PREFIX}server - информация о сервере
            {PREFIX}settings (опция) (значение) - настроить бота под сервер
            {PREFIX}economy_settings (опция) (значение) - настроить экономику под сервер
            {PREFIX}logs_settings (опция) (значение) - настроить логи под сервер
            {PREFIX}mod_settings (опция) (значение) - настроить мод-автомод под сервер
            {PREFIX}roles_settings (роль) (значение) [number] - настроить роли под сервер
            {PREFIX}channel_settings (значение) (канал) - настроить каналы под сервер
            **''')
        elif payload.message_id==message0.id and str(payload.emoji)=='💲' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по экономике',colour=discord.Color.dark_orange(),
            description=f'''**
            {PREFIX}баланс (member) - Посмотреть баланс человека
            {PREFIX}дать (member) (count) - Дать денег человеку из своего баланса
            {PREFIX}addmoney (member) (count) - Дать денег из пустоты(Доступно администрации)
            {PREFIX}казино (count) (slot) - Поставить деньги на казино
            {PREFIX}брак (member) - Предложить поженится человеку
            {PREFIX}работать - Получить прибыль(Ждать 6 часов)
            {PREFIX}халява - Получить дневной бонус(Ждать 24 часа)
            {PREFIX}лидеры (баланс) - Посмотреть лидеров по лвлу
            {PREFIX}shop_add (role) (price) - добавить в магазин роль (Доступно администрации)
            {PREFIX}shop_remove (role) - удалить роль из магазина (Доступно администрации)
            {PREFIX}shop_edit (role) (price) - изменить цену на роль в магазине (Доступно администрации)
            {PREFIX}магазин - Список ролей магазина
            {PREFIX}купить (role) - Приобрести роль
            {PREFIX}продать_роль - Продать роль
            {PREFIX}профиль - Получить сведенья о своем профиле
            {PREFIX}развод - Развестись
            {PREFIX}business_add (cтоимость) (прибыль) (название) - Добавить бизнес(Доступно администрации)
            {PREFIX}business_remove (название) - Удалить бизнес(Доступно администрации)
            {PREFIX}business_edit (cтоимость) (прибыль) (название) - Изменить бизнес(Доступно администрации)
            {PREFIX}бизнесы - Посмотреть список бизнесов
            {PREFIX}приобрести - Купить бизнес
            {PREFIX}продать - Продать бизнес
            {PREFIX}открыть_кейс - Открыть кейс на роль(Стоит 15к)
            {PREFIX}перезапустить (экономику) - Перезапустить экономику/обнулить(Доступно администрации)
            **''')
            await message0.edit(content=None,embed=emb,delete_after=20.0)
        elif payload.message_id==message0.id and str(payload.emoji)=='📝' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по лвл',colour=discord.Color.purple(),
            description=f'''**
            {PREFIX}лвлы - Помощь по лвлам
            {PREFIX}ранг [member] - Посмотреть лвл человека
            {PREFIX}лидеры (лвл) - Посмотреть лидеров по лвлу
            {PREFIX}перезапустить (лвлы) - Перезапуск системы лвлов(Доступно администрации)
            **''')
            await message0.edit(content=None,embed=emb,delete_after=20.0)
        elif payload.message_id==message0.id and str(payload.emoji)=='🤐' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по модераторским командам',colour=discord.Color.blue(),
            description=f'''**
            {PREFIX}мут (@member) (time[сек,мин,ч,д,нед,мес,лет]) [reason] - Замутить человека
            {PREFIX}анмут (@member) - Размутить человека
            {PREFIX}варн (@member) [reason] - Предупредить человека
            {PREFIX}подозрение (@member) [reason] - Добавить в подозреваемые человека
            {PREFIX}очисть [number] (member_id) - Очистить чат
            {PREFIX}бан (@member) (reason) - Забанить человека
            {PREFIX}новправила - Новые правила(Доступно администратору)
            {PREFIX}блок - Заблокировать текущий канал
            {PREFIX}анблок - Разблокировать текущий канал
            {PREFIX}лс (member) - Просмотреть лс бота и человека
            {PREFIX}массроль (добавить,убрать) (role) (role) - Массово добавить или удалить роль
            **''')
            await message0.edit(content=None,embed=emb,delete_after=20.0)
        elif payload.message_id==message0.id and str(payload.emoji)=='🎵' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по DJ',colour=discord.Color.gold(),
            description=f'''**
            {PREFIX}стоп - Остановить музыку
            {PREFIX}пауза - Приостановить музыку
            {PREFIX}продолжить - Возобновить проигрывание музыки
            {PREFIX}скип - Скипнуть текущую музыку
            {PREFIX}join - Подключить бота к каналу в котором сидишь
            {PREFIX}disconnect - Отключить бота от сессии на сервере
            {PREFIX}плей (youtube_url or search) - Проиграть музыку из ютуба(Лимит - 30 минут)
            {PREFIX}очередь - Просмотреть очередь
            {PREFIX}удалить (number) - Удалить какой-либо объект из очереди
            {PREFIX}clear_track - Очистить весь список
            **''')
            await message0.edit(content=None,embed=emb,delete_after=20.0)
        elif payload.message_id==message0.id and str(payload.emoji)=='🔍' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='**Помощь по основным командам**',colour=discord.Color.green(),
            description=f'''**
            {PREFIX}юзер [member] - информация о юзере
            {PREFIX}правила - Правила игры крестики-нолики
            {PREFIX}одиночная_фраза (text) - Поставить фразу как загадку(Доступно ведущему)
            {PREFIX}много_слов (text) - Поставить слова как загадки(Доступно ведущему)
            {PREFIX}очистить_загадки - Очистить список полностью(Доступно ведущему)
            {PREFIX}очистить_много_слов (text) - Удалить одно слово из списка(Доступно ведущему)
            {PREFIX}очистить_фразу (text) - Удалить фразу из списка(Доступно ведущему)
            {PREFIX}начать - Запустить набор в игру крестики-нолики(Доступно ведущему)
            {PREFIX}завершить - Очистить игру(Доступно ведущему)
            {PREFIX}ходкрестик (location) - Сделать ход(Доступно играющему за крестик)
            {PREFIX}ходнолик (location) - Сделать ход(Доступно играющему за нолик)
            {PREFIX}репорт (text) - Отправить репорт о человеке
            {PREFIX}новости (channel) (text) - Написать новость(Доступно администрации)
            {PREFIX}рулетка(time(сек,мин,ч,д,нед,мес)) (winners_count) [name] [channel_id] [role_id] - Сделать рулетку(Доступно администрации)
            {PREFIX}рерол (winners_count) - Сделать реролл(Доступно администрации)
            {PREFIX}экстрзав (winners_count) - Экстренно завершить рулетку(Доступно администратору)
            {PREFIX}ковид (страна_на_английском) - Статистика по COVID-19
            {PREFIX}промо (role) (coins) (usage) (promo) - Добавить промокод(Доступно администратору)
            **'''
            )
            await message0.edit(content=None,embed=emb,delete_after=20.0)
    @client.event
    async def on_raw_reaction_remove(payload):
        user = client.get_user(payload.user_id)
        if payload.message_id==message0.id and str(payload.emoji)=='⚙️' and user==ctx.author and not user.bot:
            await message0.delete()
        elif payload.message_id==message0.id and str(payload.emoji)=='💲' and user==ctx.author and not user.bot:
            await message0.delete()
        elif payload.message_id==message0.id and str(payload.emoji)=='📝' and user==ctx.author and not user.bot:
            await message0.delete()
        elif payload.message_id==message0.id and str(payload.emoji)=='🤐' and user==ctx.author and not user.bot:
            await message0.delete()
        elif payload.message_id==message0.id and str(payload.emoji)=='🎵' and user==ctx.author and not user.bot:
            await message0.delete()
        elif payload.message_id==message0.id and str(payload.emoji)=='🔍' and user==ctx.author and not user.bot:
            await message0.delete()
@client.command()
@commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
async def одиночная_фраза(ctx, *, arg):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        if len(guess[str(ctx.guild.id)])<15:
            guess[str(ctx.guild.id)].append(arg.lower())
            await ctx.send(f'{list(guess[str(ctx.guild.id)])} - ваши текущие загадки!')
        else:
            await ctx.send('Слишком много загадок!')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
@commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
async def много_слов(ctx, *args):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        if len(guess[str(ctx.guild.id)])<15 and len(args)+len(guess[str(ctx.guild.id)])<15:
            for arg in args:
                guess[str(ctx.guild.id)].append(arg.lower())
            await ctx.send(f'{guess[str(ctx.guild.id)]} - ваши текущие загадки!')
        else:
            await ctx.send('Слишком много загадок!')     
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
@commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
async def очистить_загадки(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        for i in guess[str(ctx.guild.id)]:
            guess[str(ctx.guild.id)].remove(i)
        await ctx.send('Список успешно стёрт')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
@commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
async def очистить_много_слов(ctx, *args):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        for arg in args:
            if arg.lower() in guess[str(ctx.guild.id)]:
                guess[str(ctx.guild.id)].remove(arg.lower())
                await ctx.send('Вы успешно удалили {}'.format(arg.lower()))
            else:
                await ctx.send('Данная загадка вне списка')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
@commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
async def очистить_фразу(ctx, *, arg):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        if arg.lower() in guess[str(ctx.guild.id)]:
            guess[str(ctx.guild.id)].remove(arg.lower())
            await ctx.send('Вы успешно удалили {}'.format(arg.lower()))
        else:
            await ctx.send('Данная загадка вне списка!')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
@commands.has_any_role(686912849041424385,'👱🏿Ведущий "Крестики-нолики"')
async def начать(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        emb = discord.Embed(title='Крестики-нолики', colour=discord.Color.blue())
        emb.add_field(name='Набор игроков (до 2)', value='Сыграем? Кликните эмоцию ниже, чтобы вступить в игру. ✅')
        message01 = await ctx.send(embed = emb)
        await message01.add_reaction('✅')
        @client.event
        async def on_raw_reaction_add(payload):
            user = client.get_user(payload.user_id)
            channel = client.get_channel(payload.channel_id)
            if payload.message_id==message01.id and str(payload.emoji)=='✅' and not user.bot:
                if random.randint(1,2)==1 and player1[str(payload.guild_id)]=='':
                    player1[str(payload.guild_id)]=str(user.name)
                    await channel.send(f'**{user.name} - играющий за крестик!**')
                elif random.randint(1,2)==2 and player2[str(payload.guild_id)]=='':
                    player2[str(payload.guild_id)]=str(user.name)
                    await channel.send(f'**{user.name} - играющий за нолик!**')
        @client.event
        async def on_raw_reaction_remove(payload):
            user = client.get_user(payload.user_id)
            channel = client.get_channel(payload.channel_id)
            if payload.message_id==message01.id and str(payload.emoji)=='✅' and not user.bot:
                if str(user.name)==player1[str(payload.guild_id)]:
                    player1[str(payload.guild_id)]=''
                    await channel.send(f'**{user.name} - играющий за крестик удалён!**')
                if str(user.name)==player2[str(payload.guild_id)]:
                    player2[str(payload.guild_id)]=''
                    await channel.send(f'**{user.name} - играющий за нолик удалён!**')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
async def ходкрестик(ctx,move=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        if author.name == player1[str(ctx.guild.id)] and str(ctx.guild.id) in TheBoard:
            turn = 'X'
            game = True
            while game:
                if move == '':
                    break
                elif TheBoard[str(ctx.guild.id)][move] != ' ':
                    await ctx.send('**❌ Ошибка  **' + TheBoard[str(ctx.guild.id)][move] + ' **- здесь!**')
                    await ctx.send(' **📍 Поменяйте ваш ход! **')
                    break
                TheBoard[str(ctx.guild.id)][move] = turn
                emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
                f'''
                |{TheBoard[str(ctx.guild.id)]['topL']}|{TheBoard[str(ctx.guild.id)]['topM']}|{TheBoard[str(ctx.guild.id)]['topR']}|\n
                |{TheBoard[str(ctx.guild.id)]['midL']}|{TheBoard[str(ctx.guild.id)]['midM']}|{TheBoard[str(ctx.guild.id)]['midM']}|\n
                |{TheBoard[str(ctx.guild.id)]['lowL']}|{TheBoard[str(ctx.guild.id)]['lowM']}|{TheBoard[str(ctx.guild.id)]['lowR']}|
                ''')
                await ctx.send(embed=emb)
                if 'X'==TheBoard[str(ctx.guild.id)]['topL'] and 'X'==TheBoard[str(ctx.guild.id)]['topM'] and 'X'==TheBoard[str(ctx.guild.id)]['topR'] or 'X'==TheBoard[str(ctx.guild.id)]['midL'] and 'X'==TheBoard[str(ctx.guild.id)]['midM'] and 'X'==TheBoard[str(ctx.guild.id)]['midR'] or 'X'==TheBoard[str(ctx.guild.id)]['lowR'] and 'X'==TheBoard[str(ctx.guild.id)]['lowM'] and 'X'==TheBoard[str(ctx.guild.id)]['lowM']:
                    await ctx.send(f'{player1[str(ctx.guild.id)]} выйграл')
                if 'X'==TheBoard[str(ctx.guild.id)]['topL'] and 'X'==TheBoard[str(ctx.guild.id)]['midL'] and 'X'==TheBoard[str(ctx.guild.id)]['lowL'] or 'X'==TheBoard[str(ctx.guild.id)]['topM'] and 'X'==TheBoard[str(ctx.guild.id)]['midM'] and 'X'==TheBoard[str(ctx.guild.id)]['lowM'] or 'X'==TheBoard[str(ctx.guild.id)]['topR'] and 'X'==TheBoard[str(ctx.guild.id)]['midR'] and 'X'==TheBoard[str(ctx.guild.id)]['lowR']:
                    await ctx.send(f'{player1[str(ctx.guild.id)]} выйграл')
                if 'X'==TheBoard[str(ctx.guild.id)]['topL'] and 'X'==TheBoard[str(ctx.guild.id)]['midM'] and 'X'==TheBoard[str(ctx.guild.id)]['lowR'] or 'X'==TheBoard[str(ctx.guild.id)]['topR'] and 'X'==TheBoard[str(ctx.guild.id)]['midM'] and 'X'==TheBoard[str(ctx.guild.id)]['lowL']:
                    await ctx.send(f'{player1[str(ctx.guild.id)]} выйграл')
        else:
            await ctx.send(' **❌ Вы не первый игрок!**')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
async def ходнолик(ctx,move=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        if author.name == player2[str(ctx.guild.id)] and str(ctx.guild.id) in TheBoard:
            turn = 'O'
            game = True
            while game:
                if move == '':
                    break
                elif TheBoard[str(ctx.guild.id)][move] != ' ':
                    await ctx.send('**❌ Ошибка ** ' + TheBoard[str(ctx.guild.id)][move] + '** - здесь!**')
                    await ctx.send(' **📍 Поменяйте ваш ход!**')
                    break
                TheBoard[str(ctx.guild.id)][move] = turn
                emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
                f'''
                |{TheBoard[str(ctx.guild.id)]['topL']}|{TheBoard[str(ctx.guild.id)]['topM']}|{TheBoard[str(ctx.guild.id)]['topR']}|\n
                |{TheBoard[str(ctx.guild.id)]['midL']}|{TheBoard[str(ctx.guild.id)]['midM']}|{TheBoard[str(ctx.guild.id)]['midM']}|\n
                |{TheBoard[str(ctx.guild.id)]['lowL']}|{TheBoard[str(ctx.guild.id)]['lowM']}|{TheBoard[str(ctx.guild.id)]['lowR']}|
                ''')
                await ctx.send(embed=emb)
                if 'O'==TheBoard['topL'] and 'O'==TheBoard['topM'] and 'O'==TheBoard['topR'] or 'O'==TheBoard['midL'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['midR'] or 'O'==TheBoard['lowR'] and 'O'==TheBoard['lowM'] and 'O'==TheBoard['lowM']:
                    await ctx.send(f'{player2[str(ctx.guild.id)]} выйграл')
                if 'O'==TheBoard['topL'] and 'O'==TheBoard['midL'] and 'O'==TheBoard['lowL'] or 'O'==TheBoard['topM'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['lowM'] or 'O'==TheBoard['topR'] and 'O'==TheBoard['midR'] and 'O'==TheBoard['lowR']:
                    await ctx.send(f'{player2[str(ctx.guild.id)]} выйграл')
                if 'O'==TheBoard['topL'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['lowR'] or 'O'==TheBoard['topR'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['lowL']:
                    await ctx.send(f'{player2[str(ctx.guild.id)]} выйграл')
        else:
            await ctx.send(' **❌ Вы не второй игрок!**')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.command()
@commands.has_any_role(686912849041424385,'👱🏿Ведущий "Крестики-нолики"')
async def завершить(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        if player1[str(ctx.guild.id)]!='' and player2[str(ctx.guild.id)]!='':
            player1[str(ctx.guild.id)]=''
            player2[str(ctx.guild.id)]=''
            await ctx.send(' **✅ Играюшие очищены!**')
            for move in TheBoard[str(ctx.guild.id)]:
                TheBoard[str(ctx.guild.id)][move] = ' '
            await ctx.send(' **✅ Ячейки очищены!**')
        else:
            await ctx.send('**❌ Слишком мало игроков для стирания списка!**')
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
@client.event
async def on_message(message):
    if message.channel!=discord.DMChannel:
        await client.process_commands(message)
    author=message.author
    msg = message.content.lower()
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if str(message.guild.id) in guess and str(message.guild.id) in json_data[0]:
            if msg in guess[str(message.guild.id)] and message.channel.id == 670335107617390678 and json_data[0][str(message.guild.id)][0]['games']=='on':
                guess[str(message.guild.id)].remove(msg)
                emb = discord.Embed(title = '✨**Победитель!**✨',description = f"{author}, Угадал слово.",colour = discord.Colour.green())
                emb.set_footer(text="Данное слово удаленно из списка.")
                await message.channel.send(embed=emb)
        elif str(message.guild.id) in json_data[0]:
            if message.channel.id==716343585611448321 and len(promo.keys())>0 and json_data[0][str(message.guild.id)][0]['economy']=='on':
                if message.content in promo:
                    if usage_count.count(message.content)<promo[message.content][2]:
                        usage_count.append(message.content)
                        if random.randint(1,3)==1:
                            role = discord.utils.get(message.guild.roles,id=promo[message.content][0])
                            await message.author.add_roles(role)
                            await message.channel.send(f'{message.author.mention} посредствам ввода промокода вы получиили роль {role.name}')
                        elif random.randint(1,3)==3:
                            with open(filename, mode='r') as f:
                                json_data = json.load(f)
                            summa = json_data[1]['economy'][str(author.id)]+promo[message.content][1]
                            if summa<=1000000000000:
                                with open(filename, mode='w') as f:
                                    json_data[1]['economy'][str(author.id)]=summa
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                                value=json_data[0][str(message.guild.id)][1]['value']
                                await message.channel.send(f'{message.author.mention} посредствам ввода промокода вы получиили {promo[message.content][1]} {value}')
                    else:
                        promo.pop(message.content)
            else:
                def kek(m):
                    return m.author==message.author and m.channel!=discord.DMChannel
                if json_data[0][str(message.guild.id)][0]['mod-automod']=='on':
                    if msg in json_data[0][str(message.guild.id)][1]['bad_words']:
                        await message.channel.purge(limit=1,check=kek)
                        await message.channel.send(f'**🚩 {author.mention} запрещено использовать нецензурную лексику!**')
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['warnings'].append(str(author.id))
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        if json_data[0][str(message.guild.id)][1]['warnings'].count(str(author.id))==2:
                            role = discord.utils.get(message.guild.roles,id=655356144965124096)
                            if str(author.id) not in json_data[0][str(message.guild.id)][1]['muted']:
                                await author.add_roles(role)
                                with open(filename, mode='w') as f:
                                    json_data[0][str(message.guild.id)][1]['muted'].append(str(author.id))
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await author.send(f'**🚩{author.mention} вас замутили на 1 час!**')
                            if str(author.id) in json_data[0][str(message.guild.id)][1]['muted']:
                                await asyncio.sleep(3600)
                                await author.remove_roles(role)
                                with open(filename, mode='w') as f:
                                    json_data[0][str(message.guild.id)][1]['muted'].remove(str(author.id))
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                        results1 = re.findall(r'discord\.gg\/[a-zA-z0-9]+', msg)
                        @client.event(on_message_edit)
                        async def on_message_edit(before,after):
                            if after.content.lower() in json_data[0][str(message.guild.id)][1]['bad_words']:
                                await message.channel.purge(limit=1,check=kek)
                                await message.channel.send(f'**🚩 {author.mention} запрещено использовать нецензурную лексику!**')
                                with open(filename, mode='w') as f:
                                    json_data[0][str(message.guild.id)][1]['warnings'].append(str(after.author.id))
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                                if json_data[0][str(message.guild.id)][1]['warnings'].count(str(after.author.id))==2:
                                    role = discord.utils.get(message.guild.roles,id=655356144965124096)
                                    if str(after.author.id) not in json_data[0][str(message.guild.id)][1]['muted']:
                                        await after.author.add_roles(role)
                                        with open(filename, mode='w') as f:
                                            json_data[0][str(message.guild.id)][1]['muted'].append(str(after.author.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await author.send(f'**🚩{author.mention} вас замутили на 1 час!**')
                                    if str(after.author.id) in json_data[0][str(message.guild.id)][1]['muted']:
                                        await asyncio.sleep(3600)
                                        await author.remove_roles(role)
                                        with open(filename, mode='w') as f:
                                            json_data[0][str(message.guild.id)][1]['muted'].remove(str(after.author.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                            results = re.findall(r'discord\.gg\/[a-zA-z0-9]+', after.content.lower())
                            if len(results)==0:
                                return
                            else:
                                if len(results)>0:
                                    await message.channel.purge(limit=1,check=kek)
                                    await message.channel.send(f'**🚩 {author.mention} запрещено использовать приглашения на другой сервер!**')
                                    with open(filename, mode='w') as f:
                                        json_data[0][str(message.guild.id)][1]['warnings'].append(str(after.author.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    if json_data[0][str(message.guild.id)][1]['warnings'].count(str(after.author.id))==2:
                                        role = discord.utils.get(message.guild.roles,id=655356144965124096)
                                        if str(after.author.id) not in json_data[0][str(message.guild.id)][1]['muted']:
                                            await after.author.add_roles(role)
                                            with open(filename, mode='w') as f:
                                                json_data[0][str(message.guild.id)][1]['muted'].append(str(after.author.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                        await author.send(f'**🚩{author.mention} вас замутили на 1 час!**')
                                        if str(after.author.id) in json_data[0][str(message.guild.id)][1]['muted']:
                                            await asyncio.sleep(3600)
                                            await author.remove_roles(role)
                                            with open(filename, mode='w') as f:
                                                json_data[0][str(message.guild.id)][1]['muted'].remove(str(after.author.id))
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                        for i in json_data[0][str(message.guild.id)][1]['warnings']:
                                            if i==str(after.author.id):
                                                with open(filename, mode='w') as f:
                                                    json_data[0][str(message.guild.id)][1]['warnings'].remove(i)
                                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                        if len(results1)==0:
                            return
                        else:
                            if len(results1)>0:
                                await message.channel.purge(limit=1,check=kek)
                                await message.channel.send(f'**🚩 {author.mention} запрещено использовать приглашения на другой сервер!**')
                                json_data[0][str(message.guild.id)][1]['warnings'].append(str(author.id))
                                if json_data[0][str(message.guild.id)][1]['warnings'].count(str(author.id))==2:
                                    role = discord.utils.get(message.guild.roles,id=655356144965124096)
                                    if str(author.id) not in json_data[0][str(message.guild.id)][1]['muted']:
                                        await author.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(message.guild.id)][1]['muted'].append(str(author.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await author.send(f'**🚩{author.mention} вас замутили на 1 час!**')
                                    if str(author.id) in json_data[0][str(message.guild.id)][1]['muted']:
                                        await asyncio.sleep(3600)
                                        await author.remove_roles(role)
                                        json_data[0][str(message.guild.id)][1]['muted'].remove(str(author.id))
                                    for i in json_data[0][str(message.guild.id)][1]['warnings']:
                                        if i==str(author.id):
                                            with open(filename,mode='w') as f:
                                                json_data[0][str(message.guild.id)][1]['warnings'].remove(i)
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
@client.command()
@commands.has_role(702847035153317918)
async def промо(ctx,role=discord.Role,coins_count=0,usage_count=0,promo0=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if promo0 not in promo and promo0!=None:
        if usage_count>0:
            if coins_count>0:
                if role!=None and role in ctx.guild.roles:
                    promo[promo0]=[]
                    promo[promo0].insert(0,role.id)
                    promo[promo0].insert(1,coins_count)
                    promo[promo0].insert(2,usage_count)
                    await ctx.send(f'{ctx.author.mention} вы успешно добавили {promo} в базу данных промокодов!')
                else:
                    await ctx.send(f'{ctx.author.mention} укажите роль, которая есть на сервере')
            else:
                await ctx.send(f'{ctx.author.mention} укажите число больше нуля')
        else:
            await ctx.send(f'{ctx.author.mention} укажите число больше нуля')
    else:
        await ctx.send(f'{ctx.author.mention} невозможно добавить {promo}, так как он уже есть в списке')

@client.event
async def on_command_error(ctx,error):
    if isinstance(error, commands.CommandOnCooldown):
        author = ctx.author
        emb = discord.Embed(title=f'**<:1603_Animated_Cross:716706070734700595> {author.name}, {error}!**', colour=discord.Color.dark_green())
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingRequiredArgument):
        emb = discord.Embed(title=f'**<:1603_Animated_Cross:716706070734700595> {author.name}, {error}!**', colour=discord.Color.red())
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingPermissions):
        emb = discord.Embed(title=f'**<:1603_Animated_Cross:716706070734700595> {author.name}, {error}!**', colour=discord.Color.red())
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingRole):
        emb = discord.Embed(title=f'**<:1603_Animated_Cross:716706070734700595> {author.name}, {error}!**', colour=discord.Color.red())
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingAnyRole):
        emb = discord.Embed(title=f'**<:1603_Animated_Cross:716706070734700595> {author.name}, {error}!**', colour=discord.Color.red())
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.CommandNotFound):
        emb = discord.Embed(title=f'**<:1603_Animated_Cross:716706070734700595> {author.name}, {error}!**', colour=discord.Color.red())
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.send(embed=emb,delete_after=10.0)

#--------------------------------USEFUL COMMANDS--------------------------------

@client.command(aliases=['пригласить'])
async def invite(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    me = await client.fetch_user(275246622022303754)
    emb = discord.Embed(title='**Пригласить бота на сервер**',colour=discord.Color.orange(),url='https://discord.com/oauth2/authorize?client_id=682484467272908809&permissions=8&scope=bot')
    emb.set_footer(text=f'{me.name} creator')
    await ctx.send(embed=emb)
@client.command(aliases=['сервер'])
async def server(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    members = ctx.guild.members
    online = len(list(filter(lambda x: x.status == discord.Status.online, members)))
    offline = len(list(filter(lambda x: x.status == discord.Status.offline, members)))
    idle = len(list(filter(lambda x: x.status == discord.Status.idle, members)))
    dnd = len(list(filter(lambda x: x.status == discord.Status.dnd, members)))
    allchannels = len(ctx.guild.channels)
    allvoice = len(ctx.guild.voice_channels)
    alltext = len(ctx.guild.text_channels)
    allroles = len(ctx.guild.roles)
    embed = discord.Embed(title=f"{ctx.guild.name}", colour=discord.Color.green(), timestamp=ctx.message.created_at)
    embed.description=(
        f":timer: Сервер создали: **{ctx.guild.created_at}**\n"
        f":flag_white: Регион **{ctx.guild.region}\nГлава сервера **{ctx.guild.owner.name}**\n"
        f":tools: Ботов на сервере: **{len([m for m in members if m.bot])}**\n"
        f":green_circle: Онлайн: **{online}**\n"
        f":black_circle: Оффлайн: **{offline}**\n"
        f":yellow_circle: Отошли: **{idle}**\n"
        f":red_circle: Не беспокоить: **{dnd}**\n"
        f":shield: Уровень верификации: **{ctx.guild.verification_level}**\n"
        f":musical_keyboard: Всего каналов: **{allchannels}**\n"
        f":loud_sound: Голосовых каналов: **{allvoice}**\\n"
        f":keyboard: Текстовых каналов: **{alltext}**\n"
        f":briefcase: Всего ролей: **{allroles}**\n"
        f":slight_smile: Людей на сервере **{ctx.guild.member_count}\n"
    )
    embed.set_thumbnail(url=ctx.guild.icon_url)
    embed.set_footer(text=f"ID: {ctx.guild.id}")
    embed.set_footer(text=f"ID Пользователя: {ctx.author.id}")
    await ctx.send(embed=embed)
@client.command(aliases=['user'])
async def юзер(ctx,member:discord.Member=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if member!=None:
        emb = discord.Embed(title=f'**Информация о пользователе "{member.display_name}":**',colour=discord.Color.orange())
        emb.add_field(name='',value='Основная информация')
        emb.description=(
            f'**Имя пользователя:** {member.name} ({member.display_name})'
            f'**Статус:** {member.status}'
            f'**Высшая роль:** {member.top_role.name}'
            f'**Присоединился:** {member.joined_at}'
            f'**Дата регистрации:** {member.created_at}'
        )
        emb.set_thumbnail(url=member.avatar_url)
        emb.set_footer(text=f'ID: {member.id}')
        await ctx.send(embed=emb)
    elif member==None:
        author = ctx.author
        emb = discord.Embed(title=f'**Информация о пользователе "{author.display_name}":**',colour=discord.Color.orange())
        emb.add_field(name='',value='Основная информация')
        emb.description=(
            f'**Имя пользователя:** {author.name} ({author.display_name})'
            f'**Статус:** {author.status}'
            f'**Высшая роль:** {author.top_role.name}'
            f'**Присоединился:** {author.joined_at}'
            f'**Дата регистрации:** {author.created_at}'
        )
        emb.set_thumbnail(url=author.avatar_url)
        emb.set_footer(text=f'ID: {author.id}')
        await ctx.send(embed=emb)
@client.command(aliases=['avatar'])
async def аватар(ctx,member:discord.Member=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if member!=None:
        emb = discord.Embed(title=f'Аватар **{member.display_name}**:',colour=discord.Color.orange())
        emb.set_image(url=member.avatar_url)
        await ctx.send(embed=emb)
    elif member==None:
        emb = discord.Embed(title=f'Аватар **{ctx.author.display_name}**:',colour=discord.Color.orange())
        emb.set_image(url=ctx.author.avatar_url)
        await ctx.send(embed=emb)
@client.command(aliases=['restart'])
async def перезапустить(ctx,noname2=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
            if noname2 in ['лвлы','lvls','levels','левелы','лвл']:
                if str(ctx.guild.id)==str(655019462080069642):
                    role2 = discord.utils.get(ctx.guild.roles,id=702847035153317918) 
                    if role2 in ctx.author.roles:
                        with open(filename, mode='w') as f1:
                            for member in ctx.guild.members:
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['exp'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['lvl']:
                                    json_data[0][str(ctx.guild.id)][1]['exp'][str(member.id)]=0
                                    json_data[0][str(ctx.guild.id)][1]['lvl'][str(member.id)]=0
                            json_data[0][str(ctx.guild.id)][1]['limit0'].clear()
                            json.dump(json_data,f1,indent=2,ensure_ascii=False)
                        await ctx.send(f'🚩{author.name} перезапустил лвлы! 🚩')
                    else:
                        await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
                elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
                    if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                        with open(filename, mode='w') as f1:
                            for member in ctx.guild.members:
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['exp'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['lvl']:
                                    json_data[0][str(ctx.guild.id)][1]['exp'][str(member.id)]=0
                                    json_data[0][str(ctx.guild.id)][1]['lvl'][str(member.id)]=0
                            json_data[0][str(ctx.guild.id)][1]['limit0'].clear()
                            json.dump(json_data,f1,indent=2,ensure_ascii=False)
                        await ctx.send(f'🚩{author.name} перезапустил лвлы! 🚩')
                    else:
                        await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
                elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
                    for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                        if role in ctx.author.roles:
                            with open(filename, mode='w') as f1:
                                for member in ctx.guild.members:
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['exp'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['lvl']:
                                        json_data[0][str(ctx.guild.id)][1]['exp'][str(member.id)]=0
                                        json_data[0][str(ctx.guild.id)][1]['lvl'][str(member.id)]=0
                                json_data[0][str(ctx.guild.id)][1]['limit0'].clear()
                                json.dump(json_data,f1,indent=2,ensure_ascii=False)
                            await ctx.send(f'🚩{author.name} перезапустил лвлы! 🚩')
    elif json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        if noname2 in ['экономику','economy','экономика']:
            if str(ctx.guild.id)==str(655019462080069642):
                role2 = discord.utils.get(ctx.guild.roles,id=702847035153317918)
                if role2 in ctx.author.roles:
                    with open(filename, mode='w') as f:
                        for member in ctx.guild.members:
                            if str(member.id) in json_data[0][str(ctx.guild.id)][1]['balance'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['marry'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['business_owners']:
                                json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]=0
                                json_data[0][str(ctx.guild.id)][1]['marry'][str(member.id)]=None
                                json_data[0][str(ctx.guild.id)][1]['business_owners'][str(member.id)]=None
                        json_data[0][str(ctx.guild.id)][1]['limit1'].clear()
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'🚩{author.name} перезапустил экономику! 🚩')
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
                if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                    with open(filename, mode='w') as f:
                        for member in ctx.guild.members:
                            if str(member.id) in json_data[0][str(ctx.guild.id)][1]['balance'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['marry'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['business_owners']:
                                json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]=0
                                json_data[0][str(ctx.guild.id)][1]['marry'][str(member.id)]=None
                                json_data[0][str(ctx.guild.id)][1]['business_owners'][str(member.id)]=None
                        json_data[0][str(ctx.guild.id)][1]['limit1'].clear()
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'🚩{author.name} перезапустил экономику! 🚩')
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
                for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                    if role in ctx.author.roles:
                        with open(filename, mode='w') as f:
                            for member in ctx.guild.members:
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['balance'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['marry'] and str(member.id) in json_data[0][str(ctx.guild.id)][1]['business_owners']:
                                    json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]=0
                                    json_data[0][str(ctx.guild.id)][1]['marry'][str(member.id)]=None
                                    json_data[0][str(ctx.guild.id)][1]['business_owners'][str(member.id)]=None
                            json_data[0][str(ctx.guild.id)][1]['limit1'].clear()
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(f'🚩{author.name} перезапустил экономику! 🚩')
    else:
        await ctx.send('**❌ Для начала включите элементы ECONOMY и LVL в настройках!**')
@client.command(aliases=['report'])
async def репорт(ctx,*,arg):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if arg!=None:
        if json_data[0][ctx.guid.id][1]['mod-automod']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role = discord.utils.get(ctx.guild.roles,id=655752102148177941)
                for member in ctx.guild.members:
                    if role in member.roles:
                        emb = discord.Embed(title='**Репорт**', colour=discord.Color.red(), description=f'{author.mention} **Отправил вам репорт о человеке -** **{arg}**')
                        emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await member.send(embed=emb)
            elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
                for member in ctx.guild.members:
                    if json_data[0][str(ctx.guild.id)][1]['Moderation'] in member.roles:
                        emb = discord.Embed(title='**Репорт**', colour=discord.Color.red(), description=f'{author.mention} **Отправил вам репорт о человеке -** **{arg}**')
                        emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await member.send(embed=emb)
        await ctx.send('**❌ Для начала включите элемент MOD в настройках!**')
    else:
        await ctx.send(f'❌ {author.mention}**не пытайтесь отправить бессмысленный репорт!**')
@client.command(aliases=['covid'])
async def ковид(ctx, country):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    for item in json.loads(requests.get("https://corona.lmao.ninja/v2/countries").text):
        if item['country'] == country:
            embed = discord.Embed(title=f'COVID-19 в {country}',colour = discord.Color.orange())
            embed.add_field(name='Выздоровело:',          value=f'{item["recovered"]} человек')
            embed.add_field(name='Заболело:',        value=f'{item["cases"]} человек')
            embed.add_field(name='Летальных исходов:',        value=f'{item["deaths"]} человек')
            embed.add_field(name='Проведено тестов:',    value=f'{item["tests"]} на человек')
            embed.set_thumbnail(url=item["countryInfo"]['flag'])
            await ctx.send(embed=embed)

#--------------------------------GIVEAWAY COMMANDS--------------------------------
"""
участники = []
@client.group()
@commands.has_role(702847035153317918)
async def рулетка(ctx, timename=None, winners=int(), name=None, chan_id=int(), role0=int()):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    winners_count = 0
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
                            channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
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
@рулетка.command()
@commands.has_role(702847035153317918)
async def рерол(ctx,winners_count=int()):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
    f'''
    {random.sample(участники, winners_count)}
    ''')
    await ctx.send(embed=emb2)
    await ctx.send(f'{author.name} очистить список участников?')
    @client.event
    async def on_message(message):
        await client.process_commands(message)
        author2=message.author
        msg = message.content.lower()
        if msg in ['да','yes'] and author2==ctx.author:
            role =discord.utils.get(message.guild.roles,id=702847035153317918)
            if role in author.roles:
                участники.clear()
"""
#--------------------------------MOD COMMANDS--------------------------------
            
@client.command(aliases=['под'])
async def подозрение(ctx,member:discord.Member,*,reason=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if str(ctx.guild.id)==str(655019462080069642):
        if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
            role = discord.utils.get(ctx.guild.roles, id=689169082100220046)
            role2 = discord.utils.get(ctx.guild.roles, id=655752102148177941)
            if role2 in ctx.author.roles:
                if role not in member.roles:
                    if reason!=None:
                        await member.add_roles(role)
                        await member.send(f'**🚩 {member.name} вас добавил(-а) в подозреваемые {author.name} по причине {reason}!**')
                        await ctx.send(f'**✅ {author.name} вы добавил(-а) в подозреваемые {member.name} по причине {reason}!**')
                    else:
                        await member.add_roles(role)
                        await member.send(f'**🚩 {member.name} вас добавил в подозреваемые {author.name} без причины!**')
                        await ctx.send(f'✅ {author.name} вы добавили в подозреваемые {member.name} без причины!**')
                else:
                    await ctx.send(f'**❌ {author.name}, {member.name} уже есть в подозреваемых!')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        else:
            await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
@client.command(aliases=['ban'])
async def бан(ctx,member: discord.Member,*,reason='без причины'):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role = discord.utils.get(ctx.guild.roles,id=703974710832267284)
            if role in ctx.author.roles:
                emb0 = discord.Embed(colour=discord.Color.red(),description=
                f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                emb1 = discord.Embed(colour=discord.Color.red(),description=
                f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
                emb1.set_author(name=author.name,icon_url=author.avatar_url)
                await member.send(embed=emb0)
                await member.ban(reason=reason,delete_message_days=0)
                await ctx.send(embed=emb1)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(ban_members=True) in ctx.author.guild_permissions:
                emb0 = discord.Embed(colour=discord.Color.red(),description=
                f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                emb1 = discord.Embed(colour=discord.Color.red(),description=
                f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
                emb1.set_author(name=author.name,icon_url=author.avatar_url)
                await member.send(embed=emb0)
                await member.ban(reason=reason,delete_message_days=0)
                await ctx.send(embed=emb1)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Head-Mod'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Head-Mod']:
                if role in ctx.author.roles:
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
                    emb1.set_author(name=author.name,icon_url=author.avatar_url)
                    await member.send(embed=emb0)
                    await member.ban(reason=reason,delete_message_days=0)
                    await ctx.send(embed=emb1)
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
@client.command(aliases=['lockdown','block'])
async def блок(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    PREFIX=json_data[0][str(ctx.guild.id)][0]['prefix']
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role2=discord.utils.get(ctx.guild.roles,id=703974710832267284)
            if role2 in ctx.author.roles:
                role = discord.utils.get(ctx.guild.roles,name='@everyone')
                await ctx.channel.set_permissions(role,send_messages=False,read_messages=False)
                emb = discord.Embed(title = '🚨**БЛОКИРОВКА**🚨',description =f"Чат закрыт, используйте {PREFIX}анблок, чтобы его открыть.",colour = discord.Colour.red())
                emb.set_footer(text="Администрация ХК")
                await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(ban_members=True) in ctx.author.guild_permissions:
                role = discord.utils.get(ctx.guild.roles,name='@everyone')
                await ctx.channel.set_permissions(role,send_messages=False,read_messages=False)
                emb = discord.Embed(title = '🚨**БЛОКИРОВКА**🚨',description =f"Чат закрыт, используйте {PREFIX}анблок, чтобы его открыть.",colour = discord.Colour.red())
                emb.set_footer(text="Администрация ХК")
                await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Head-Mod'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Head-Mod']:
                if role in ctx.author.roles:
                    role = discord.utils.get(ctx.guild.roles,name='@everyone')
                    await ctx.channel.set_permissions(role,send_messages=False,read_messages=False)
                    emb = discord.Embed(title = '🚨**БЛОКИРОВКА**🚨',description =f"Чат закрыт, используйте {PREFIX}анблок, чтобы его открыть.",colour = discord.Colour.red())
                    emb.set_footer(text="Администрация ХК")
                    await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
@client.command(aliases=['unblock'])
async def анблок(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role2=discord.utils.get(ctx.guild.roles,id=703974710832267284)
            if role2 in ctx.author.roles:
                role = discord.utils.get(ctx.guild.roles,name='@everyone')
                await ctx.channel.set_permissions(role,send_messages=None,read_messages=False)
                emb = discord.Embed(title = '✅**Чат Разблокирован**✅',description = "Чат открыт.",colour = discord.Colour.green())
                emb.set_footer(text="Администрация ХК")
                await ctx.send(embed=emb)
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(ban_members=True) in ctx.author.guild_permissions:
                role = discord.utils.get(ctx.guild.roles,name='@everyone')
                await ctx.channel.set_permissions(role,send_messages=None,read_messages=False)
                emb = discord.Embed(title = '✅**Чат Разблокирован**✅',description = "Чат открыт.",colour = discord.Colour.green())
                emb.set_footer(text="Администрация ХК")
                await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Head-Mod'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Head-Mod']:
                if role in ctx.author.roles:
                    role = discord.utils.get(ctx.guild.roles,name='@everyone')
                    await ctx.channel.set_permissions(role,send_messages=None,read_messages=False)
                    emb = discord.Embed(title = '✅**Чат Разблокирован**✅',description = "Чат открыт.",colour = discord.Colour.green())
                    emb.set_footer(text="Администрация ХК")
                    await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
@client.command(aliases=['clear','очистить','клир'])
async def очисть(ctx,number=5,member: discord.Member=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role2=discord.utils.get(ctx.guild.roles,id=655752102148177941)
            if role2 in ctx.author.roles:
                if member!=None:
                    def is_him(m):
                        return m.author.id==member.id
                    await ctx.channel.purge(limit=number,check=is_him)
                else:
                    await ctx.channel.purge(limit=number)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(manage_roles=True) in ctx.author.guild_permissions:
                if member!=None:
                    def is_him(m):
                        return m.author.id==member.id
                    await ctx.channel.purge(limit=number,check=is_him)
                else:
                    await ctx.channel.purge(limit=number)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Moderation']:
                if role in ctx.author.roles:
                    if member!=None:
                        def is_him(m):
                            return m.author.id==member.id
                        await ctx.channel.purge(limit=number,check=is_him)
                    else:
                        await ctx.channel.purge(limit=number)
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
@client.command(aliases=['mass_role','масс_роль'])
async def массроль(ctx,what: None,rolee: discord.Role,rolel: discord.Role):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role2=discord.utils.get(ctx.guild.roles,id=702847035153317918)
            if role2 in ctx.author.roles:
                if what.lower() in ['добавить','add']:
                    for member in ctx.guild.members:
                        if rolee in member.roles:
                            await member.add_roles(rolel)
                    await ctx.send(f'{ctx.author.name} я завершил добавление ролей')
                elif what.lower() in ['убрать','rm','remove']:
                    for member in ctx.guild.members:
                        if rolee in member.roles:
                            await member.remove_roles(rolel)
                    await ctx.send(f'{ctx.author.name} я завершил очистку ролей')
                else:
                    await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (добавить,убрать).**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                if what.lower() in ['добавить','add']:
                    for member in ctx.guild.members:
                        if rolee in member.roles:
                            await member.add_roles(rolel)
                    await ctx.send(f'{ctx.author.name} я завершил добавление ролей')
                elif what.lower() in ['убрать','rm','remove']:
                    for member in ctx.guild.members:
                        if rolee in member.roles:
                            await member.remove_roles(rolel)
                    await ctx.send(f'{ctx.author.name} я завершил очистку ролей')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                if role in ctx.author.roles:
                    if what.lower() in ['добавить','add']:
                        for member in ctx.guild.members:
                            if rolee in member.roles:
                                await member.add_roles(rolel)
                        await ctx.send(f'{ctx.author.name} я завершил добавление ролей')
                    elif what.lower() in ['убрать','rm','remove']:
                        for member in ctx.guild.members:
                            if rolee in member.roles:
                                await member.remove_roles(rolel)
                        await ctx.send(f'{ctx.author.name} я завершил очистку ролей')
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')

#--------------------------------ADMIN COMMANDS--------------------------------

@client.command(aliases=['news'])
async def новости(ctx, channel=discord.TextChannel, *, new):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role2=discord.utils.get(ctx.guild.roles,id=702847035153317918)
            if role2 in ctx.author.roles:
                role=discord.utils.get(ctx.guid.roles,id=703845094922649661)
                emb = discord.Embed(title='**Новости**', colour=discord.Color.red(), description=f'**{new}**')
                emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='Администрация ХК©', icon_url=emb.Empty)
                await channel.send(content=f'{role.mention}',embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                role=discord.utils.get(ctx.guid.roles,name='@everyone')
                emb = discord.Embed(title='**Новости**', colour=discord.Color.red(), description=f'**{new}**')
                emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='Администрация ХК©', icon_url=emb.Empty)
                await channel.send(content=f'{role.mention}',embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                if role in ctx.author.roles:
                    role=discord.utils.get(ctx.guid.roles,name='@everyone')
                    emb = discord.Embed(title='**Новости**', colour=discord.Color.red(), description=f'**{new}**')
                    emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='Администрация ХК©', icon_url=emb.Empty)
                    await channel.send(content=f'{role.mention}',embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
@client.command(aliases=['dm'])
@commands.has_permissions(administrator=True)
async def лс(ctx,member: discord.Member):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role2=discord.utils.get(ctx.guild.roles,id=702847035153317918)
            if role2 in ctx.author.roles:
                try:
                    messages = await member.dm_channel.history().flatten()
                    if len(messages)!=0:
                        async for message in member.dm_channel.history():
                            if not message.author.bot:
                                await ctx.send(f'```{member.name}: \n{message.content} \n({message.created_at})```')
                    else:
                        await ctx.send(f'{member.name} ваше лс пустое')
                except AttributeError:
                    await ctx.send(f'❌**Похоже у {member.mention} нет лс с {client.user.name}\n Произвожу создание...**')
                    await member.create_dm()
                    messages = await member.dm_channel.history().flatten()
                    if len(messages)!=0:
                        async for message in member.dm_channel.history():
                            if not message.author.bot:
                                await ctx.send(f'```{member.name}: \n{message.content} \n({message.created_at})```')
                    else:
                        await ctx.send(f'{member.name} ваше лс пустое')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                try:
                    messages = await member.dm_channel.history().flatten()
                    if len(messages)!=0:
                        async for message in member.dm_channel.history():
                            if not message.author.bot:
                                await ctx.send(f'```{member.name}: \n{message.content} \n({message.created_at})```')
                    else:
                        await ctx.send(f'{member.name} ваше лс пустое')
                except AttributeError:
                    await ctx.send(f'❌**Похоже у {member.mention} нет лс с {client.user.name}\n Произвожу создание...**')
                    await member.create_dm()
                    messages = await member.dm_channel.history().flatten()
                    if len(messages)!=0:
                        async for message in member.dm_channel.history():
                            if not message.author.bot:
                                await ctx.send(f'```{member.name}: \n{message.content} \n({message.created_at})```')
                    else:
                        await ctx.send(f'{member.name} ваше лс пустое')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                if role in ctx.author.roles:
                    try:
                        messages = await member.dm_channel.history().flatten()
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    await ctx.send(f'```{member.name}: \n{message.content} \n({message.created_at})```')
                        else:
                            await ctx.send(f'{member.name} ваше лс пустое')
                    except AttributeError:
                        await ctx.send(f'❌**Похоже у {member.mention} нет лс с {client.user.name}\n Произвожу создание...**')
                        await member.create_dm()
                        messages = await member.dm_channel.history().flatten()
                        if len(messages)!=0:
                            async for message in member.dm_channel.history():
                                if not message.author.bot:
                                    await ctx.send(f'```{member.name}: \n{message.content} \n({message.created_at})```')
                        else:
                            await ctx.send(f'{member.name} ваше лс пустое')
    else:
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')

#--------------------------------PRIVATE COMMANDS--------------------------------

@client.command(aliases=['rules'])
async def правила(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['games']=='on':
        emb = discord.Embed(title='**Правила крестики-нолики**', colour=discord.Color.red(), description='Игра на 2 игрока, один играет за крестик, другой за нолик, \nпобеду можно засчитать только при вертикальном , горизонтальном или диагональном пересечении 3 одинаковых единиц')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_image(url='https://i.absurdopedia.net/thumb/c/ca/XO3.png/300px-XO3.png')
        emb.set_thumbnail(url='https://2.bp.blogspot.com/-EdTXGeagmLU/VK8XQP_TspI/AAAAAAAAB9o/lqnJLY7PlCQ/s1600/%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%B8%D0%BA-%D0%BD%D0%BE%D0%BB%D0%B8%D0%BA.jpg')
        await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
ROLES={
    '🐍':661254521393250363,
    '🤔':670337311602638914,
    '🤠':690187973878349899,
    '👍':692671316532265030,
    '📰':703845094922649661,
    '🐸':707666344816148501
}
@client.command()
@commands.has_role(702847035153317918)
async def reaction_checker(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if str(ctx.guild.id)==str(655019462080069642):
        role00 = discord.utils.get(ctx.guild.roles,id=692671316532265030)
        emb = discord.Embed(title='', colour=discord.Color.purple(), description='🐍 - Лесная возня\n\n🤔 - Угадай-ка\n\n🤠 - Крестики-нолики')
        emb2 = discord.Embed(title='📰**Для ивентов!**', colour=discord.Color.red(), description=
        f'''
        **Чтобы не отвлекать людей, которые не хотят участвовать в ивентах. Мы 
        сделали вот такую штучку. Нажмите на реакцию и вы будете получать пинг 
        на ивент, а если не хотите, тогда не нажимайте. В ивентах различные призы.
        Также и рулетки.**


        **Нажмите, чтобы получить роль -** {role00.mention}
        ''')
        emb2.set_footer(text='Администрация ХК',icon_url=ctx.guild.icon_url)
        emb3 = discord.Embed(title='**📑 Для Новостей**',colour=discord.Color.blue(),description='**Для того, чтобы получить эту роль, нажмите на реакцию, тем самым вы будете получать оповещания о наборах и о самом главном в новостях!**')
        emb3.set_footer(text='Администрация ХК',icon_url=ctx.guild.icon_url)
        channel222=client.get_channel(661255191051501568)
        message1 = await channel222.send(embed=emb)
        channel111=client.get_channel(655085980201648168)
        message2 = await channel111.send(embed=emb2)
        channel333=client.get_channel(655085980201648168)
        message3 = await channel333.send(embed=emb3)
        await message1.add_reaction('🐍')
        await message1.add_reaction('🤔')
        await message1.add_reaction('🤠')
        await message2.add_reaction('👍')
        await message3.add_reaction('📰')
        @client.event
        async def on_raw_reaction_add(payload):
            user = client.get_user(payload.user_id)
            guild = client.get_guild(payload.guild_id)
            if payload.message_id == message1.id and not user.bot and str(payload.emoji) in ['🐍','🤔','🤠']:
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.add_roles(role)
            elif payload.message_id == message2.id and not user.bot and str(payload.emoji) == '👍':
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.add_roles(role)
            elif payload.message_id == message3.id and not user.bot and str(payload.emoji) == '📰':
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.add_roles(role)
        @client.event
        async def on_raw_reaction_remove(payload):
            user = client.get_user(payload.user_id)
            guild = client.get_guild(payload.guild_id)
            if payload.message_id == message1.id and not user.bot and str(payload.emoji) in ['🐍','🤔','🤠']:
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.remove_roles(role)      
            elif payload.message_id == message2.id and not user.bot and str(payload.emoji) == '👍':
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.remove_roles(role)
            elif payload.message_id == message3.id and not user.bot and str(payload.emoji) == '📰':
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.remove_roles(role)
@client.command()
@commands.has_role(707668253895557121)
async def reaction_checker_2(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if str(ctx.guild.id)==str(707664443558985848):
        emb = discord.Embed(title=f'**Добро пожаловать на сервер {ctx.guild.name}**',colour=discord.Color.green(),description='**Для того, чтобы начать, нажмите на реакцию ниже, чтобы выбрать вашу категорию.\n🐸 - RU(вы русский)\n??? - EU(you speak english)(coming soon)**')
        channel444 = client.get_channel(707665878967124110)
        message4 = await channel444.send(content='@everyone',embed=emb)
        await message4.add_reaction('🐸')
        @client.event
        async def on_raw_reaction_add(payload):
            user = client.get_user(payload.user_id)
            guild = client.get_guild(payload.guild_id)
            if payload.message_id == message4.id and not user.bot and str(payload.emoji)=='🐸':
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.add_roles(role)
        @client.event
        async def on_raw_reaction_remove(payload):
            user = client.get_user(payload.user_id)
            guild = client.get_guild(payload.guild_id)
            if payload.message_id == message4.id and not user.bot and str(payload.emoji)=='🐸':
                emoji = str(payload.emoji)
                role = guild.get_role(ROLES[emoji])
                await user.remove_roles(role)

#--------------------------------DJ(обрезанный)--------------------------------

@client.command(aliases=['stop'])
async def стоп(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                ctx.guild.voice_client.stop()
                emb = discord.Embed(title="🔇 **Бот остановил музыку!**",colour= discord.Color.red()) 
                await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    ctx.guild.voice_client.stop()
                    emb = discord.Embed(title="🔇 **Бот остановил музыку!**",colour= discord.Color.red()) 
                    await ctx.send(embed=emb)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:   
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command(aliases=['pause'])
async def пауза(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                ctx.guild.voice_client.pause()
                emb = discord.Embed(title="🔇 **Бот поставил музыку на паузу!**",colour= discord.Color.red()) 
                await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    ctx.guild.voice_client.pause()
                    emb = discord.Embed(title="🔇 **Бот поставил музыку на паузу!**",colour= discord.Color.red()) 
                    await ctx.send(embed=emb)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command(aliases=['continue','resume'])
async def продолжить(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                ctx.guild.voice_client.resume()
                emb = discord.Embed(title="✅ **Бот возобновил музыку!**",colour=discord.Color.green()) 
                await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    ctx.guild.voice_client.resume()
                    emb = discord.Embed(title="✅ **Бот возобновил музыку!**",colour=discord.Color.green()) 
                    await ctx.send(embed=emb)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command(aliases=['skip'])
async def скип(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                emb = discord.Embed(title= f"✅ **Скипаю...**",colour=discord.Color.green())
                if len(json_data[0][str(ctx.guild.id)][1]['musics'])>1:
                    ctx.guild.voice_client.stop()
                    if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
                        os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                    else:
                        json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                        await ctx.send(embed=emb)
                        ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                        ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                else:
                    ctx.guild.voice_client.stop()
                    os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                    json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                    await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    emb = discord.Embed(title= f"✅ **Скипаю...**",colour=discord.Color.green())
                    if len(json_data[0][str(ctx.guild.id)][1]['musics'])>1:
                        ctx.guild.voice_client.stop()
                        if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
                            os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                        else:
                            json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                            await ctx.send(embed=emb)
                            ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                            ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                    else:
                        ctx.guild.voice_client.stop()
                        os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                        json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                        await ctx.send(embed=emb)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')  
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command(aliases=['отключить','отключись'])
async def disconnect(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                emb = discord.Embed(title= "🔕 **Бот отключен!**",colour=discord.Color.red())
                if ctx.guild.voice_client!=None:
                    await ctx.guild.voice_client.disconnect()
                    await ctx.send(embed=emb)
                    with open(filename,mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['musics']=[]
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
                        os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    emb = discord.Embed(title= "🔕 **Бот отключен!**",colour=discord.Color.red())
                    if ctx.guild.voice_client!=None:
                        await ctx.guild.voice_client.disconnect()
                        await ctx.send(embed=emb)
                        with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['musics']=[]
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
                            os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command(aliases=['подключись','джоин'])
async def join(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                channel = ctx.message.author.voice.channel
                emb0 = discord.Embed(title= "❌ **Ошибка подключения бота!**",colour=discord.Color.red())
                emb1 = discord.Embed(title= f"✅ **Бот подключён к {ctx.message.author.voice.channel}!**",colour=discord.Color.green())
                emb2 = discord.Embed(title= f"✅ **Бот перемещён в {ctx.message.author.voice.channel}!**",colour=discord.Color.green())
                if ctx.guild.voice_client!=None:
                    try:
                        await ctx.guild.voice_client.move_to(channel)
                        await ctx.send(embed=emb2)
                    except:
                        await ctx.send(embed=emb0)
                else:
                    await channel.connect(timeout=120.0)
                    await ctx.send(embed=emb1)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    channel = ctx.message.author.voice.channel
                    emb0 = discord.Embed(title= "❌ **Ошибка подключения бота!**",colour=discord.Color.red())
                    emb1 = discord.Embed(title= f"✅ **Бот подключён к {ctx.message.author.voice.channel}!**",colour=discord.Color.green())
                    emb2 = discord.Embed(title= f"✅ **Бот перемещён в {ctx.message.author.voice.channel}!**",colour=discord.Color.green())
                    if ctx.guild.voice_client!=None:
                        try:
                            await ctx.guild.voice_client.move_to(channel)
                            await ctx.send(embed=emb2)
                        except:
                            await ctx.send(embed=emb0)
                    else:
                        await channel.connect(timeout=120.0)
                        await ctx.send(embed=emb1)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
def cleaner(ctx):
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if ctx.guild.voice_client.is_playing()==False:
        if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
            os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
async def adder(ctx):
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    for file in os.listdir('./'):
        if file.endswith('.mp3'):
            name = file
            if name not in json_data[0][str(ctx.guild.id)][1]['musics']:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['musics'].append(name)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb= discord.Embed(title=f":cd: **Бот добавил в очередь {name}!**")
                await ctx.send(embed=emb)
@client.command(aliases=['play','p','п'])
async def плей(ctx, *, search: str):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                results228 = re.findall('http://www.youtube.com/watch?v=',search)
                if len(results228)>0:
                    ydl_opts = {
                        'format' : 'bestaudio/best',
                        'noplaylist' : 'True',
                        'postprocessors' : [{
                            'key' : 'FFmpegExtractAudio',
                            'preferredcodec' : 'mp3',
                            'preferredquality' : '192'
                        }],
                        'max_filesize' : 72351744
                    }
                    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                        emb= discord.Embed(title="👀 **Бот ищет это видео!**")
                        await ctx.send(embed=emb)
                        ydl.download([search])
                    await adder(ctx)
                    try:
                        if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                            ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                            ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                    except discord.ClientException:
                        await adder(ctx)
                else:
                    query_string = urllib.parse.urlencode({
                    'search_query': search
                    })
                    htm_contetnt = urllib.request.urlopen(
                        'http://www.youtube.com/results?' + query_string
                    )
                    search_results = re.findall(f'href="\/watch\?v=(.{11})', htm_contetnt.read().decode())
                    srtf = 'http://www.youtube.com/watch?v=' + search_results[0]
                    ydl_opts = {
                        'format' : 'bestaudio/best',
                        'noplaylist' : 'True',
                        'postprocessors' : [{
                            'key' : 'FFmpegExtractAudio',
                            'preferredcodec' : 'mp3',
                            'preferredquality' : '192'
                        }],
                        'max_filesize' : 72351744
                    }
                    with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                        emb= discord.Embed(title="👀 **Бот ищет это видео!**")
                        await ctx.send(embed=emb)
                        ydl.download([srtf])
                    await adder(ctx)
                    try:
                        if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                            ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                            ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                    except discord.ClientException:
                        await adder(ctx)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    results228 = re.findall('http://www.youtube.com/watch?v=',search)
                    if len(results228)>0:
                        ydl_opts = {
                            'format' : 'bestaudio/best',
                            'noplaylist' : 'True',
                            'postprocessors' : [{
                                'key' : 'FFmpegExtractAudio',
                                'preferredcodec' : 'mp3',
                                'preferredquality' : '192'
                            }],
                            'max_filesize' : 72351744
                        }
                        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                            emb= discord.Embed(title="👀 **Бот ищет это видео!**")
                            await ctx.send(embed=emb)
                            ydl.download([search])
                        await adder(ctx)
                        try:
                            if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                                ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                        except discord.ClientException:
                            await adder(ctx)
                    else:
                        query_string = urllib.parse.urlencode({
                        'search_query': search
                        })
                        htm_contetnt = urllib.request.urlopen(
                            'http://www.youtube.com/results?' + query_string
                        )
                        search_results = re.findall(f'href="\/watch\?v=(.{11})', htm_contetnt.read().decode())
                        srtf = 'http://www.youtube.com/watch?v=' + search_results[0]
                        ydl_opts = {
                            'format' : 'bestaudio/best',
                            'noplaylist' : 'True',
                            'postprocessors' : [{
                                'key' : 'FFmpegExtractAudio',
                                'preferredcodec' : 'mp3',
                                'preferredquality' : '192'
                            }],
                            'max_filesize' : 72351744
                        }
                        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                            emb= discord.Embed(title="👀 **Бот ищет это видео!**")
                            await ctx.send(embed=emb)
                            ydl.download([srtf])
                        await adder(ctx)
                        try:
                            if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                                ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                        except discord.ClientException:
                            await adder(ctx)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command(aliases=['queue','quene'])
async def очередь(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                musics=json_data[0][str(ctx.guild.id)][1]['musics']
                emb = discord.Embed(title= f'**Очередь**',colour=discord.Color.purple(),description=f'{musics} - ваша текущая очередь')
                await ctx.send(embed=emb)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    musics=json_data[0][str(ctx.guild.id)][1]['musics']
                    emb = discord.Embed(title= f'**Очередь**',colour=discord.Color.purple(),description=f'{musics} - ваша текущая очередь')
                    await ctx.send(embed=emb)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command(aliases=['delete_track','remove_track','rm_track','del_track'])
async def удалить(ctx,number=1):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить играющую музыку!**",colour=discord.Color.red())
                emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от 1 элемента!**",colour=discord.Color.green())
                if number==0 and ctx.guild.voice_client.is_playing()==True:
                    await ctx.send(embed=emb0)
                else:
                    os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][number]))
                    with open(filename,mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['musics'].pop(number)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(embed=emb1)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить играющую музыку!**",colour=discord.Color.red())
                    emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от 1 элемента!**",colour=discord.Color.green())
                    if number==0 and ctx.guild.voice_client.is_playing()==True:
                        await ctx.send(embed=emb0)
                    else:
                        os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][number]))
                        with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['musics'].pop(number)
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(embed=emb1)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ!')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
@client.command()
async def clear_track(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655078028975669248)
            if role in ctx.author.roles:
                emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить список, пока играет музыка!**",colour=discord.Color.red())
                emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от всех элементов!**",colour=discord.Color.green())
                if ctx.guild.voice_client.is_playing()==False:
                    with open(filename,mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['musics'].clear()
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    for file in os.listdir('./'):
                        if file.endswith('.mp3'):
                            os.remove(str(file))    
                    await ctx.send(embed=emb1)
                await ctx.send(embed=emb0)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['DJ']:
                if role in ctx.author.roles:
                    emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить список, пока играет музыка!**",colour=discord.Color.red())
                    emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от всех элементов!**",colour=discord.Color.green())
                    if ctx.guild.voice_client.is_playing()==False:
                        with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['musics'].clear()
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        for file in os.listdir('./'):
                            if file.endswith('.mp3'):
                                os.remove(str(file))    
                        await ctx.send(embed=emb1)
                    await ctx.send(embed=emb0)
        else:
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
    else:
        await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')

#----------------------------------------------------------------ЛОГИ----------------------------------------------------------------

@client.event
async def on_message_edit(before, after):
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
                embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
                for channel_id in json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs']:
                    channel = client.get_channel(channel_id)
                    await channel.send(embed=embemb)
@client.event
async def on_raw_message_delete(payload):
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
                the_channel=client.get_channel(payload.channel_id)
                embemb = discord.Embed(colour=discord.Color.red(), description=
                f"**Удалил сообщение в:** {the_channel}\n**Содержание:** ```{payload.cached_message.content}```\n**Айди:**\n```Юзер: {payload.cached_message.author.id}\nСообщение: {payload.message_id}```")
                embemb.set_author(name=f"{payload.cached_message.author.name}({payload.cached_message.author.id})", icon_url=payload.cached_message.author.avatar_url)
                embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
                for channel_id in json_data[0][str(payload.guild_id)][1]['log_channels']['basic-logs']:
                    channel = client.get_channel(channel_id)
                    await channel.send(embed=embemb)
@client.event
async def on_member_join(member):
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
                    embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
                    for channel_id in json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs']:
                        channel=client.get_channel(int(channel_id))
                        await channel.send(embed=embemb)
                    for channel2_id in json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye']:
                        channel2=client.get_channel(int(channel2_id))
                        await channel2.send(f"Привет, {member.mention}, добро пожаловать на {member.guild.name}!")
@client.event
async def on_member_remove(member):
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
                    embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
                    for channel_id in json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs']:
                        channel = client.get_channel(int(channel_id))
                        await channel.send(embed=embemb)
                    for channel2_id in json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye']:
                        channel2 = client.get_channel(int(channel2_id))
                        await channel2.send(f"**{member.name} покинул нас!**")
@client.event
async def on_member_update(before,after):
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
                        embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
                        for channel_id in json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs']:
                            channel = client.get_channel(int(channel_id))
                            await channel.send(embed=embemb)
for filename in os.listdir('./cogs'):
    if filename.endswith('.py'):
        commands.Bot.load_extension(client,name=f'cogs.{filename[:-3]}')
client.run('NjgyNDg0NDY3MjcyOTA4ODA5.XuCUxQ.Zi2UOO3tK-1DDWMsw1p1yuDlbhk')
