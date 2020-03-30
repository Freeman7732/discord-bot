import discord
import random
import time
import typing
import os
from collections import OrderedDict
from discord.ext import commands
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
    emb = discord.Embed(title='Помощь по командам')
    emb.add_field(name='{}помощь'.format(PREFIX), value='Помощь')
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
    emb.add_field(name='{}создатьбаланс'.format(PREFIX), value='Создать/обнулить свой баланс')
    emb.add_field(name='{}баланс'.format(PREFIX), value='Посмотреть баланс человека(В том числе себя)')
    emb.add_field(name='{}дать'.format(PREFIX), value='Дать денег человеку')
    emb.add_field(name='{}addmoney'.format(PREFIX), value='Дать денег из пустоты(Доступно администратору)')
    emb.add_field(name='{}казино'.format(PREFIX), value='Поставить деньги на казино(Шанс - 12,5%)')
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

@client.event
async def on_message(message):
    await client.process_commands(message)
    author=message.author.name
    msg = message.content.lower()
    if msg in guess:
        await message.channel.send('{} - первый победитель'.format(author))
        guess.remove(msg)
        await message.channel.send('Данная загадка теперь удалена из списка')
    if author in economy and message.channel.id == 692459364149100645 and economy[author]!=1000000000000:
        summary3 = economy[author]+3
        economy[author] = summary3

@client.command()
async def создатьбаланс(ctx):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    economy[author.name] = 0
    emb = discord.Embed(title='**Создал баланс** ' + str(author.name), colour=discord.Color.dark_green(), description='Вы обнулили/создали себе баланс')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
    emb.set_footer(text='Balance©', icon_url=emb.Empty)
    await ctx.channel.send(embed=emb)

@client.command()
async def баланс(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    if member.name in economy:
        emb = discord.Embed(title='**Баланс** ' + str(member.name), colour=discord.Color.dark_green(), description=str(economy[member.name]) + ' HC coins')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
        emb.set_footer(text='Balance©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('Вы не можете проверить баланс человека не создавшего его')

@client.command()
async def дать(ctx,member:discord.Member,number=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if member.name in economy and economy[author.name] != 0 and member != author and economy[member.name]!=1000000000000:
        summary = economy[member.name]+number
        summary1 = economy[author.name]-number
        economy[member.name] = summary
        economy[author.name] = summary1
        emb = discord.Embed(title='**Дал баланс** ' + str(member.name), colour=discord.Color.dark_green(), description=str(summary) + ' HC coins - новый баланс данного человека')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
        emb.set_footer(text='Balance©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('Вы не можете дать денег самому себе/человеку не создавшему баланс, либо у вас нулевой баланс, либо баланс человека слишком велик')

@client.command()
@commands.has_permissions(administrator=True)
async def addmoney(ctx,member:discord.Member,number=int()):
    await ctx.channel.purge(limit=1)
    if member.name in economy and economy[member.name]!=1000000000000:
        summary = economy[member.name]+number
        economy[member.name] = summary
        emb = discord.Embed(title='**Дал баланс** ' + str(member.name), colour=discord.Color.dark_green(), description=str(summary) + ' HC coins - новый баланс данного человека')
        emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
        emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
        emb.set_footer(text='Balance©', icon_url=emb.Empty)
        await ctx.channel.send(embed=emb)
    else:
        await ctx.channel.send('Вы не можете дать денег человеку не создавшему баланс либо баланс человека слишком велик')


@client.command()
async def казино(ctx,number=int()):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if economy[author.name]!=0:
        summary1 = economy[author.name]-number
        economy[author.name] = summary1
        await ctx.channel.send('Ждите прокрутку барабана')
        time.sleep(5)
        if random.randint(1,8) == 4:
            twice=number*2
            summary2 = economy[author.name]+twice
            economy[author.name] = summary2
            emb = discord.Embed(title='**Выйграл казино** ' + str(author.name), colour=discord.Color.dark_green(), description=str(twice) + ' HC coins')
            emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
            emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
            emb.set_footer(text='Casino©', icon_url=emb.Empty)
            await ctx.channel.send(embed=emb)
        else:
            await ctx.channel.send(str(author.mention) + ' Вы теряете свои средства')
    else:
        await ctx.channel.send('Вы не можете играть в казино с нулевым балансом')

@client.command()
async def лидеры(ctx):
    await ctx.channel.purge(limit=1)
    sorted_economy = sorted(economy.items(), key=lambda x: -x[1])
    for i in sorted_economy:
        await ctx.channel.send(str(i[0]) + ':' + str(i[1]))

without_mean=('привет','как дела','что делать','бот не работает')

@client.command()
async def багрепорт(ctx,member:discord.Member,*,arg):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if member.id == 275246622022303754:
        if arg.lower() not in without_mean:
            emb = discord.Embed(title='**Был обнаружен баг**', colour=discord.Color.red(), description=str(author.name) + ' Отправил вам репорт о баге - ' + '**' + str(arg) + '**')
            emb.set_author(name='H😄ppyCommunity', icon_url=emb.Empty)
            emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
            emb.set_footer(text='BugReporter©', icon_url=emb.Empty)
            await member.send(embed=emb)
        else:
            await ctx.channel.send(str(author.mention) + ' - не пытайтесь отправить бессмысленный репорт')
    elif member.id == 499233697690550273:
        if arg.lower() not in without_mean:
            emb = discord.Embed(title='**Был обнаружен баг**', colour=discord.Color.red(), description=str(author.name) + ' Отправил вам репорт о баге - ' + '**' + str(arg) + '**')
            emb.set_author(name='H😄ppyCommunity', icon_url=emb.Empty)
            emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
            emb.set_footer(text='BugReporter©', icon_url=emb.Empty)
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
    emb.set_thumbnail(url='https://cdn.discordapp.com/attachments/655072472336564224/691365777781293126/232323.png')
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
