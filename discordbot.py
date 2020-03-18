import discord
import random
import time
import typing
import config
import os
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
    emb.add_field(name='{}enter'.format(PREFIX), value='Подключиться к игре и получить роль, принимает в аргумент ваше упоминание')
    emb.add_field(name='{}quickenter'.format(PREFIX), value='Подключиться к быстрой игре и получить роль, принимает в аргумент ваше упоминание')
    emb.add_field(name='{}rules'.format(PREFIX), value='Правила игры мафия')
    emb.add_field(name='{}invite'.format(PREFIX), value='Пригласить бота на сервер')
    emb.add_field(name='{}day'.format(PREFIX), value='Установить день, только после ночи и только после действий мафии и комиссара(Доступно ведущему)')
    emb.add_field(name='{}quickday'.format(PREFIX), value='Установить день в быстрой игре, только после ночи и только после действий мафии и комиссара(Доступно ведущему)')
    emb.add_field(name='{}night'.format(PREFIX), value='Установить ночь, только после голосования днём(Доступно ведущему)')
    emb.add_field(name='{}quicknight'.format(PREFIX), value='Установить ночь в быстрой игре, только после голосования днём(Доступно ведущему)')
    emb.add_field(name='{}kill'.format(PREFIX), value='Убить игрока мафией в быстрой игре(Доступно только мафии)')
    emb.add_field(name='{}quickkill'.format(PREFIX), value='Убить игрока мафии(Доступно только мафии)')
    emb.add_field(name='{}unkill'.format(PREFIX), value='Удалить голосование за убийство(Доступно только мафии)')  
    emb.add_field(name='{}define_member'.format(PREFIX), value='Определить роль игрока(Доступно только комиссару)')
    emb.add_field(name='{}define_member2'.format(PREFIX), value='Определить роль игрока быстрой игры(Доступно только комиссару)')
    emb.add_field(name='{}end'.format(PREFIX), value='Окончить игру(Доступно администраторам) принимает в аргумент список участников в формате @Nick#teg')
    emb.add_field(name='{}end2'.format(PREFIX), value='Окончить быструю игру(Доступно администраторам) принимает в аргумент список участников в формате @Nick#teg')
    emb.add_field(name='{}vote_member'.format(PREFIX), value='Проголосовать за арест(Доступно после дня знакомства)')
    emb.add_field(name='{}vote_member2'.format(PREFIX), value='Проголосовать за арест в быстрой игре(Доступно после дня знакомства)')
    emb.add_field(name='{}get_member_list'.format(PREFIX), value='Получить список игроков(Доступно ведущему)')
    emb.add_field(name='{}get_member_list2'.format(PREFIX), value='Получить список игроков быстрой игры(Доступно ведущему)')
    emb.add_field(name='{}get_winner'.format(PREFIX), value='Получить список победителей(Доступно ведущему)')
    emb.add_field(name='{}get_winner2'.format(PREFIX), value='Получить список победителей быстрой игры(Доступно ведущему)')
    emb.add_field(name='{}del_member'.format(PREFIX), value='Удалить игрока из игры(Доступно администраторам) принимает в аргумент участника в формате @Nick#teg')
    emb.add_field(name='{}del_member2'.format(PREFIX), value='Удалить игрока из быстрой игры(Доступно администраторам) принимает в аргумент участника в формате @Nick#teg')
    emb.add_field(name='{}put', value='Зайти в игру заражение и получить роль(Максимум - 5 игроков)')
    emb.add_field(name='{}infect',value='Заразить игрока(Доступно заражённому)')
    emb.add_field(name='{}uninfect',value='Вылечить игрока(Доступно доктору)')
    emb.add_field(name='{}destroy',value='Убить игрока(Доступно военному)')
    emb.add_field(name='{}get_winner3',value='Получить список победителей(Достуно только если заражённых нет либо если доктора и военного нет)')
    await ctx.send(embed=emb)
