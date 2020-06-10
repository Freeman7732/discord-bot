import discord
import os
import re
import json
import time
import random
import typing
import asyncio
import inspect
import requests
import youtube_dl
from threading import Timer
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
                        'games':'off',
                        'custom_roles':'off'},
                        {}]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            if str(guild.id) not in guess and json_data[0][str(guild.id)][0]['games']=='on':
                guess[str(guild.id)]=[]
            if str(guild.id) not in player1 and json_data[0][str(guild.id)][0]['games']=='on':
                player1[str(guild.id)]=''
            if str(guild.id) not in player2 and json_data[0][str(guild.id)][0]['games']=='on':
                player2[str(guild.id)]=''
            if str(guild.id) not in TheBoard and json_data[0][str(guild.id)][0]['games']=='on':
                TheBoard[str(guild.id)]={
                    'topL':' ', 'topM':' ', 'topR':' ',
                    'midL':' ', 'midM':' ', 'midR':' ',
                    'lowL':' ', 'lowM':' ', 'lowR':' '
                }
def get_prefix(client, message):
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        return json_data[0][str(message.guild.id)][0]['prefix']
PREFIX=get_prefix
client = commands.Bot(command_prefix=get_prefix)
client.remove_command('help')
@client.event
async def on_ready():
    something0()
    print('BOT launched')
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей"))
@client.command(aliases=['настройки','set','настрой'])
@commands.has_permissions(administrator=True)
async def settings(ctx,element=str,elements=None,elements2=None):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if element.lower() in ['prefix','префикс','преф','pref']:
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][0]['prefix']=elements
            await ctx.send(f'{ctx.author.mention} вы успешно изменили префик на {elements}')
        elif ctx.author.id==275246622022303754 and element.lower()==discord.Guild and elements.lower() in ['on','он','вкл']:
            with open(filename,mode='w') as f:
                json_data[0][element.id][0]['premium']='on'
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        elif elements.lower() in ['on','он','вкл']:
            if element.lower() in ['lvl','лвл','levels','level','левел'] and json_data[0][str(ctx.guild.id)][0]['lvl']=='off':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['lvl']='on'
                    json_data[0][str(ctx.guild.id)][1]['exp']={}
                    json_data[0][str(ctx.guild.id)][1]['lvl']={}
                    json_data[0][str(ctx.guild.id)][1]['limit0']=[]
                    for user in ctx.guild.members:
                        if not user.bot:
                            json_data[0][str(ctx.guild.id)][1]['exp'][user.id]=0
                            json_data[0][str(ctx.guild.id)][1]['lvl'][user.id]=0
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно включили левел в {ctx.guild.name}')
            elif element.lower() in ['economy','экономика','экономи','economics'] and json_data[0][str(ctx.guild.id)][0]['economy']=='off':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['economy']='on'
                    json_data[0][str(ctx.guild.id)][1]['value']='HC coins'
                    json_data[0][str(ctx.guild.id)][1]['balance']={}
                    json_data[0][str(ctx.guild.id)][1]['marry']={}
                    json_data[0][str(ctx.guild.id)][1]['business']={}
                    json_data[0][str(ctx.guild.id)][1]['business_owners']={}
                    json_data[0][str(ctx.guild.id)][1]['shop']={}
                    json_data[0][str(ctx.guild.id)][1]['limit1']=[]
                    json_data[0][str(ctx.guild.id)][1]['warnings']=[]
                    for user in ctx.guild.members:
                        if not user.bot:
                            json_data[0][str(ctx.guild.id)][1]['balance'][user.id]=0
                            json_data[0][str(ctx.guild.id)][1]['marry'][user.id]=None
                            json_data[0][str(ctx.guild.id)][1]['business_owners'][user.id]=None
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно включили экономику в {ctx.guild.name}')
            elif element.lower() in ['mod-automod','мод-автомод','mod','automod','мод','автомод'] and json_data[0][str(ctx.guild.id)][0]['mod-automod']=='off':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['mod-automod']='on'
                    json_data[0][str(ctx.guild.id)][1]['bad_words']=[]
                    json_data[0][str(ctx.guild.id)][1]['muted']=[]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                if 'Muted' not in ctx.guild.roles:
                    await ctx.guild.create_role(name='Muted',permissions=discord.Permissions(send_messages=False),hoist=False,mentionable=False)
                await ctx.send(f'{ctx.author.mention} вы успешно включили авто-мод в {ctx.guild.name}')
                await ctx.send(f'{ctx.author.mention} а теперь укажите список плохих слов прописав команду снова')
            elif element.lower() in ['giveaway','гивэвей','раздачи'] and json_data[0][str(ctx.guild.id)][0]['giveaway']=='off':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['giveaway']='on'
                    json_data[0][str(ctx.guild.id)][1]['участники']=[]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно включили розыгрыши в {ctx.guild.name}')
            elif element.lower() in ['dj','дж','диджей'] and json_data[0][str(ctx.guild.id)][0]['DJ']=='off' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['DJ']='on'
                    json_data[0][str(ctx.guild.id)][1]['musics']=[]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно включили диджея в {ctx.guild.name}')
            elif element.lower() in ['logs','логи','log','лог'] and json_data[0][str(ctx.guild.id)][0]['logs']=='off':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['logs']='on'
                    json_data[0][str(ctx.guild.id)][0]['log_channels']={}
                    json_data[0][str(ctx.guild.id)][1]['log_channels']['hello-goodbye']=[]
                    json_data[0][str(ctx.guild.id)][1]['log_channels']['basic-logs']=[]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно включили логи в {ctx.guild.name}')
            elif element.lower() in ['games','игры','game','game'] and json_data[0][str(ctx.guild.id)][0]['games']=='off':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['games']='on'
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                if '🤔Ведущий "Угадай-ка"' not in ctx.guild.roles and '👱🏿Ведущий "Крестики-нолики"' not in ctx.guild.roles:
                    await ctx.guild.create_role(name='🤔Ведущий "Угадай-ка"',colour=discord.Color.blue(),hoist=False,mentionable=False,reason='Необходимо для игры')
                    await ctx.guild.create_role(name='👱🏿Ведущий "Крестики-нолики"',colour=discord.Color.red(),hoist=False,mentionable=False,reason='Необходимо для игры') 
                await ctx.send(f'{ctx.author.mention} вы успешно включили игры в {ctx.guild.name}')
            elif element.lower()=='custom_roles' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['custom_roles']='on'
                    json_data[0][str(ctx.guild.id)][1]['Administration']=[]
                    json_data[0][str(ctx.guild.id)][1]['Moderation']=[]
                    json_data[0][str(ctx.guild.id)][1]['Head-Mod']=[]
                    json_data[0][str(ctx.guild.id)][1]['DJ']=[]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно включили кастомные роли в {ctx.guild.name}')
                await ctx.send(f'{ctx.author.mention} а теперь укажите роль и её категорию прописав команду снова')
        elif elements.lower() in ['off','офф','выкл']:
            if element.lower() in ['lvl','лвл','levels','level','левел'] and json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['lvl']='off'
                    json_data[0][str(ctx.guild.id)][1].pop('lvl')
                    json_data[0][str(ctx.guild.id)][1].pop('exp')
                    json_data[0][str(ctx.guild.id)][1].pop('limit0')
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно выключили левел в {ctx.guild.name}')
            elif element.lower() in ['economy','экономика','экономи','economics'] and json_data[0][str(ctx.guild.id)][0]['economy']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['economy']='off'
                    json_data[0][str(ctx.guild.id)][1].pop('value')
                    json_data[0][str(ctx.guild.id)][1].pop('balance')
                    json_data[0][str(ctx.guild.id)][1].pop('marry')
                    json_data[0][str(ctx.guild.id)][1].pop('business')
                    json_data[0][str(ctx.guild.id)][1].pop('business_owners')
                    json_data[0][str(ctx.guild.id)][1].pop('shop')
                    json_data[0][str(ctx.guild.id)][1].pop('limit1')
                    json_data[0][str(ctx.guild.id)][1].pop('warnings')
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно выключили экономику в {ctx.guild.name}')
            elif element.lower() in ['mod-automod','мод-автомод','mod','automod','мод','автомод'] and json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['mod-automod']='off'
                    json_data[0][str(ctx.guild.id)][1].pop('bad_words')
                    json_data[0][str(ctx.guild.id)][1].pop('muted')
            elif element.lower() in ['giveaway','гивэвей','раздачи'] and json_data[0][str(ctx.guild.id)][0]['giveaway']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['giveaway']='off'
                    json_data[0][str(ctx.guild.id)][1].pop('участники')
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно выключили розыгрыши в {ctx.guild.name}')
            elif element.lower() in ['dj','дж','диджей'] and json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['DJ']='off'
                    json_data[0][str(ctx.guild.id)][1].pop('musics')
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно выключили диджея в {ctx.guild.name}')
            elif element.lower() in ['logs','логи','log','лог'] and json_data[0][str(ctx.guild.id)][0]['logs']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['logs']='off'
                    json_data[0][str(ctx.guild.id)][1].pop('log_channels')
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно выключили логи в {ctx.guild.name}')
            elif element.lower() in ['games','игры','game','game'] and json_data[0][str(ctx.guild.id)][0]['games']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['games']='off'
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно выключили игры в {ctx.guild.name}')
            elif element.lower()=='custom_roles' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on':
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][0]['custom_roles']='off'
                    json_data[0][str(ctx.guild.id)][1].pop('Administration')
                    json_data[0][str(ctx.guild.id)][1].pop('Moderation')
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно выключили кастомные роли в {ctx.guild.name}')
        elif element.lower() in ['value','валюта','курс'] and json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['value']=elements
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно изменили валюту на {elements}')
        elif element.lower() in ['logs','логи'] and json_data[0][str(ctx.guild.id)][0]['logs']=='on':
            if elements in ['hello-goodbye','привет-пока']:
                if elements2==discord.TextChannel:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['hello-goodbye'].append(elements2)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно изменили канал логов привет-пока')
            elif elements in ['basic-logs','обычные-логи']:
                if elements2==discord.TextChannel:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['basic-logs'].append(elements2)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} вы успешно изменили канал обычных логов')
        elif element.lower() in ['bad_words','плохие_слова','нецензурщина','obscene'] and json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['bad_words'].append(elements)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} вы успешно изменили валюту на {elements}')
        elif elements.lower() in ['administration','admin','администрация','админ'] and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on':
            if element==discord.Role:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['Administration'].append(element)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
        elif elements.lower() in ['moderation','moderator','модерация','модер','модератор'] and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on':
            if element==discord.Role:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['Moderation'].append(element)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
        elif elements.lower() in ['dj','диджей','дж'] and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on':
            if element==discord.Role:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['DJ'].append(element)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
        elif elements.lower() in ['head-mod','гл.модер','главный модератор','head moderator'] and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on':
            if element==discord.Role:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['Head-Mod'].append(element)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
        else:
            await ctx.send(f'{ctx.author.mention} на данный момент доступны ["Channel"] под доп.опции, ["Moderation","Administration","Head-Mod","DJ","Off","On","Hello-Goodbye","Basic-Logs"] доп.опции, и ["Logs","Value","Prefix","LVL","Economy","Mod-Automod","Giveaway","DJ","Logs","Custom_roles","Role","Bad-words"] основные опции')
