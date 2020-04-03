import discord
import random
import time
import typing
import os
from threading import Timer
from discord.ext import commands,tasks
import asyncio
PREFIX = '>'

client = commands.Bot(command_prefix=PREFIX)
client.remove_command('help')

@client.event

async def on_ready():
    print('BOT launched')
    await client.change_presence(status=discord.Status.online, activity=discord.Game('>помощь'))

@client.command(pass_context = True)
async def помощь(ctx):
    #Помощь
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='**Помощь по разделам**', colour=discord.Color.dark_red(), description='''
┍━━━━╝🔶️╚━━━━┑
Узнать подробнее об экономике:
➥ >экономика

Узнать подробнее о других командах:
➥ >команды
┕━━━━╗🔶️️╔━━━━┙
''')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_thumbnail(url=ctx.guild.icon_url)
    emb.set_footer(text='An Levi©', icon_url=emb.Empty)

@client.command(pass_context = True)
async def экономика(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по экономике')
    emb.add_field(name='{}создатьбаланс'.format(PREFIX), value='Создать/обнулить свой баланс')
    emb.add_field(name='{}баланс'.format(PREFIX), value='Посмотреть баланс человека(В том числе себя)')
    emb.add_field(name='{}дать'.format(PREFIX), value='Дать денег человеку')
    emb.add_field(name='{}addmoney'.format(PREFIX), value='Дать денег из пустоты(Доступно администрации)')
    emb.add_field(name='{}казино'.format(PREFIX), value='Поставить деньги на казино(удвоить деньги - шанс - 12,5%)')
    emb.add_field(name='{}лидеры'.format(PREFIX), value='Узнать лидеров баланса')
    emb.add_field(name='{}брак'.format(PREFIX), value='Предложить поженится человеку')
    emb.add_field(name='{}работать'.format(PREFIX), value='Получить прибыль(Ждать 6 часов)')
    emb.add_field(name='{}халява'.format(PREFIX), value='Получить дневной бонус(Ждать 24 часа)')
    emb.add_field(name='{}магазин'.format(PREFIX), value='Список ролей магазина')
    emb.add_field(name='{}shopadd'.format(PREFIX), value='Добавить в магазин роль(Доступно администрации)')
    emb.add_field(name='{}shopdel'.format(PREFIX), value='Удалить магазин(Доступно администратору)')
    emb.add_field(name='{}купить'.format(PREFIX), value='Приобрести роль')
    emb.add_field(name='{}профиль'.format(PREFIX), value='Получить сведенья о своем профиле')
    emb.add_field(name='{}развод'.format(PREFIX), value='Развестись')
    emb.add_field(name='{}бизнесadd'.format(PREFIX), value='Добавить бизнес(Доступно администрации)')
    emb.add_field(name='{}бизнесы'.format(PREFIX), value='Посмотреть список бизнесов')
    emb.add_field(name='{}приобрести'.format(PREFIX), value='Купить бизнес')
    emb.add_field(name='{}продать'.format(PREFIX), value='Продать бизнес')
    await ctx.send(embed=emb)

@client.command(pass_context = True)
async def команды(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по основным командам')
    emb.add_field(name='{}помощь'.format(PREFIX), value='Помощь по разделам')
    emb.add_field(name='{}экономика'.format(PREFIX), value='Помощь по экономике')
    emb.add_field(name='{}правила'.format(PREFIX), value='Правила игры крестики-нолики')
    emb.add_field(name='{}одиночнаяфраза'.format(PREFIX), value='Поставить фразу как загадку(Доступно ведущему)')
    emb.add_field(name='{}многослов'.format(PREFIX), value='Поставить слова как загадки(Доступно ведущему)')
    emb.add_field(name='{}очиститьзагадки'.format(PREFIX), value='Очистить список полностью(Доступно ведущему)')
    emb.add_field(name='{}очиститьмногослов'.format(PREFIX), value='Удалить одно слово из списка(Доступно ведущему)')
    emb.add_field(name='{}очиститьфразу'.format(PREFIX), value='Удалить фразу из списка(Доступно ведущему)')
    emb.add_field(name='{}начать'.format(PREFIX), value='Запустить набор в игру крестики-нолики(Доступно ведущему)')
    emb.add_field(name='{}завершить'.format(PREFIX), value='Очистить игру, только при полном кол-ве участников и только после победы одного(Доступно ведущему)')
    emb.add_field(name='{}ходкрестик + location'.format(PREFIX), value='Запустить набор в игру крестики-нолики(Доступно играющему за крестик)')
    emb.add_field(name='{}ходнолик + location'.format(PREFIX), value='Запустить набор в игру крестики-нолики(Доступно играющему за нолик)')
    await ctx.send(embed=emb)

#Угадайка
guess = []
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def одиночнаяфраза(ctx, *, arg):
    await ctx.channel.purge(limit=1)
    if len(guess)<15:
        guess.append(arg.lower())
        await ctx.channel.send(str(list(guess)) + ' - ваши текущие загадки')
    else:
        await ctx.channel.send('Слишком много загадок!')
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def многослов(ctx, *args):
    for arg in args:
        if len(guess)<15:
            guess.append(arg.lower())
            await ctx.channel.send(str(list(guess)) + ' - ваши текущие загадки')
        else:
            await ctx.channel.send('Слишком много загадок!')
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def очиститьзагадки(ctx):
    await ctx.channel.purge(limit=1)
    for i in guess:
        guess.remove(i)
    await ctx.channel.send('Список успешно стёрт')
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def очиститьмногослов(ctx, *args):
    await ctx.channel.purge(limit=1)
    for arg in args:
        if arg.lower() in guess:
            guess.remove(arg.lower())
            await ctx.channel.send('Вы успешно удалили {}'.format(arg.lower()))
        else:
            await ctx.channel.send('Данная загадка вне списка')
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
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

@client.command()
@commands.has_role('👱🏿Ведущий "Крестики-нолики"')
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
@commands.has_role('👱🏿Ведущий "Крестики-нолики"')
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

economy={}
marry1={}

@client.event
async def on_message(message):
    await client.process_commands(message)
    author=message.author.name
    msg = message.content.lower()
    if msg in guess and message.channel.id == 670335107617390678:
        await message.channel.send('{} - первый победитель'.format(author))
        guess.remove(msg)
        await message.channel.send('Данная загадка теперь удалена из списка')
    if author.name in economy and message.channel.id == 692459364149100645 and economy[author.name]!=1000000000000:
        summary3 = economy[author.name]+3
        if summary3<=1000000000000:
            economy[author.name] = summary3
        else:
            economy[author.name] = 1000000000000

@client.command()
async def создатьбаланс(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    economy[author.name] = 0
    marry1[author.name] = None
    emb = discord.Embed(title='**Баланс** ' + str(author.name), colour=discord.Color.dark_green(), description='Вы обнулили/создали себе баланс')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_thumbnail(url=ctx.guild.icon_url)
    emb.set_footer(text='An Levi©', icon_url=emb.Empty)
    await ctx.channel.send(embed=emb)

@client.command()
async def баланс(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    if member.name in economy:
        emb = discord.Embed(title='**Баланс** ' + str(member.name), colour=discord.Color.dark_green(), description=str(economy[member.name]) + ' HC coins')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='An Levi©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('Вы не можете проверить баланс человека не создавшего его')

@client.command()
async def дать(ctx,member:discord.Member,number=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    summa0=number+economy[member.name]
    if member.name in economy and member != author and economy[member.name]!=1000000000000 and summa0!=1000000000001 and number<=economy[author.name]:
        summary = economy[member.name]+number
        summary1 = economy[author.name]-number
        economy[member.name] = summary
        economy[author.name] = summary1
        emb = discord.Embed(title='**' + str(author.name) + ' отдал деньги ' + str(member.name) + '**', colour=discord.Color.dark_green(), description=str(summary) + ' HC coins - новый баланс данного человека')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='An Levi©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('Вы не можете дать денег самому себе/человеку не создавшему баланс, либо баланс человека слишком велик, либо вы пытаетесь дать денег выше лимита, либо вы пытаетесь дать денег больше чем у тебя есть')

@client.command()
@commands.has_permissions(administrator=True)
async def addmoney(ctx,member:discord.Member,number=int()):
    await ctx.channel.purge(limit=1)
    summa0=number+economy[member.name]
    if member.name in economy and economy[member.name]!=1000000000000 and summa0!=1000000000001:
        summary = economy[member.name]+number
        economy[member.name] = summary
        emb = discord.Embed(title='**' + str(ctx.message.author.name) + ' добавил деньги ' + str(member.name) + '**', colour=discord.Color.dark_green(), description=str(summary) + ' HC coins - новый баланс данного человека')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url=ctx.guild.icon_url)
        emb.set_footer(text='An Levi©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('Вы не можете дать денег человеку не создавшему баланс либо баланс человека слишком велик, либо вы пытаетесь дать денег выше лимита')


@client.command()
async def казино(ctx,number=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author.name in economy and number<=6000000000 and number<=economy[author.name]:
        summary1 = economy[author.name]-number
        economy[author.name] = summary1
        if random.randint(1,8) == 4:
            twice=number*2
            summary2 = economy[author.name]+twice
            if summary2<=1000000000000:
                economy[author.name] = summary2
                emb = discord.Embed(title='**'+str(author.name) + ' выйграл(-a) казино', colour=discord.Color.dark_green(), description=str(twice) + ' HC coins')
                emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='An Levi©', icon_url=emb.Empty)
                await ctx.channel.send(embed=emb)
            else:
                economy[author.name] = 1000000000000
                emb = discord.Embed(title='**'+str(author.name) + ' выйграл(-a) казино', colour=discord.Color.dark_green(), description='1000000000000 HC coins')
                emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='An Levi©', icon_url=emb.Empty)
                await ctx.channel.send(embed=emb)
        else:
            await ctx.channel.send(str(author.mention) + ' Вы теряете свои средства')
    else:
        await ctx.channel.send('Вы не можете играть в казино со ставкой выше вашего баланса, либо у вас ставка выше чем половина максимального баланса, либо вы не завели баланс')

ограничение=[]
ограничение2=[]
@client.command()
async def работать(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author.name in economy and author.name not in ограничение:
        ограничение.append(author.name)
        summary4 = economy[author.name]+random.randint(100,1000)
        await ctx.channel.send(str(author.mention) + ' жди, через 6 часов будет прибыль')
        asyncio.sleep(21600)
        if summary4<=1000000000000:
            economy[author.name] = summary4
            emb = discord.Embed(title='**'+str(author.name) + ' заработал(-a)**', colour=discord.Color.dark_green(), description=str(summary4) + ' HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
            ограничение.remove(author.name)
        else:
            economy[author.name] = 1000000000000
            emb = discord.Embed(title='**'+str(author.name) + ' заработал(-a)**', colour=discord.Color.dark_green(), description='1000000000000 HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
            ограничение.remove(author.name)
    else:
        await ctx.channel.send('Вы не можете работать не заведя баланс, либо вы уже написали данную команду')

@client.command()
async def халява(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author.name in economy and author.name not in ограничение2:
        ограничение2.append(author.name)
        summary5 = economy[author.name]+random.randint(1000,10000)
        await ctx.channel.send(str(author.mention) + ' жди, через 24 часа будет прибыль')
        asyncio.sleep(86400)
        if summary5<=1000000000000:
            economy[author.name] = summary5
            emb = discord.Embed(title='**'+str(author.name)+' получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description=str(summary5) + ' HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
            ограничение2.remove(author.name)
        else:
            economy[author.name] = 1000000000000
            emb = discord.Embed(title='**'+str(author.name)+' получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description='1000000000000 HC coins - новый баланс данного человека')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
            ограничение2.remove(author.name)
    else:
        await ctx.channel.send('Вы не можете получить дневной бонус не заведя баланс, либо вы уже написали данную команду')

@tasks.loop(hours=24)
async def start(ctx):
    await ctx.channel.purge(limit=1)
    for member in ctx.guild.members:
        if member.name in economy:
            role1 = discord.utils.get(ctx.guild.roles, id=655071265048231938)
            role2 = discord.utils.get(ctx.guild.roles, id=655071258563837993)
            role3 = discord.utils.get(ctx.guild.roles, id=655071258236551171)
            role4 = discord.utils.get(ctx.guild.roles, id=655071254516072488)
            role5 = discord.utils.get(ctx.guild.roles, id=673217046129147925)
            if role1 in member.roles:
                summa = economy[member.name]+500
                if summa<=1000000000000:
                    economy[member.name] = summa               
                else:
                    economy[member.name] = 1000000000000                   
            elif role2 in member.roles:
                summaa = economy[member.name]+1000
                if summaa<=1000000000000:
                    economy[member.name] = summaa                    
                else:
                    economy[member.name] = 1000000000000                    
            elif role3 in member.roles:
                summab = economy[member.name]+2000
                if summab<=1000000000000:
                    economy[member.name] = summab
                else:
                    economy[member.name] = 1000000000000
            elif role4 in member.roles:
                summac = economy[member.name]+3000
                if summac<=1000000000000:
                    economy[member.name] = summac
                else:
                    economy[member.name] = 1000000000000
            elif role5 in member.roles:
                summad = economy[member.name]+3750
                if summad<=1000000000000:
                    economy[member.name] = summad
                else:
                    economy[member.name] = 1000000000000
            else:
                return
        else:
            return

бизнесы1={}
прибыль1={}
авторы1={}
@client.command()
@commands.has_permissions(administrator=True)
async def бизнесadd(ctx,name=None,income=int(),price=int()):
    await ctx.channel.purge(limit=1)
    if name!=None and income!=0 and price!=0:
        бизнесы1[name] = income
        прибыль1[name] = price
        await ctx.channel.send(str(ctx.message.author.mention) + ' добавил бизнес под названием ' + str(name) + ' с прибылью ' + str(income) + ' c ценой ' + str(price))
    else:
        await ctx.channel.send('Вы не можете добавить бизнес под названием '+str(name)+' с прибылью '+str(income)+' c ценой '+str(price))

@client.command()
async def бизнесы(ctx):
    await ctx.channel.purge(limit=1)
    sorted_business = sorted(прибыль1.items(), key=lambda v: v)
    for i1 in sorted_business:
        await ctx.channel.send('╋━━━━━━◥◣◆◢◤━━━━━━━╋\n'+'**'+str(i1[0])+'**' + ' - ' + '**'+str(i1[1])+'HC coins**\n'+'╋━━━━━━◥◣◆◢◤━━━━━━━╋')

@client.command()
async def приобрести(ctx,name=None):
    author = ctx.message.author
    if name!=None:
        if author.name in economy and economy[author.name]>=прибыль1[name] and author.name not in авторы1:
            авторы1[author.name]=name
            сумма=economy[author.name]-прибыль1[name]
            economy[author.name]=сумма
            @tasks.loop(hours=24)
            async def вашбизнес(ctx,name=name,income=бизнесы1[name]):
                if author.name in авторы1:
                    сумма2=economy[author.name]+бизнесы1[name]
                    if сумма2<=1000000000000:
                        economy[author.name]=сумма2
                    else:
                        economy[author.name]=1000000000000
                else:
                    return
        else:
            await ctx.channel.send('Вы не завели баланс, либо у вас недостаточно средств, либо у вас уже есть бизнес')
    else:
        await ctx.channel.send('Вы не можете приобрести бизнес под названием '+str(name))

@client.command()
async def продать(ctx,name=None):
    author = ctx.message.author
    if name!=None:
        if author.name in авторы1 and author.name in economy:
            авторы1[author.name]=None
            сумма3=прибыль1[name]//3
            economy[author.name]=сумма3
            await ctx.channel.send(str(author.mention)+' вернул '+str(сумма3)+' HC coins')
        else:
            await ctx.channel.send('Вы не завели баланс, либо у вас нет бизнеса')
    else:
        await ctx.channel.send('Вы не можете продать бизнес под названием '+str(name))

@client.command()
async def лидеры(ctx):
    await ctx.channel.purge(limit=1)
    sorted_economy = sorted(economy.items(), key=lambda x: -x[1])
    for i in sorted_economy:
        await ctx.channel.send('**'+str(i[0])+'**' + ':' + '**'+str(i[1])+'HC coins**')

without_mean=('привет','как дела','что делать','бот не работает')

@client.command()
async def брак(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author.name in economy and member.name in economy:
        if economy[author.name]>=2000 and economy[member.name]>=2000 and marry1[author.name]==None and marry1[member.name]==None:
            emb = discord.Embed(title='**'+str(author.name)+' женится**', colour=discord.Color.dark_green(), description=str(author.name) + ' предложил поженится ' + str(member.name)+ '\n' + 'У ' + str(member.name)+ ' 30 секунд нажать на реакцию ниже')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            message2 = await ctx.channel.send(embed=emb)
            emoji = '✅'
            id2 = message2.id
            await message2.add_reaction(emoji)
            summa1 = economy[author.name]-2000
            summa2 = economy[member.name]-2000
            def TiMer():
                marry1[author.name]=None
            t1 = Timer(30.0,TiMer)
            t1.start()
            @client.event
            async def on_raw_reaction_add(payload):
                if payload.message_id == id2:
                    channel = client.get_channel(payload.channel_id)
                    message = await channel.fetch_message(payload.message_id)
                    member = discord.utils.get(message.guild.members, id=payload.user_id)
                    if payload.user_id == 682484467272908809:
                        return
                    elif payload.user_id == member.id:
                        t1.cancel()
                        await ctx.channel.send('Таймер приостановлен')
                        economy[author.name] = summa1
                        economy[member.name] = summa2
                        marry1[author.name]=member.name
                        marry1[member.name]=author.name
                        await ctx.channel.send('Вы успешно поженились')
        else:
            await ctx.channel.send('Вы не можете подать брак с балансом ниже 2к HC coin-ов, либо тот кому вы предлагаете имеет баланс ниже 2к HC coin-ов(Либо кто-то из вас уже женат)')
    else:
        await ctx.channel.send('У одного из вас не создан баланс')

@client.command()
async def развод(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author.namw in marry1 and marry1[author.name]!=None:
        await ctx.channel.send('**'+str(author.name) + ' успешно развёлся с ' + str(marry1[author.name])+'**')
        marry1[author.name]=None
    else:
        await ctx.channel.send('Вы не женаты')

магазин1={}

@client.command()
async def магазин(ctx):
    await ctx.channel.purge(limit=1)
    sorted_shop = sorted(магазин1.items(), key=lambda v: v)
    for i1 in sorted_shop:
        await ctx.channel.send('╋━━━━━━◥◣◆◢◤━━━━━━━╋\n'+'**'+str(i1[0])+'**' + ' - ' + '**'+str(i1[1])+'HC coins**\n'+'╋━━━━━━◥◣◆◢◤━━━━━━━╋')

@client.command()
@commands.has_permissions(administrator=True)
async def shopadd(ctx,name=None,price=int()):
    await ctx.channel.purge(limit=1)
    if name == None and price==0:
        await ctx.channel.send('Вы не можете добавить роль под названием '+str(name)+' с ценой '+str(price))
    else:
        магазин1[name]=price
        await ctx.channel.send(str(ctx.message.author.mention) + ' добавил в магазин роль ' + str(name) + ' с ценой ' + str(price))

@client.command()
@commands.has_permissions(administrator=True)
async def shopdel(ctx):
    await ctx.channel.purge(limit=1)
    магазин1.clear()
    await ctx.channel.send('Вы успешно очистили магазин')

@client.command()
async def купить(ctx,name1=None):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author.name in economy:
        if name1 in магазин1:
            if economy[author.name]>=магазин1[name1]:
                summary6 = economy[author.name]-магазин1[name1]
                economy[author.name] = summary6
                role=discord.utils.get(ctx.message.guild.roles,name=name1)
                await author.add_roles(role)
                await ctx.channel.send('Вы успешно приобрели ' + str(магазин1[name1]))
            else:
                await ctx.channel.send('У вас недостаточно средств для покупки роли под названием ' + str(магазин1[name1]))
        else:
            await ctx.channel.send('Такой роли нет')
    else:
        await ctx.channel.send('Вы не можете купить роль не заведя баланс')

@client.command()
async def профиль(ctx):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    emb = discord.Embed(title='**Профиль** ' + str(author.name), colour=discord.Color.dark_green(), description='Состояние: ' + str(economy[author.name]) + ' HC coins\n' + 'Семейное положение: ' + str(author.name) + ' женат на ' + str(marry1[author.name]))
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_thumbnail(url=ctx.guild.icon_url)
    emb.set_footer(text='An Levi©', icon_url=emb.Empty)
    await ctx.channel.send(embed=emb)

@client.command()
async def багрепорт(ctx,member:discord.Member,*,arg):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if member.id == 275246622022303754:
        if arg.lower() not in without_mean:
            emb = discord.Embed(title='**Был обнаружен баг**', colour=discord.Color.red(), description=str(author.name) + ' Отправил вам репорт о баге - ' + '**' + str(arg) + '**')
            emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await member.send(embed=emb)
        else:
            await ctx.channel.send(str(author.mention) + ' - не пытайтесь отправить бессмысленный репорт')
    elif member.id == 499233697690550273:
        if arg.lower() not in without_mean:
            emb = discord.Embed(title='**Был обнаружен баг**', colour=discord.Color.red(), description=str(author.name) + ' Отправил вам репорт о баге - ' + '**' + str(arg) + '**')
            emb.set_author(name=ctx.guild.name, icon_url=emb.Empty)
            emb.set_thumbnail(url=ctx.guild.icon_url)
            emb.set_footer(text='An Levi©', icon_url=emb.Empty)
            await member.send(embed=emb)
        else:
            await ctx.channel.send(str(author.mention) + ' - не пытайтесь отправить бессмысленный репорт')
            

@client.command()
async def правила(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='**Правила крестики-нолики**', colour=discord.Color.red(), description='Игра на 2 игрока, один играет за крестик, другой за нолик, \nпобеду можно засчитать только при вертикальном , горизонтальном или диагональном пересечении 3 одинаковых единиц')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_image(url='https://i.absurdopedia.net/thumb/c/ca/XO3.png/300px-XO3.png')
    emb.set_thumbnail(url='https://2.bp.blogspot.com/-EdTXGeagmLU/VK8XQP_TspI/AAAAAAAAB9o/lqnJLY7PlCQ/s1600/%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%B8%D0%BA-%D0%BD%D0%BE%D0%BB%D0%B8%D0%BA.jpg')
    await ctx.send(embed=emb)

@client.command(pass_context = True)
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
@commands.has_role('Staff')
async def сказать(ctx, channelid=int(), *, arg):
    await ctx.channel.purge(limit=1)
    channel=discord.utils.get(client.get_all_channels(), id=channelid)
    await channel.send(arg)

ROLES={
    '🐍':661254521393250363,
    '🤔':670337311602638914,
    '🤠':690187973878349899
}
@client.command()
@commands.has_permissions(administrator=True)
async def reaction_checker(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='', colour=discord.Color.purple(), description='🐍 - Лесная возня\n\n🤔 - Угадай-ка\n\n🤠 - Крестики-нолики')
    message = await ctx.channel.send(embed=emb)
    emoji1 = '🐍'
    emoji2 = '🤔'
    emoji3 = '🤠'
    await message.add_reaction(emoji1)
    await message.add_reaction(emoji2)
    await message.add_reaction(emoji3)

NUM=(1,2)
@client.event
async def on_raw_reaction_add(payload):
    if payload.channel_id == 661255191051501568:
        channel = client.get_channel(payload.channel_id)
        message = await channel.fetch_message(payload.message_id)
        member = discord.utils.get(message.guild.members, id=payload.user_id)
        emoji=str(payload.emoji)
        role = discord.utils.get(message.guild.roles, id=ROLES[emoji])
        if payload.user_id == 682484467272908809:
            return
        else:
            await member.add_roles(role)

            
@client.event
async def on_raw_reaction_remove(payload):
    if payload.channel_id == 661255191051501568:
        channel = client.get_channel(payload.channel_id)
        message = await channel.fetch_message(payload.message_id)
        member = discord.utils.get(message.guild.members, id=payload.user_id)
        emoji=str(payload.emoji)
        role = discord.utils.get(message.guild.roles, id=ROLES[emoji])
        await member.remove_roles(role)


token = os.environ.get('BOT_TOKEN')
client.run(token)