#Мафия
roles_mafia=('Мафия','Комиссар','Мирный')
recieved=[]
recieved2=[]
mafia=[]
mafia2=[]
commissioner=[]
commissioner2=[]
village=[]
village2=[]
to_kill=[]
to_kill2=[]
time_night=[]
time_night2=[]
time_day=[]
time_day2=[]
limit_use2=[]
limit_use4=[]
vote=[]
vote2=[]
@client.command(pass_context = True)
async def enter( ctx,member:discord.Member):
    #Подключение к игре
    await ctx.channel.purge(limit=1)
    #Удаляет команду
    author=ctx.message.author
    if len(recieved) < 8 and author not in recieved and author == member and author not in recieved2:
        recieved.append(author)
        await ctx.send('{0} добавлен(-а) в игру'.format(author.mention))
        if random.choice(roles_mafia) == 'Мафия' and len(mafia) < 2:
            mafia.append(author)
            channel1=discord.utils.get(client.get_all_channels(), name='🦹mafia1')
            await channel1.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Мафия, никому не раскрывайте её!(Вам открывается доступ к каналу 🦹mafia1)')
        elif random.choice(roles_mafia) == 'Комиссар' and len(commissioner) < 1:
            commissioner.append(author)
            channel2=discord.utils.get(client.get_all_channels(), name='🕵mafia2')
            await channel2.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Комиссар, никому не раскрывайте её!(Вам открывается доступ к каналу 🕵mafia2)')
        elif random.choice(roles_mafia) == 'Мирный' and len(village) < 5:
            village.append(author)
            await ctx.author.send('Ваша роль - Мирный, никому не раскрывайте её!')
    else:
        await ctx.send('{0}, игра заполнена; вы уже подключены; вы упомянули не себя; вы зашли в быструю игру!'.format(author.mention))
    #Регистрирует количество игроков и кол-во повторных заходов