@client.event
async def on_guild_join(guild):
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей"))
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
                    'games':'off',
                    'custom_roles':'off'},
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
async def помощь(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    message0 = await ctx.send('Подождите...')
    await message0.add_reaction('💲')
    await message0.add_reaction('📝')
    await message0.add_reaction('🤐')
    await message0.add_reaction('🎵')
    await message0.add_reaction('🔍')
    emb = discord.Embed(title='**Помощь по разделам**',colour=discord.Color.red(),description=
    '''**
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
    async def on_reaction_add(reaction,user):
        if reaction.message.id==message0.id and reaction.emoji=='💲' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по экономике',colour=discord.Color.dark_orange(),
            description=f'''**
            {PREFIX}баланс (member) - Посмотреть баланс человека
            {PREFIX}дать (member) (count) - Дать денег человеку из своего баланса
            {PREFIX}addmoney (member) (count) - Дать денег из пустоты(Доступно администрации)
            {PREFIX}казино (count) - Поставить деньги на казино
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
        if reaction.message.id==message0.id and reaction.emoji=='📝' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по лвл',colour=discord.Color.purple(),
            description=f'''**
            {PREFIX}лвлы - Помощь по лвлам
            {PREFIX}ранг (member) - Посмотреть лвл человека
            {PREFIX}лидеры (лвл) - Посмотреть лидеров по лвлу
            {PREFIX}перезапустить (лвлы) - Перезапуск системы лвлов(Доступно администрации)
            **''')
            await message0.edit(content=None,embed=emb,delete_after=20.0)
        if reaction.message.id==message0.id and reaction.emoji=='🤐' and user==ctx.author and not user.bot:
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
        if reaction.message.id==message0.id and reaction.emoji=='🎵' and user==ctx.author and not user.bot:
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
        if reaction.message.id==message0.id and reaction.emoji=='🔍' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='**Помощь по основным командам**',colour=discord.Color.green(),
            description=f'''**
            {PREFIX}settings (осн.опция) (доп.опция) (под доп.опция) - настроить бота под сервер
            {PREFIX}правила - Правила игры крестики-нолики\n
            {PREFIX}одиночная_фраза (text) - Поставить фразу как загадку(Доступно ведущему)
            {PREFIX}много_слов (text) - Поставить слова как загадки(Доступно ведущему)
            {PREFIX}очистить_загадки - Очистить список полностью(Доступно ведущему)
            {PREFIX}очистить_много_слов (text) - Удалить одно слово из списка(Доступно ведущему)
            {PREFIX}очистить_фразу (text) - Удалить фразу из списка(Доступно ведущему)
            {PREFIX}начать - Запустить набор в игру крестики-нолики(Доступно ведущему)
            {PREFIX}завершить - Очистить игру(Доступно ведущему)
            {PREFIX}ходкрестик (location) - Сделать ход(Доступно играющему за крестик)
            {PREFIX}ходнолик (location) - Сделать ход(Доступно играющему за нолик)
            {PREFIX}reactionchecker - Запустить проверку на реакцию(Доступно администрации)
            {PREFIX}багрепорт (text) - Отправить репорт о баге бота
            {PREFIX}репорт (text) - Отправить репорт о человеке
            {PREFIX}новости (channel_id) (text) - Написать новость(Доступно администрации)
            {PREFIX}рулетка(time(сек,мин,ч,д,нед,мес)) (winners_count) [name] [channel_id] [role_id] - Сделать рулетку(Доступно администрации)
            {PREFIX}рерол (winners_count) - Сделать реролл(Доступно администрации)
            {PREFIX}экстрзав (winners_count) - Экстренно завершить рулетку(Доступно администратору)
            {PREFIX}ковид (страна_на_английском) - Статистика по COVID-19
            {PREFIX}промо (role) (coins) (usage) (promo) - Добавить промокод(Доступно администратору)
            **'''
            )
            await message0.edit(content=None,embed=emb,delete_after=20.0)
    @client.event
    async def on_reaction_remove(reaction,user):
        if reaction.message.id==message0.id and reaction.emoji=='💲' and user==ctx.author and not user.bot:
            await message0.delete()
        if reaction.message.id==message0.id and reaction.emoji=='📝' and user==ctx.author and not user.bot:
            await message0.delete()
        if reaction.message.id==message0.id and reaction.emoji=='🤐' and user==ctx.author and not user.bot:
            await message0.delete()
        if reaction.message.id==message0.id and reaction.emoji=='🎵' and user==ctx.author and not user.bot:
            await message0.delete()
        if reaction.message.id==message0.id and reaction.emoji=='🔍' and user==ctx.author and not user.bot:
            await message0.delete()
