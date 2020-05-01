import discord
import random
import time
import typing
import os
import json
from collections import Counter
import re
from threading import Timer
from discord.ext import commands,tasks
import asyncio
PREFIX = '='
client = commands.Bot(command_prefix=PREFIX)
client.remove_command('help')
@client.event
async def on_ready():
    print('BOT launched')
    await client.change_presence(status=discord.Status.online, activity=discord.Game('=помощь'))
@client.command()
async def помощь(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='**Помощь по разделам**',colour=discord.Color.red(),description=
    f'''
    ┍━━━━╝🔶️╚━━━━┑
    Узнать подробнее об экономике:
    ➥ {PREFIX}экономика
    
    Узнать подробнее об лвлах:
    ➥ {PREFIX}лвлы

    Узнать подробнее об модераторских командах:
    ➥ {PREFIX}мод

    Узнать подробнее о других командах:
    ➥ {PREFIX}команды
    ┕━━━━╗🔶️️╔━━━━┙
    ''')
    await ctx.send(embed=emb)
@client.command()
async def команды(ctx):
    #Помощь
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='**Помощь по основным командам**',colour=discord.Color.green())
    emb.add_field(name='{}команды'.format(PREFIX), value='Помощь по командам')
    emb.add_field(name='{}мод'.format(PREFIX), value='Помощь по модераторским командам(Доступно модераторскому составу)')
    emb.add_field(name='{}лвлы'.format(PREFIX), value='Помощь по лвлам')
    emb.add_field(name='{}правила'.format(PREFIX), value='Правила игры крестики-нолики')
    emb.add_field(name='{}одиночнаяфраза(text)'.format(PREFIX), value='Поставить фразу как загадку(Доступно ведущему)')
    emb.add_field(name='{}многослов(text)'.format(PREFIX), value='Поставить слова как загадки(Доступно ведущему)')
    emb.add_field(name='{}очиститьзагадки'.format(PREFIX), value='Очистить список полностью(Доступно ведущему)')
    emb.add_field(name='{}очиститьмногослов(text)'.format(PREFIX), value='Удалить одно слово из списка(Доступно ведущему)')
    emb.add_field(name='{}очиститьфразу(text)'.format(PREFIX), value='Удалить фразу из списка(Доступно ведущему)')
    emb.add_field(name='{}начать'.format(PREFIX), value='Запустить набор в игру крестики-нолики(Доступно ведущему)')
    emb.add_field(name='{}завершить'.format(PREFIX), value='Очистить игру, только при полном кол-ве участников и только после победы одного(Доступно ведущему)')
    emb.add_field(name='{}ходкрестик + location'.format(PREFIX), value='Запустить набор в игру крестики-нолики(Доступно играющему за крестик)')
    emb.add_field(name='{}ходнолик + location'.format(PREFIX), value='Запустить набор в игру крестики-нолики(Доступно играющему за нолик)')
    emb.add_field(name='{}reactionchecker'.format(PREFIX), value='Запустить проверку на реакцию(Доступно администрации)')
    emb.add_field(name='{}багрепорт(text)'.format(PREFIX), value='Отправить репорт о баге бота')
    emb.add_field(name='{}репорт(text)'.format(PREFIX), value='Отправить репорт о человеке')
    emb.add_field(name='{}сказать(channel_id),(text)'.format(PREFIX), value='Написать в чат через бота(Доступно Staff)')
    emb.add_field(name='{}новости(channel_id),(text)'.format(PREFIX), value='Написать новость(Доступно администрации)')
    emb.add_field(name='{}рулетка(time[сек,мин,ч,д,нед,мес]),(winners_count),[name],[channel_id],[role_id]'.format(PREFIX), value='Сделать рулетку,(Доступно администрации)')
    emb.add_field(name='{}рерол',value='Сделать реролл (Доступно администрации)')
    emb.add_field(name='{}экстрзав(winners_count)'.format(PREFIX), value='Экстренно завершить рулетку(Доступно администратору)')
    await ctx.send(embed=emb)