@client.command(pass_context=True)
async def quickenter(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if len(recieved2) < 4 and author not in recieved2 and author == member and author not in recieved:
        recieved2.append(author)
        await ctx.channel.send('{0} добавлен(-а) в быструю игру'.format(author.mention))
        if random.choice(roles_mafia) == 'Мафия' and len(mafia2) < 1:
            mafia2.append(author)
            channel1=discord.utils.get(client.get_all_channels(), name='🦹mafia3')
            await channel1.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Мафия, никому не раскрывайте её!(Вам открывается доступ к каналу 🦹mafia3)')
        elif random.choice(roles_mafia) == 'Комиссар' and len(commissioner2) < 1:
            commissioner2.append(author)
            channel2=discord.utils.get(client.get_all_channels(), name='🕵mafia4')
            await channel2.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Комиссар, никому не раскрывайте её!(Вам открывается доступ к каналу 🕵mafia4)')
        elif random.choice(roles_mafia) == 'Мирный' and len(village2) < 2:
            village2.append(author)
            await ctx.author.send('Ваша роль - Мирный, никому не раскрывайте её!')
    else:
        await ctx.channel.send('Быстрая игра заполнена; вы уже подключены; вы упомянули не себя; вы зашли в медленную игру')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def get_member_list(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved) <= 8:
        await ctx.channel.send(list(recieved))
        await ctx.channel.send('Человек вошло: '+ str(len(recieved)))
        await ctx.channel.send('Учтите, для старта надо 8 человек!')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def get_member_list2(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved2) <= 4:
        await ctx.channel.send(list(recieved2))
        await ctx.channel.send('Человек вошло: '+ str(len(recieved2)))
        await ctx.channel.send('Учтите, для старта надо 4 человека!')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def night(ctx):
    await ctx.channel.purge(limit=1)
    if len(mafia)!=0 and len(village)!=0:
        role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
        for member in recieved:
            for roles in member.roles:
                if roles == role:
                    member.add_roles(role)
        time_night.append('Ночь')
        await ctx.channel.send('Наступает ночь, просыпаются мафия и комиссар')
    else:
        await ctx.channel.send('Мафии 0 или же жителей 0')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def day(ctx):
    await ctx.channel.purge(limit=1)
    if len(mafia)!=0 and len(village)!=0 and len(time_night)==1:
        role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
        for member in recieved:
            for roles in member.roles:
                if roles == role:
                    member.remove_roles(role)
        time_night.remove('Ночь')
        time_day.append('День')
        await ctx.channel.send('Наступает день, время голосования')
    else:
        await ctx.channel.send('Мафии 0 или же жителей 0')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def get_winner(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved)<=3 and len(mafia)==0:
        await ctx.channel.send(list(recieved))
        await ctx.channel.send('Выграли мирные жители')
    elif len(recieved)<=3 and len(mafia)==1:
        await ctx.channel.send(list(village))
        await ctx.channel.send('Выграли мирные жители')
    elif len(recieved)<=3 and len(mafia)==2:
        await ctx.channel.send(list(mafia))
        await ctx.channel.send('Выграли мафиози')
    else:
        await ctx.channel.send('Слишком много или мало игроков для получения победителя')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def quicknight(ctx):
    await ctx.channel.purge(limit=1)
    if len(mafia2)!=0 and len(village2)!=0:
        role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
        for member in recieved2:
            for roles in member.roles:
                if roles == role:
                    member.add_roles(role)
        time_night2.append('Ночь')
        await ctx.channel.send('Наступает ночь, просыпаются мафия и комиссар')
    else:
        await ctx.channel.send('Мафии 0 или же жителей 0')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def quickday(ctx):
    await ctx.channel.purge(limit=1)
    if len(mafia2)!=0 and len(village2)!=0 and len(time_night2)==1:
        role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
        for member in recieved2:
            for roles in member.roles:
                if roles == role:
                    member.remove_roles(role)
        time_night2.remove('Ночь')
        time_day2.append('День')
        await ctx.channel.send('Наступает день, время голосования')
    else:
        await ctx.channel.send('Мафии 0 или же жителей 0')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def get_winner2(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved2)<=2 and len(mafia2)==0:
        await ctx.channel.send('{} - список победителей'.format(list(recieved2)))
        await ctx.channel.send('Выграли мирные жители')
    elif len(recieved2)<=2 and len(mafia2)==1:
        await ctx.channel.send('{} - список победителей'.format(list(mafia2)))
        await ctx.channel.send('Выграли мафиози')
    else:
        await ctx.channel.send('Слишком много или мало игроков для получения победителя')

@client.command(pass_context = True)

async def kill(ctx,member:discord.Member):
    #Голосовать за уб-во(мафия)
    await ctx.channel.purge(limit=1)
    ctx.channel.send('Прежде чем убивать, согласуйтесь!')
    author = ctx.message.author
    if author in mafia and member not in mafia and len(time_night)==1 and len(to_kill)<2 and author in recieved:
        to_kill.append(discord.Member)
        await ctx.channel.send('Вы успешно проголосовали!')
        if to_kill.count(member) == 2 or len(mafia)==1 and to_kill.count(discord.Member)==1:
            recieved.remove(member)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            for rolesm in member.roles:
                    if rolesm == role:
                        await member.remove_roles(role) 
            if member in commissioner:
                commissioner.remove(member)
                for rolesm in member.roles:
                    if rolesm == role:
                        await member.remove_roles(role)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
                await ctx.channel.send('Вы убили комиссара')
            elif member in village:
                village.remove(member)
                await ctx.channel.send('Вы убили мирного')
        else:
            await ctx.channel.send('Голосование не согласовано!')
    else:
        await ctx.send('Такой человек вне игры; вы не мафия; вы голосуете за вашего союзника; ещё не ночь; вы пытаетесь убить ещё людей')

@client.command(pass_context = True)
async def quickkill(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    ctx.channel.send('Прежде чем убивать, согласуйтесь!')
    author = ctx.message.author
    if member in recieved2 and author in mafia2 and member not in mafia2 and len(time_night2)==1 and len(to_kill2)<1 and author in recieved2:
        to_kill2.append(member)
        await ctx.channel.send('Вы успешно проголосовали!')
        if len(to_kill2)==1:
            recieved2.remove(member)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            for rolesm in member.roles:
                    if rolesm == role:
                        await member.remove_roles(role)
            await ctx.channel.send('Вы успешно проголосовали!')
            if member in commissioner2:
                commissioner2.remove(member)
                for rolesm in member.roles:
                    if rolesm == role:
                        await member.remove_roles(role)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia4')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
                await ctx.channel.send('Вы убили комиссара')
            elif member in village2:
                village2.remove(member)
                await ctx.channel.send('Вы убили мирного')
    else:
        await ctx.send('Такой человек вне игры; вы не мафия; вы голосуете за cебя; ещё не ночь; вы пытаетесь убить ещё людей; вы вне игры')

@client.command(pass_context = True)

async def unkill(ctx):
    #Переголосовать за уб-во(мафия)
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if to_kill.count(discord.Member) == 1 and author in mafia and len(time_night)==1 and len(to_kill)==2:
        to_kill.remove([0],[1])
    else:
        await ctx.channel.send('Вы не мафия ;вы всё согласовали; сейчас не ночь')

@client.command(pass_context = True)

async def define_member(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author in commissioner and author in recieved and member in recieved and limit_use2.count(author) < 1 and len(time_night)==1:
        limit_use2.append(author)
        if member in mafia:
            await ctx.channel.send('Это мафия')
        elif member in commissioner:
            await ctx.channel.send('Это комиссар')
        else:
            await ctx.channel.send('Это мирный житель')
    else:
        await ctx.channel.send('Вы не комиссар; такого человека нет; вы пытаетесь проверить более 1 игрока; сейчас не ночь')

@client.command(pass_context = True)
async def define_member2(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author in commissioner2 and author in recieved2 and member in recieved2 and limit_use4.count(author) < 1 and len(time_night2)==1:
        limit_use4.append(author)
        if member in mafia2:
            await ctx.channel.send('Это мафия')
        elif member in commissioner2:
            await ctx.channel.send('Это комиссар')
        else:
            await ctx.channel.send('Это мирный житель')
    else:
        await ctx.channel.send('Вы не комиссар; такого человека нет; вы пытаетесь проверить более 1 игрока; сейчас не ночь')

@client.command(pass_context = True)

async def vote_member(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if author in recieved and member in recieved and len(time_day)==1 and author != member and len(vote) <7 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >= 4:
            if member in recieved:
                recieved.remove(member)
                if member in mafia:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили мафиози')
                elif member in commissioner:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили коммисара')
                elif member in village:
                    village.remove(member)
                    await ctx.channel.send('Вы посадили мирного')
    elif author in recieved and member in recieved and len(time_day)==1 and author != member and len(vote) <6 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=3:
            if member in recieved:
                recieved.remove(member)   
                if member in mafia:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили мафиози')
                elif member in commissioner:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили коммисара')
                elif member in village:
                    village.remove(member)
                    await ctx.channel.send('Вы посадили мирного')
    elif author in recieved and member in recieved and len(time_day)==1 and author != member and len(vote) <5 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=3:
            if member in recieved:
                recieved.remove(member)      
                if member in mafia:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили мафиози')
                elif member in commissioner:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили коммисара')
                elif member in village:
                    village.remove(member)
                    await ctx.channel.send('Вы посадили мирного')
    elif author in recieved and member in recieved and len(time_day)==1 and author != member and len(vote) <4 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=2:
            if member in recieved:
                recieved.remove(member)      
                if member in mafia:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили мафиози')
                elif member in commissioner:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили коммисара')
                elif member in village:
                    village.remove(member)
                    await ctx.channel.send('Вы посадили мирного')
    elif author in recieved and member in recieved and len(time_day)==1 and author != member and len(vote) <3 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=2:
            if member in recieved:
                recieved.remove(member)      
                if member in mafia:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили мафиози')
                elif member in commissioner:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили коммисара')
                elif member in village:
                    village.remove(member)
                    await ctx.channel.send('Вы посадили мирного')
    elif author in recieved and member in recieved and len(time_day)==1 and author != member and len(vote) <2 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=2:
            if member in recieved:
                recieved.remove(member)
                if member in mafia:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили мафиози')
                elif member in commissioner:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили коммисара')
                elif member in village:
                    village.remove(member)
                    await ctx.channel.send('Вы посадили мирного')
    else:
        ctx.channel.send('Вы вне игры; данный игрок вне игры; сейчас нельзя голосовать; нельзя голосовать за себя; недостаточно игроков для голосования; жителей - 0 или комиссаров - 0')

@client.command(pass_context = True)
async def vote_member2(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if author in recieved2 and member in recieved2 and len(time_day2)==1 and author != member and len(vote2) <3 and len(village2) != 0 or len(commissioner2) !=0:
        vote2.append(member)
        if vote2.count(member) >=2:
            if member in recieved2:
                recieved2.remove(member)      
                if member in mafia2:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia3')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили мафиози')
                elif member in commissioner2:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia4')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Вы посадили коммисара')
                elif member in village2:
                    village.remove(member)
                    await ctx.channel.send('Вы посадили мирного')
    else:
        ctx.channel.send('Вы вне игры; данный игрок вне игры; сейчас нельзя голосовать; нельзя голосовать за себя; недостаточно игроков для голосования; жителей - 0 или комиссаров - 0')

@client.command(pass_context = True)
async def unvote(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if author in recieved and member in recieved and len(time_day)==1 and author != member and vote.count(member)<=3 and len(village) != 0 or len(commissioner) !=0:
        vote.remove(member)
        await ctx.channel.send('Согласуйтесь больше!')
    elif author in recieved and member in recieved and len(time_day)==1 and author != member and vote.count(member)<=2 and len(village) != 0 or len(commissioner) !=0:
        vote.remove(member)
        await ctx.channel.send('Согласуйтесь больше!')
    elif author in recieved and member in recieved and len(time_day)==1 and author != member and vote.count(member)<=1 and len(village) != 0 or len(commissioner) !=0:
        vote.remove(member)
        await ctx.channel.send('Согласуйтесь больше!')
    else:
        await ctx.channel.send('Вы вне игры, человек не в голосовании, сейчас не день, вы пытаетесь удалить себя, вы всё согласовали; жителей ноль или комиссаров ноль')
@client.command(pass_context = True)
async def unvote2(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if author in recieved2 and member in vote2 and len(time_day2)==1 and author != member and vote2.count(member) <=1 and len(village2) != 0 or len(commissioner2) !=0:
        vote2.remove(member)
        await ctx.channel.send('Согласуйтесь больше!')
    else:
        await ctx.channel.send('Вы вне игры, человек не в голосовании, сейчас не день, вы пытаетесь удалить себя, вы всё согласовали; жителей ноль или комиссаров ноль')
@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def end(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved)<=3:
        for member in recieved:
            if member in recieved:
                recieved.remove(member)
                if member in mafia:
                    mafia.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
                    for rolesm in member.roles:
                        if rolesm == role:
                            await member.remove_roles(role)
                    if member in vote:
                        vote.remove(member)
                    if len(time_night)==1:
                        time_night.remove([0])
                    elif len(time_day)==1:
                        time_day.remove([0])
                elif member in commissioner:
                    commissioner.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
                    for rolesm in member.roles:
                        if rolesm == role:
                            await member.remove_roles(role)
                    if member in to_kill:
                        to_kill.remove(member)
                    if member in limit_use2:
                        limit_use2.remove(member)
                    if len(time_night)==1:
                        time_night.remove([0])
                    elif len(time_day)==1:
                        time_day.remove([0])
                    if member in vote:
                        vote.remove(member)
                elif member in village:
                    village.remove(member)
                    role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
                    for rolesm in member.roles:
                        if rolesm == role:
                            await member.remove_roles(role)
                    if member in to_kill:
                        to_kill.remove(member)
                    if len(time_night)==1:
                        time_night.remove([0])
                    elif len(time_day)==1:
                        time_day.remove([0])
                    if member in vote:
                        vote.remove(member)
                await ctx.channel.send('Игра успешно остановлена!(Стёрты все переменные)')
            else:
                await ctx.channel.send('Кто-то кого вы вписали вне игры либо не получил роль!')
    else:
        await ctx.channel.send('Вы пытаетесь остановить игру с большим количеством игроков')

@client.command(pass_context = True)
@commands.has_role('Ведущий "Мафии"')
async def end2(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved2)<=2:
        for member in recieved2:
            if member in recieved2:
                recieved2.remove(member)
                if member in mafia2:
                    mafia2.remove(member)
                    channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia3')
                    await channel1.set_permissions(member, read_messages=False, send_messages=False)
                    role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
                    for rolesm in member.roles:
                        if rolesm == role:
                            await member.remove_roles(role)
                    if member in vote2:
                        vote2.remove(member)
                    if len(time_night2)==1:
                        time_night2.remove([0])
                    elif len(time_day2)==1:
                        time_day2.remove([0])
                elif member in commissioner2:
                    commissioner2.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia4')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
                    for rolesm in member.roles:
                        if rolesm == role:
                            await member.remove_roles(role)
                    if member in to_kill2:
                        to_kill2.remove(member)
                    if member in limit_use4:
                        limit_use4.remove(member)
                    if len(time_night2)==1:
                        time_night2.remove([0])
                    elif len(time_day2)==1:
                        time_day2.remove([0])
                    if member in vote2:
                        vote2.remove(member)
                elif member in village2:
                    village2.remove(member)
                    role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
                    for rolesm in member.roles:
                        if rolesm == role:
                            await member.remove_roles(role)
                    if member in to_kill2:
                        to_kill2.remove(member)
                    if len(time_night2)==1:
                        time_night2.remove([0])
                    elif len(time_day2)==1:
                        time_day2.remove([0])
                    if member in vote2:
                        vote2.remove(member)
                await ctx.channel.send('Игра успешно остановлена!(Стёрты все переменные)')
            else:
                await ctx.channel.send('Кто-то кого вы вписали вне игры либо не получил роль!')
    else:
        await ctx.channel.send('Вы пытаетесь остановить игру с большим количеством игроков.')

@client.command(pass_context = True)
@commands.has_permissions(administrator=True)
async def del_member(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    if member in recieved:
        recieved.remove(member)
        if member in mafia:
            mafia.remove(member)  
            channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
            await channel1.set_permissions(member, read_messages=False, send_messages=False)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            if member in vote:
                vote.remove(member)
            for rolesm in member.roles:
                if rolesm == role:
                    await member.remove_roles(role)
        elif member in commissioner:
            commissioner.remove(member)
            channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
            await channel2.set_permissions(member, read_messages=False, send_messages=False)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            if member in to_kill:
                to_kill.remove(member)
            if member in limit_use2:
                limit_use2.remove(member)
            if member in vote:
                vote.remove(member)
        elif member in village:
            village.remove(member)
            if member in to_kill:
                to_kill.remove(member)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            for rolesm in member.roles:
                if rolesm == role:
                    await member.remove_roles(role)
            if member in vote:
                vote.remove(member)
    else:
        await ctx.channel.send('Кто-то кого вы вписали вне игры и не получил роль!')

@client.command(pass_context = True)
@commands.has_permissions(administrator=True)
async def del_member2(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    if member in recieved2:
        recieved2.remove(member)
        if member in mafia2:
            mafia2.remove(member)  
            channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia3')
            await channel1.set_permissions(member, read_messages=False, send_messages=False)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            if member in vote2:
                vote2.remove(member)
            for rolesm in member.roles:
                if rolesm == role:
                    await member.remove_roles(role)
        elif member in commissioner2:
            commissioner2.remove(member)
            channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia4')
            await channel2.set_permissions(member, read_messages=False, send_messages=False)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            if member in to_kill2:
                to_kill2.remove(member)
            if member in limit_use4:
                limit_use4.remove(member)
            if member in vote2:
                vote2.remove(member)
        elif member in village2:
            village2.remove(member)
            if member in to_kill2:
                to_kill2.remove(member)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            for rolesm in member.roles:
                if rolesm == role:
                    await member.remove_roles(role)
            if member in vote2:
                vote2.remove(member)
    else:
        await ctx.channel.send('Кто-то кого вы вписали вне игры и не получил роль!')
#Угадайка
guess = []
@client.command(pass_context = True)
@commands.has_role('🤔Ведущий "Угадай-ка"')
async def set_guess(ctx, arg):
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
@client.event
async def on_message(message):
    await client.process_commands(message)
    msg = message.content.lower()
    if msg in guess:
        await message.channel.send('{} - первый победитель'.format(message.author.name))
#Заражение
aclass=('Здоровый','Заражённый','Лекарь','Военный')
bclass=('Неизлечим','Легкая простуда')
cclass=[]
healthy=[]
infected=[]
easy=[]
impossible=[]
doctor=[]
military=[]

@client.command
async def put(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if len(cclass)<5 and member == author and author not in cclass:
        cclass.append(author)
        await ctx.send('{0} добавлен(-а) в игру'.format(author.mention))
        if random.choice(aclass) == 'Здоровый' and len(healthy) < 2:
            healthy.append(author)
            await ctx.author.send('Ваша роль - Здоровый, никому не раскрывайте её!')
        elif random.choice(aclass) == 'Заражённый' and len(infected) < 1:
            infected.append(author)
            channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
            if random.choice(bclass) == 'Легкая простуда':
                easy.append(author)
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.author.send('Ваша роль - излечимый заражённый, никому не раскрывайте её!(Вам открывается доступ к каналу 🧟♂infected)')
            elif random.choice(bclass) == 'Неизлечим':
                impossible.append(author)
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.author.send('Ваша роль - неизлечимый заражённый, никому не раскрывайте её!(Вам открывается доступ к каналу 🧟♂infected)')
        elif random.choice(aclass) == 'Лекарь' and len(doctor) < 1:
            doctor.append(author)
            channel3=discord.utils.get(client.get_all_channels(), name='👨⚕doctor')
            await channel3.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Лекарь, никому не раскрывайте её!(Вам открывается доступ к каналу 👨⚕doctor)')
        elif random.choice(aclass) == 'Военный' and len(military) < 1:
            military.append(author)
            channel4=discord.utils.get(client.get_all_channels(), name='💂military')
            await channel4.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Военный, никому не раскрывайте её!(Вам открывается доступ к каналу 💂military)')
    else:
        await ctx.channel.send('Игра переполнена; вы упомянули не себя; вы уже зашли в игру')

@client.command
async def infect(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author in infected and member in cclass and member != author:
        if author in easy:
            if member in healthy:
                healthy.remove(member)
                infected.append(member)
                easy.append(author)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.member.send('Вас заразили неизлечимой болезнью!(Вам открывается доступ к каналу 🧟♂infected)')
                await ctx.channel.send('Вы заразили {} неизлечимой болезнью'.format(member.mention))
            elif member in doctor:
                doctor.remove(member)
                infected.append(member)
                easy.append(author)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.member.send('Вас заразили неизлечимой болезнью!(Вам открывается доступ к каналу 🧟♂infected)')
                await ctx.channel.send('Вы заразили {} неизлечимой болезнью'.format(member.mention))
            elif member in military:
                military.remove(member)
                infected.append(member)
                easy.append(author)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.member.send('Вас заразили неизлечимой болезнью!(Вам открывается доступ к каналу 🧟♂infected)')
                await ctx.channel.send('Вы заразили {} неизлечимой болезнью'.format(member.mention))
        if author in impossible:
            if member in healthy:
                healthy.remove(member)
                infected.append(member)
                impossible.append(author)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.member.send('Вас заразили неизлечимой болезнью!(Вам открывается доступ к каналу 🧟♂infected)')
                await ctx.channel.send('Вы заразили {} неизлечимой болезнью'.format(member.mention))
            elif member in doctor:
                doctor.remove(member)
                infected.append(member)
                impossible.append(author)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.member.send('Вас заразили неизлечимой болезнью!(Вам открывается доступ к каналу 🧟♂infected)')
                await ctx.channel.send('Вы заразили {} неизлечимой болезнью'.format(member.mention))
            elif member in military:
                military.remove(member)
                infected.append(member)
                impossible.append(author)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=True, send_messages=True)
                await ctx.member.send('Вас заразили неизлечимой болезнью!(Вам открывается доступ к каналу 🧟♂infected)')
                await ctx.channel.send('Вы заразили {} неизлечимой болезнью'.format(member.mention))
    else:
        await ctx.channel.send('Вы не заражённый; данный игрок вне игры; вы не можете заразить себя')

@client.command
async def uninfect(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author in doctor and member in cclass and member != author and member in infected and member not in impossible:
        easy.remove(member)
        healthy.append(member)
        channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
        await channel2.set_permissions(member, read_messages=False, send_messages=False)
        await ctx.member.send('Вас излечили от болезни, вам закрыт канал 🧟♂infected')
        await ctx.channel.send('Вы излечили {}'.format(member.mention))
    else:
        await ctx.channel.send('Вы не доктор; человек вне игры; вы не можете лечить себя; вы не можете лечить здоровых; вы не можете излечить неизлечимых')

@client.command
async def destroy(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if author in military and member in cclass and member != author:
        if member in healthy:
            cclass.remove(member)
            healthy.remove(member)
            await ctx.channel.send('Вы убили здорового {}'.format(member.mention))
        elif member in infected:
            if member in easy:
                infected.remove(member)
                easy.remove(member)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
                await ctx.member.send('Вас убили, вам закрыт канал 🧟♂infected')
                await ctx.channel.send('Вы убили излечимого {}'.format(member.mention))
            elif member in impossible:
                infected.remove(member)
                impossible.remove(member)
                channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
                await ctx.member.send('Вас убили, вам закрыт канал 🧟♂infected')
                await ctx.channel.send('Вы убили неизлечимого {}'.format(member.mention))
        elif member in doctor:
            cclass.remove(member)
            doctor.remove(member)
            channel3=discord.utils.get(client.get_all_channels(), name='👨⚕doctor')
            await channel3.set_permissions(member, read_messages=False, send_messages=False)
            await ctx.member.send('Вас убил военный(Вам закрывается доступ к каналу 👨⚕doctor)')
            await ctx.channel.send('Вы убили доктора {}'.format(member.mention))
    else:
        await ctx.channel.send('Вы не военный; человек вне игры; вы не можете убить себя')

@client.command
async def get_winner3(ctx):
    if len(infected)==0:
        await ctx.channel.send(str(list(cclass)+' - список победителей' + str(len(cclass))) + ' - число участников')
        await ctx.channel.send('Победили не заражённые!')
    elif len(infected)==5 or len(military)==0 and len(doctor)==0:
        await ctx.channel.send(str(list(infected))+' - список победителей')
        await ctx.channel.send('Победили заражённые')
    else:
        await ctx.channel.send('Недостаточно оснований для получения списка победителей')

@client.command
@commands.has_role('🤕Ведущий "Заражения"')
async def end3(ctx):
    if len(infected)==0 or len(infected)==5:
        if len(infected)==0:
            for member in cclass:
                if member in healthy:
                    cclass.remove(member)
                    healthy.remove(member)
                    await ctx.channel.send('Мирный успешно стёрт')
                elif member in doctor:
                    cclass.remove(member)
                    doctor.remove(member)
                    channel3=discord.utils.get(client.get_all_channels(), name='👨⚕doctor')
                    await channel3.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.member.send('Доктор успешно стёрт')
                elif member in military:
                    cclass.remove(member)
                    military.remove(member)
                    channel4=discord.utils.get(client.get_all_channels(), name='💂military')
                    await channel4.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.member.send('Доктор успешно стёрт')
        elif len(infected)==5:
            for member in infected:
                if member in cclass:
                    cclass.remove(member)
                    infected.remove(member)
                    channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
                    await channel2.set_permissions(member, read_messages=False, send_messages=False)
                    await ctx.channel.send('Заражённый успешно стёрт')
                    if member in easy:
                        easy.remove(member)
                    elif member in impossible:
                        impossible.remove(member)
    else:
        await ctx.channel.send('Победитель ещё не опознан!')

@client.command
@commands.has_permissions(administrator=True)
async def forciblyend(ctx):
    for member in cclass:
        if member in healthy:
            cclass.remove(member)
            healthy.remove(member)
            await ctx.channel.send('Мирный успешно стёрт')
        elif member in doctor:
            cclass.remove(member)
            doctor.remove(member)
            channel3=discord.utils.get(client.get_all_channels(), name='👨⚕doctor')
            await channel3.set_permissions(member, read_messages=False, send_messages=False)
            await ctx.member.send('Доктор успешно стёрт')
        elif member in military:
            cclass.remove(member)
            military.remove(member)
            channel4=discord.utils.get(client.get_all_channels(), name='💂military')
            await channel4.set_permissions(member, read_messages=False, send_messages=False)
            await ctx.member.send('Доктор успешно стёрт')
        elif member in infected:
            cclass.remove(member)
            infected.remove(member)
            channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
            await channel2.set_permissions(member, read_messages=False, send_messages=False)
            await ctx.channel.send('Заражённый успешно стёрт')
            if member in easy:
                easy.remove(member)
            elif member in impossible:
                impossible.remove(member)

@client.command
@commands.has_permissions(administrator=True)
async def forciblydel(ctx,member:discord.Member):
    if member in healthy:
        cclass.remove(member)
        healthy.remove(member)
        await ctx.channel.send('Мирный успешно стёрт')
    elif member in doctor:
        cclass.remove(member)
        doctor.remove(member)
        channel3=discord.utils.get(client.get_all_channels(), name='👨⚕doctor')
        await channel3.set_permissions(member, read_messages=False, send_messages=False)
        await ctx.member.send('Доктор успешно стёрт')
    elif member in military:
        cclass.remove(member)
        military.remove(member)
        channel4=discord.utils.get(client.get_all_channels(), name='💂military')
        await channel4.set_permissions(member, read_messages=False, send_messages=False)
        await ctx.member.send('Доктор успешно стёрт')
    elif member in infected:
        cclass.remove(member)
        infected.remove(member)
        channel2=discord.utils.get(client.get_all_channels(), name='🧟♂infected')
        await channel2.set_permissions(member, read_messages=False, send_messages=False)
        await ctx.channel.send('Заражённый успешно стёрт')
        if member in easy:
            easy.remove(member)
        elif member in impossible:
            impossible.remove(member)
    else:
        await ctx.channel.send('Вы пытаетесь удалить игрока вне игры')

@client.command
async def rules(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Mafia rules', colour=discord.Color.red(), description='Тык по ссылке', url='https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%84%D0%B8%D1%8F_(%D0%B8%D0%B3%D1%80%D0%B0)')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    emb.set_image(url='https://pngimg.com/uploads/gangster/gangster_PNG62.png')
    emb.set_thumbnail(url='https://upload.wikimedia.org/wikipedia/ru/e/e3/Mafia.gif')
    await ctx.send(embed=emb)
 

@client.command(pass_context = True)

async def invite(ctx):
    await ctx.channel.purge(limit=1)
    emb = discord.Embed(title='Invite', colour=discord.Color.blue(), url='https://discordapp.com/api/oauth2/authorize?client_id=682484467272908809&permissions=8&scope=bot')
    emb.set_author(name=client.user.name, icon_url=client.user.avatar_url)
    await ctx.send(embed=emb)

test_game=[]
@client.command
@commands.has_permissions(administrator=True)
async def reaction_checker(ctx):
    await ctx.channel.purge(limit=1)
    await ctx.channel.send('Тестовое сообщение, нажите реакцию ниже чтобы получить роль или войти в игру')


token = os.environ.get('BOT_TOKEN')
client.run(token)