@client.command()
async def одиночная_фраза(ctx, *, arg):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role=discord.utils.get(ctx.guild.roles,id=670337141745778688)
                if role in ctx.author.roles:
                    if len(guess[str(ctx.guild.id)])<15:
                        guess[str(ctx.guild.id)].append(arg.lower())
                        await ctx.send(str(list(guess[str(ctx.guild.id)])) + ' - ваши текущие загадки')
                    else:
                        await ctx.send('Слишком много загадок!')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
            else:
                if '🤔Ведущий "Угадай-ка"' in ctx.author.roles:
                    if len(guess[str(ctx.guild.id)])<15:
                        guess[str(ctx.guild.id)].append(arg.lower())
                        await ctx.send(str(list(guess[str(ctx.guild.id)])) + ' - ваши текущие загадки')
                    else:
                        await ctx.send('Слишком много загадок!')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def много_слов(ctx, *args):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role=discord.utils.get(ctx.guild.roles,id=670337141745778688)
                if role in ctx.author.roles:
                    if len(guess[str(ctx.guild.id)])<15 and len(args)+len(guess[str(ctx.guild.id)])<15:
                        for arg in args:
                            guess[str(ctx.guild.id)].append(arg.lower())
                        await ctx.send(str(guess[str(ctx.guild.id)]) + ' - ваши текущие загадки')
                    else:
                        await ctx.send('Слишком много загадок!')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
            else:
                if '🤔Ведущий "Угадай-ка"' in ctx.author.roles:
                    if len(guess[str(ctx.guild.id)])<15 and len(args)+len(guess[str(ctx.guild.id)])<15:
                        for arg in args:
                            guess[str(ctx.guild.id)].append(arg.lower())
                        await ctx.send(str(guess[str(ctx.guild.id)]) + ' - ваши текущие загадки')
                    else:
                        await ctx.send('Слишком много загадок!')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def очистить_загадки(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role=discord.utils.get(ctx.guild.roles,id=670337141745778688)
                if role in ctx.author.roles:
                    for i in guess[str(ctx.guild.id)]:
                        guess[str(ctx.guild.id)].remove(i)
                    await ctx.send('Список успешно стёрт')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
            else:
                if '🤔Ведущий "Угадай-ка"' in ctx.author.roles:
                    for i in guess[str(ctx.guild.id)]:
                        guess[str(ctx.guild.id)].remove(i)
                    await ctx.send('Список успешно стёрт')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def очистить_много_слов(ctx, *args):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role=discord.utils.get(ctx.guild.roles,id=670337141745778688)
                if role in ctx.author.roles:
                    for arg in args:
                        if arg.lower() in guess[str(ctx.guild.id)]:
                            guess[str(ctx.guild.id)].remove(arg.lower())
                            await ctx.send('Вы успешно удалили {}'.format(arg.lower()))
                        else:
                            await ctx.send('Данная загадка вне списка')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
            else:
                if '🤔Ведущий "Угадай-ка"' in ctx.author.roles:
                    for arg in args:
                        if arg.lower() in guess[str(ctx.guild.id)]:
                            guess[str(ctx.guild.id)].remove(arg.lower())
                            await ctx.send('Вы успешно удалили {}'.format(arg.lower()))
                        else:
                            await ctx.send('Данная загадка вне списка')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def очистить_фразу(ctx, *, arg):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role=discord.utils.get(ctx.guild.roles,id=670337141745778688)
                if role in ctx.author.roles:
                    if arg.lower() in guess[str(ctx.guild.id)]:
                        guess[str(ctx.guild.id)].remove(arg.lower())
                        await ctx.send('Вы успешно удалили {}'.format(arg.lower()))
                    else:
                        await ctx.send('Данная загадка вне списка')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
            else:
                if '🤔Ведущий "Угадай-ка"' in ctx.author.roles:
                    if arg.lower() in guess[str(ctx.guild.id)]:
                        guess[str(ctx.guild.id)].remove(arg.lower())
                        await ctx.send('Вы успешно удалили {}'.format(arg.lower()))
                    else:
                        await ctx.send('Данная загадка вне списка')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 🤔Ведущий "Угадай-ка"')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def начать(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role=discord.utils.get(ctx.guild.roles,id=686912849041424385)
                if role in ctx.author.roles:
                    emb = discord.Embed(title='Крестики-нолики', colour=discord.Color.blue())
                    emb.add_field(name='Набор игроков (до 2)', value='Сыграем? Кликните эмоцию ниже, чтобы вступить в игру. ✅')
                    message01 = await ctx.send(embed = emb)
                    await message01.add_reaction('✅')
                    @client.event
                    async def on_reaction_add(reaction,user):
                        if reaction.message.id==message01.id and reaction.emoji=='✅' and not user.bot:
                            if random.randint(1,2)==1 and player1[str(ctx.guild.id)]=='':
                                player1[str(ctx.guild.id)]=str(user.name)
                                await reaction.message.channel.send(f'**{user.name} - играющий за крестик!**')
                            elif random.randint(1,2)==2 and player2[str(ctx.guild.id)]=='':
                                player2[str(ctx.guild.id)]=str(user.name)
                                await reaction.message.channel.send(f'**{user.name} - играющий за нолик!**')
                    @client.event
                    async def on_reaction_remove(reaction,user):
                        if reaction.message.id==message01.id and reaction.emoji=='✅' and not user.bot: 
                            if str(user.name)==player1[str(ctx.guild.id)]:
                                await reaction.message.channel.send(f'**{user.name} - играющий за крестик удалён!**')
                                player1[str(ctx.guild.id)]=''
                            if str(user.name)==player2[str(ctx.guild.id)]:
                                await reaction.message.channel.send(f'**{user.name} - играющий за нолик удалён!**')
                                player2[str(ctx.guild.id)]=''
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 👱🏿Ведущий "Крестики-нолики"')
            else:
                if '👱🏿Ведущий "Крестики-нолики"' in ctx.author.roles:
                    emb = discord.Embed(title='Крестики-нолики', colour=discord.Color.blue())
                    emb.add_field(name='Набор игроков (до 2)', value='Сыграем? Кликните эмоцию ниже, чтобы вступить в игру. ✅')
                    message01 = await ctx.send(embed = emb)
                    await message01.add_reaction('✅')
                    @client.event
                    async def on_reaction_add(reaction,user):
                        if reaction.message.id==message01.id and reaction.emoji=='✅' and not user.bot:
                            if random.randint(1,2)==1 and player1[str(ctx.guild.id)]=='':
                                player1[str(ctx.guild.id)]=str(user.name)
                                await reaction.message.channel.send(f'**{user.name} - играющий за крестик!**')
                            elif random.randint(1,2)==2 and player2[str(ctx.guild.id)]=='':
                                player2[str(ctx.guild.id)]=str(user.name)
                                await reaction.message.channel.send(f'**{user.name} - играющий за нолик!**')
                    @client.event
                    async def on_reaction_remove(reaction,user):
                        if reaction.message.id==message01.id and reaction.emoji=='✅' and not user.bot: 
                            if str(user.name)==player1[str(ctx.guild.id)]:
                                await reaction.message.channel.send(f'**{user.name} - играющий за крестик удалён!**')
                                player1[str(ctx.guild.id)]=''
                            if str(user.name)==player2[str(ctx.guild.id)]:
                                await reaction.message.channel.send(f'**{user.name} - играющий за нолик удалён!**')
                                player2[str(ctx.guild.id)]=''
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 👱🏿Ведущий "Крестики-нолики"')  
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def ходкрестик(ctx,move=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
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
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def ходнолик(ctx,move=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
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
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def завершить(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if str(ctx.guild.id)==str(655019462080069642):
                role=discord.utils.get(ctx.guild.roles,id=686912849041424385)
                if role in ctx.author.roles:
                    if player1[str(ctx.guild.id)]!='' and player2[str(ctx.guild.id)]!='':
                        player1[str(ctx.guild.id)]=''
                        player2[str(ctx.guild.id)]=''
                        await ctx.send(' **✅ Играюшие очищены!**')
                        TheBoard[str(ctx.guild.id)]['topL'] = ' '
                        TheBoard[str(ctx.guild.id)]['topM'] = ' '
                        TheBoard[str(ctx.guild.id)]['topR'] = ' '
                        TheBoard[str(ctx.guild.id)]['midL'] = ' '
                        TheBoard[str(ctx.guild.id)]['midM'] = ' '
                        TheBoard[str(ctx.guild.id)]['midR'] = ' '
                        TheBoard[str(ctx.guild.id)]['lowL'] = ' '
                        TheBoard[str(ctx.guild.id)]['lowM'] = ' '
                        TheBoard[str(ctx.guild.id)]['lowR'] = ' '
                        await ctx.send(' **✅ Ячейки очищены!**')
                    else:
                        await ctx.send('**❌ Слишком мало игроков для стирания списка!**')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 👱🏿Ведущий "Крестики-нолики"')
            else:
                if '👱🏿Ведущий "Крестики-нолики"' in ctx.author.roles:
                    if player1[str(ctx.guild.id)]!='' and player2[str(ctx.guild.id)]!='':
                        player1[str(ctx.guild.id)]=''
                        player2[str(ctx.guild.id)]=''
                        await ctx.send(' **✅ Играюшие очищены!**')
                        TheBoard[str(ctx.guild.id)]['topL'] = ' '
                        TheBoard[str(ctx.guild.id)]['topM'] = ' '
                        TheBoard[str(ctx.guild.id)]['topR'] = ' '
                        TheBoard[str(ctx.guild.id)]['midL'] = ' '
                        TheBoard[str(ctx.guild.id)]['midM'] = ' '
                        TheBoard[str(ctx.guild.id)]['midR'] = ' '
                        TheBoard[str(ctx.guild.id)]['lowL'] = ' '
                        TheBoard[str(ctx.guild.id)]['lowM'] = ' '
                        TheBoard[str(ctx.guild.id)]['lowR'] = ' '
                        await ctx.send(' **✅ Ячейки очищены!**')
                    else:
                        await ctx.send('**❌ Слишком мало игроков для стирания списка!**')
                else:
                    await ctx.send(f'{ctx.author.mention} недостаточно прав, вам необходимо иметь роль 👱🏿Ведущий "Крестики-нолики"')  
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.event
async def on_message(message):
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
            if message.channel.id == 692459364149100645 and json_data[0][str(message.guild.id)][0]['lvl']=='on':
                if json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]!=100 and str(author.id) not in json_data[0][str(message.guild.id)][1]['limit0'] and not author.bot:
                    with open(filename, mode='w') as f:
                        json_data[0][str(message.guild.id)][1]['limit0'].append(str(author.id))
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    result = json_data[0][str(message.guild.id)][1]['exp'][str(author.id)]+random.randint(15,25)
                    exp0 = 5*json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]**2+50*json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]+100
                    exp1 = 5*(json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]-1)**2+50*(json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]-1)+100
                    if result>=exp0 and json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]-1==-1:
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]+=1
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(title='**Поздравляю**', colour=discord.Color.dark_green(), description='**Поздравляю, __{}__, ты смог достичь {} лвл**'.format(author.name,json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]))
                        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                        emb.set_thumbnail(url=message.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await author.send(embed=emb)
                        if json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==1:
                            role = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.add_roles(role)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==5:
                            role1 = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071265048231938)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==10:
                            role2 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==15:
                            role1 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==20:
                            role1 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==30:
                            role1 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=673217046129147925)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==40:
                            role1 = discord.utils.get(message.guild.roles,id=673217046129147925)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=716842364068560947)
                            await author.add_roles(role2)
                    elif result>=exp0+exp1 and json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]-1>=0:
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]+=1
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(title='**Поздравляю**', colour=discord.Color.dark_green(), description='**Поздравляю, __{}__, ты смог достичь {} лвл**'.format(author.name,json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]))
                        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                        emb.set_thumbnail(url=message.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await author.send(embed=emb)
                        if json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==1:
                            role = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.add_roles(role)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==5:
                            role1 = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071265048231938)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==10:
                            role2 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==15:
                            role1 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==20:
                            role1 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==30:
                            role1 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=673217046129147925)
                            await author.add_roles(role2)
                        elif json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]==40:
                            role1 = discord.utils.get(message.guild.roles,id=673217046129147925)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=716842364068560947)
                            await author.add_roles(role2)
                    with open(filename, mode='w') as f:
                        json_data[0][str(message.guild.id)][1]['exp'][str(author.id)]=result
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await asyncio.sleep(150)
                    if str(author.id) in json_data[0][str(message.guild.id)][1]['limit0']:
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['limit0'].remove(str(author.id))
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                now = time.time()
                endT = now+150
                endD = datetime.fromtimestamp(endT)
                if datetime.today()<=endD:
                    if str(author.id) in json_data[0][str(message.guild.id)][1]['limit0']:
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['limit0'].remove(str(author.id))
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    if str(author.id) in json_data[0][str(message.guild.id)][1]['limit1']:
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['limit1'].remove(str(author.id))
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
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
                                await message.channel.send(f'{message.author.mention} посредствам ввода промокода вы получиили {promo[message.content][1]} HC coins')
                    else:
                        promo.pop(message.content)
            with open(filename, mode='r') as f:
                json_data = json.load(f)
            if message.channel.id == 692459364149100645 and json_data[0][str(message.guild.id)][0]['economy']=='on':
                if str(author.id) in json_data[0][str(message.guild.id)][1]['economy'] and message.channel.id == 692459364149100645 and str(author.id) not in json_data[0][str(message.guild.id)][1]['limit1'] and not author.bot:
                    summa = json_data[0][str(message.guild.id)][1]['economy'][str(author.id)]+random.randint(15,25)
                    with open(filename,mode='w') as f:
                        json_data[0][str(message.guild.id)][1]['limit1'].append(str(author.id))
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    if summa<=1000000000000:
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['economy'][str(author.id)]=summa
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await asyncio.sleep(60)
                        with open(filename,mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['limit1'].remove(str(author.id))
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    else:
                        with open(filename, mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['economy'][str(author.id)]=1000000000000
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await asyncio.sleep(60)
                        with open(filename,mode='w') as f:
                            json_data[0][str(message.guild.id)][1]['limit1'].remove(str(author.id))
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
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
                    @client.event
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
async def промо(ctx,role=discord.Role,coins_count=int(),usage_count=int(),promo0=str()):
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

#--------------------------------LVL SYSTEM COMMANDS--------------------------------
 
@client.command(aliases=['rank','ранк','r','р'])
async def ранг(ctx,member:discord.Member):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
        member_level=json_data[0][str(ctx.guild.id)][1]['lvl'][str(ctx.author.id)]
        member_exp=json_data[0][str(ctx.guild.id)][1]['exp'][str(ctx.author.id)]
        exp0 = 5*member_level**2+50*member_level+100
        exp1 = 5*(member_level-1)**2+50*(member_level-1)+100
        if member_level-1==-1:
            emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'{member.mention} лвл - {member_level}, {member_exp}/{exp0}')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        else:
            emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'{member.mention} лвл - {member_level}, {member_exp}/{exp0+exp1}')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент LVL в настройках!**')
