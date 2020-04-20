import discord
import random
import time
import typing
import os
import re
import threading
from discord.ext import commands,tasks
import asyncio
PREFIX = ':'
client = commands.Bot(command_prefix=PREFIX)
client.remove_command('help')
@client.event
async def on_ready():
    print('BOT launched')
    await client.change_presence(status=discord.Status.online, activity=discord.Game(':помощь'))
@client.command()
async def помощь(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='**Помощь по разделам**',colour=discord.Color.red(),description=
    '''
    ┍━━━━╝🔶️╚━━━━┑
    Узнать подробнее об экономике:
    ➥ *экономика
    
    Узнать подробнее об лвлах:
    ➥ :лвлы

    Узнать подробнее об модераторских командах:
    ➥ :мод

    Узнать подробнее о других командах:
    ➥ :команды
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
    emb.add_field(name='{}рулетка(time),(winners_count),[name],[channel_id],[role_id]'.format(PREFIX), value='Сделать рулетку,(Доступно администрации)')
    emb.add_field(name='{}экстрзав(winners_count)'.format(PREFIX), value='Экстренно завершить рулетку(Доступно администратору)')
    await ctx.send(embed=emb)
@client.command()
@commands.has_role(655752102148177941)
async def мод(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по модераторским командам',colour=discord.Color.blue())
    emb.add_field(name='{}мут(@member),(time),[reason]'.format(PREFIX), value='Замутить человека')
    emb.add_field(name='{}анмут(@member)'.format(PREFIX), value='Размутить человека')
    emb.add_field(name='{}варн(@member),[reason]'.format(PREFIX), value='Предупредить человека')
    emb.add_field(name='{}подозрение(@member),[reason]'.format(PREFIX), value='Добавить в подозреваемые человека')
    emb.add_field(name='{}очисть(number)'.format(PREFIX), value='Очистить чат')
    emb.add_field(name='{}бан(@member)(reason)'.format(PREFIX), value='забанить человека')
    emb.add_field(name='{}новправила'.format(PREFIX), value='новые правила(Доступно администратору)')
    await ctx.send(embed=emb)
@client.command()
async def лвлы(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по экономике',colour=discord.Color.purple())
    emb.add_field(name='{}лвлы'.format(PREFIX), value='Помощь по лвлам')
    emb.add_field(name='{}ранг(@member)'.format(PREFIX), value='Посмотреть лвл человека(В том числе и себя)')
    emb.add_field(name='{}лидеры'.format(PREFIX), value='Посмотреть лидеров по лвлу')
    emb.add_field(name='{}перезапустить_лвлы'.format(PREFIX), value='Перезапуск системы лвлов(Доступно администрации)')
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
                    await channel.send(str(member.name) + ' - играющий за крестик')
                elif random.choice(NUM)==2 and len(player2)<1:
                    player2.append(member)
                    await channel.send(str(member.name) + ' - играющий за нолик')
    @client.event
    async def on_raw_reaction_remove(payload):
        if payload.message_id == id12:
            channel = client.get_channel(payload.channel_id)
            message = await channel.fetch_message(payload.message_id)
            member = discord.utils.get(message.guild.members, id=payload.user_id)
            if member in player1:
                await channel.send(str(player1) + ' - играющий за крестик удалён')
                player1.remove(member)
            elif member in player2:
                await channel.send(str(player2) + ' - играющий за нолик удалён')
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
                await ctx.channel.send('Ошибка ' + TheBoard[move] + ' - здесь')
                await ctx.channel.send('Поменяйте ваш ход')
                break
            TheBoard[move] = turn
            emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
            '|' + TheBoard['topL'] + '|' + TheBoard['topM'] + '|' + TheBoard['topR']+ '|\n' +
            '|' + TheBoard['midL'] + '|' + TheBoard['midM'] + '|' + TheBoard['midR']+ '|\n' +
            '|' + TheBoard['lowL'] + '|' + TheBoard['lowM'] + '|' + TheBoard['lowR']+ '|')
            await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('Вы не первый игрок')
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
                await ctx.channel.send('Ошибка ' + TheBoard[move] + ' - здесь')
                await ctx.channel.send('Поменяйте ваш ход')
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
        await ctx.channel.send('Вы не второй игрок')
@client.command()
@commands.has_role(686912849041424385)
async def завершить(ctx):
    await ctx.channel.purge(limit=1)
    if len(player1)==1 and len(player2)==1:
        for i in player1:
            player1.remove(i)
        for i2 in player2:
            player2.remove(i2)
        await ctx.channel.send('Играющие удалены!')
        TheBoard['topL'] = ' '
        TheBoard['topM'] = ' '
        TheBoard['topR'] = ' '
        TheBoard['midL'] = ' '
        TheBoard['midM'] = ' '
        TheBoard['midR'] = ' '
        TheBoard['lowL'] = ' '
        TheBoard['lowM'] = ' '
        TheBoard['lowR'] = ' '
        await ctx.channel.send('Ячейки очищены')
    else:
        await ctx.channel.send('Слишком мало игроков для стирания списка')
warnings=[]
leveling1={} #экспи
leveling2={} #лвлы
limit=[]
@client.event
async def on_message(message):
    await client.process_commands(message)
    author=message.author
    msg = message.content.lower()
    if msg in guess and message.channel.id == 670335107617390678:
        await message.channel.send('{} - первый победитель'.format(author))
        guess.remove(msg)
        await message.channel.send('Данная загадка теперь удалена из списка')
    if message.channel.id == 692459364149100645 and author.name not in limit:
        if author.name in leveling1 and author.name in leveling2 and leveling2[author.name]!=100 and leveling1[author.name]!=55100:
            limit.append(author.name)
            result = leveling1[author.name]+random.randint(15,25)
            exp = 5*leveling2[author.name]**2+50*leveling2[author.name]+100
            if leveling1[author.name]>=exp:
                leveling2[author.name]+=1
                leveling1[author.name]=0
                emb = discord.Embed(title='**Поздравляю**', colour=discord.Color.dark_green(), description=f'**Поздравляю, __{author.name}__, ты смог достичь {leveling2[author.name]} лвл**')
                emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                emb.set_thumbnail(url=message.guild.icon_url)
                emb.set_footer(text='An Levi©', icon_url=emb.Empty)
                await author.send(embed=emb)
                if leveling2[author.name]==1:
                    role = discord.utils.get(message.guild.roles,id=673215840174211081)
                    await author.add_roles(role)
                elif leveling2[author.name]==5:
                    role1 = discord.utils.get(message.guild.roles,id=673215840174211081)
                    await author.remove_roles(role1)
                    role2 = discord.utils.get(message.guild.roles,id=655071265048231938)
                    await author.add_roles(role2)
                elif leveling2[author.name]==10:
                    role2 = discord.utils.get(message.guild.roles,id=655071258563837993)
                    await author.add_roles(role2)
                elif leveling2[author.name]==15:
                    role1 = discord.utils.get(message.guild.roles,id=655071258563837993)
                    await author.remove_roles(role1)
                    role2 = discord.utils.get(message.guild.roles,id=655071258236551171)
                    await author.add_roles(role2)
                elif leveling2[author.name]==20:
                    role1 = discord.utils.get(message.guild.roles,id=655071258236551171)
                    await author.remove_roles(role1)
                    role2 = discord.utils.get(message.guild.roles,id=655071254516072488)
                    await author.add_roles(role2)
                elif leveling2[author.name]==30:
                    role1 = discord.utils.get(message.guild.roles,id=655071254516072488)
                    await author.remove_roles(role1)
                    role2 = discord.utils.get(message.guild.roles,id=673217046129147925)
                    await author.add_roles(role2)
            leveling1[author.name]=result
            await asyncio.sleep(60)
            limit.remove(author.name)
        elif author.name not in leveling1 and author.name not in leveling2:
            leveling1[author.name]=0
            leveling2[author.name]=0
        else:
            return
    results1 = re.findall(r'discord\.gg\/[a-zA-z0-9]+', msg)
    if len(results1)==0:
        return
    else:
        if len(results1)>0:
            await message.channel.purge(limit=1)
            await message.channel.send(f'{author.mention} запрещено использовать invite links!')
            warnings.append(author.name)
            if warnings.count(author.name)==2:
                role = discord.utils.get(message.guild.roles,id=655356144965124096)
                await author.add_roles(role)
                await author.send(f'{author.mention} вас замутили на 1 час')
                await asyncio.sleep(3600)
                await author.remove_roles(role)
                for i in warnings:
                    warnings.remove(i.name)
            else:
                return
@client.command()
async def ранг(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if member.name in leveling1 and member.name in leveling2:
        exp = 5*leveling2[author.name]**2+50*leveling2[author.name]+100
        emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'{author.name} лвл - {leveling2[author.name]}, {leveling1[author.name]}/{exp}')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='An Levi©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        leveling1[author.name]=0
        leveling2[author.name]=0
@client.command()
async def лидеры(ctx):
    await ctx.channel.purge(limit=1)
    sorted_lvls = sorted(leveling2.items(), key=lambda x: -x[1])
    emb = discord.Embed(title='**Ranks**', colour=discord.Color.red(), description=
    f'''
    **{sorted_lvls[0]} Лвл**
    **{sorted_lvls[1]} Лвл**
    **{sorted_lvls[2]} Лвл**
    **{sorted_lvls[3]} Лвл**
    **{sorted_lvls[4]} Лвл**
    **{sorted_lvls[5]} Лвл**
    **{sorted_lvls[6]} Лвл**
    **{sorted_lvls[7]} Лвл**
    **{sorted_lvls[8]} Лвл**
    **{sorted_lvls[9]} Лвл**
    ''')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_thumbnail(url=ctx.guild.icon_url)
    emb.set_footer(text='An Levi©', icon_url=emb.Empty)
@client.command()
async def перезапустить_лвлы(ctx):
    await ctx.channel.purge(limit=1)
    leveling1.clear()
    leveling2.clear()
    limit.clear()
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
                    emb.set_footer(text='An Levi©', icon_url=emb.Empty)
                    await member.send(embed=emb)
                else:
                    await ctx.channel.send(str(author.mention) + ' - не пытайтесь отправить бессмысленный репорт')
    else:
        await ctx.channel.send(f'{author.mention} - не пытайтесь отправить бессмысленный репорт')
@client.command()
async def репорт(ctx,*,arg):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if arg!=None:
        for member in ctx.guild.members:
            role = discord.utils.get(ctx.guild.roles,id=655752102148177941)
            if role in member.roles:
                emb = discord.Embed(title='**Репорт**', colour=discord.Color.red(), description=f'{author.mention} Отправил вам репорт о человеке - **{arg}**')
                emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='An Levi©', icon_url=emb.Empty)
                await member.send(embed=emb)
            else:
                return
    else:
        await ctx.channel.send(f'{author.mention} - не пытайтесь отправить бессмысленный репорт')
участники=[]
@client.command()
@commands.has_permissions(administrator=True)
async def рулетка(ctx,time1=int(),winners=int(),name=None,chan_id=int(),role0=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if name!=None:
        if chan_id!=0 and chan_id>0:
            if role0!=0 and role0>0:
                if time1!=0 and time1>0:
                    if winners!=0 and winners>0:
                        emoji1 = '👌'
                        channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
                        if channel1 in ctx.guild.channels:
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {time1} секунд
                            Составил - {author.mention}
                            ''')
                            message3 = await channel1.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:
                                @tasks.loop(seconds=1,count=time1)
                                async def timer():
                                    if int(time.time())==time1:
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                        участники.clear()                              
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
                            else:
                                await ctx.channel.send(f'Роли под айди {role0} нет')
                        else:
                            await ctx.channel.send(f'Канала под айди {chan_id} нет')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
            else:
                emoji1 = '👌'
                channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
                if channel1 in ctx.guild.channels:
                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                    f'''
                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                    Время до окончания - {time1} секунд
                    Составил - {author.mention}
                    ''')
                    message3 = await channel1.send(embed=emb)
                    await message3.add_reaction(emoji1)
                    @tasks.loop(seconds=1,count=time1)
                    async def timer():
                        if int(time.time())==time1:
                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                            f'''
                            {random.sample(участники, winners)}
                            ''')
                            await channel1.send(embed=emb2)
                            участники.clear()                 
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
                else:
                    await ctx.channel.send(f'Канала под айди {chan_id} нет')
        else:
            if role0!=0 and role0>0:
                if time1!=0 and time1>0:
                    if winners!=0 and winners>0:
                        emoji1 = '👌'
                        emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                        f'''
                        Нажмите реакцию {emoji1} ниже, чтобы участвовать
                        Время до окончания - {time1} секунд
                        Составил - {author.mention}
                        ''')
                        message3 = await ctx.channel.send(embed=emb)
                        await message3.add_reaction(emoji1)
                        role = discord.utils.get(ctx.guild.roles, id=role0)
                        if role in ctx.guild.roles:
                            @tasks.loop(seconds=1,count=time1)
                            async def timer():
                                if int(time.time())==time1:
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                    участники.clear()                          
                            @client.event
                            async def on_raw_reaction_add(payload):
                                if payload.message_id == message3.id:
                                    channel = client.get_channel(payload.channel_id)
                                    message = await channel.fetch_message(payload.message_id)
                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                    if payload.user_id == 682484467272908809:
                                        return
                                    elif role in member.roles:
                                        участники.append(member.name)
                                    else:
                                        await message3.remove_reaction(emoji1,member)
                            @client.event
                            async def on_raw_reaction_remove(payload):
                                if payload.message_id == message3.id:
                                    channel = client.get_channel(payload.channel_id)
                                    message = await channel.fetch_message(payload.message_id)
                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                    участники.remove(member.name)
                        else:
                            await ctx.channel.send(f'Роли под айди {role0} нет')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
            else:
                if time1!=0 and time1>0:
                    if winners!=0 and winners>0:
                        emoji1 = '👌'
                        emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                        f'''
                        Нажмите реакцию {emoji1} ниже, чтобы участвовать
                        Время до окончания - {time1} секунд
                        Составил - {author.mention}
                        ''')
                        message3 = await ctx.channel.send(embed=emb)
                        await message3.add_reaction(emoji1)
                        @tasks.loop(seconds=1,count=time1)
                        async def timer():
                            if int(time.time())==time1:
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                                участники.clear()                        
                        @client.event
                        async def on_raw_reaction_add(payload):
                            if payload.message_id == message3.id:
                                channel = client.get_channel(payload.channel_id)
                                message = await channel.fetch_message(payload.message_id)
                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                if payload.user_id == 682484467272908809:
                                    return
                                else:
                                    участники.append(member.name)
                        @client.event
                        async def on_raw_reaction_remove(payload):
                            if payload.message_id == message3.id:
                                channel = client.get_channel(payload.channel_id)
                                message = await channel.fetch_message(payload.message_id)
                                member = discord.utils.get(message.guild.members, id=payload.user_id)
                                участники.remove(member.name)
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')    
    else:
        if chan_id!=0 and chan_id>0:
            if role0!=0 and role0>0:
                if time1!=0 and time1>0:
                    if winners!=0 and winners>0:
                        emoji1 = '👌'
                        channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
                        if channel1 in ctx.guild.channels:
                            emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                            f'''
                            Нажмите реакцию {emoji1} ниже, чтобы участвовать
                            Время до окончания - {time1} секунд
                            Составил - {author.mention}
                            ''')
                            message3 = await channel1.send(embed=emb)
                            await message3.add_reaction(emoji1)
                            role = discord.utils.get(ctx.guild.roles, id=role0)
                            if role in ctx.guild.roles:
                                @tasks.loop(seconds=1,count=time1)
                                async def timer():
                                    if int(time.time())==time1:
                                        emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                        f'''
                                        {random.sample(участники, winners)}
                                        ''')
                                        await channel1.send(embed=emb2)
                                        участники.clear()                                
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
                            else:
                                await ctx.channel.send(f'Роли под айди {role0} нет')
                        else:
                            await ctx.channel.send(f'Канала под айди {chan_id} нет')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
            else:
                emoji1 = '👌'
                channel1 = discord.utils.get(client.get_all_channels(), id=chan_id)
                if channel1 in ctx.guild.channels:
                    emb = discord.Embed(title=f'**{name}**',colour=discord.Color.dark_purple(),description=
                    f'''
                    Нажмите реакцию {emoji1} ниже, чтобы участвовать
                    Время до окончания - {time1} секунд
                    Составил - {author.mention}
                    ''')
                    message3 = await channel1.send(embed=emb)
                    await message3.add_reaction(emoji1)
                    @tasks.loop(seconds=1,count=time1)
                    async def timer():
                        if int(time.time())==time1:
                            emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                            f'''
                            {random.sample(участники, winners)}
                            ''')
                            await channel1.send(embed=emb2)
                            участники.clear()                    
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
                else:
                    await ctx.channel.send(f'Канала под айди {chan_id} нет')
        else:
            if role0!=0 and role0>0:
                if time1!=0 and time1>0:
                    if winners!=0 and winners>0: 
                        emoji1 = '👌'
                        emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                        f'''
                        Нажмите реакцию {emoji1} ниже, чтобы участвовать
                        Время до окончания - {time1} секунд
                        Составил - {author.mention}
                        ''')
                        message3 = await ctx.channel.send(embed=emb)
                        await message3.add_reaction(emoji1)
                        role = discord.utils.get(ctx.guild.roles, id=role0)
                        if role in ctx.guild.roles:
                            @tasks.loop(seconds=1,count=time1)
                            async def timer():
                                if int(time.time())==time1:
                                    emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                    f'''
                                    {random.sample(участники, winners)}
                                    ''')
                                    await channel1.send(embed=emb2)
                                    участники.clear()                            
                            @client.event
                            async def on_raw_reaction_add(payload):
                                if payload.message_id == message3.id:
                                    channel = client.get_channel(payload.channel_id)
                                    message = await channel.fetch_message(payload.message_id)
                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                    if payload.user_id == 682484467272908809:
                                        return
                                    elif role in member.roles:
                                        участники.append(member.name)
                                    else:
                                        await message3.remove_reaction(emoji1,member)
                            @client.event
                            async def on_raw_reaction_remove(payload):
                                if payload.message_id == message3.id:
                                    channel = client.get_channel(payload.channel_id)
                                    message = await channel.fetch_message(payload.message_id)
                                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                                    участники.remove(member.name)
                        else:
                            await ctx.channel.send(f'Роли под айди {role0} нет')
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')       
            else:
                if time1!=0 and time1>0:
                    if winners!=0 and winners>0:     
                        emoji1 = '👌'
                        emb = discord.Embed(title=f'',colour=discord.Color.dark_purple(),description=
                        f'''
                        Нажмите реакцию {emoji1} ниже, чтобы участвовать
                        Время до окончания - {time1} секунд
                        Составил - {author.mention}
                        ''')
                        message3 = await ctx.channel.send(embed=emb)
                        await message3.add_reaction(emoji1)
                        @tasks.loop(seconds=1,count=time1)
                        async def timer():
                            if int(time.time())==time1:
                                emb2 = discord.Embed(title='**Победители**', colour=discord.Color.red(),description=
                                f'''
                                {random.sample(участники, winners)}
                                ''')
                                await channel1.send(embed=emb2)
                                участники.clear()                        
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
                    else:
                        await ctx.channel.send(f'Нельзя установить кол-во победителей на {winners}')
                else:
                    await ctx.channel.send(f'Нельзя установить таймер на {time1} секунд')