@client.command(pass_context = True)
async def экономика(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по экономике',colour=discord.Color.dark_orange())
    emb.add_field(name='{}экономика'.format(PREFIX), value='Помощь по экономике')
    emb.add_field(name='{}баланс'.format(PREFIX), value='Посмотреть баланс человека(В том числе себя)')
    emb.add_field(name='{}дать'.format(PREFIX), value='Дать денег человеку')
    emb.add_field(name='{}addmoney'.format(PREFIX), value='Дать денег из пустоты(Доступно администрации)')
    emb.add_field(name='{}казино'.format(PREFIX), value='Поставить деньги на казино(удвоить деньги - шанс - 12,5%)')
    emb.add_field(name='{}брак'.format(PREFIX), value='Предложить поженится человеку')
    emb.add_field(name='{}работать'.format(PREFIX), value='Получить прибыль(Ждать 6 часов)')
    emb.add_field(name='{}халява'.format(PREFIX), value='Получить дневной бонус(Ждать 24 часа)')
    emb.add_field(name='{}лидеры(баланс)'.format(PREFIX), value='Посмотреть лидеров по лвлу')
    emb.add_field(name='{}магазин'.format(PREFIX), value='Список ролей магазина')
    emb.add_field(name='{}купить'.format(PREFIX), value='Приобрести роль')
    emb.add_field(name='{}продать_роль'.format(PREFIX), value='Продать роль')
    emb.add_field(name='{}профиль'.format(PREFIX), value='Получить сведенья о своем профиле')
    emb.add_field(name='{}развод'.format(PREFIX), value='Развестись')
    emb.add_field(name='{}бизнесadd'.format(PREFIX), value='Добавить бизнес(Доступно администрации)')
    emb.add_field(name='{}бизнесы'.format(PREFIX), value='Посмотреть список бизнесов')
    emb.add_field(name='{}приобрести'.format(PREFIX), value='Купить бизнес')
    emb.add_field(name='{}продать'.format(PREFIX), value='Продать бизнес')
    emb.add_field(name='{}открыть_кейс'.format(PREFIX), value='Открыть кейс на роль(Стоит 15к)')
    emb.add_field(name='{}перезапустить(экономику)'.format(PREFIX), value='Перезапустить экономику/обнулить(Доступно администрации)')
    await ctx.send(embed=emb)
@client.command()
@commands.has_role(655752102148177941)
async def мод(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по модераторским командам',colour=discord.Color.blue())
    emb.add_field(name='{}мут(@member),(time[сек,мин,ч,д,нед,мес,лет]),[reason]'.format(PREFIX), value='Замутить человека')
    emb.add_field(name='{}анмут(@member)'.format(PREFIX), value='Размутить человека.')
    emb.add_field(name='{}варн(@member),[reason]'.format(PREFIX), value='Предупредить человека.')
    emb.add_field(name='{}подозрение(@member),[reason]'.format(PREFIX), value='Добавить в подозреваемые человека.')
    emb.add_field(name='{}очисть[member_id](number)'.format(PREFIX), value='Очистить чат.')
    emb.add_field(name='{}бан(@member)(reason)'.format(PREFIX), value='Забанить человека.')
    emb.add_field(name='{}новправила'.format(PREFIX), value='Новые правила(Доступно администратору).')
    emb.add_field(name='{}блок'.format(PREFIX), value='Заблокировать текущий канал.')
    emb.add_field(name='{}анблок'.format(PREFIX), value='Разблокировать текущий канал.')
    await ctx.send(embed=emb)
@client.command()
async def лвлы(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по лвл',colour=discord.Color.purple())
    emb.add_field(name='{}лвлы'.format(PREFIX), value='Помощь по лвлам')
    emb.add_field(name='{}ранг(@member)'.format(PREFIX), value='Посмотреть лвл человека(В том числе и себя)')
    emb.add_field(name='{}лидеры(лвл)'.format(PREFIX), value='Посмотреть лидеров по лвлу')
    emb.add_field(name='{}перезапустить(лвлы)'.format(PREFIX), value='Перезапуск системы лвлов(Доступно администрации)')
    await ctx.send(embed=emb)
#Угадайка
guess = []
@client.command()
@commands.has_role(670337141745778688)
async def одиночнаяфраза(ctx, *, arg):
    await ctx.channel.purge(limit=1)
    if len(guess)<15:
        guess.append(arg.lower())
        await ctx.channel.send(str(list(guess)) + ' - ваши текущие загадки')
    else:
        await ctx.channel.send('Слишком много загадок!')
@client.command()
@commands.has_role(670337141745778688)
async def многослов(ctx, *args):
    for arg in args:
        if len(guess)<15:
            guess.append(arg.lower())
            await ctx.channel.send(str(list(guess)) + ' - ваши текущие загадки')
        else:
            await ctx.channel.send('Слишком много загадок!')
@client.command()
@commands.has_role(670337141745778688)
async def очиститьзагадки(ctx):
    await ctx.channel.purge(limit=1)
    for i in guess:
        guess.remove(i)
    await ctx.channel.send('Список успешно стёрт')
@client.command()
@commands.has_role(670337141745778688)
async def очиститьмногослов(ctx, *args):
    await ctx.channel.purge(limit=1)
    for arg in args:
        if arg.lower() in guess:
            guess.remove(arg.lower())
            await ctx.channel.send('Вы успешно удалили {}'.format(arg.lower()))
        else:
            await ctx.channel.send('Данная загадка вне списка')
@client.command()
@commands.has_role(670337141745778688)
async def очиститьфразу(ctx, *, arg):
    await ctx.channel.purge(limit=1)
    if arg.lower() in guess:
        guess.remove(arg.lower())
        await ctx.channel.send('Вы успешно удалили {}'.format(arg.lower()))
    else:
        await ctx.channel.send('Данная загадка вне списка')
#Крестики-нолики
TheBoard = {
         'topL':' ', 'topM':' ', 'topR':' ',
         'midL':' ', 'midM':' ', 'midR':' ',
         'lowL':' ', 'lowM':' ', 'lowR':' '}
player1=[]
player2=[]
NUM=(1,2)
@client.command()
@commands.has_role(686912849041424385)
async def начать(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Крестики-нолики', colour=discord.Color.blue())
    emb.add_field(name='Набор игроков (до 2)', value='Сыграем? Кликните эмоцию ниже, чтобы вступить в игру. ✅')
    emoji = '✅'
    message12 = await ctx.channel.send(embed = emb)
    id12 = message12.id
    await message12.add_reaction(emoji)
    @client.event
    async def on_raw_reaction_add(payload):
        if payload.message_id == id12:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            if payload.user_id == 682484467272908809:
                return
            else:
                if random.choice(NUM)==1 and len(player1)<1:
                    player1.append(member)
                    await channel.send(str(member.name) + '** - играющий за крестик!**')
                elif random.choice(NUM)==2 and len(player2)<1:
                    player2.append(member)
                    await channel.send(str(member.name) + '** - играющий за нолик!**')
    @client.event
    async def on_raw_reaction_remove(payload):
        if payload.message_id == id12:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            if member in player1:
                await channel.send(str(player1) + '** - играющий за крестик удалён!**')
                player1.remove(member)
            elif member in player2:
                await channel.send(str(player2) + '** - играющий за нолик удалён!**')
                player2.remove(member)   
@client.command()
async def ходкрестик(ctx,move=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author in player1:
        turn = 'X'
        game = True
        while game:
            if move == '':
                break
            if TheBoard[move] != ' ':
                await ctx.channel.send('**❌ Ошибка  **' + TheBoard[move] + ' **- здесь!**')
                await ctx.channel.send(' **📍 Поменяйте ваш ход! **')
                break
            TheBoard[move] = turn
            emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
            '|' + TheBoard['topL'] + '|' + TheBoard['topM'] + '|' + TheBoard['topR']+ '|\n' +
            '|' + TheBoard['midL'] + '|' + TheBoard['midM'] + '|' + TheBoard['midR']+ '|\n' +
            '|' + TheBoard['lowL'] + '|' + TheBoard['lowM'] + '|' + TheBoard['lowR']+ '|')
            await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send(' **❌ Вы не первый игрок!**')
@client.command()
async def ходнолик(ctx,move=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author in player2:
        turn = 'O'
        game = True
        while game:
            if move == '':
                break
            if TheBoard[move] != ' ':
                await ctx.channel.send('**❌ Ошибка ** ' + TheBoard[move] + '** - здесь!**')
                await ctx.channel.send(' **📍 Поменяйте ваш ход!**')
                break
            TheBoard[move] = turn
            emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
            '|' + TheBoard['topL'] + '|' + TheBoard['topM'] + '|' + TheBoard['topR']+ '|\n' +
            '|' + TheBoard['midL'] + '|' + TheBoard['midM'] + '|' + TheBoard['midR']+ '|\n' +
            '|' + TheBoard['lowL'] + '|' + TheBoard['lowM'] + '|' + TheBoard['lowR']+ '|')
            await ctx.channel.send(embed=emb)
            if turn == 'O':
                turn = 'X'
            else:
                turn = 'O'
    else:
        await ctx.channel.send(' **❌ Вы не второй игрок!**')
@client.command()
@commands.has_role(686912849041424385)
async def завершить(ctx):
    await ctx.channel.purge(limit=1)
    if len(player1)==1 and len(player2)==1:
        for i in player1:
            player1.remove(i)
        for i2 in player2:
            player2.remove(i2)
        await ctx.channel.send(' **✅ Играющие удалены!**')
        TheBoard['topL'] = ' '
        TheBoard['topM'] = ' '
        TheBoard['topR'] = ' '
        TheBoard['midL'] = ' '
        TheBoard['midM'] = ' '
        TheBoard['midR'] = ' '
        TheBoard['lowL'] = ' '
        TheBoard['lowM'] = ' '
        TheBoard['lowR'] = ' '
        await ctx.channel.send(' **✅ Ячейки очищены!**')
    else:
        await ctx.channel.send('**❌ Слишком мало игроков для стирания списка!**')
filename = 'economy_data.json'
filename1 = 'lvl_data.json'
filename2='limit_data.json'
limit=[]#ограничение
limit1=[]#ограничение
warnings=[]#предупреждения
economy={}#состояние
marry1={}#на ком женат
бизнесы1={}#цена
прибыль1={}#прибыль
авторы1={}#чем владеет
leveling1={} #экспи
leveling2={} #лвлы
if os.path.exists(r'/root/botcool/lvl_data.json')==False:
    with open(filename1, mode='w') as f1:
        mydata1=[{},{}]
        json.dump(mydata1,f1,indent=2,ensure_ascii=False)
if os.path.exists(r'/root/botcool/economy_data.json')==False:
    with open(filename, mode='w') as f:
        mydata=[{},{},{},{},{}]
        json.dump(mydata,f,indent=2,ensure_ascii=False)
@client.event
async def on_message(message):
    await client.process_commands(message)
    author=message.author
    msg = message.content.lower()
    if msg in guess and message.channel.id == 670335107617390678:
        guess.remove(msg)
        emb = discord.Embed(title = '✨**Победитель!**✨',description = f"{author}, Угадал слово.",colour = discord.Colour.green())
        emb.set_footer(text="Данное слово удаленно из списка.")
        await message.channel.send(embed=emb)
    if message.channel.id == 692459364149100645 and author.name not in limit1:
        with open(filename1, mode='r') as fff:
            json_data1 = json.load(fff)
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
                    role3 = discord.utils.get(message.guild.roles,id=702847035153317918)
                    for member in message.guild.members:
                        if role3 in member.roles:
                            await member.send(f'{author.name} получил {json_data1[1][str(author.id)]}')
                elif json_data1[1][str(author.id)]==30:
                    role1 = discord.utils.get(message.guild.roles,id=655071254516072488)
                    await author.remove_roles(role1)
                    role2 = discord.utils.get(message.guild.roles,id=673217046129147925)
                    await author.add_roles(role2)
                    role3 = discord.utils.get(message.guild.roles,id=702847035153317918)
                    for member in message.guild.members:
                        if role3 in member.roles:
                            await member.send(f'{author.name} получил {json_data1[1][str(author.id)]}')
                elif json_data1[1][str(author.id)]==40:
                    role3 = discord.utils.get(message.guild.roles,id=702847035153317918)
                    for member in message.guild.members:
                        if role3 in member.roles:
                            await member.send(f'{author.name} получил {json_data1[1][str(author.id)]}')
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
                    role3 = discord.utils.get(message.guild.roles,id=702847035153317918)
                    for member in message.guild.members:
                        if role3 in member.roles:
                            await member.send(f'{author.name} получил {json_data1[1][str(author.id)]}')
                elif json_data1[1][str(author.id)]==30:
                    role1 = discord.utils.get(message.guild.roles,id=655071254516072488)
                    await author.remove_roles(role1)
                    role2 = discord.utils.get(message.guild.roles,id=673217046129147925)
                    await author.add_roles(role2)
                    role3 = discord.utils.get(message.guild.roles,id=702847035153317918)
                    for member in message.guild.members:
                        if role3 in member.roles:
                            await member.send(f'{author.name} получил {json_data1[1][str(author.id)]}')
                elif json_data1[1][str(author.id)]==40:
                    role3 = discord.utils.get(message.guild.roles,id=702847035153317918)
                    for member in message.guild.members:
                        if role3 in member.roles:
                            await member.send(f'{author.name} получил {json_data1[1][str(author.id)]}')
            with open(filename1, mode='r') as fff:
                json_data1 = json.load(fff)
                with open(filename1, mode='w') as f1:
                    json_data1[0][author.id]=result
                    json.dump(json_data1,f1,indent=2,ensure_ascii=False)
            await asyncio.sleep(60)
            limit1.remove(str(author.id))
        elif str(author.id) not in json_data1[0] and str(author.id) not in json_data1[1]:
            with open(filename1, mode='r') as fff:
                json_data1 = json.load(fff)
                with open(filename1, mode='w') as f1:
                    json_data1[0][author.id]=random.randint(15,25)
                    json_data1[1][author.id]=0
                    json.dump(json_data1,f1,indent=2,ensure_ascii=False)
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0] and message.channel.id == 692459364149100645 and str(author.id) not in limit and not author.bot:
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
    elif str(author.id) not in json_data[0] and message.channel.id == 692459364149100645 and str(author.id) not in json_data[4] and str(author.id) not in json_data[1]:
        with open(filename, mode='r') as ff:
            json_data = json.load(ff)
            with open(filename, mode='w') as f:
                json_data[0][author.id]=random.randint(15,25)
                json_data[1][author.id]=None
                json_data[4][author.id]=None
                json.dump(json_data,f,indent=2,ensure_ascii=False)
    results1 = re.findall(r'discord\.gg\/[a-zA-z0-9]+', msg)
    if len(results1)==0:
        return
    else:
        if len(results1)>0:
            await message.channel.purge(limit=1)
            await message.channel.send(f'**🚩 {author.mention} запрещено использовать приглашения на другой сервер!**')
            warnings.append(str(author.id))
            if warnings.count(str(author.id))==2:
                role = discord.utils.get(message.guild.roles,id=655356144965124096)
                await author.add_roles(role)
                await author.send(f'**🚩{author.mention} вас замутили на 1 час!**')
                await asyncio.sleep(3600)
                await author.remove_roles(role)
                for i in warnings:
                    warnings.remove(i)
            else:
                return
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
        ограничение.clear()
        ограничение2.clear()
        await ctx.channel.send(f'🚩{author.name} перезапустил экономику! 🚩')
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
            emb = discord.Embed(title='**' + str(author.name) + ' отдал деньги ' + str(member.name) + '**', colour=discord.Color.dark_green(), description=str(summary) + ' HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        else:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][member.id] = 1000000000000
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**' + str(author.name) + ' отдал деньги ' + str(member.name) + '**', colour=discord.Color.dark_green(), description='1000000000000 HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('**❌ Вы не можете дать денег самому себе/человеку не создавшему баланс, либо баланс человека слишком велик, либо вы пытаетесь дать денег выше лимита, либо вы пытаетесь дать денег больше чем у тебя есть, либо вы пытаетесь дать отрицательное число денег')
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
        if random.randint(1,8) == 4:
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
ограничение=[]
ограничение2=[]
@client.command()
async def работать(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0] and str(author.id) not in ограничение:
        ограничение.append(str(author.id))
        summary4 = json_data[0][str(author.id)]+random.randint(100,1000)
        if summary4<=1000000000000:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][author.id] = summary4
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**'+str(author.name) + ' заработал(-a)**', colour=discord.Color.dark_green(), description=str(summary4) + ' HC coins - новый баланс данного человека')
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
            emb = discord.Embed(title='**'+str(author.name) + ' заработал(-a)**', colour=discord.Color.dark_green(), description='1000000000000 HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        await asyncio.sleep(21600)
        ограничение.remove(str(author.id))
    else:
        await ctx.channel.send(' **❌ Вы не можете работать не заведя баланс, либо вы уже написали данную команду! **')
@client.command()
async def халява(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    with open(filename, mode='r') as ff:
        json_data = json.load(ff)
    if str(author.id) in json_data[0] and str(author.id) not in ограничение2:
        ограничение2.append(str(author.id))
        summary5 = json_data[0][str(author.id)]+random.randint(1000,10000)
        if summary5<=1000000000000:
            with open(filename, mode='r') as ff:
                json_data = json.load(ff)
                with open(filename, mode='w') as f:
                    json_data[0][author.id] = summary5
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb = discord.Embed(title='**'+str(author.name)+' получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description=str(summary5) + ' HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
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
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        await asyncio.sleep(86400)
        ограничение2.remove(str(author.id))
    else:
        await ctx.channel.send(' **❌ Вы не можете получить дневной бонус не заведя баланс, либо вы уже написали данную команду! **')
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
            @tasks.loop(hours=24.0)
            async def start1():
                with open(filename, mode='r') as ff:
                    json_data = json.load(ff)
                if str(author.id) in json_data[4]:
                    сумма2=json_data[0][str(author.id)]+random.randint(1,json_data[2][name])
                    if сумма2<=1000000000000:
                        with open(filename, mode='r') as ff:
                            json_data = json.load(ff)
                            with open(filename, mode='w') as f:
                                json_data[0][author.id]=сумма2
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                    else:
                        with open(filename, mode='r') as ff:
                            json_data = json.load(ff)
                            with open(filename, mode='w') as f:
                                json_data[0][author.id]=1000000000000
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
            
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
            emb = discord.Embed(title='**'+str(author.name)+' женится**', colour=discord.Color.dark_green(), description= '**' + str(author.name) + ' предложил поженится <@' + str(member.name)+ '>\n' + 'У <@' + str(member.name)+ '> 30 секунд нажать на реакцию ниже!**')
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
    '⏰Магистр':500000,
    '🎶Меломан':35000,
    '🏮Premium pass [shop]':100000,
    '🔔VIP [shop]':300000,
    '🤙Low':35000,
    'DJ [shop]':300000
}
магазин2={
    500000:'⏰Магистр',
    35000:'🎶Меломан',
    100000:'🏮Premium pass [shop]',
    300000:'🔔VIP [shop]',
    35000:'🤙Low',
    300000:'DJ [shop]'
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
                await ctx.channel.send(f'**Вы успешно приобрели {name1} ✅**')
            else:
                await ctx.channel.send('**❌ У вас недостаточно средств для покупки роли под названием ' + str(магазин1[name1]) + '**!**' + '**')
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
участники=[]
winners_count=0
@client.command()
@commands.has_permissions(administrator=True)
async def рулетка(ctx,timename=None,winners=int(),name=None,chan_id=int(),role0=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if name!=None:
        if chan_id!=0 and chan_id>0:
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1):
                                        while time1!=0:                              
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)                                   
                                    await printer(time1)
                                else:
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1):
                                        while time1!=0:                              
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1                                   
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
                                else:
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1): 
                                        while time1!=0:                             
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
                                else:
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1):
                                        while time1!=0:                              
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2) 
                                    await printer(time1)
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
                                    async def printer(time1):
                                        while time1!=0:                              
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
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
                                    async def printer(time1):    
                                        while time1!=0:                          
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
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
                                async def printer(time1): 
                                    while time1!=0:    
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)            
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:     
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)            
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2) 
                                await printer(time1)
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
                                async def printer(time1): 
                                    while time1!=0:    
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)            
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:     
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)            
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:     
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)            
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2) 
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:     
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)            
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} секунд
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:
                                async def printer(time1):    
                                    while time1!=0:                      
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} минут
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:
                                async def printer(time1): 
                                    while time1!=0:                         
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} часов
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:
                                async def printer(time1):   
                                    while time1!=0:                       
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} дней
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:
                                async def printer(time1):
                                    while time1!=0:                          
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} недель
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:
                                async def printer(time1): 
                                    while time1!=0:                         
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} месяцев
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:                               
                                async def printer(time1):
                                    while time1!=0:                          
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                        
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} секунд
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            async def printer(time1):
                                while time1!=0:               
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1                           
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} минут
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            async def printer(time1):
                                while time1!=0:               
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1                           
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} часов
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            async def printer(time1):
                                while time1!=0:               
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1                            
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} дней
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            async def printer(time1):
                                while time1!=0:               
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1                                                    
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} недель
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            async def printer(time1):
                                while time1!=0:               
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1                            
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {int(i)} месяцев
                            Составил - {author.mention}
                            ''')
                            message3 = await ctx.channel.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            async def printer(time1):
                                while time1!=0:               
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1                            
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')    
    else:
        if chan_id!=0 and chan_id>0:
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1):
                                        while time1!=0:                                   
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1                                    
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
                                else:
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1):  
                                        while time1!=0:                                 
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1                                   
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
                                else:
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1):
                                        while time1!=0:                                   
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1                                    
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
                                else:
                                    await ctx.channel.send(f'Роли под айди {role0} нет')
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
                                role = discord.utils.get(ctx.guild.roles, id=role0)
                                if role in ctx.guild.roles:
                                    async def printer(time1):  
                                        while time1!=0:                                 
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1                                    
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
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
                                    async def printer(time1):
                                        while time1!=0:                                   
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1                                    
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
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
                                    async def printer(time1):
                                        while time1!=0:                                   
                                            @client.event
                                            async def on_raw_reaction_add(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    if payload.user_id == 682484467272908809:
                                                        return
                                                    elif role in member.roles:
                                                        участники.append(member.mention)
                                                    else:
                                                        await message3.remove_reaction(emoji1,member)
                                            @client.event
                                            async def on_raw_reaction_remove(payload):
                                                if payload.message_id == message3.id:
                                                    channel = client.get_channel(payload.channel_id)
                                                    message = await channel.fetch_message(payload.message_id)
                                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                    участники.remove(member.mention)
                                                    await message3.remove_reaction(emoji1,member)
                                            await asyncio.sleep(1.0)
                                            time1-=1                                   
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                    await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:                 
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                                
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:                  
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                                
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1): 
                                    while time1!=0:                 
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                                
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:                  
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                              
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:                  
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                               
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2) 
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:                  
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                else:
                                                    участники.append(member.mention)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                              
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)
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
                                async def printer(time1):
                                    while time1!=0:                            
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                               
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)   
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
                                async def printer(time1):
                                    while time1!=0:                            
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                              
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)  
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
                                async def printer(time1):
                                    while time1!=0:                            
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                              
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1) 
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
                                async def printer(time1):
                                    while time1!=0:                            
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1                              
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)   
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
                                async def printer(time1):
                                    while time1!=0:                            
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                await printer(time1)    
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
                                async def printer(time1):
                                    while time1!=0:                            
                                        @client.event
                                        async def on_raw_reaction_add(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                if payload.user_id == 682484467272908809:
                                                    return
                                                elif role in member.roles:
                                                    участники.append(member.mention)
                                                else:
                                                    await message3.remove_reaction(emoji1,member)
                                        @client.event
                                        async def on_raw_reaction_remove(payload):
                                            if payload.message_id == message3.id:
                                                channel = client.get_channel(payload.channel_id)
                                                message = await channel.fetch_message(payload.message_id)
                                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                                участники.remove(member.mention)
                                                await message3.remove_reaction(emoji1,member)
                                        await asyncio.sleep(1.0)
                                        time1-=1
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)   
                                await printer(time1) 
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
                            async def printer(time1):
                                while time1!=0:                 
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            async def printer(time1):
                                while time1!=0:                 
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            async def printer(time1): 
                                while time1!=0:                
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            async def printer(time1): 
                                while time1!=0:                
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2) 
                            await printer(time1)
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
                            async def printer(time1): 
                                while time1!=0:                
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                            await printer(time1)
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
                            async def printer(time1):
                                while time1!=0:                 
                                    @client.event
                                    async def on_raw_reaction_add(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            if payload.user_id == 682484467272908809:
                                                return
                                            else:
                                                участники.append(member.mention)
                                    @client.event
                                    async def on_raw_reaction_remove(payload):
                                        if payload.message_id == message3.id:
                                            channel = client.get_channel(payload.channel_id)
                                            message = await channel.fetch_message(payload.message_id)
                                            member = discord.utils.get(message.guild.members, id=payload.user_id)
                                            участники.remove(member.mention)
                                            await message3.remove_reaction(emoji1,member)
                                    await asyncio.sleep(1.0)
                                    time1-=1
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)                            
                            await printer(time1)
                        else:
                            await ctx.send(f'**❌ {author.mention} вы не ввели один из аргументов (сек,мин,ч,д,нед,мес).**')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
@client.command()
@commands.has_role(675709876504100872)
async def рерол(ctx):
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
                    await member.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)} секунд\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)} секунд')
                    await ctx.channel.send(embed=emb0)
                    await asyncio.sleep(int(time1))
                    await member.remove_roles(role)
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
                    time1+=i*60
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    await member.add_roles(role)
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(time1)//60} минут\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(time1)//60} минут\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(time1)//60} минут')
                    await ctx.channel.send(embed=emb0)
                    await asyncio.sleep(int(time1))
                    await member.remove_roles(role)
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
            elif results01==['ч']:
                time1=''
                for i in results11:
                    time1+=i*3600
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    await member.add_roles(role)
                    i = ''
                    for lol in results11:
                        i+=lol
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(i)} часов\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(i)} часов\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(i)} часов')
                    await ctx.channel.send(embed=emb0)
                    await asyncio.sleep(int(time1))
                    await member.remove_roles(role)
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
            elif results01==['д']:
                time1=''
                for i in results11:
                    time1+=i*86400
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    await member.add_roles(role)
                    i = ''
                    for lol in results11:
                        i+=lol
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(i)} дней\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(i)} дней\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(i)} дней')
                    await ctx.channel.send(embed=emb0)
                    await asyncio.sleep(int(time1))
                    await member.remove_roles(role)
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
            elif results00==['нед']:
                time1=''
                for i in results11:
                    time1+=i*604800
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    await member.add_roles(role)
                    i = ''
                    for lol in results11:
                        i+=lol
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(i)} недель\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(i)} недель\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(i)} недель')
                    await ctx.channel.send(embed=emb0)
                    await asyncio.sleep(int(time1))
                    await member.remove_roles(role)
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
            elif results00==['мес']:
                time1=''
                for i in results11:
                    time1+=i*2419200
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    await member.add_roles(role)
                    i = ''
                    for lol in results11:
                        i+=lol
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(i)} месяцев\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(i)} месяцев\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'✅ {member.name} замутили на {int(i)} месяцев')
                    await ctx.channel.send(embed=emb0)
                    await asyncio.sleep(int(time1))
                    await member.remove_roles(role)
                    emb2 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    emb2.set_author(name=author.name,icon_url=author.avatar_url)
                    emb3 = discord.Embed(colour=discord.Color.green(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Действие:** Анмут\n**Причина:** Автоматический анмут')
                    await ctx.channel.send(embed=emb2)
                    await member.send(embed=emb3)
                else:
                    await ctx.send(f'{author.mention} вы не можете опять замутить уже замученного человека')
            elif results00==['лет']:
                time1=''
                for i in results11:
                    time1+=i*29030400
                role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
                member = discord.utils.get(ctx.guild.members,id=mem_id)
                if role not in member.roles:
                    await member.add_roles(role)
                    i = ''
                    for lol in results11:
                        i+=lol
                    emb0 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Юзер:** {member.name} ({member.id})\n**Действие:** Мут\n**Длительность:**{int(i)} лет\n**Причина:** {reason}')
                    emb0.set_author(name=author.name,icon_url=author.avatar_url)
                    emb1 = discord.Embed(colour=discord.Color.red(),description=
                    f'**Сервер:** {ctx.guild.name}\n**Автор:** {author.mention}\n**Длительность:**{int(i)} лет\n**Причина:** {reason}')
                    await member.send(embed=emb1)
                    await ctx.channel.send(f'**✅ {member.name} замутили на {int(i)} лет.**')
                    await ctx.channel.send(embed=emb0)
                    await asyncio.sleep(int(time1))
                    await member.remove_roles(role)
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
        await member.send(f'**✅ {member.name} вас размутил(-а) {author.name}**')
        await ctx.channel.send(f'**✅ {author.name} вы размутили {member.name}**')
    else:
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
        f'**Сервер:** H✨ppyCommunity\n**Юзер:** {member.name} \n**Действие:** Бан\n**Причина:** {reason}\n**Аппеляция:** http://happycommunity.xyz/bans.php')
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
async def очисть(ctx,mem_id=int(),number=5):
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
async def правила(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='**Правила крестики-нолики**', colour=discord.Color.red(), description='Игра на 2 игрока, один играет за крестик, другой за нолик, \nпобеду можно засчитать только при вертикальном , горизонтальном или диагональном пересечении 3 одинаковых единиц')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_image(url='https://i.absurdopedia.net/thumb/c/ca/XO3.png/300px-XO3.png')
    emb.set_thumbnail(url='https://2.bp.blogspot.com/-EdTXGeagmLU/VK8XQP_TspI/AAAAAAAAB9o/lqnJLY7PlCQ/s1600/%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%B8%D0%BA-%D0%BD%D0%BE%D0%BB%D0%B8%D0%BA.jpg')
    await ctx.send(embed=emb)
@client.command()
@commands.has_role(702847035153317918)
async def новости(ctx, channelid=int(), *, new):
    await ctx.channel.purge(limit=1)
    channel1=discord.utils.get(client.get_all_channels(), id=channelid)
    emb = discord.Embed(title='**Новости**', colour=discord.Color.red(), description='**' + str(new) + '**')
    emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
    emb.set_thumbnail(url=ctx.guild.icon_url)
    emb.set_footer(text='Администрация ХК©', icon_url=emb.Empty)
    await channel1.send('@everyone')
    await channel1.send(embed=emb)
@client.command()
@commands.has_role(702847035153317918)
async def новправила(ctx):
    await ctx.channel.purge(limit=1)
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
```
''')
    await channel1.send('__**Правила -HappyCommunity-**__')
    await channel1.send(embed=emb1)