@client.command(aliases=['lb','leaderboard','лидер','лидерство'])
async def лидеры(ctx,noname=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if noname.lower() in ['лвл','lvl','exp','xp','level','экспи','икспи','левел']:
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
            c1 = Counter(json_data[0][str(ctx.guild.id)][1]['lvl']).most_common(10)
            emb = discord.Embed(title='**TOP ЛВЛ**', colour=discord.Color.green(), description=
            f'''
            <@{c1[0][0]}> : {c1[0][1]} лвл
            <@{c1[1][0]}> : {c1[1][1]} лвл
            <@{c1[2][0]}> : {c1[2][1]} лвл
            <@{c1[3][0]}> : {c1[3][1]} лвл
            <@{c1[4][0]}> : {c1[4][1]} лвл
            <@{c1[5][0]}> : {c1[5][1]} лвл
            <@{c1[6][0]}> : {c1[6][1]} лвл
            <@{c1[7][0]}> : {c1[7][1]} лвл
            <@{c1[8][0]}> : {c1[8][1]} лвл
            <@{c1[9][0]}> : {c1[9][1]} лвл
            ''')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент LVL в настройках!**')
    elif noname.lower() in ['баланс','balance','bal','бал']:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            c = Counter(json_data[0][str(ctx.guild.id)][1]['balance']).most_common(10)
            emb = discord.Embed(title='**TOP БАЛАНС**', colour=discord.Color.green(), description=
            f'''
            <@{c[0][0]}> : {c[0][1]} {value}
            <@{c[1][0]}> : {c[1][1]} {value}
            <@{c[2][0]}> : {c[2][1]} {value}
            <@{c[3][0]}> : {c[3][1]} {value}
            <@{c[4][0]}> : {c[4][1]} {value}
            <@{c[5][0]}> : {c[5][1]} {value}
            <@{c[6][0]}> : {c[6][1]} {value}
            <@{c[7][0]}> : {c[7][1]} {value}
            <@{c[8][0]}> : {c[8][1]} {value}
            <@{c[9][0]}> : {c[9][1]} {value}
            ''')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')

#--------------------------------ECONOMY COMMANDS--------------------------------

@client.command(aliases=['бал','bal','balance'])
async def баланс(ctx,member:discord.Member):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        member_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]
        value = json_data[0][str(ctx.guild.id)][1]['value']
        if str(member.id) in json_data[0][str(ctx.guild.id)][1]['balance']:
            emb = discord.Embed(title=f'**Баланс** {member.name}', colour=discord.Color.dark_green(), description=f'{member_balance} {value}')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌Вы не можете проверить баланс человека не создавшего его!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['give','pay','отдать'])
