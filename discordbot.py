import discord
import random
import time
import typing
import config
import os
from threading import Timer
from discord.ext import commands
PREFIX = 'a'

client = commands.Bot(command_prefix=PREFIX)
client.remove_command('help')

@client.event

async def on_ready():
    print('BOT launched')
    await client.change_presence(status=discord.Status.online, activity=discord.Game('ahelp'))

@client.command(pass_context = True)

async def help(ctx):
    #Помощь
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Помощь по командам')
    emb.add_field(name='{}help'.format(PREFIX), value='Помощь')
    emb.add_field(name='{}rules'.format(PREFIX), value='Правила игры мафия')
    emb.add_field(name='{}invite'.format(PREFIX), value='Пригласить бота на сервер')
    await ctx.send(embed=emb)
#Угадайка
guess = []
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def set_guess(ctx, *, arg):
    await ctx.channel.purge(limit=1)
    if len(guess)<15:
        guess.append(arg.lower())
        await ctx.channel.send(str(list(guess)) + ' - ваши текущие загадки')
    else:
        await ctx.channel.send('Слишком много загадок!')
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def clear_guess(ctx):
    await ctx.channel.purge(limit=1)
    for i in guess:
        guess.remove(i)
    await ctx.channel.send('Список успешно стёрт')
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def del_guess(ctx, arg):
    await ctx.channel.purge(limit=1)
    if arg.lower() in guess:
        guess.remove(arg.lower())
        await ctx.channel.send('Вы успешно удалили {}'.format(arg.lower()))
    else:
        await ctx.channel.send('Данная загадка вне списка')

#Крестики-нолики
TheBoard = {'topL':' ', 'topM':' ', 'topR':' ',
         'midL':' ', 'midM':' ', 'midR':' ',
         'lowL':' ', 'lowM':' ', 'lowR':' '}
player1=[]
player2=[]


@client.command()
@commands.has_role('👱🏿Ведущий "Крестики-нолики"')
async def enter(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Крестики-нолики', colour=discord.Color.blue())
    emb.add_field(name='Набор игроков (до 2)', value='Сыграем? Кликните эмоцию ниже, чтобы вступить в игру. ✅')
    emoji = '✅'
    message = await ctx.channel.send(embed = emb)
    await message.add_reaction(emoji)
    


@client.command()
async def turnX(ctx,move=None):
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
            await ctx.channel.send(
                '|' + TheBoard['topL'] + '|' + TheBoard['topM'] + '|' + TheBoard['topR'] + '|\n' +
                '|' + TheBoard['midL'] + '|' + TheBoard['midM'] + '|' + TheBoard['midR'] + '|\n' +
                '|' + TheBoard['lowL'] + '|' + TheBoard['lowM'] + '|' + TheBoard['lowR'] + '|')
            if turn == 'X':
                turn = 'O'
            else:
                turn = 'X'
    else:
        await ctx.channel.send('Вы не первый игрок')
@client.command()
async def turnO(ctx,move=None):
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
            await ctx.channel.send(
                '|' + TheBoard['topL'] + '|' + TheBoard['topM'] + '|' + TheBoard['topR'] + '|\n' +
                '|' + TheBoard['midL'] + '|' + TheBoard['midM'] + '|' + TheBoard['midR'] + '|\n' +
                '|' + TheBoard['lowL'] + '|' + TheBoard['lowM'] + '|' + TheBoard['lowR'] + '|')
            if turn == 'O':
                turn = 'X'
            else:
                turn = 'O'
    else:
        await ctx.channe.send('Вы не второй игрок')

@client.command()
@commands.has_role('👱🏿Ведущий "Крестики-нолики"')
async def end(ctx):
    await ctx.channel.purge(limit=1)
    if len(player1)==1 and len(player2)==1:
        for i in player1:
            player1.remove(i)
        for i2 in player2:
            player2.remove(i2)
        await ctx.channel.send('Играющие удалены!')
    else:
        await ctx.channel.send('Слишком мало игроков для стирания списка')

@client.event
async def on_message(message):
    await client.process_commands(message)
    msg = message.content.lower()
    if msg in guess:
        await message.channel.send('{} - первый победитель'.format(message.author.name))
        guess.remove(msg)
        await message.channel.send('Данная загадка теперь удалена из списка')
    

@client.command()
async def rules(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='', colour=discord.Color.red(), description='Тык по ссылке', url='')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_image(url='')
    emb.set_thumbnail(url='')
    await ctx.send(embed=emb)
 

@client.command(pass_context = True)

async def invite(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Invite', colour=discord.Color.blue(), url='https://discordapp.com/api/oauth2/authorize?client_id=682484467272908809&permissions=8&scope=bot')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    await ctx.send(embed=emb)

@client.command(pass_context = True)
@commands.has_permissions(administrator=True)
async def news(ctx, channelid=int(), *, new):
    await ctx.channel.purge(limit=1)
    channel1=discord.utils.get(client.get_all_channels(), id=channelid)
    emb = discord.Embed(title='**Новости**', colour=discord.Color.red(), description=new)
    await channel1.send('@everyone')
    await channel1.send(embed=emb)

@client.command()
@commands.has_role('Staff')
async def say(ctx, channelid=int(), *, arg):
    await ctx.channel.purge(limit=1)
    channel=discord.utils.get(client.get_all_channels(), id=channelid)
    await channel.send(arg)

@client.command()
@commands.has_role('Staff')
async def mute(ctx, member:discord.Member, time1=float(), reason=None):
    await ctx.channel.purge(limit=1)
    role=discord.utils.get(ctx.channel.guild.roles, id=655356144965124096)
    await member.add_roles(role)
    sum = time.time()+time1
    help1 = int(time.time())
    help2 = float(help1)
    sum2 = help2+time1
    await ctx.channel.send(f'Вы замутили {member.mention} до {time.ctime(sum)} по причине {reason}')
    await member.send(f'Вас замутили до {time.ctime(sum)} по причине {reason}')
    gfg = await member.remove_roles(role)
    gfg2 = await ctx.channel.send(f'{member.mention} был размучен')
    t1 = Timer(sum2, gfg, gfg2)
    t1.start()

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
    if payload.channel_id == 689817346847670305:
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
            else:
                await channel.send('Игра заполнена')

            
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