@client.command()
@commands.has_role(655752102148177941)
async def сказать(ctx, channelid=int(), *, arg):
    await ctx.channel.purge(limit=1)
    channel=discord.utils.get(client.get_all_channels(), id=channelid)
    await channel.send(arg)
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
    emb = discord.Embed(title='', colour=discord.Color.purple(), description='🐍 - Лесная возня\n\n🤔 - Угадай-ка\n\n🤠 - Крестики-нолики')
    channel222=discord.utils.get(ctx.guild.channels,id=661255191051501568)
    message1 = await channel222.send(embed=emb)
    emoji1 = '🐍'
    emoji2 = '🤔'
    emoji3 = '🤠'
    emoji4 = '👍'
    emoji5 = '📰'
    await message1.add_reaction(emoji1)
    await message1.add_reaction(emoji2)
    await message1.add_reaction(emoji3)
    role00 = discord.utils.get(ctx.guild.roles,id=692671316532265030)
    emb2 = discord.Embed(title='📰**Для ивентов!**', colour=discord.Color.purple(), description=
    f'''
    **Чтобы не отвлекать людей, которые не хотят участвовать в ивентах. Мы 
    сделали вот такую штучку. Нажмите на реакцию и вы будете получать пинг 
    на ивент, а если не хотите, тогда не нажимайте. В ивентах различные призы.
    Также и рулетки.**


    **Нажмите, чтобы получить роль -** {role00.mention}
    ''')
    emb2.set_footer(text='Администрация ХК',icon_url=ctx.guild.icon_url)
    channel111=discord.utils.get(ctx.guild.channels,id=655085980201648168)
    message2 = await channel111.send(embed=emb2)
    await message2.add_reaction(emoji4)
    emb3 = discord.Embed(title='**Новости**',colour=discord.Color.dark_blue(),description='**Для того, чтобы получить эту роль, нажмите на реакцию, тем самым вы будете получать оповещания о наборах и о самом главном в новостях!**')
    emb3.set_footer(text='Администрация ХК',icon_url=ctx.guild.icon_url)
    channel333=discord.utils.get(ctx.guild.channels,id=655085980201648168)
    message3 = await channel333.send(embed=emb3)
    await message3.add_reaction(emoji5)
    @client.event
    async def on_raw_reaction_add(payload):
        if payload.message_id == message1.id:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            emoji=str(payload.emoji)
            role = discord.utils.get(message.guild.roles, id=ROLES[emoji])
            if payload.user_id == 682484467272908809:
                return
            else:
                await member.add_roles(role)
        elif payload.message_id == message2.id:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            emoji=str(payload.emoji)
            role = discord.utils.get(message.guild.roles, id=ROLES2[emoji])
            if payload.user_id == 682484467272908809:
                return
            else:
                await member.add_roles(role)
        elif payload.message_id == message3.id:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            emoji=str(payload.emoji)
            role = discord.utils.get(message.guild.roles, id=ROLES3[emoji])
            if payload.user_id == 682484467272908809:
                return
            else:
                await member.add_roles(role)
    @client.event
    async def on_raw_reaction_remove(payload):
        if payload.message_id == message1.id:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            emoji=str(payload.emoji)
            role = discord.utils.get(message.guild.roles, id=ROLES[emoji])
            await member.remove_roles(role)        
        elif payload.message_id == message2.id:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            emoji=str(payload.emoji)
            role = discord.utils.get(message.guild.roles, id=ROLES2[emoji])
            if payload.user_id == 682484467272908809:
                return
            else:
                await member.remove_roles(role)
        elif payload.message_id == message3.id:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            emoji=str(payload.emoji)
            role = discord.utils.get(message.guild.roles, id=ROLES3[emoji])
            if payload.user_id == 682484467272908809:
                return
            else:
                await member.remove_roles(role)
client.run('NjgyNDg0NDY3MjcyOTA4ODA5.Xqkuqw.Ave_PhAsUq9OmOniDKen99B1JPo')