async def дать(ctx,member:discord.Member,number=int()):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        member_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]
        author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        value = json_data[0][str(ctx.guild.id)][1]['value']
        summary = member_balance+number
        if str(member.id) in json_data[0][str(ctx.guild.id)][1]['balance'] and member != author and member_balance!=1000000000000 and number<=author_balance and number>0:
            emb = discord.Embed(title=f'**{author.name} отдал деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{summary} {value} - новый баланс данного человека!')
            if summary>=1000000000000:
                with open(filename, mode='w') as f:
                    author_balance = author_balance-number
                    member_balance = 1000000000000
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(embed=emb)
            elif summary<=1000000000000:
                with open(filename, mode='w') as f:
                    json_data[0][str(member.id)] = summary
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['добавить','add_money'])
@commands.has_permissions(administrator=True)
async def addmoney(ctx,member:discord.Member,number=int()):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
        if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
            member_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]
            value = json_data[0][str(ctx.guild.id)][1]['value']
            if str(member.id) in json_data[0][str(ctx.guild.id)][1]['balance'] and member_balance!=1000000000000 and number>0:
                summary = member_balance+number
                if summary<=1000000000000:
                    with open(filename, mode='w') as f:
                        member_balance = summary
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title=f'**{ctx.author.name} добавил деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{summary} {value} - новый баланс данного человека!')
                    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
                else:
                    with open(filename, mode='w') as f:
                        member_balance = 1000000000000
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title=f'**{ctx.author.name} добавил деньги {member.name}**', colour=discord.Color.dark_green(), description=f'1000000000000 {value} - новый баланс данного человека!')
                    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
            else:
                await ctx.send('**❌ Вы не можете дать денег человеку не создавшему баланс либо баланс человека слишком велик, либо вы пытаетесь дать денег выше лимита, либо вы пытаетесь дать отрицательное число денег!**')
        else:
            await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
    elif json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
        for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
            if role in ctx.author.roles:
                member_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]
                value = json_data[0][str(ctx.guild.id)][1]['value']
                if member_balance!=1000000000000 and number>0:
                    summary = member_balance+number
                    if summary<=1000000000000:
                        with open(filename, mode='w') as f:
                            member_balance = summary
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(title=f'**{ctx.author.name} добавил деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{summary} {value} - новый баланс данного человека!')
                        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await ctx.send(embed=emb)
                    else:
                        with open(filename, mode='w') as f:
                            member_balance = 1000000000000
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(title=f'**{ctx.author.name} добавил деньги {member.name}**', colour=discord.Color.dark_green(), description=f'1000000000000 {value} - новый баланс данного человека!')
                        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await ctx.send(embed=emb)
                else:
                    await ctx.send('**❌ Вы не можете дать денег человеку не создавшему баланс либо баланс человека слишком велик, либо вы пытаетесь дать денег выше лимита, либо вы пытаетесь дать отрицательное число денег!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['casino','bet','ставка'])
async def казино(ctx,number=int()):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        value = json_data[0][str(ctx.guild.id)][1]['value']
        if  number<=6000000000 and number<=author_balance and number>0:
            summary1 = author_balance-number
            with open(filename, mode='w') as f:
                author_balance = summary1
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            if random.randint(0,1) == 1:
                twice=number*2
                summary2 = author_balance+twice
                if summary2<=1000000000000:
                    with open(filename, mode='w') as f:
                        json_data[0][str(author.id)] = summary2
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title=f'**{author.name} выйграл(-a) казино', colour=discord.Color.dark_green(), description=f'{twice} {value}')
                    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
                else:
                    with open(filename, mode='w') as f:
                        json_data[0][str(author.id)] = 1000000000000
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title=f'**{author.name} выйграл(-a) казино', colour=discord.Color.dark_green(), description=f'1000000000000 {value}')
                    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
            else:
                await ctx.send(f'**🚩 {author.mention} Вы теряете свои средства!**')
        else:
            await ctx.send('**❌ Вы не можете играть в казино со ставкой выше вашего баланса, либо у вас ставка выше чем половина максимального баланса, либо вы не завели баланс, либо вы пытаетесь поставить отрицательное число денег!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['work','раб','working'])
@commands.cooldown(1,21600,type=BucketType.user)
async def работать(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        value = json_data[0][str(ctx.guild.id)][1]['value']
        summary4 = author_balance+random.randint(100,1000)
        if summary4<=1000000000000:
            with open(filename, mode='w') as f:
                author_balance = summary4
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title=f'**{author.name} заработал(-a)**', colour=discord.Color.dark_green(), description=f'{summary4} {value} - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        else:
            with open(filename, mode='w') as f:
                author_balance = 1000000000000
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title=f'**{author.name} заработал(-a)**', colour=discord.Color.dark_green(), description=f'1000000000000 {value} - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyComunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['free','bonus','бонус'])
@commands.cooldown(1,86400,type=BucketType.user)
async def халява(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        value = json_data[0][str(ctx.guild.id)][1]['value']
        summary5 = author_balance+random.randint(1000,10000)
        if summary5<=1000000000000:
            with open(filename, mode='w') as f:
                author_balance = summary5
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title=f'**{author.name} получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description=f'{summary5} {value} - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        else:
            with open(filename, mode='w') as f:
                author_balance = 1000000000000
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title=f'**{author.name} получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description=f'1000000000000 {value} - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.event
async def on_command_error(ctx,error):
    if isinstance(error, discord.ext.commands.CommandOnCooldown):
        await ctx.send(f'{ctx.author.mention} ошибка, попробуйте позже, на команду установлен лимит')
    if isinstance(error, discord.ext.commands.MissingRequiredArgument):
        await ctx.send(f'{ctx.author.mention} вы пропустили аргумент')
@client.command(aliases=['добавить_бизнес','доб_бизнес','append_buisness'])
@commands.has_permissions(administrator=True)
async def business_add(ctx,price=int(),income=int(),*,name=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
        if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
            if name!=None and price!=0 and income!=0:
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business'][name] = []
                    json_data[0][str(ctx.guild.id)][1]['business'][name].insert(0,price)
                    json_data[0][str(ctx.guild.id)][1]['business'][name].insert(1,income)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'**{ctx.author.mention} добавил бизнес под названием {name} с прибылью {income} c ценой {price} ✅!**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} Вы не можете добавить бизнес под названием {name} с прибылью {income} c ценой {price}!**')
        else:
            await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
    elif json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
        for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
            if role in ctx.author.roles:
                if name!=None and price!=0 and income!=0:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['business'][name] = []
                        json_data[0][str(ctx.guild.id)][1]['business'][name].insert(0,price)
                        json_data[0][str(ctx.guild.id)][1]['business'][name].insert(1,income)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'**{ctx.author.mention} добавил бизнес под названием {name} с прибылью {income} c ценой {price} ✅!**')
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} Вы не можете добавить бизнес под названием {name} с прибылью {income} c ценой {price}!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['rm_business','business_rm','биз_уд','удалить_бизнес'])
async def business_remove(ctx,*,name=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
        if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
            if name in json_data[0][str(ctx.guild.id)][1]['business']:
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business'].pop(name)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            else:
                await ctx.send(f'{ctx.author.mention} такого бизнеса нет')
        else:
            await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
    elif json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
        for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
            if role in ctx.author.roles:
                if name in json_data[0][str(ctx.guild.id)][1]['business']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['business'].pop(name)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                else:
                    await ctx.send(f'{ctx.author.mention} такого бизнеса нет')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['ed_business','business_ed','биз_ред','редактировать_бизнес'])
