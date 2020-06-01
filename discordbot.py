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
                    json_data[0][guild.id]=[{
                        'prefix':'!',
                        'lvl':'off',
                        'economy':'off',
                        'mod-automod':'off',
                        'giveaway':'off',
                        'DJ':'off',
                        'logs':'off',
                        'games':'off'},
                        {}]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            if guild.id not in guess and json_data[0][guild.id]['games']=='on':
                guess[guild.id]=[]
            if guild.id not in player1 and json_data[0][guild.id]['games']=='on':
                player1[guild.id]=''
            if guild.id not in player2 and json_data[0][guild.id]['games']=='on':
                player2[guild.id]=''
            if guild.id not in TheBoard and json_data[0][guild.id]['games']=='on':
                TheBoard[guild.id]={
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
        return json_data[0][message.guild.id][0]['prefix']
PREFIX=get_prefix
client = commands.Bot(command_prefix=PREFIX)
client.remove_command('help')
@client.event
async def on_ready():
    something0()
    print('BOT launched')
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей"))
    await start1()
@client.command(aliases=['настройки','set','настрой'])
@commands.has_permissions(administrator=True)
async def settings(ctx,element=str,*,elements):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if element=='prefix' or element=='префикс' or element=='преф' or element=='pref':
            with open(filename, mode='w') as f:
                json_data[0][ctx.guild.id][0]['prefix']=elements
            await ctx.send(f'{ctx.author.mention} вы успешно изменили префик на {elements}')
        if elements=='on' or elements=='он' or elements=='вкл':
            if element=='lvl':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['lvl']='on'
                    json_data[0][ctx.guild.id][1]['exp']={}
                    json_data[0][ctx.guild.id][1]['lvl']={}
                    for user in ctx.guild.users:
                        json_data[0][ctx.guild.id][1]['exp'][user.id]=0
                        json_data[0][ctx.guild.id][1]['lvl'][user.id]=0
                await ctx.send(f'{ctx.author.mention} вы успешно включили левел в {ctx.guild.name}')
            elif element=='economy':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['economy']='on'
                await ctx.send(f'{ctx.author.mention} вы успешно включили экономику в {ctx.guild.name}')
            elif element=='mod-automod':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['mod-automod']='on'
                await ctx.send(f'{ctx.author.mention} вы успешно включили авто-мод в {ctx.guild.name}')
            elif element=='giveaway':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['giveaway']='on'
                await ctx.send(f'{ctx.author.mention} вы успешно включили розыгрыши в {ctx.guild.name}')
            elif element=='DJ':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['DJ']='on'
                await ctx.send(f'{ctx.author.mention} вы успешно включили диджея в {ctx.guild.name}')
            elif element=='logs':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['logs']='on'
                await ctx.send(f'{ctx.author.mention} вы успешно включили логи в {ctx.guild.name}')
            elif element=='games':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['games']='on'
                await ctx.send(f'{ctx.author.mention} вы успешно включили игры в {ctx.guild.name}')
            elif element=='custom_roles':
                with open(filename, mode='w') as f:
                    json_data[0][ctx.guild.id][0]['custom_roles']='on'
                await ctx.send(f'{ctx.author.mention} вы успешно включили кастомные роли в {ctx.guild.name}')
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
                json_data[0][guild.id]=[{
                    'prefix':'!',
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
                json_data[0].pop(guild.id)
@client.command()
async def помощь(ctx):
    await ctx.channel.purge(limit=1)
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
    await message0.edit(content=None,embed=emb)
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
            {PREFIX}магазин - Список ролей магазина
            {PREFIX}купить (role) - Приобрести роль
            {PREFIX}продать_роль - Продать роль
            {PREFIX}профиль - Получить сведенья о своем профиле
            {PREFIX}развод - Развестись
            {PREFIX}бизнесadd (cтоимость) (прибыль) (название) - Добавить бизнес(Доступно администрации)
            {PREFIX}бизнесы - Посмотреть список бизнесов
            {PREFIX}приобрести - Купить бизнес
            {PREFIX}продать - Продать бизнес
            {PREFIX}открыть_кейс - Открыть кейс на роль(Стоит 15к)
            {PREFIX}перезапустить(экономику) - Перезапустить экономику/обнулить(Доступно администрации)
            **''')
            await message0.edit(content=None,embed=emb)
        if reaction.message.id==message0.id and reaction.emoji=='📝' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по лвл',colour=discord.Color.purple(),
            description=f'''**
            {PREFIX}лвлы - Помощь по лвлам
            {PREFIX}ранг (member) - Посмотреть лвл человека
            {PREFIX}лидеры (лвл) - Посмотреть лидеров по лвлу
            {PREFIX}перезапустить (лвлы) - Перезапуск системы лвлов(Доступно администрации)
            **''')
            await message0.edit(content=None,embed=emb)
        if reaction.message.id==message0.id and reaction.emoji=='🤐' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='Помощь по модераторским командам',colour=discord.Color.blue(),
            description=f'''**
            {PREFIX}мут (@member) (time[сек,мин,ч,д,нед,мес,лет]) [reason] - Замутить человека
            {PREFIX}анмут(@member) - Размутить человека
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
            await message0.edit(content=None,embed=emb)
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
            {PREFIX}очистить - Очистить весь список
            **''')
            await message0.edit(content=None,embed=emb)
        if reaction.message.id==message0.id and reaction.emoji=='🔍' and user==ctx.author and not user.bot:
            emb = discord.Embed(title='**Помощь по основным командам**',colour=discord.Color.green(),
            description=f'''**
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
            {PREFIX}рулетка(time[сек,мин,ч,д,нед,мес]) (winners_count) [name] [channel_id] [role_id] - Сделать рулетку(Доступно администрации)
            {PREFIX}рерол (winners_count) - Сделать реролл(Доступно администрации)
            {PREFIX}экстрзав (winners_count) - Экстренно завершить рулетку(Доступно администратору)
            {PREFIX}ковид (страна_на_английском) - Статистика по COVID-19
            {PREFIX}промо (role) (coins) (usage) (promo) - Добавить промокод(Доступно администратору)
            **'''
            )
            await message0.edit(content=None,embed=emb)
@client.command()
@commands.has_role(670337141745778688)
async def одиночная_фраза(ctx, *, arg):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on': 
            if ctx.guild.id in guess:
                if len(guess[ctx.guild.id])<15:
                    guess[ctx.guild.id].append(arg.lower())
                    await ctx.channel.send(str(list(guess[ctx.guild.id])) + ' - ваши текущие загадки')
                else:
                    await ctx.channel.send('Слишком много загадок!')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
@commands.has_role(670337141745778688)
async def много_слов(ctx, *args):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on':
            if ctx.guild.id in guess:
                for arg in args:
                    if len(guess[ctx.guild.id])<15:
                        guess[ctx.guild.id].append(arg.lower())
                        await ctx.channel.send(str(list(guess[ctx.guild.id])) + ' - ваши текущие загадки')
                    else:
                        await ctx.channel.send('Слишком много загадок!')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
@commands.has_role(670337141745778688)
async def очистить_загадки(ctx):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on':
            if ctx.guild.id in guess:
                for i in guess[ctx.guild.id]:
                    guess[ctx.guild.id].remove(i)
                await ctx.channel.send('Список успешно стёрт')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
@commands.has_role(670337141745778688)
async def очистить_много_слов(ctx, *args):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][message.guild.id][0]['games']=='on':
            if ctx.guild.id in guess:
                for arg in args:
                    if arg.lower() in guess[ctx.guild.id]:
                        guess[ctx.guild.id].remove(arg.lower())
                        await ctx.channel.send('Вы успешно удалили {}'.format(arg.lower()))
                    else:
                        await ctx.channel.send('Данная загадка вне списка')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
@commands.has_role(670337141745778688)
async def очистить_фразу(ctx, *, arg):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on':
            if ctx.guild.id in guess:
                if arg.lower() in guess[ctx.guild.id]:
                    guess[ctx.guild.id].remove(arg.lower())
                    await ctx.channel.send('Вы успешно удалили {}'.format(arg.lower()))
                else:
                    await ctx.channel.send('Данная загадка вне списка')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
@commands.has_role(686912849041424385)
async def начать(ctx):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on':
            emb = discord.Embed(title='Крестики-нолики', colour=discord.Color.blue())
            emb.add_field(name='Набор игроков (до 2)', value='Сыграем? Кликните эмоцию ниже, чтобы вступить в игру. ✅')
            message0 = await ctx.channel.send(embed = emb)
            await message0.add_reaction('✅')
            @client.event
            async def on_reaction_add(reaction,user):
                if reaction.message.id==message0.id and reaction.emoji=='✅' and not user.bot:
                    if random.randint(1,2)==1 and player1[ctx.guild.id]=='':
                        player1[ctx.guild.id]=str(user.name)
                        await reaction.message.channel.send(f'**{user.name} - играющий за крестик!**')
                    elif random.randint(1,2)==2 and player2[ctx.guild.id]=='':
                        player2[ctx.guild.id]=str(user.name)
                        await reaction.message.channel.send(f'**{user.name} - играющий за нолик!**')
            @client.event
            async def on_reaction_remove(reaction,user):
                if reaction.message.id==message0.id and reaction.emoji=='✅' and not user.bot: 
                    if str(user.name)==player1[ctx.guild.id]:
                        await reaction.message.channel.send(f'**{user.name} - играющий за крестик удалён!**')
                        player1[ctx.guild.id]=''
                    if str(user.name)==player2[ctx.guild.id]:
                        await reaction.message.channel.send(f'**{user.name} - играющий за нолик удалён!**')
                        player2[ctx.guild.id]=''   
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def ходкрестик(ctx,move=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on':
            if author.name == player1[ctx.guild.id] and ctx.guild.id in TheBoard:
                turn = 'X'
                game = True
                while game:
                    if move == '':
                        break
                    elif TheBoard[ctx.guild.id][move] != ' ':
                        await ctx.channel.send('**❌ Ошибка  **' + TheBoard[ctx.guild.id][move] + ' **- здесь!**')
                        await ctx.channel.send(' **📍 Поменяйте ваш ход! **')
                        break
                    TheBoard[ctx.guild.id][move] = turn
                    emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
                    f'''
                    |{TheBoard[ctx.guild.id]['topL']}|{TheBoard[ctx.guild.id]['topM']}|{TheBoard[ctx.guild.id]['topR']}|\n
                    |{TheBoard[ctx.guild.id]['midL']}|{TheBoard[ctx.guild.id]['midM']}|{TheBoard[ctx.guild.id]['midM']}|\n
                    |{TheBoard[ctx.guild.id]['lowL']}|{TheBoard[ctx.guild.id]['lowM']}|{TheBoard[ctx.guild.id]['lowR']}|
                    ''')
                    await ctx.channel.send(embed=emb)
                    if 'X'==TheBoard[ctx.guild.id]['topL'] and 'X'==TheBoard[ctx.guild.id]['topM'] and 'X'==TheBoard[ctx.guild.id]['topR'] or 'X'==TheBoard[ctx.guild.id]['midL'] and 'X'==TheBoard[ctx.guild.id]['midM'] and 'X'==TheBoard[ctx.guild.id]['midR'] or 'X'==TheBoard[ctx.guild.id]['lowR'] and 'X'==TheBoard[ctx.guild.id]['lowM'] and 'X'==TheBoard[ctx.guild.id]['lowM']:
                        await ctx.send(f'{player1[ctx.guild.id]} выйграл')
                    if 'X'==TheBoard[ctx.guild.id]['topL'] and 'X'==TheBoard[ctx.guild.id]['midL'] and 'X'==TheBoard[ctx.guild.id]['lowL'] or 'X'==TheBoard[ctx.guild.id]['topM'] and 'X'==TheBoard[ctx.guild.id]['midM'] and 'X'==TheBoard[ctx.guild.id]['lowM'] or 'X'==TheBoard[ctx.guild.id]['topR'] and 'X'==TheBoard[ctx.guild.id]['midR'] and 'X'==TheBoard[ctx.guild.id]['lowR']:
                        await ctx.send(f'{player1[ctx.guild.id]} выйграл')
                    if 'X'==TheBoard[ctx.guild.id]['topL'] and 'X'==TheBoard[ctx.guild.id]['midM'] and 'X'==TheBoard[ctx.guild.id]['lowR'] or 'X'==TheBoard[ctx.guild.id]['topR'] and 'X'==TheBoard[ctx.guild.id]['midM'] and 'X'==TheBoard[ctx.guild.id]['lowL']:
                        await ctx.send(f'{player1[ctx.guild.id]} выйграл')
            else:
                await ctx.channel.send(' **❌ Вы не первый игрок!**')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
async def ходнолик(ctx,move=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on':
            if author.name == player2[ctx.guild.id] and ctx.guild.id in TheBoard:
                turn = 'O'
                game = True
                while game:
                    if move == '':
                        break
                    elif TheBoard[ctx.guild.id][move] != ' ':
                        await ctx.channel.send('**❌ Ошибка ** ' + TheBoard[ctx.guild.id][move] + '** - здесь!**')
                        await ctx.channel.send(' **📍 Поменяйте ваш ход!**')
                        break
                    TheBoard[ctx.guild.id][move] = turn
                    emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
                    f'''
                    |{TheBoard[ctx.guild.id]['topL']}|{TheBoard[ctx.guild.id]['topM']}|{TheBoard[ctx.guild.id]['topR']}|\n
                    |{TheBoard[ctx.guild.id]['midL']}|{TheBoard[ctx.guild.id]['midM']}|{TheBoard[ctx.guild.id]['midM']}|\n
                    |{TheBoard[ctx.guild.id]['lowL']}|{TheBoard[ctx.guild.id]['lowM']}|{TheBoard[ctx.guild.id]['lowR']}|
                    ''')
                    await ctx.channel.send(embed=emb)
                    if 'O'==TheBoard['topL'] and 'O'==TheBoard['topM'] and 'O'==TheBoard['topR'] or 'O'==TheBoard['midL'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['midR'] or 'O'==TheBoard['lowR'] and 'O'==TheBoard['lowM'] and 'O'==TheBoard['lowM']:
                        await ctx.send(f'{player2[ctx.guild.id]} выйграл')
                    if 'O'==TheBoard['topL'] and 'O'==TheBoard['midL'] and 'O'==TheBoard['lowL'] or 'O'==TheBoard['topM'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['lowM'] or 'O'==TheBoard['topR'] and 'O'==TheBoard['midR'] and 'O'==TheBoard['lowR']:
                        await ctx.send(f'{player2[ctx.guild.id]} выйграл')
                    if 'O'==TheBoard['topL'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['lowR'] or 'O'==TheBoard['topR'] and 'O'==TheBoard['midM'] and 'O'==TheBoard['lowL']:
                        await ctx.send(f'{player2[ctx.guild.id]} выйграл')
            else:
                await ctx.channel.send(' **❌ Вы не второй игрок!**')
        else:
            await ctx.send(f'{ctx.author.mention} {ctx.guild.name} не включил игры в настройке!')
@client.command()
@commands.has_role(686912849041424385)
async def завершить(ctx):
    await ctx.channel.purge(limit=1)
    try:
        with open(filename, mode='r') as f:
            json_data = json.load(f)
    except json.JSONDecodeError:
        print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
    else:
        if json_data[0][ctx.guild.id][0]['games']=='on':
            if player1[ctx.guild.id]!='' and player2[ctx.guild.id]!='':
                player1[ctx.guild.id]=''
                player2[ctx.guild.id]=''
                await ctx.channel.send(' **✅ Играюшие очищены!**')
                TheBoard[ctx.guild.id]['topL'] = ' '
                TheBoard[ctx.guild.id]['topM'] = ' '
                TheBoard[ctx.guild.id]['topR'] = ' '
                TheBoard[ctx.guild.id]['midL'] = ' '
                TheBoard[ctx.guild.id]['midM'] = ' '
                TheBoard[ctx.guild.id]['midR'] = ' '
                TheBoard[ctx.guild.id]['lowL'] = ' '
                TheBoard[ctx.guild.id]['lowM'] = ' '
                TheBoard[ctx.guild.id]['lowR'] = ' '
                await ctx.channel.send(' **✅ Ячейки очищены!**')
            else:
                await ctx.channel.send('**❌ Слишком мало игроков для стирания списка!**')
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
        if message.guild.id in json_data[0]:
            if msg in guess[message.guild.id] and message.channel.id == 670335107617390678 and json_data[0][message.guild.id][0]['games']=='on':
                guess[message.guild.id].remove(msg)
                emb = discord.Embed(title = '✨**Победитель!**✨',description = f"{author}, Угадал слово.",colour = discord.Colour.green())
                emb.set_footer(text="Данное слово удаленно из списка.")
                await message.channel.send(embed=emb)
            if message.channel.id == 692459364149100645 and json_data[0][message.guild.id][0]['lvl']=='on':
                if str(author.id) in json_data1[0] and str(author.id) in json_data1[1] and json_data1[1][str(author.id)]!=100 and str(author.id) not in limit1 and not author.bot:
                    limit1.append(str(author.id))
                    result = json_data1[0][str(author.id)]+random.randint(15,25)
                    exp0 = 5*json_data1[1][str(author.id)]**2+50*json_data1[1][str(author.id)]+100
                    exp1 = 5*(json_data1[1][str(author.id)]-1)**2+50*(json_data1[1][str(author.id)]-1)+100
                    if result>=exp0 and json_data1[1][str(author.id)]-1==-1:
                        with open(filename1, mode='r') as fff:
                            json_data1 = json.load(fff)
                            with open(filename1, mode='w') as f1:
                                json_data1[1][str(author.id)]+=1
                                json.dump(json_data1,f1,indent=2,ensure_ascii=False)
                        with open(filename1,mode='r') as f0:
                            json_data1 = json.load(f0)
                        emb = discord.Embed(title='**Поздравляю**', colour=discord.Color.dark_green(), description=f'**Поздравляю, __{author.name}__, ты смог достичь {json_data1[1][str(author.id)]} лвл**')
                        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                        emb.set_thumbnail(url=message.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await author.send(embed=emb)
                        with open(filename1,mode='r') as f0:
                            json_data1 = json.load(f0)
                        if json_data1[1][str(author.id)]==1:
                            role = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.add_roles(role)
                        elif json_data1[1][str(author.id)]==5:
                            role1 = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071265048231938)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==10:
                            role2 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==15:
                            role1 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==20:
                            role1 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==30:
                            role1 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=673217046129147925)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==40:
                            role1 = discord.utils.get(message.guild.roles,id=673217046129147925)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=716842364068560947)
                            await author.add_roles(role2)
                    elif result>=exp0+exp1 and json_data1[1][str(author.id)]-1>=0:
                        with open(filename1, mode='r') as fff:
                            json_data1 = json.load(fff)
                            with open(filename1, mode='w') as f1:
                                json_data1[1][str(author.id)]+=1
                                json.dump(json_data1,f1,indent=2,ensure_ascii=False)
                        with open(filename1,mode='r') as f0:
                            json_data1 = json.load(f0)
                        emb = discord.Embed(title='**Поздравляю**', colour=discord.Color.dark_green(), description=f'**Поздравляю, __{author.name}__, ты смог достичь {json_data1[1][str(author.id)]} лвл**')
                        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                        emb.set_thumbnail(url=message.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await author.send(embed=emb)
                        with open(filename1,mode='r') as f0:
                            json_data1 = json.load(f0)
                        if json_data1[1][str(author.id)]==1:
                            role = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.add_roles(role)
                        elif json_data1[1][str(author.id)]==5:
                            role1 = discord.utils.get(message.guild.roles,id=673215840174211081)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071265048231938)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==10:
                            role2 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==15:
                            role1 = discord.utils.get(message.guild.roles,id=655071258563837993)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==20:
                            role1 = discord.utils.get(message.guild.roles,id=655071258236551171)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.add_roles(role2)
                        elif json_data1[1][str(author.id)]==30:
                            role1 = discord.utils.get(message.guild.roles,id=655071254516072488)
                            await author.remove_roles(role1)
                            role2 = discord.utils.get(message.guild.roles,id=673217046129147925)
                            await author.add_roles(role2)
                    with open(filename1, mode='r') as fff:
                        json_data1 = json.load(fff)
                        with open(filename1, mode='w') as f1:
                            json_data1[0][author.id]=result
                            json.dump(json_data1,f1,indent=2,ensure_ascii=False)
                    await asyncio.sleep(150)
                    if str(author.id) in limit1:
                        limit1.remove(str(author.id))
                now = time.time()
                endT = now+150
                endD = datetime.fromtimestamp(endT)
                if datetime.today()<=endD:
                    if str(author.id) in limit1:
                        limit1.remove(str(author.id))
                elif str(author.id) not in json_data1[0] and str(author.id) not in json_data1[1]:
                    with open(filename1, mode='r') as fff:
                        json_data1 = json.load(fff)
                        with open(filename1, mode='w') as f1:
                            json_data1[0][author.id]=random.randint(15,25)
                            json_data1[1][author.id]=0
                            json.dump(json_data1,f1,indent=2,ensure_ascii=False)
            usage_count=[]
            if message.channel.id==716343585611448321 and len(list(promo.keys()))>0 and json_data[0][message.guild.id][0]['economy']=='on':
                if message.content in promo:
                    if usage_count.count(message.content)<promo[message.content][2]:
                        usage_count.append(message.content)
                        if random.randint(1,3)==1:
                            role = discord.utils.get(message.guild.roles,id=promo[message.content][0])
                            await message.author.add_roles(role)
                            await message.channel.send(f'{message.author.mention} посредствам ввода промокода вы получиили роль {role.name}')
                        elif random.randint(1,3)==3:
                            with open(filename, mode='r') as ff:
                                json_data = json.load(ff)
                            summa = json_data[1]['economy'][author.id]+promo[message.content][1]
                            if summa<=1000000000000:
                                with open(filename, mode='w') as f:
                                    json_data[1]['economy'][author.id]=summa
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                                await message.channel.send(f'{message.author.mention} посредствам ввода промокода вы получиили {promo[message.content][1]} HC coins')
                    else:
                        promo.pop(message.content)
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
            if str(author.id) in json_data[0] and message.channel.id == 692459364149100645 and str(author.id) not in limit and not author.bot and json_data[0][message.guild.id][0]['economy']=='on':
                summa = json_data[0][str(author.id)]+random.randint(15,25)
                limit.append(str(author.id))
                if summa<=1000000000000:
                    with open(filename, mode='r') as ff:
                        json_data = json.load(ff)
                        with open(filename, mode='w') as f:
                            json_data[0][author.id]=summa
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await asyncio.sleep(60)
                    limit.remove(str(author.id))
                else:
                    with open(filename, mode='r') as ff:
                        json_data = json.load(ff)
                        with open(filename, mode='w') as f:
                            json_data[0][author.id]=1000000000000
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await asyncio.sleep(60)
                    limit.remove(str(author.id))
            if str(author.id) not in json_data[0] and message.channel.id == 692459364149100645 and str(author.id) not in json_data[4] and str(author.id) not in json_data[1]:
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                    with open(filename, mode='w') as f:
                        json_data[0][author.id]=random.randint(15,25)
                        json_data[1][author.id]=None
                        json_data[4][author.id]=None
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
            results1 = re.findall(r'discord\.gg\/[a-zA-z0-9]+', msg)
            @client.event
            async def on_message_edit(before,after):
                results000 = re.findall(r'discord\.gg\/[a-zA-z0-9]+', after.content.lower())
                if len(results000)==0:
                    return
                else:
                    if len(results000)>0:
                        await message.channel.purge(limit=1)
                        await message.channel.send(f'**🚩 {author.mention} запрещено использовать приглашения на другой сервер!**')
                        warnings2.append(str(author.id))
                        if warnings2.count(str(author.id))==2:
                            role = discord.utils.get(message.guild.roles,id=655356144965124096)
                            if str(after.author.id) not in muted20:
                                await author.add_roles(role)
                                muted20.append(str(after.author.id))
                                @client.event
                                async def on_member_join(member):
                                    if str(member.id) in muted20:
                                        await author.add_roles(role)
                            await author.send(f'**🚩{author.mention} вас замутили на 1 час!**')
                            if str(after.author.id) in muted20:
                                await asyncio.sleep(3600)
                                await author.remove_roles(role)
                                muted20.remove(str(after.author.id))
                            for i in warnings2:
                                if i==str(author.id):
                                    warnings2.remove(i)
                        else:
                            return
            if len(results1)==0:
                return
            else:
                if len(results1)>0:
                    await message.channel.purge(limit=1)
                    await message.channel.send(f'**🚩 {author.mention} запрещено использовать приглашения на другой сервер!**')
                    warnings.append(str(author.id))
                    if warnings.count(str(author.id))==2:
                        role = discord.utils.get(message.guild.roles,id=655356144965124096)
                        if str(author.id) not in muted20:
                            await author.add_roles(role)
                            muted20.append(str(author.id))
                            @client.event
                            async def on_member_join(member):
                                if str(member.id) in muted20:
                                    await author.add_roles(role)
                        await author.send(f'**🚩{author.mention} вас замутили на 1 час!**')
                        if str(author.id) in muted20:
                            await asyncio.sleep(3600)
                            await author.remove_roles(role)
                            muted20.remove(str(author.id))
                        for i in warnings:
                            if i==str(author.id):
                                warnings.remove(i)
                    else:
                        return
@client.command
@commands.has_role(702847035153317918)
async def промо(ctx,role=discord.Role,coins_count=int(),usage_count=int(),promo0=str()):
    await ctx.channel.purge(limit=1)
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
 
@client.command()
async def ранг(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    with open(filename1,mode='r') as f0:
        json_data1 = json.load(f0)
    if str(member.id) in json_data1[0] and str(member.id) in json_data1[1]:
        exp0 = 5*json_data1[1][str(member.id)]**2+50*json_data1[1][str(member.id)]+100
        exp1 = 5*(json_data1[1][str(member.id)]-1)**2+50*(json_data1[1][str(member.id)]-1)+100
        if json_data1[1][str(member.id)]-1==-1:
            emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'<@{member.id}> лвл - {json_data1[1][str(member.id)]}, {json_data1[0][str(member.id)]}/{exp0}')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        else:
            emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'<@{member.id}> лвл - {json_data1[1][str(member.id)]}, {json_data1[0][str(member.id)]}/{exp0+exp1}')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('**❌ Вы не можете проверить лвл человека не создавшего его!**')
@client.command()
async def лидеры(ctx,noname=None):
    await ctx.channel.purge(limit=1)
    if noname=='лвл':
        with open(filename1,mode='r') as f0:
            json_data1 = json.load(f0)
        c1 = Counter(json_data1[1]).most_common(10)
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
        await ctx.channel.send(embed=emb)
    elif noname=='баланс':
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
        c = Counter(json_data[0]).most_common(10)
        emb = discord.Embed(title='**TOP БАЛАНС**', colour=discord.Color.green(), description=
        f'''
        <@{c[0][0]}> : {c[0][1]} HC coins
        <@{c[1][0]}> : {c[1][1]} HC coins
        <@{c[2][0]}> : {c[2][1]} HC coins
        <@{c[3][0]}> : {c[3][1]} HC coins
        <@{c[4][0]}> : {c[4][1]} HC coins
        <@{c[5][0]}> : {c[5][1]} HC coins
        <@{c[6][0]}> : {c[6][1]} HC coins
        <@{c[7][0]}> : {c[7][1]} HC coins
        <@{c[8][0]}> : {c[8][1]} HC coins
        <@{c[9][0]}> : {c[9][1]} HC coins
        ''')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)

#--------------------------------ECONOMY COMMANDS--------------------------------

@client.command()
async def баланс(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(member.id) in json_data[0]:
        emb = discord.Embed(title='**Баланс** ' + str(member.name), colour=discord.Color.dark_green(), description=str(json_data[0][str(member.id)]) + ' HC coins')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('**❌Вы не можете проверить баланс человека не создавшего его!**')
@client.command()
async def дать(ctx,member:discord.Member,number=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(member.id) in json_data[0] and member != author and json_data[0][str(member.id)]!=1000000000000 and number<=json_data[0][str(author.id)] and number>0:
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
            with open(filename, mode='w') as f:
                summary = json_data[0][str(member.id)]+number
                summary1 = json_data[0][str(author.id)]-number
                json_data[0][author.id] = summary1
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        if summary<=1000000000000:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][member.id] = summary
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**' + str(author.name) + ' отдал деньги ' + str(member.name) + '**', colour=discord.Color.dark_green(), description=str(summary) + ' HC coins - новый баланс данного человека!')
@client.command()
@commands.has_permissions(administrator=True)
async def addmoney(ctx,member:discord.Member,number=int()):
    await ctx.channel.purge(limit=1)
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(member.id) in json_data[0] and json_data[0][str(member.id)]!=1000000000000 and number>0:
        summary = json_data[0][str(member.id)]+number
        if summary<=1000000000000:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][member.id] = summary
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**' + str(ctx.message.author.name) + ' добавил деньги ' + str(member.name) + '**', colour=discord.Color.dark_green(), description=str(summary) + ' HC coins - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        else:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][member.id] = 1000000000000
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**' + str(ctx.message.author.name) + ' добавил деньги ' + str(member.name) + '**', colour=discord.Color.dark_green(), description='1000000000000 HC coins - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('**❌ Вы не можете дать денег человеку не создавшему баланс либо баланс человека слишком велик, либо вы пытаетесь дать денег выше лимита, либо вы пытаетесь дать отрицательное число денег!**')
@client.command()
async def казино(ctx,number=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0] and number<=6000000000 and number<=json_data[0][str(author.id)] and number>0:
        summary1 = json_data[0][str(author.id)]-number
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
            with open(filename, mode='w') as f:
                json_data[0][author.id] = summary1
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        if random.randint(0,1) == 1:
            twice=number*2
            summary2 = json_data[0][str(author.id)]+twice
            if summary2<=1000000000000:
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                    with open(filename, mode='w') as f:
                        json_data[0][author.id] = summary2
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb = discord.Embed(title='**'+str(author.name) + ' выйграл(-a) казино', colour=discord.Color.dark_green(), description=str(twice) + ' HC coins')
                emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.channel.send(embed=emb)
            else:
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                    with open(filename, mode='w') as f:
                        json_data[0][author.id] = 1000000000000
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb = discord.Embed(title='**'+str(author.name) + ' выйграл(-a) казино', colour=discord.Color.dark_green(), description='1000000000000 HC coins')
                emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.channel.send(embed=emb)
        else:
            await ctx.channel.send(str(author.mention) + '**🚩 Вы теряете свои средства!**')
    else:
        await ctx.channel.send('**❌ Вы не можете играть в казино со ставкой выше вашего баланса, либо у вас ставка выше чем половина максимального баланса, либо вы не завели баланс, либо вы пытаетесь поставить отрицательное число денег!**')
@client.command()
@commands.cooldown(1,21600,type=BucketType.user)
async def работать(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0]:
        summary4 = json_data[0][str(author.id)]+random.randint(100,1000)
        if summary4<=1000000000000:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][author.id] = summary4
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**'+str(author.name) + ' заработал(-a)**', colour=discord.Color.dark_green(), description=str(summary4) + ' HC coins - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        else:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][author.id] = 1000000000000
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**'+str(author.name) + ' заработал(-a)**', colour=discord.Color.dark_green(), description='1000000000000 HC coins - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyComunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send(' **❌ Вы не можете работать не заведя баланс, либо вы уже написали данную команду! **')
@client.command()
@commands.cooldown(1,86400,type=BucketType.user)
async def халява(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0]:
        summary5 = json_data[0][str(author.id)]+random.randint(1000,10000)
        if summary5<=1000000000000:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][author.id] = summary5
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**'+str(author.name)+' получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description=str(summary5) + ' HC coins - новый баланс данного человека!')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        else:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][author.id] = 1000000000000
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**'+str(author.name)+' получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description='1000000000000 HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send(' **❌ Вы не можете получить дневной бонус не заведя баланс, либо вы уже написали данную команду! **')
@client.event
async def on_command_error(ctx,error):
    if isinstance(error, discord.ext.commands.CommandOnCooldown):
        await ctx.send(f'{ctx.author.mention} ошибка, попробуйте позже, на команду установлен лимит')
    if isinstance(error, discord.ext.commands.MissingRequiredArgument):
        await ctx.send(f'{ctx.author.mention} вы пропустили аргумент')
@client.command()
@commands.has_permissions(administrator=True)
async def бизнесadd(ctx,price=int(),income=int(),*,name=None):
    await ctx.channel.purge(limit=1)
    if name!=None and price!=0 and income!=0:
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
            with open(filename, mode='w') as f:
                json_data[2][name] = price
                json_data[3][name] = income
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        await ctx.channel.send(f'**{ctx.message.author.mention} добавил бизнес под названием {name} с прибылью {income} c ценой {price} ✅!**')
    else:
        await ctx.channel.send(f'**❌ Вы не можете добавить бизнес под названием {name} с прибылью {income} c ценой {price}!**')
@client.command()
async def бизнесы(ctx):
    await ctx.channel.purge(limit=1)
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    sorted_business = sorted(json_data[3].items(), key=lambda v: v)
    for i1 in sorted_business:
        await ctx.channel.send('╋━━━━━━◥◣◆◢◤━━━━━━━╋\n'+'**'+str(i1[0])+'**' + ' - ' + '**'+str(i1[1])+'HC coins**\n'+'╋━━━━━━◥◣◆◢◤━━━━━━━╋')
@client.command()
async def приобрести(ctx,*,name=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if name!=None:
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
        if str(author.id) in json_data[0] and  json_data[0][str(author.id)]>= json_data[3][name] and str(author.id) not in  json_data[4]:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[4][author.id]=name
                    сумма=json_data[0][str(author.id)]-json_data[3][name]
                    json_data[0][author.id]=сумма
            async def start1():
                while True:
                    with open(filename, mode='r') as ff:
                        json_data = json.load(ff)
                    if author.id in json_data[4]:
                        сумма2=json_data[0][str(author.id)]+random.randint(1,json_data[2][name])
                        if сумма2<=1000000000000:
                            with open(filename, mode='w') as f:
                                json_data[0][author.id]=сумма2
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await asyncio.sleep(86400)
                        else:
                            with open(filename, mode='w') as f:
                                json_data[0][author.id]=1000000000000
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await asyncio.sleep(86400)
                    await asyncio.sleep(86400)
        else:
            await ctx.channel.send('**❌ Вы не завели баланс, либо у вас недостаточно средств, либо у вас уже есть бизнес!**')
    else:
        await ctx.channel.send('**❌ Вы не можете приобрести бизнес под названием **'+str(name)+'**!**')
@client.command()
async def продать(ctx,*,name=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if name!=None:
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
        if str(author.id) in json_data[4] and str(author.id) in json_data[0]:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[4].pop(str(author.id))
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            сумма3=json_data[3][name]//3
            if сумма3<=1000000000000:
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                    with open(filename, mode='w') as f:
                        json_data[0][author.id]=сумма3
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.channel.send(str(author.mention)+' **вернул** '+str(сумма3)+' **HC coins! ✅**')
            else:
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                    with open(filename, mode='w') as f:
                        json_data[0][author.id]=1000000000000
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.channel.send(str(author.mention)+'** вернул 1000000000000 HC coins! ✅**')
        else:
            await ctx.channel.send('**❌ Вы не завели баланс, либо у вас нет бизнеса!**')
    else:
        await ctx.channel.send('**❌ Вы не можете продать бизнес под названием**'+str(name) + '**!**')
@client.command()
async def брак(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0] and str(member.id) in json_data[0] and member!=author:
        if json_data[0][str(author.id)]>=2000 and json_data[0][str(member.id)]>=2000 and json_data[1][str(author.id)]==None and json_data[1][str(member.id)]==None:
            emb = discord.Embed(title='**'+str(author.name)+' женится**', colour=discord.Color.dark_green(), description= '**' + str(author.name) + ' предложил поженится ' + str(member.name)+ '\n' + 'У ' + str(member.name)+ ' 30 секунд нажать на реакцию ниже!**')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            message2 = await ctx.channel.send(embed=emb)
            emoji = '✅'
            id2 = message2.id
            await message2.add_reaction(emoji)
            summa1 = json_data[0][str(author.id)]-2000
            summa2 = json_data[0][str(member.id)]-2000
            def TiMer():
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                    with open(filename, mode='w') as f:
                        json_data[1][author.id]=None
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
            t1 = Timer(30.0,TiMer)
            t1.start()
            @client.event
            async def on_raw_reaction_add(payload):
                if payload.message_id == id2:
                    if payload.user_id == 682484467272908809:
                        return
                    elif payload.user_id == member.id:
                        t1.cancel()
                        await ctx.channel.send('**🚩Таймер Приостановлен🚩**')
                        with open(filename, mode='r') as ff:
                            json_data = json.load(ff)
                            with open(filename, mode='w') as f:
                                json_data[0][author.id] = summa1
                                json_data[0][member.id] = summa2
                                json_data[1][author.id]=member.id
                                json_data[1][member.id]=author.id
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.channel.send('**Вы успешно поженились ✅!**')
                        await message2.remove_reaction(emoji,member)
                        await message2.remove_reaction(emoji,member.bot)
        else:
            await ctx.channel.send('**❌ Вы не можете подать брак с балансом ниже 2к HC coin-ов, либо тот кому вы предлагаете имеет баланс ниже 2к HC coin-ов(Либо кто-то из вас уже женат)**')
    else:
        await ctx.channel.send('**❌ У одного из вас не создан баланс**')
@client.command()
async def развод(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[1] and json_data[1][str(author.id)]!=None:
        await ctx.channel.send('**'+str(author.name) + ' успешно развёлся с <@' + str(json_data[1][str(author.id)])+'>**')
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
            with open(filename, mode='w') as f:
                json_data[1][author.id]=None
                json.dump(json_data,f,indent=2,ensure_ascii=False)
    else:
        await ctx.channel.send('**🚩 Вы не женаты 🚩**')
магазин1={
    '⏰Магистр':300000,
    '🎶Меломан':35000,
    '🏮Premium pass [shop]':100000,
    '🔔VIP [shop]':70000,
    '🤙Low':35000,
    'DJ [shop]':150000
}
магазин2={
    300000:'⏰Магистр',
    35000:'🎶Меломан',
    100000:'🏮Premium pass [shop]',
    70000:'🔔VIP [shop]',
    35000:'🤙Low',
    150000:'DJ [shop]'
}
@client.command()
async def магазин(ctx):
    await ctx.channel.purge(limit=1)
    sorted_shop = sorted(магазин1.items(), key=lambda v: v)
    for i1 in sorted_shop:
        await ctx.channel.send('╋━━━━━━◥◣◆◢◤━━━━━━━╋\n'+'**'+str(i1[0])+'**' + ' - ' + '**'+str(i1[1])+'HC coins**\n'+'╋━━━━━━◥◣◆◢◤━━━━━━━╋')
@client.command()
async def купить(ctx,*,name1=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0]:
        if name1 in магазин1:
            if json_data[0][str(author.id)]>=магазин1[name1]:
                summary6 = json_data[0][str(author.id)]-магазин1[name1]
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                    with open(filename, mode='w') as f:
                        json_data[0][author.id] = summary6
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                role=discord.utils.get(ctx.message.guild.roles,name=name1)
                await author.add_roles(role)
                await ctx.channel.send(f'**Вы успешно приобрели {name1} !**')
            else:
                await ctx.channel.send('**❌ У вас недостаточно средств для покупки роли под названием ' + str(name1) + '**!**' + '**')
        else:
            await ctx.channel.send('**❌ Такой роли нет! **')
    else:
        await ctx.channel.send('**❌ Вы не можете купить роль не заведя баланс!**')
@client.command()
async def продать_роль(ctx,*,name1=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0]:
        if name1 in магазин1:
            role=discord.utils.get(ctx.message.guild.roles,name=name1)
            if role in author.roles:
                summary6 = json_data[0][str(author.id)]+(магазин1[name1]//3)
                if summary6<=1000000000000:
                    with open(filename, mode='r') as ff:
                        json_data = json.load(ff)
                        with open(filename, mode='w') as f:
                            json_data[0][author.id] = summary6
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await author.remove_roles(role)
                    await ctx.channel.send('**Вы успешно продали ' + str(магазин1[name1]) + ' и вернули ' + str(магазин1[name1]//3) + ' HC coins**✅')
                else:
                    with open(filename, mode='r') as ff:
                        json_data = json.load(ff)
                        with open(filename, mode='w') as f:
                            json_data[0][author.id] = 1000000000000
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
            else:
                await ctx.channel.send('**❌ Такой роли у вас нет!**')
        else:
            await ctx.channel.send('**❌ Такой роли нет!**')
    else:
        await ctx.channel.send('**❌ Вы не можете продать роль не заведя баланс!**')
@client.command()
async def открыть_кейс(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0] and json_data[0][str(author.id)]>=15000:
        ы = json_data[0][str(author.id)]-15000
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
            with open(filename, mode='w') as f:
                json_data[0][author.id] = ы
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        await ctx.channel.send('**С вашего счёта снято 15000 монет, ждите прокрутки барабана!✅**')
        if random.randint(1,100)==15:
            ы1 = max(магазин2.keys())
            role = discord.utils.get(ctx.guild.roles, name=магазин2[ы1])
            await author.add_roles(role)
            await ctx.channel.send(f'**{author.name} тебе выпал {магазин2[ы1]}✅**')
        elif random.randint(1,100)==30:
            list_keys = list(магазин2.keys())
            list_keys.sort()
            list_keys.pop()
            v = random.choice(list_keys)
            role = discord.utils.get(ctx.guild.roles, name=магазин2[v])
            if role in ctx.guild.roles:
                await author.add_roles(role)
                await ctx.channel.send(f'**<@{author.id}> тебе выпал {магазин2[v]} ✅**')
            else:
                return
        else:
            await ctx.channel.send('**🚩 Вам не повезло, вы теряете средства!**')
    else:
        await ctx.channel.send(f'**❌ {author.name} вы не завели баланс либо ваш баланс меньше 15к, для покупки кейса!**')
@client.command()
async def профиль(ctx):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    emb = discord.Embed(title='**Профиль** ' + str(author.name), colour=discord.Color.dark_green(), description=f'Состояние: {json_data[0][str(author.id)]} HC coins\nСемейное положение: {author.name} женат на <@{json_data[1][str(author.id)]}>\nВладеет бизнесом: {json_data[4][str(author.id)]}')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_thumbnail(url=ctx.guild.icon_url)
    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
    await ctx.channel.send(embed=emb)

#--------------------------------USEFUL COMMANDS--------------------------------

@client.command()
@commands.has_role(702847035153317918)
async def перезапустить(ctx,noname2=None):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if noname2=='лвлы':
        with open(filename1, mode='r') as fff:
            json_data1 = json.load(fff)
            with open(filename1, mode='w') as f1:
                json_data1[0].clear()
                json_data1[1].clear()
                json.dump(json_data1,f1,indent=2,ensure_ascii=False)
        limit.clear()
        await ctx.channel.send(f'🚩{author.name} перезапустил лвлы! 🚩')
    elif noname2=='экономику':
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
            with open(filename, mode='w') as f:
                json_data[0].clear()
                json_data[1].clear()
                json_data[2].clear()
                json_data[3].clear()
                json_data[4].clear()
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        магазин1.clear()
        магазин2.clear()
        await ctx.channel.send(f'🚩{author.name} перезапустил экономику! 🚩')
without_mean=('привет','как дела','что делать','бот не работает')
@client.command()
async def багрепорт(ctx,*,arg=None):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if arg!=None:
        for member in ctx.guild.members:
            role = discord.utils.get(ctx.guild.roles,id=655062300633333797)
            if role in member.roles:
                if arg.lower() not in without_mean:
                    emb = discord.Embed(title='**Был обнаружен баг**', colour=discord.Color.red(), description=f'{author.mention} Отправил вам репорт о баге - **{arg}**')
                    emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await member.send(embed=emb)
                else:
                    await ctx.channel.send('❌' + str(author.mention) + ' - **не пытайтесь отправить бессмысленный репорт!**')
    else:
        await ctx.channel.send(f'❌' + {author.mention} - 'не пытайтесь отправить бессмысленный репорт!**')
@client.command()
async def репорт(ctx,*,arg):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if arg!=None:
        for member in ctx.guild.members:
            role = discord.utils.get(ctx.guild.roles,id=655752102148177941)
            if role in member.roles:
                emb = discord.Embed(title='**Репорт**', colour=discord.Color.red(), description=f'{author.mention} **Отправил вам репорт о человеке -** **{arg}**')
                emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await member.send(embed=emb)
            else:
                return
    else:
        await ctx.channel.send(f'❌' + {author.mention} - '**не пытайтесь отправить бессмысленный репорт!**')
@client.command()
async def ковид(ctx, country):
    await ctx.channel.purge(limit=1)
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

участники = []
@client.group()
@commands.has_role(702847035153317918)
async def рулетка(ctx, timename=None, winners=int(), name=None, chan_id=int(), role0=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
                            else:
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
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
                                await ctx.channel.send(f'Канала под айди {chan_id} нет')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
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
                            message3 = await ctx.channel.send(embed=emb)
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
                                await ctx.channel.send(f'Роли под айди {role0} нет')
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')       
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                            message3 = await ctx.channel.send(embed=emb)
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
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
@рулетка.command()
@commands.has_role(702847035153317918)
async def рерол(ctx,winners_count=int()):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
    f'''
    {random.sample(участники, winners_count)}
    ''')
    await ctx.channel.send(embed=emb2)
    await ctx.channel.send(f'{author.name} очистить список участников?')
    @client.event
    async def on_message(message):
        await client.process_commands(message)
        author=message.author
        msg = message.content.lower()
        if msg=='да' or msg=='yes':
            role =discord.utils.get(message.guild.roles,id=702847035153317918)
            if role in author.roles:
                участники.clear()

#--------------------------------MOD COMMANDS--------------------------------

@client.command(aliases=['м'])
@commands.has_role(655752102148177941)
async def мут(ctx,mem_id=int(),timename=None,*,reason=None):
    author=ctx.message.author
    if reason!=None:
        if timename!=None:
            results00 = re.findall(r'[а-я, А-Я]{3}',timename)
            results01 = re.findall(r'[а-я, А-Я]{1}',timename)
            results11 = re.findall(r'\d',timename)
            if results00==['сек']:
                time1=''
                for i in results11:
                    time1+=i
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    if str(member.id) not in muted20:
                        await member.add_roles(role)
                        muted20.append(str(member.id))
                        @client.event
                        async def on_member_join(member):
                            if str(member.id) in muted20:
                                await author.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)} секунд')
                    await ctx.channel.send(embed=emb0)
                    if str(member.id) in muted20:
                        await asyncio.sleep(int(time1))
                        await member.remove_roles(role)
                        muted20.remove(str(member.id))
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
            elif results00==['мин']:
                time1=''
                for i in results11:
                    time1+=i
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    if str(member.id) not in muted20:
                        await member.add_roles(role)
                        muted20.append(str(member.id))
                        @client.event
                        async def on_member_join(member):
                            if str(member.id) in muted20:
                                await author.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Мут\n**Длительность:**{int(time1)} минут\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)} минут')
                    await ctx.channel.send(embed=emb0)
                    if str(member.id) in muted20:
                        await asyncio.sleep(int(time1)*60)
                        await member.remove_roles(role)
                        muted20.remove(str(member.id))
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
            elif results01==['ч']:
                time1=''
                for i in results11:
                    time1+=i
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    if str(member.id) not in muted20:
                        await member.add_roles(role)
                        muted20.append(str(member.id))
                        @client.event
                        async def on_member_join(member):
                            if str(member.id) in muted20:
                                await author.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} часов\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)} часов')
                    await ctx.channel.send(embed=emb0)
                    if str(member.id) in muted20:
                        await asyncio.sleep(int(time1)*3600)
                        await member.remove_roles(role)
                        muted20.remove(str(member.id))
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
            elif results01==['д']:
                time1=''
                for i in results11:
                    time1+=i
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    if str(member.id) not in muted20:
                        await member.add_roles(role)
                        muted20.append(str(member.id))
                        @client.event
                        async def on_member_join(member):
                            if str(member.id) in muted20:
                                await author.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} дней\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)} дней')
                    await ctx.channel.send(embed=emb0)
                    if str(member.id) in muted20:
                        await asyncio.sleep(int(time1)*86400)
                        await member.remove_roles(role)
                        muted20.remove(str(member.id))
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
            elif results00==['нед']:
                time1=''
                for i in results11:
                    time1+=i
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    if str(member.id) not in muted20:
                        await member.add_roles(role)
                        muted20.append(str(member.id))
                        @client.event
                        async def on_member_join(member):
                            if str(member.id) in muted20:
                                await author.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} недель\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)} недель')
                    await ctx.channel.send(embed=emb0)
                    if str(member.id) in muted20:
                        await asyncio.sleep(int(time1)*604800)
                        await member.remove_roles(role)
                        muted20.remove(str(member.id))
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
            elif results00==['мес']:
                time1=''
                for i in results11:
                    time1+=i
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    if str(member.id) not in muted20:
                        await member.add_roles(role)
                        muted20.append(str(member.id))
                        @client.event
                        async def on_member_join(member):
                            if str(member.id) in muted20:
                                await author.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} месяцев\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)} месяцев')
                    await ctx.channel.send(embed=emb0)
                    if str(member.id) in muted20:
                        await asyncio.sleep(int(time1)*2419200)
                        await member.remove_roles(role)
                        muted20.remove(str(member.id))
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'❌ {author.mention} **вы не можете опять замутить уже замученного человека!**')
            elif results00==['лет']:
                time1=''
                for i in results11:
                    time1+=i
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    if str(member.id) not in muted20:
                        await member.add_roles(role)
                        muted20.append(str(member.id))
                        @client.event
                        async def on_member_join(member):
                            if str(member.id) in muted20:
                                await author.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} лет\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'**✅ {member.name} замутили на {int(time1)} лет.**')
                    await ctx.channel.send(embed=emb0)
                    if str(member.id) in muted20:
                        await asyncio.sleep(int(time1)*29030400)
                        await member.remove_roles(role)
                        muted20.remove(str(member.id))
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'**❌ {author.mention} вы не можете опять замутить уже замученного человека.**')
            else:
                await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес,лет).**')
        else:
              await ctx.send(f'**❌ {author.mention} вы не можете замутить не указав времени.**')        
    else:
        await ctx.send(f'**❌ {author.mention} вы не можете замутить без причины.**')              
@client.command()
@commands.has_role(655752102148177941)
async def анмут(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
    if role in member.roles:
        await member.remove_roles(role)
        muted20.remove(str(member.id))
        await member.send(f'**✅ {member.name} вас размутил(-а) {author.name}**')
        await ctx.channel.send(f'**✅ {author.name} вы размутили {member.name}**')
    else:
        if str(member.id) in muted20:
            muted20.remove(str(member.id))
        await ctx.channel.send(f'**❌ {author.name} у {member.name} нету роли Muted**')
@client.command()
@commands.has_role(655752102148177941)
async def подозрение(ctx,member:discord.Member,*,reason=None):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    role = discord.utils.get(ctx.guild.roles, id=689169082100220046)
    if role not in member.roles:
        if reason!=None:
            await member.add_roles(role)
            await member.send(f'**🚩 {member.name} вас добавил(-а) в подозреваемые {author.name} по причине {reason}!**')
            await ctx.channel.send(f'**✅ {author.name} вы добавил(-а) в подозреваемые {member.name} по причине {reason}!**')
        else:
            await member.add_roles(role)
            await member.send(f'**🚩 {member.name} вас добавил в подозреваемые {author.name} без причины!**')
            await ctx.channel.send(f'✅ {author.name} вы добавили в подозреваемые {member.name} без причины!**')
    else:
        await ctx.channel.send(f'**❌ {author.name}, {member.name} уже есть в подозреваемых!')
@client.command(aliases=['в'])
@commands.has_role(655752102148177941)
async def варн(ctx,member:discord.Member,*,reason=None):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if reason!=None:
        emb0 = discord.Embed(colour=discord.Color.red(),description=
        f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Предупреждение\n**Причина:** {reason}')
    emb0.set_author(name=author.name,icon_url=author.avatar_url)
    await member.send(embed=emb0)
    await ctx.channel.send(embed=emb0)
@client.command()
@commands.has_role(703974710832267284)
async def бан(ctx,member: discord.Member,*,reason='без причины'):
    author=ctx.message.author
    emb0 = discord.Embed(colour=discord.Color.red(),description=
    f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
    emb0.set_author(name=author.name,icon_url=author.avatar_url)
    emb1 = discord.Embed(colour=discord.Color.red(),description=
    f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}')
    emb1.set_author(name=author.name,icon_url=author.avatar_url)
    await ctx.channel.purge(limit=1)
    await member.send(embed=emb0)
    await member.ban(reason=reason,delete_message_days=0)
    await ctx.channel.send(embed=emb1)
@client.command()
@commands.has_role(703974710832267284)
async def блок(ctx):
    await ctx.channel.purge(limit=1)
    role = discord.utils.get(ctx.guild.roles,id=655019462080069642)
    await ctx.channel.set_permissions(role,send_messages=False,read_messages=False)
    emb = discord.Embed(title = '🚨**БЛОКИРОВКА**🚨',description =f"Чат закрыт, используйте {PREFIX}анблок, чтобы его открыть.",colour = discord.Colour.red())
    emb.set_footer(text="Администрация ХК")
    await ctx.channel.send(embed=emb)
@client.command()
@commands.has_role(703974710832267284)
async def анблок(ctx):
    await ctx.channel.purge(limit=1)
    role = discord.utils.get(ctx.guild.roles,id=655019462080069642)
    await ctx.channel.set_permissions(role,send_messages=None,read_messages=False)
    emb = discord.Embed(title = '✅**Чат Разблокирован**✅',description = "Чат открыт.",colour = discord.Colour.green())
    emb.set_footer(text="Администрация ХК")
    await ctx.channel.send(embed=emb)
@client.command()
@commands.has_role(655752102148177941)
async def очисть(ctx,number=5,mem_id=int()):
    await ctx.channel.purge(limit=1)
    if mem_id!=0:
        member = discord.utils.get(ctx.guild.members,id=mem_id)
        if member in ctx.guild.members:
            def is_him(m):
                return m.author.id==member.id
            await ctx.channel.purge(limit=number,check=is_him)
        else:
            await ctx.send('**❌ Такого человека нет!**')
    else:
        await ctx.channel.purge(limit=number)
@client.command()
@commands.has_role(702847035153317918)
async def массроль(ctx,what: None,rolee: discord.Role,rolel: discord.Role):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if what.lower()=='добавить':
        if rolee in ctx.guild.roles:
            if rolel in ctx.guild.roles:
                for member in ctx.guild.members:
                    if rolee in member.roles:
                        await member.add_roles(rolel)
            else:
                await ctx.send(f'**❌ {author.mention} такой роли на вашем сервере не существует**')
        else:
            await ctx.send(f'**❌ {author.mention} такой роли на вашем сервере не существует**')
    elif what.lower()=='убрать':
        if rolee in ctx.guild.roles:
            if rolel in ctx.guild.roles:
                for member in ctx.guild.members:
                    if rolee in member.roles:
                        await member.remove_roles(rolel)
            else:
                await ctx.send(f'**❌ {author.mention} такой роли на вашем сервере не существует**')
        else:
            await ctx.send(f'**❌ {author.mention} такой роли на вашем сервере не существует**')
    else:
        await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (добавить,убрать).**')

#--------------------------------ADMIN COMMANDS--------------------------------

@client.command()
@commands.has_role(702847035153317918)
async def новости(ctx, channelid=int(), *, new):
    await ctx.channel.purge(limit=1)
    channel1=discord.utils.get(client.get_all_channels(), id=channelid)
    emb = discord.Embed(title='**Новости**', colour=discord.Color.red(), description='**' + str(new) + '**')
    emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
    emb.set_thumbnail(url=ctx.guild.icon_url)
    emb.set_footer(text='Администрация ХК©', icon_url=emb.Empty)
    await channel1.send('@News')
    await channel1.send(embed=emb)
@client.command()
@commands.has_permissions(administrator=True)
async def лс(ctx,member: discord.Member):
    await ctx.channel.purge(limit=1)
    try:
        messages = await member.dm_channel.history().flatten()
        if len(messages)!=0:
            async for message in member.dm_channel.history():
                if not message.author.bot:
                    await ctx.send(f'```{member.name}: \n{message.content} \n({message.created_at})```')
        await ctx.send(f'{member.name} ваше лс пустое')
    except AttributeError:
        await ctx.send(f'❌**Похоже у {member.mention} нет лс с {client.user.name}\n Произвожу создание...**')
        await member.create_dm()

#--------------------------------PRIVATE COMMANDS--------------------------------

@client.command()
async def правила(ctx):
    await ctx.channel.purge(limit=1)
    if ctx.guild.id==655019462080069642:
        emb = discord.Embed(title='**Правила крестики-нолики**', colour=discord.Color.red(), description='Игра на 2 игрока, один играет за крестик, другой за нолик, \nпобеду можно засчитать только при вертикальном , горизонтальном или диагональном пересечении 3 одинаковых единиц')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_image(url='https://i.absurdopedia.net/thumb/c/ca/XO3.png/300px-XO3.png')
        emb.set_thumbnail(url='https://2.bp.blogspot.com/-EdTXGeagmLU/VK8XQP_TspI/AAAAAAAAB9o/lqnJLY7PlCQ/s1600/%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%B8%D0%BA-%D0%BD%D0%BE%D0%BB%D0%B8%D0%BA.jpg')
        await ctx.send(embed=emb)
@client.command()
@commands.has_role(702847035153317918)
async def новправила(ctx):
    await ctx.channel.purge(limit=1)
    if ctx.guild.id==655019462080069642:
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
    '🤠':690187973878349899
}
ROLES2={
    '👍':692671316532265030
}
ROLES3={
    '📰':703845094922649661
}
@client.command()
@commands.has_role(702847035153317918)
async def reaction_checker(ctx):
    await ctx.channel.purge(limit=1)
    if ctx.guild.id==655019462080069642:
        emoji1 = '🐍'
        emoji2 = '🤔'
        emoji3 = '🤠'
        emoji4 = '👍'
        emoji5 = '📰'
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
        channel222=discord.utils.get(ctx.guild.channels,id=661255191051501568)
        global message1
        message1 = await channel222.send(embed=emb)
        channel111=discord.utils.get(ctx.guild.channels,id=655085980201648168)
        global message2
        message2 = await channel111.send(embed=emb2)
        channel333=discord.utils.get(ctx.guild.channels,id=655085980201648168)
        global message3
        message3 = await channel333.send(embed=emb3)
        await message1.add_reaction(emoji1)
        await message1.add_reaction(emoji2)
        await message1.add_reaction(emoji3)
        await message2.add_reaction(emoji4)
        await message3.add_reaction(emoji5)
@client.event
async def on_reaction_add(reaction,user):
    if reaction.message.id == message1.id and not user.bot and reaction.emoji in ['🐍','🤔','🤠']:
        emoji = str(reaction.emoji)
        role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
        await user.add_roles(role)
    if reaction.message.id == message2.id and not user.bot and reaction.emoji=='👍':
        emoji = str(reaction.emoji)
        role = discord.utils.get(reaction.message.guild.roles, id=ROLES2[emoji])
        await user.add_roles(role)
    if reaction.message.id == message3.id and not user.bot and reaction.emoji=='📰':
        emoji = str(reaction.emoji)
        role = discord.utils.get(reaction.message.guild.roles, id=ROLES3[emoji])
        await user.add_roles(role)
@client.event
async def on_reaction_remove(reaction,user):
    if reaction.message.id == message1.id and not user.bot and reaction.emoji in ['🐍','🤔','🤠']:
        emoji = str(reaction.emoji)
        role = discord.utils.get(reaction.message.guild.roles, id=ROLES[emoji])
        await user.remove_roles(role)        
    if reaction.message.id == message2.id and not user.bot and reaction.emoji=='👍':
        emoji = str(reaction.emoji)
        role = discord.utils.get(reaction.message.guild.roles, id=ROLES2[emoji])
        await user.remove_roles(role)
    if reaction.message.id == message3.id and not user.bot and reaction.emoji=='📰':
        emoji = str(reaction.emoji)
        role = discord.utils.get(reaction.message.guild.roles, id=ROLES3[emoji])
        await user.remove_roles(role)

#--------------------------------DJ(обрезанный)--------------------------------

musics={}
@client.command()
@commands.has_role(655078028975669248)
async def стоп(ctx):
    await ctx.channel.purge(limit=1)
    ctx.guild.voice_client.stop()
    emb = discord.Embed(title="🔇 **Бот остановил музыку!**",colour= discord.Color.red()) 
    await ctx.channel.send(embed=emb)
@client.command()
@commands.has_role(655078028975669248)
async def пауза(ctx):
    await ctx.channel.purge(limit=1)
    ctx.guild.voice_client.pause()
    emb = discord.Embed(title="🔇 **Бот поставил музыку на паузу!**",colour= discord.Color.red()) 
    await ctx.channel.send(embed=emb)
@client.command()
@commands.has_role(655078028975669248)
async def продолжить(ctx):
    await ctx.channel.purge(limit=1)
    ctx.guild.voice_client.resume()
    emb = discord.Embed(title="✅ **Бот возобновил музыку!**",colour=discord.Color.green()) 
    await ctx.channel.send(embed=emb)
@client.command()
@commands.has_role(655078028975669248)
async def скип(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title= f"✅ **Скипаю**",colour=discord.Color.green())
    if len(musics[ctx.guild.id])>1:
        ctx.guild.voice_client.stop()
        if os.path.isfile(str(musics[ctx.guild.id][0])):
            if ctx.guild.id in list(musics.keys()):
                os.remove(str(musics[ctx.guild.id][0]))
                musics[ctx.guild.id].pop(0)
                await ctx.send(embed=emb)
                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(musics[ctx.guild.id][0])), after = lambda e: cleaner(ctx))
                ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
    else:
        ctx.guild.voice_client.stop()
        os.remove(str(musics[ctx.guild.id][0]))
        musics[ctx.guild.id].pop(0)
        await ctx.send(embed=emb)
@client.command()
@commands.has_role(655078028975669248)
async def disconnect(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title= "🔕 **Бот отключен!**",colour=discord.Color.red())
    if ctx.guild.voice_client!=None:
            await ctx.guild.voice_client.disconnect()
            await ctx.send(embed=emb)
            if ctx.guild.id in list(musics.keys()):
                musics[ctx.guild.id]=[]
@client.command()
@commands.has_role(655078028975669248)
async def join(ctx):
    await ctx.channel.purge(limit=1)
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
def cleaner(ctx):
    if ctx.guild.voice_client.is_playing()==False:
        if os.path.isfile(str(musics[ctx.guild.id][0])):
            if ctx.guild.id in list(musics.keys()):
                os.remove(str(musics[ctx.guild.id][0]))
                musics[ctx.guild.id].pop(0)
                if len(musics[ctx.guild.id])>0:
                    ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(musics[ctx.guild.id][0])), after = lambda e: cleaner(ctx))
                    ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
async def adder(ctx):
    for file in os.listdir('./'):
        if file.endswith('.mp3'):
            name = file
            if ctx.guild.id in list(musics.keys()):
                if name not in musics[ctx.guild.id]:
                    musics[ctx.guild.id].append(name)
                    emb= discord.Embed(title=f":cd: **Бот добавил в очередь {name}!**")
                    await ctx.send(embed=emb)
            else:
                musics[ctx.guild.id] = []
                if name not in musics[ctx.guild.id]:
                    musics[ctx.guild.id].append(name)
                    emb= discord.Embed(title=f":cd: **Бот добавил в очередь {name}!**")
                    await ctx.send(embed=emb)
@client.command()
@commands.has_role(655078028975669248)
async def плей(ctx, *, search: str):
    await ctx.channel.purge(limit=1)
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
            if len(musics[ctx.guild.id])>0:
                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(musics[ctx.guild.id][0])), after = lambda e: cleaner(ctx))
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
            if len(musics[ctx.guild.id])>0:
                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(musics[ctx.guild.id][0])), after = lambda e: cleaner(ctx))
                ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
        except discord.ClientException:
            await adder(ctx)
@client.command()
@commands.has_role(655078028975669248)
async def очередь(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title= f'**Очередь**',colour=discord.Color.purple(),description=f'{musics[ctx.guild.id]} - ваша текущая очередь')
    await ctx.send(embed=emb)
@client.command()
@commands.has_role(655078028975669248)
async def удалить(ctx,number=1):
    await ctx.channel.purge(limit=1)
    emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить играющую музыку!**",colour=discord.Color.red())
    emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от 1 элемента!**",colour=discord.Color.green())
    if number==0 and ctx.guild.voice_client.is_playing()==True:
        await ctx.send(embed=emb0)
    else:
        os.remove(str(musics[ctx.guild.id][number]))
        musics[ctx.guild.id].pop(number)
        await ctx.send(embed=emb1)
@client.command()
@commands.has_role(655078028975669248)
async def очистить(ctx):
    await ctx.channel.purge(limit=1)
    emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить список, пока играет музыка!**",colour=discord.Color.red())
    emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от всех элементов!**",colour=discord.Color.green())
    if ctx.guild.voice_client.is_playing()==False:
        if ctx.guild.id in list(musics.keys()):
            musics[ctx.guild.id].clear()
        for file in os.listdir('./'):
            if file.endswith('.mp3'):
                os.remove(str(file))    
        await ctx.send(embed=emb1)
    await ctx.send(embed=emb0)

#----------------------------------------------------------------ЛОГИ----------------------------------------------------------------

@client.event
async def on_message_edit(before, after):
    channel = client.get_channel(655071977815408640)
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
    await channel.send(embed=embemb)
@client.event
async def on_message_delete(message):
    channel = client.get_channel(655071977815408640)
    if message.content == None:
        return
    embemb = discord.Embed(colour=discord.Color.red(), description=
    f"**Удалил сообщение в:** {message.channel.mention}\n**Содержание:** ```{message.content}```\n**Айди:**\n```Юзер: {message.author.id}\nСообщение: {message.id}```")
    embemb.set_author(name=f"{message.author.name}({message.author.id})", icon_url=message.author.avatar_url)
    embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
    await channel.send(embed=embemb)
@client.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.channels,id=655071977815408640)
    embemb = discord.Embed(colour=discord.Color.green(), description=
    f"**{member.mention} вошёл:**\n**Имя:** {member.mention}```({member.id})```\n**Дата захода:** ```{member.joined_at}```\n**Возраст аккаунта:** ```{(datetime.today()-member.created_at)}```\n**Кол-во людей:** {len(member.guild.members)}\n**Айди:** ```Юзер: {member.id}\n Сервер: {member.guild.id}```")
    embemb.set_author(name=f"{member.name}", icon_url=member.avatar_url)
    embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
    channel2 = discord.utils.get(member.guild.channels,id=655077252853399592)
    await channel.send(embed=embemb)
    await channel2.send(f"Привет, {member.mention}, добро пожаловать на {member.guild.name}!")
@client.event
async def on_member_remove(member):
    channel = discord.utils.get(member.guild.channels,id=655071977815408640)
    listofroles=[]
    for role in member.roles:
        listofroles.append(str(role.name))
    embemb = discord.Embed(colour=discord.Color.red(), description=
    f"**{member.name} вышел:**\n**Имя:** **{member.name}({member.id}){member.mention}**\n**Роли:** {listofroles}\n**Айди:** ```Юзер: {member.id}```")
    listofroles.clear()
    embemb.set_author(name=f"{member.name}", icon_url=member.avatar_url)
    embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
    channel2 = discord.utils.get(member.guild.channels,id=655077252853399592)
    await channel.send(embed=embemb)
    await channel2.send(f"**{member.name} покинул нас!**")
@client.event
async def on_member_update(before,after):
    channel = discord.utils.get(before.guild.channels,id=655071977815408640)
    beforeroles=[]
    afterroles=[]
    for i in before.roles:
        beforeroles.append(i.name)
    for i in after.roles:
        afterroles.append(i.name)
    if beforeroles!=afterroles:
        embemb = discord.Embed(colour=discord.Color.red(), description=f'**У {before.name} обновились роли**\n**До:** {beforeroles}\n**После:** {afterroles}')
        beforeroles.clear()
        afterroles.clear()
        embemb.set_author(name=f"{before.name}", icon_url=before.avatar_url)
        embemb.set_footer(text=f"{client.user.name}",icon_url=client.user.avatar_url)
        await channel.send(embed=embemb)
    beforeroles.clear()
    afterroles.clear()
client.run('NjgyNDg0NDY3MjcyOTA4ODA5.Xqkuqw.Ave_PhAsUq9OmOniDKen99B1JPo')