@client.command()
@commands.has_role(655752102148177941)
async def мут(ctx,member:discord.Member,time2=int(),*,reason=None):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if reason==None:
        role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
        if role not in member.roles:
            await member.add_roles(role)
            await member.send(f'{author.name} замутил(-а) вас на {time2} секунд, без причины')
            await ctx.channel.send(f'{author.name} вы замутили {member.name} на {time2} секунд, без причины')
            await asyncio.sleep(time2)
            await member.remove_roles(role)
        else:
            return
    else:
        role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
        if role not in member.roles:
            await member.add_roles(role)
            await member.send(f'{author.name} замутил(-а) вас на {time2} секунд, по причине {reason}')
            await ctx.channel.send(f'{author.name} вы замутили {member.name} на {time2} секунд, по причине {reason}')
            await asyncio.sleep(time2)
            await member.remove_roles(role)
        else:
            return
@client.command()
@commands.has_role(655752102148177941)
async def анмут(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    role = discord.utils.get(ctx.guild.roles, id=655356144965124096)
    if role in member.roles:
        await member.remove_roles(role)
        await member.send(f'{member.name} вас размутил(-а) {author.name}')
        await ctx.channel.send(f'{author.name} вы размутили {member.name}')
    else:
        await ctx.channel.send(f'{author.name} у {member.name} нету роли Muted')
@client.command()
@commands.has_role(655752102148177941)
async def подозрение(ctx,member:discord.Member,*,reason=None):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    role = discord.utils.get(ctx.guild.roles, id=689169082100220046)
    if role not in member.roles:
        if reason!=None:
            await member.add_roles(role)
            await member.send(f'{member.name} вас добавил(-а) в подозреваемые {author.name} по причине {reason}')
            await ctx.channel.send(f'{author.name} вы добавил(-а) в подозреваемые {member.name} по причине {reason}')
        else:
            await member.add_roles(role)
            await member.send(f'{member.name} вас добавил в подозреваемые {author.name} без причины')
            await ctx.channel.send(f'{author.name} вы добавили в подозреваемые {member.name} без причины')
    else:
        await ctx.channel.send(f'{author.name} у {member.name} уже есть в подозреваемых')
@client.command()
@commands.has_role(655752102148177941)
async def варн(ctx,member:discord.Member,*,reason=None):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if reason!=None:
        await member.send(f'{member.name} вас предупредил(-a) {author.name} по причине {reason}')
        await ctx.channel.send(f'{author.name} вы предупредили {member.name} по причине {reason}')
    else:
        await member.send(f'{member.name} вас предупредил(-a) {author.name} без причины')
        await ctx.channel.send(f'{author.name} вы предупредили {member.name} без причины')
@client.command()
@commands.has_role(655752102148177941)
async def бан(ctx,member: discord.Member,*,reason='без причины'):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    await member.send(f'{member.name} вас забанил(-a) {author.name} по причине {reason}')
    await member.ban(reason=reason,delete_message_days=0)
    await ctx.channel.send(f'{author.name} вы кикнули {member.name} по причине {reason}')
@client.command()
@commands.has_role(655752102148177941)
async def очисть(ctx,number=5):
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
@commands.has_permissions(administrator=True)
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
@commands.has_permissions(administrator=True)
async def новправила(ctx,*, rule):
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
    
    [-][Сылки только по разрешению ,сылки на игры можно.]
    [13][Запрещено выдавать себя за представителя администрации,если таковым Вы им не являетесь.]
    [14][Запрещено попрошайничать.]
    [15][Запрещено заказывать музыку в чате для общения]  
    [16][СПОНСОРАМ запрещено удалять сообщения без причины!]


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
@client.command()
@commands.has_permissions(administrator=True)
async def reaction_checker(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='', colour=discord.Color.purple(), description='🐍 - Лесная возня\n\n🤔 - Угадай-ка\n\n🤠 - Крестики-нолики')
    message1 = await ctx.channel.send(embed=emb)
    emoji1 = '🐍'
    emoji2 = '🤔'
    emoji3 = '🤠'
    emoji4 = '👍'
    await message1.add_reaction(emoji1)
    await message1.add_reaction(emoji2)
    await message1.add_reaction(emoji3)
    emb2 = discord.Embed(title='📰**Для ивентов!**', colour=discord.Color.purple(), description=
    '''
    **Чтобы не отвлекать людей, которые не хотят участвовать в ивентах. Мы 
    сделали вот такую штучку. Нажмите на реакцию и вы будете получать пинг 
    на ивент, а если не хотите, тогда не нажимайте. В ивентах различные призы.
    Также и рулетки.**


    **Нажмите, чтобы получить роль -** @Events
    ''')
    emb2.set_footer(text='Администрация ХК',icon_url=ctx.guild.icon_url)
    message2 = await ctx.channel.send(embed=emb2)
    await message2.add_reaction(emoji4)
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
token = os.environ.get('BOT_TOKEN')
client.run(token)