async def business_edit(ctx,price=int(),income=int(),*,name=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
        if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
            if name!=None and price!=0 and income!=0 and name in json_data[0][str(ctx.guild.id)][1]['business']:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business'][name].insert(0,price)
                    json_data[0][str(ctx.guild.id)][1]['business'][name].insert(1,income)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'**{ctx.author.mention} изменил бизнес под названием {name} с прибылью {income} c ценой {price} ✅!**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} Вы не можете изменить бизнес под названием {name} с прибылью {income} c ценой {price}!**')
        else:
            await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
    elif json_data[0][str(ctx.guild.id)][0]['economy']=='on' and json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
        for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
            if role in ctx.author.roles:
                if name!=None and price!=0 and income!=0 and name in json_data[0][str(ctx.guild.id)][1]['business']:
                    with open(filename, mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['business'][name].insert(0,price)
                        json_data[0][str(ctx.guild.id)][1]['business'][name].insert(1,income)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'**{ctx.author.mention} изменил бизнес под названием {name} с прибылью {income} c ценой {price} ✅!**')
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} Вы не можете изменить бизнес под названием {name} с прибылью {income} c ценой {price}!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['business'])
async def бизнесы(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        value = json_data[0][str(ctx.guild.id)][1]['value']
        sorted_business = sorted(json_data[0][str(ctx.guild.id)][1]['business'].items(), key=lambda v: v)
        for i1 in sorted_business:
            await ctx.send(f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{i1[0]}** - **{i1[1][0]} {value}**\n╋━━━━━━◥◣◆◢◤━━━━━━━╋')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['buy_business','купить_бизнес'])
async def приобрести(ctx,*,name=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    if name!=None:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            if author_balance>=json_data[0][str(ctx.guild.id)][1]['business'][name][0] and json_data[0][str(ctx.guild.id)][1]['business_owners'][str(author.id)]==None:
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business_owners'][str(author.id)]=name
                    author_balance=author_balance-json_data[0][str(ctx.guild.id)][1]['business'][name][0]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                @tasks.loop(hours=24)
                async def start1():
                    with open(filename, mode='r') as f:
                        json_data = json.load(f)
                    if str(author.guild.id) in json_data[0] and json_data[0][str(author.guild.id)][0]['economy']=='on':
                        author_balance = json_data[0][str(author.guild.id)][1]['balance'][str(author.id)]
                        author_business = json_data[0][str(author.guild.id)][1]['business_owners'][str(author.id)]
                        if str(author.id) in json_data[0][str(author.guild.id)][1]['business_owners']:
                            сумма2=author_balance+random.randint(1,json_data[0][str(author.guild.id)][1]['business'][author_business][1])
                            if сумма2<=1000000000000:
                                with open(filename, mode='w') as f:
                                    author_balance=сумма2
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            else:
                                with open(filename, mode='w') as f:
                                    author_balance=1000000000000
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                start1.start()
            else:
                await ctx.send('**❌ Вы не завели баланс, либо у вас недостаточно средств, либо у вас уже есть бизнес!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    else:
        await ctx.send(f'**❌ Вы не можете приобрести бизнес под названием **{name}**!**')
@client.command(aliases=['sell_business','продать_бизнес'])
async def продать(ctx,*,name=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    if name!=None:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            if str(author.id) in json_data[0][str(ctx.guild.id)][1]['business_owners']:
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business_owners'][str(author.id)]=None
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                сумма3=author_balance>=json_data[0][str(ctx.guild.id)][1]['business'][name][0]//3
                if сумма3<=1000000000000:
                    with open(filename, mode='w') as f:
                        author_balance=сумма3
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{author.mention} **вернул** {сумма3} **{value}! ✅**')
                else:
                    with open(filename, mode='w') as f:
                        author_balance=1000000000000
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{author.mention} ** вернул 1000000000000 {value}! ✅**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} У вас нет бизнеса!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    else:
        await ctx.send(f'**❌ Вы не можете продать бизнес под названием {name} !**')
@client.command(aliases=['marry'])
async def брак(ctx,member:discord.Member):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance=json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        member_balance=json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]
        author_marry=json_data[0][str(ctx.guild.id)][1]['marry'][str(author.id)]
        member_marry=json_data[0][str(ctx.guild.id)][1]['marry'][str(member.id)]
        if member!=author:
            if author_balance>=2000 and member_balance>=2000 and author_marry==None and member_marry==None:
                emb = discord.Embed(title=f'**{author.name} женится**', colour=discord.Color.dark_green(), description=f'**{author.name} предложил поженится {member.name}\nУ {member.name} 30 секунд нажать на реакцию ниже!**')
                emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                message2 = await ctx.send(embed=emb)
                emoji = '✅'
                await message2.add_reaction(emoji)
                summa1 = author_balance-2000
                summa2 = member_balance-2000
                def TiMer():
                    with open(filename, mode='r') as f:
                        json_data = json.load(f)
                    with open(filename, mode='w') as f:
                        author_marry=None
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                t1 = Timer(30.0,TiMer)
                t1.start()
                @client.event
                async def on_reaction_add(reaction,user):
                    if reaction.message.id==message2.id and reaction.emoji=='✅' and user==member:
                        t1.cancel()
                        await ctx.send('**🚩Таймер Приостановлен🚩**')
                        with open(filename, mode='r') as f:
                            json_data = json.load(f)
                        with open(filename, mode='w') as f:
                            author_balance = summa1
                            member_balance = summa2
                            author_marry=str(member.id)
                            member_marry=str(author.id)
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send('**Вы успешно поженились ✅!**')
                        for reaction in message2.reactions:
                            await message2.remove_reaction(reaction)
            else:
                await ctx.send('**❌ Вы не можете подать брак с балансом ниже 2к HC coin-ов, либо тот кому вы предлагаете имеет баланс ниже 2к HC coin-ов(Либо кто-то из вас уже женат)**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['divorce'])
async def развод(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_marry=json_data[0][str(ctx.guild.id)][1]['marry'][str(author.id)]
        if author!=None:
            await ctx.send(f'** {author.name} успешно развёлся с <@{author_marry}>**')
            with open(filename, mode='r') as f:
                json_data = json.load(f)
            with open(filename, mode='w') as f:
                json_data[1][str(author.id)]=None
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        else:
            await ctx.send(f'**🚩 {ctx.author.mention} Вы не женаты 🚩**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['s_add','шоп_адд','добавить_роль'])
async def shop_add(ctx,role2=discord.Role,price=int()):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        value=json_data[0][str(ctx.guild.id)][1]['value']
        if json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['shop'][role2.name]=price
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} добавил роль {role2.name} в магазин за {price} {value}')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                if role in ctx.author.roles:
                    with open(filename,mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['shop'][role2.name]=price
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} добавил роль {role2.name} в магазин за {price} {value}')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['s_rm','шоп_ремув','удалить_роль'])
async def shop_remove(ctx,role2=discord.Role):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        value=json_data[0][str(ctx.guild.id)][1]['value']
        if json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                if role2.name in json_data[0][str(ctx.guild.id)][1]['shop']:
                    with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['shop'].pop(role2.name)
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} удалил роль {role2.name} из магазина')
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} такой роли не существует в магазине!**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                if role in ctx.author.roles:
                    if role2.name in json_data[0][str(ctx.guild.id)][1]['shop']:
                        with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['shop'].pop(role2.name)
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(f'{ctx.author.mention} удалил роль {role2.name} из магазина')
                    else:
                        await ctx.send(f'**❌ {ctx.author.mention} такой роли не существует в магазине!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['s_ed','шоп_эд','изменить_роль','редактировать_шоп'])
async def shop_edit(ctx,role2=discord.Role,price=int()):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        value=json_data[0][str(ctx.guild.id)][1]['value']
        if json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(administrator=True) in ctx.author.guild_permissions:
                if role2.name in json_data[0][str(ctx.guild.id)][1]['shop']:
                    with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['shop'][role2.name]=price
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{ctx.author.mention} удалил роль {role2.name} из магазина')
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} такой роли не существует в магазине!**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Administration'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Administration']:
                if role in ctx.author.roles:
                    if role2.name in json_data[0][str(ctx.guild.id)][1]['shop']:
                        with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['shop'][role2.name]=price
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(f'{ctx.author.mention} удалил роль {role2.name} из магазина')
                    else:
                        await ctx.send(f'**❌ {ctx.author.mention} такой роли не существует в магазине!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['shop'])
async def магазин(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        value=json_data[0][str(ctx.guild.id)][1]['value']
        sorted_shop = sorted(json_data[0][str(ctx.guild.id)][1]['shop'].items(), key=lambda v: v)
        for i1 in sorted_shop:
            await ctx.send(f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{i1[0]}** - **{i1[1]} {value}**\n'+'╋━━━━━━◥◣◆◢◤━━━━━━━╋')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['buy_role','купить_роль'])
async def купить(ctx,*,role=discord.Role):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance=json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        if role.name in json_data[0][str(ctx.guild.id)][1]['shop']:
            if author_balance>=json_data[0][str(ctx.guild.id)][1]['shop'][role.name]:
                summary6 = author_balance-json_data[0][str(ctx.guild.id)][1]['shop'][role.name]
                with open(filename, mode='w') as f:
                    author_balance = summary6
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await author.add_roles(role)
                await ctx.send(f'**Вы успешно приобрели {role.name} !**')
            else:
                await ctx.send(f'**❌ У вас недостаточно средств для покупки роли под названием {role.name}**!**' + '**')
        else:
            await ctx.send('**❌ Такой роли нет! **')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['sell_role'])
async def продать_роль(ctx,*,name1=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance=json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        value=json_data[0][str(ctx.guild.id)][1]['value']
        if name1 in json_data[0][str(ctx.guild.id)][1]['shop']:
            shop0=json_data[0][str(ctx.guild.id)][1]['shop'][name1]
            role=discord.utils.get(ctx.message.guild.roles,name=name1)
            if role in author.roles:
                summary6 = author_balance+json_data[0][str(ctx.guild.id)][1]['shop'][name1]//3
                if summary6<=1000000000000:
                    with open(filename, mode='w') as f:
                        author_balance = summary6
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await author.remove_roles(role)
                    await ctx.send(f'**Вы успешно продали {name1} и вернули {shop0//3} {value}**✅')
                else:
                    with open(filename, mode='w') as f:
                        author_balance = 1000000000000
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
            else:
                await ctx.send('**❌ Такой роли нет!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['open_case'])
async def открыть_кейс(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        shop228 = json_data[0][str(ctx.guild.id)][1]['shop']
        if author_balance>=15000:
            with open(filename, mode='w') as f:
                author_balance = author_balance-15000
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send('**С вашего счёта снято 15000 монет, ждите прокрутки барабана!✅**')
            if random.randint(1,100)==15:
                for (key, value) in shop228.items():
                    if value == max(shop228.values()):
                        role = discord.utils.get(ctx.guild.roles, name=key)
                await author.add_roles(role)
                await ctx.send(f'**{author.name} тебе выпал {role}✅**')
            elif random.randint(1,100)==30:
                shop228.values().sort()
                shop228.values().pop()
                for (key, value) in shop228.items():
                    if value == random.choice(shop228.values()):
                        role = discord.utils.get(ctx.guild.roles, name=key)
                if role in ctx.guild.roles:
                    await author.add_roles(role)
                    await ctx.send(f'**{author.mention} тебе выпал {role} ✅**')
            else:
                await ctx.send('**🚩 Вам не повезло, вы теряете средства!**')
        else:
            await ctx.send(f'**❌ {author.name} вы не завели баланс либо ваш баланс меньше 15к, для покупки кейса!**')
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
@client.command(aliases=['profile'])
async def профиль(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
        author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
        value = json_data[0][str(ctx.guild.id)][1]['value']
        author_marry = json_data[0][str(ctx.guild.id)][1]['marry'][str(author.id)]
        author_business = json_data[0][str(ctx.guild.id)][1]['business_owners'][str(author.id)]
        if author_marry!=None and author_business!=None:
            emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: {author.name} женат на <@{author_marry}>\nВладеет бизнесом: {author_business}')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        elif author_marry!=None:
            emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: {author.name} женат на <@{author_marry}>\nНе имеет бизнеса')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        elif author_business!=None:
            emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: Не  женат\nВладеет бизнесом: {author_business}')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
        else:
            emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: Не женат\nНе имеет бизнеса')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.send(embed=emb)
    else:
        await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')

#--------------------------------USEFUL COMMANDS--------------------------------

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
            embed.add_field(name='Заболело:',          value=f'{item["cases"]} человек')
            embed.add_field(name='Летальных исходов:',              value=f'{item["deaths"]} человек')
            embed.add_field(name='Проведено тестов:',     value=f'{item["tests"]} на человек')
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

@client.command(aliases=['м','mute','m'])
async def мут(ctx,member: discord.Member,timename=None,*,reason=None):
    author = ctx.author
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if reason!=None:
        if timename!=None:
            if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
                if str(ctx.guild.id)==str(655019462080069642):
                    role2 = discord.utils.get(ctx.guild.roles,id=655752102148177941)
                    if role2 in ctx.author.roles:
                        if timename in ['inf','навсегда','беск']:
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили навсегда',embed=emb0)
                            else:
                                await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                        results00 = re.findall(r'[a-z,A-Z,а-я, А-Я]+',timename.lower())
                        results11 = re.findall(r'\d',timename)
                        if results00 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} секунд',embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1))
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                        elif results00 in [['min'],['мин'],['minute'],['minutes'],['минут']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} минут',embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*60)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['ч'],['час'],['hour'],['hours'],['часов']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} часов',embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*3600)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['д'],['дней'],['день'],['day'],['days']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} замутили на {int(time1)} дней')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*86400)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['нед'],['недель'],['weeks'],['week'],['неделя']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} замутили на {int(time1)} недель')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*604800)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['мес'],['месяц'],['месяцев'],['month'],['months']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} замутили на {int(time1)} месяцев')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*2419200)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['лет'],['год'],['year'],['years']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'**✅ {member.name} замутили на {int(time1)} лет.**')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*29030400)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не можете опять замутить уже замученного человека.**')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес,лет).**')
                    else:
                        await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
                elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
                    if discord.Permissions(manage_roles=True) in ctx.author.guild_permissions:
                        if timename in ['inf','навсегда','беск']:
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили навсегда',embed=emb0)
                            else:
                                await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                        results00 = re.findall(r'[a-z,A-Z,а-я, А-Я]+',timename.lower())
                        results11 = re.findall(r'\d',timename)
                        if results00 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} секунд',embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1))
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                        elif results00 in [['min'],['мин'],['minute'],['minutes'],['минут']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} минут',embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*60)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['ч'],['час'],['hour'],['hours'],['часов']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} часов',embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*3600)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['д'],['дней'],['день'],['day'],['days']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} замутили на {int(time1)} дней')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*86400)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['нед'],['недель'],['weeks'],['week'],['неделя']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} замутили на {int(time1)} недель')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*604800)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['мес'],['месяц'],['месяцев'],['month'],['months']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'✅ {member.name} замутили на {int(time1)} месяцев')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*2419200)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                        elif results00 in [['лет'],['год'],['year'],['years']]:
                            time1=''
                            for i in results11:
                                time1+=i
                            role = discord.utils.get(ctx.guild.roles, name='Muted')
                            if role not in member.roles:
                                if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await member.add_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb0 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                emb1 = discord.Embed(colour=discord.Color.red(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                await member.send(embed=emb1)
                                await ctx.send(f'**✅ {member.name} замутили на {int(time1)} лет.**')
                                await ctx.send(embed=emb0)
                                if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                    await asyncio.sleep(int(time1)*29030400)
                                    await member.remove_roles(role)
                                    with open(filename,mode='w') as f:
                                        json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb2 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                emb3 = discord.Embed(colour=discord.Color.green(),description=
                                f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                await ctx.send(embed=emb2)
                                await member.send(embed=emb3)
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не можете опять замутить уже замученного человека.**')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес,лет).**')
                    else:
                        await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
                elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
                    for role in json_data[0][str(ctx.guild.id)][1]['Moderation']:
                        if role in ctx.author.roles:
                            if timename in ['inf','навсегда','беск']:
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:** Навсегда\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили навсегда',embed=emb0)
                                else:
                                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                            results00 = re.findall(r'[a-z,A-Z,а-я, А-Я]+',timename.lower())
                            results11 = re.findall(r'\d',timename)
                            if results00 in [['сек'],['sec'],['секунд'],['seconds'],['second'],['s']]:
                                time1=''
                                for i in results11:
                                    time1+=i
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} секунд',embed=emb0)
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await asyncio.sleep(int(time1))
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
                            elif results00 in [['min'],['мин'],['minute'],['minutes'],['минут']]:
                                time1=''
                                for i in results11:
                                    time1+=i
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} минут',embed=emb0)
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await asyncio.sleep(int(time1)*60)
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                            elif results00 in [['ч'],['час'],['hour'],['hours'],['часов']]:
                                time1=''
                                for i in results11:
                                    time1+=i
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(content=f'✅ {member.name} замутили на {int(time1)} часов',embed=emb0)
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await asyncio.sleep(int(time1)*3600)
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                            elif results00 in [['д'],['дней'],['день'],['day'],['days']]:
                                time1=''
                                for i in results11:
                                    time1+=i
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'✅ {member.name} замутили на {int(time1)} дней')
                                    await ctx.send(embed=emb0)
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await asyncio.sleep(int(time1)*86400)
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                            elif results00 in [['нед'],['недель'],['weeks'],['week'],['неделя']]:
                                time1=''
                                for i in results11:
                                    time1+=i
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'✅ {member.name} замутили на {int(time1)} недель')
                                    await ctx.send(embed=emb0)
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await asyncio.sleep(int(time1)*604800)
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                            elif results00 in [['мес'],['месяц'],['месяцев'],['month'],['months']]:
                                time1=''
                                for i in results11:
                                    time1+=i
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'✅ {member.name} замутили на {int(time1)} месяцев')
                                    await ctx.send(embed=emb0)
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await asyncio.sleep(int(time1)*2419200)
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
                            elif results00 in [['лет'],['год'],['year'],['years']]:
                                time1=''
                                for i in results11:
                                    time1+=i
                                role = discord.utils.get(ctx.guild.roles, name='Muted')
                                if role not in member.roles:
                                    if str(member.id) not in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await member.add_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].append(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                                    await member.send(embed=emb1)
                                    await ctx.send(f'**✅ {member.name} замутили на {int(time1)} лет.**')
                                    await ctx.send(embed=emb0)
                                    if str(member.id) in json_data[0][str(ctx.guild.id)][1]['muted']:
                                        await asyncio.sleep(int(time1)*29030400)
                                        await member.remove_roles(role)
                                        with open(filename,mode='w') as f:
                                            json_data[0][str(ctx.guild.id)][1]['muted'].remove(str(member.id))
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                                    await ctx.send(embed=emb2)
                                    await member.send(embed=emb3)
                                else:
                                    await ctx.send(f'**❌ {author.mention} вы не можете опять замутить уже замученного человека.**')
                            else:
                                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес,лет).**')
            else:
                await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
        else:
              await ctx.send(f'**❌ {author.mention} вы не можете замутить не указав времени.**')        
    else:
        await ctx.send(f'**❌ {author.mention} вы не можете замутить без причины.**')              
@client.command(aliases=['unmute'])
async def анмут(ctx,member:discord.Member):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
            role2 = discord.utils.get(ctx.guild.roles,id=655752102148177941)
            if role2 in author.roles:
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
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(manage_roles=True) in ctx.author.guild_permissions:
                role = discord.utils.get(ctx.guild.roles, name='Muted')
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
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Moderation']:
                if role in ctx.author.roles:
                    role = discord.utils.get(ctx.guild.roles, name='Muted')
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
        await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')    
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
@client.command(aliases=['в','warn','w'])
async def варн(ctx,member:discord.Member,*,reason=None):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    author = ctx.author
    with open(filename,mode='w') as f:
        json_data = json.load(f)
    if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
        if str(ctx.guild.id)==str(655019462080069642):
            role=discord.utils.get(ctx.guild.roles,id=655752102148177941)
            if role in ctx.author.roles:
                if reason!=None:
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Предупреждение\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    await member.send(embed=emb0)
                    await ctx.send(embed=emb0)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='off':
            if discord.Permissions(manage_roles=True) in ctx.author.guild_permissions:
                if role in ctx.author.roles:
                    if reason!=None:
                        emb0 = discord.Embed(colour=discord.Color.red(),description=
                        f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Предупреждение\n**Причина:** {reason}')
                        emb0.set_author(name=author.name,icon_url=author.avatar_url)
                        await member.send(embed=emb0)
                        await ctx.send(embed=emb0)
            else:
                await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')   
        elif json_data[0][str(ctx.guild.id)][0]['custom_roles']=='on' and len(json_data[0][str(ctx.guild.id)][1]['Moderation'])>0:
            for role in json_data[0][str(ctx.guild.id)][1]['Moderation']:
                if role in ctx.author.roles:
                    if reason!=None:
                        emb0 = discord.Embed(colour=discord.Color.red(),description=
                        f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Предупреждение\n**Причина:** {reason}')
                        emb0.set_author(name=author.name,icon_url=author.avatar_url)
                        await member.send(embed=emb0)
                        await ctx.send(embed=emb0)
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
@client.command()
@commands.has_role(702847035153317918)
async def новправила(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if str(ctx.guild.id)==str(655019462080069642):
        channel1=discord.utils.get(client.get_all_channels(),id=655078219887804454)
        emb0 = discord.Embed(title='**Приветствие**', colour=discord.Color.red(),description=f'Добро пожаловать в текстовый канал - {channel1.mention}')
        emb0.set_image(url='https://media.discordapp.net/attachments/549130055037747212/660439467445714944/1234.png')
        emb0.set_footer(text='Обращение к новеньким, читайте все правила, чтобы потом в лс модерации не писать: "Почему мне дали мут я же не нарушал!". За неадекватное поведение в лс и оскорбления,вас смело модератор может заблокировать в личных сообщениях!**')
        await channel1.send(embed=emb0)
        emb1 = discord.Embed(colour=discord.Color.red(),description='''
        ```md

        [1][Запрещен бред, чушь, капс, спам, флуд, накрутка лвл'а]
        [2][Запрещены оскорбления, мат и грубые выражения (на любом языке)]
        [3][Запрещено устраивать торговую площадку и т.п.]
        [4][Запрещена неадекватная Ава и Никнейм]
        [5][Запрещены подозрительные ссылки]
        [6][Запрещено скидывать изображения NSFW (18+, шок контент и т.п.)]
        [7][Запрещен обман участников сервера, в том числе и в лс]
        [8][Не злоупотреблять выделением текста]
        [9][Нельзя использовать сторонние шрифты, также запрещено использовать в нике иероглифы]
        [10][Запрещена национальная и рассовая ненависть, экстремизм и прочая дребедень в этом духе]
        [11][Запрещены угрозы/принижения/насмешки/унижение/подражание и провокация игроков/админов/модераторов]
        [12][Запрещено обсуждать действия Администратора/модератора]
        [-][За нарушения правил пользователь получает mute на определенное время или БАН на неопределенный срок]
        [-][Нельзя пиариться без согласия Хеппи карается снятием роли, мутом, в крайнем случае баном.]

        [-][Ссылки только по разрешению ,ссылки на игры можно.]
        [13][Запрещено выдавать себя за представителя администрации,если таковым Вы им не являетесь.]
        [14][Запрещено попрошайничать.]
        [15][Запрещено заказывать музыку в чате для общения]
        [16][СПОНСОРАМ запрещено удалять сообщения без причины!]
        [17][Запрещено устраивать различные бунты в голосовых каналах]
        [18][Запрещено оскорблять,унижать в голосовых каналах]


        [-]Администрация сервера оставляет последнее слово за собой
        [-]Также необходимо соблюдать Правила Использования Discord'a.
        ```
        ''')
        await channel1.send('__**Правила -HappyCommunity-**__')
        await channel1.send(embed=emb1)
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
        async def on_reaction_add(reaction,user):
            if reaction.message.id == message1.id and not user.bot and reaction.emoji in ['🐍','🤔','🤠']:
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
                await user.add_roles(role)
            if reaction.message.id == message2.id and not user.bot and reaction.emoji=='👍':
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
                await user.add_roles(role)
            if reaction.message.id == message3.id and not user.bot and reaction.emoji=='📰':
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
                await user.add_roles(role)
        @client.event
        async def on_reaction_remove(reaction,user):
            if reaction.message.id == message1.id and not user.bot and reaction.emoji in ['🐍','🤔','🤠']:
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
                await user.remove_roles(role)        
            if reaction.message.id == message2.id and not user.bot and reaction.emoji=='👍':
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
                await user.remove_roles(role)
            if reaction.message.id == message3.id and not user.bot and reaction.emoji=='📰':
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
                await user.remove_roles(role)
@client.command()
@commands.has_role(707668253895557121)
async def reaction_checker_2(ctx):
    def is_me(m):
        return m.author==ctx.author
    await ctx.channel.purge(limit=1,check=is_me)
    if str(ctx.guild.id)==str(707664443558985848):
        emb = discord.Embed(title=f'**Добро пожаловать на сервер {ctx.guild.name}**',colour=discord.Color.green(),description='**Для того, чтобы начать, нажмите на реакцию ниже, чтобы выбрать вашу категорию.\n🐸 - RU(вы русский)\n??? - EU(you speak english)(coming soon)**')
        emb.set_footer(text='Ꮨℵ ℒℯۣۣۜVℐ#6043 © | Все права защищены')
        channel444 = client.get_channel(707665878967124110)
        message4 = await channel444.send(content='@everyone',embed=emb)
        await message4.add_reaction('🐸')
        @client.event
        async def on_reaction_add(reaction,user):
            if reaction.message.id == message4.id and not user.bot and reaction.emoji=='🐸':
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
                await user.add_roles(role)
        @client.event
        async def on_reaction_remove(reaction,user):
            if reaction.message.id == message4.id and not user.bot and reaction.emoji=='🐸':
                emoji = str(reaction.emoji)
                role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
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
            await ctx.send(f'{ctx.author.mention} установите в настройках кастомные роли для DJ')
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
    with open(filename,mode='r') as f:
        json_data = json.load(f)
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
            for channel in json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs']:
                await channel.send(embed=embemb)
@client.event
async def on_raw_message_delete(payload):
    with open(filename,mode='r') as f:
        json_data = json.load(f)
    if json_data[0][str(payload.guild_id)][0]['logs']=='on':
        if len(json_data[0][str(payload.guild_id)][1]['log_channels']['basic-logs'])>0:
            if payload.cached_message.content == None:
                return
            the_channel=client.get_channel(payload.channel_id)
            embemb = discord.Embed(colour=discord.Color.red(), description=
            f"**Удалил сообщение в:** {the_channel}\n**Содержание:** ```{payload.cached_message.content}```\n**Айди:**\n```Юзер: {payload.cached_message.author.id}\nСообщение: {payload.message_id}```")
            embemb.set_author(name=f"{payload.cached_message.author.name}({payload.cached_message.author.id})", icon_url=payload.cached_message.author.avatar_url)
            embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
            for channel in json_data[0][str(payload.guild_id)][1]['log_channels']['basic-logs']:
                await channel.send(embed=embemb)
@client.event
async def on_member_join(member):
    with open(filename, mode='r') as f:
        json_data = json.load(f)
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
                for channel in json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs']:
                    await channel.send(embed=embemb)
                for channel2 in json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye']:
                    await channel2.send(f"Привет, {member.mention}, добро пожаловать на {member.guild.name}!")
@client.event
async def on_member_remove(member):
    with open(filename, mode='r') as f:
        json_data = json.load(f)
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
                for channel in json_data[0][str(member.guild.id)][1]['log_channels']['basic-logs']:
                    await channel.send(embed=embemb)
                for channel2 in json_data[0][str(member.guild.id)][1]['log_channels']['hello-goodbye']:
                    await channel2.send(f"**{member.name} покинул нас!**")
@client.event
async def on_member_update(before,after):
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if str(after.guild.id) in json_data[0]:
        if json_data[0][str(after.guild.id)][0]['logs']=='on':
            if len(json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs'])>0:
                async for entry in channel.guild.audit_logs(limit=1,action=discord.AuditLogAction.member_role_update):
                    embemb = discord.Embed(colour=discord.Color.red(), description=f'**У {entry.target.name} обновились роли**\n**До:** {entry.target.roles}\n**После:** {entry.target.roles}')
                    embemb.set_author(name=f"{before.name}", icon_url=before.avatar_url)
                    embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
                    for channel in json_data[0][str(after.guild.id)][1]['log_channels']['basic-logs']:
                        await channel.send(embed=embemb)
client.run('NjgyNDg0NDY3MjcyOTA4ODA5.XuCUxQ.Zi2UOO3tK-1DDWMsw1p1yuDlbhk')
