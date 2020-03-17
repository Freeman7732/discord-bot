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
    emb.add_field(name='{}start'.format(PREFIX), value='Начать игру(Доступна только при 8 человек и Ведущему) через пробел после команды вписать участников в формате @Nick#teg')
    emb.add_field(name='{}quickstart'.format(PREFIX), value='Начать быструю игру(Доступна только при 4 человек и Ведущему) через пробел после команды вписать участников в формате @Nick#teg')
    emb.add_field(name='{}invite'.format(PREFIX), value='Пригласить бота на сервер')
    emb.add_field(name='{}kill'.format(PREFIX), value='Убить игрока мафии(Доступно только мафии)(QuickGame)')
    emb.add_field(name='{}quickkill'.format(PREFIX), value='Убить игрока мафии(Доступно только мафии)')
    emb.add_field(name='{}unkill'.format(PREFIX), value='Удалить голосование за убийство(Доступно только мафии)')  
    emb.add_field(name='{}define_member'.format(PREFIX), value='Определить роль игрока(Доступно только комиссару)')
    emb.add_field(name='{}define_member2'.format(PREFIX), value='Определить роль игрока(Доступно только комиссару)(QuickGame)')
    emb.add_field(name='{}end'.format(PREFIX), value='Окончить игру(Доступно администраторам) принимает в аргумент список участников в формате @Nick#teg')
    emb.add_field(name='{}end2'.format(PREFIX), value='Окончить быструю игру(Доступно администраторам) принимает в аргумент список участников в формате @Nick#teg')
    emb.add_field(name='{}vote_member'.format(PREFIX), value='Проголосовать за арест(Доступно после дня знакомства)')
    emb.add_field(name='{}vote_member2'.format(PREFIX), value='Проголосовать за арест(Доступно после дня знакомства)(QuickGame)')
    emb.add_field(name='{}get_member_list'.format(PREFIX), value='Получить список игроков(Доступно Ведущему)(Скопируйте name в полученном списке)')
    emb.add_field(name='{}get_member_list2'.format(PREFIX), value='Получить список игроков(Доступно Ведущему)(Скопируйте name в полученном списке)(QuickGame)')
    emb.add_field(name='{}del_member'.format(PREFIX), value='Удалить игрока из игры(Доступно администраторам) принимает в аргумент участника в формате @Nick#teg')
    emb.add_field(name='{}del_member2'.format(PREFIX), value='Удалить игрока из быстрой игры(Доступно администраторам) принимает в аргумент участника в формате @Nick#teg')
    await ctx.send(embed=emb)
players=[]
players2=[]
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
            mafia.append(author)
            channel1=discord.utils.get(client.get_all_channels(), name='🦹mafia3')
            await channel1.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Мафия, никому не раскрывайте её!(Вам открывается доступ к каналу 🦹mafia3)')
        elif random.choice(roles_mafia) == 'Комиссар' and len(commissioner2) < 1:
            commissioner.append(author)
            channel2=discord.utils.get(client.get_all_channels(), name='🕵mafia4')
            await channel2.set_permissions(member, read_messages=True, send_messages=True)
            await ctx.author.send('Ваша роль - Комиссар, никому не раскрывайте её!(Вам открывается доступ к каналу 🕵mafia4)')
        elif random.choice(roles_mafia) == 'Мирный' and len(village2) < 2:
            village2.append(author)
            await ctx.author.send('Ваша роль - Мирный, никому не раскрывайте её!')
    else:
        await ctx.channel.send('Быстрая игра заполнена; вы уже подключены; вы упомянули не себя; вы зашли в медленную игру')

@client.command(pass_context = True)
@commands.has_role('Ведущий')
async def get_member_list(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved) <= 8:
        await ctx.channel.send(list(recieved))
        await ctx.channel.send('Человек вошло: '+ str(len(recieved)))
        await ctx.channel.send('Учтите, для старта надо 8 человек! Cчитайте всё что находится в "name="')

@client.command(pass_context = True)
@commands.has_role('Ведущий')
async def get_member_list2(ctx):
    await ctx.channel.purge(limit=1)
    if len(recieved2) <= 4:
        await ctx.channel.send(list(recieved2))
        await ctx.channel.send('Человек вошло: '+ str(len(recieved2)))
        await ctx.channel.send('Учтите, для старта надо 4 человека! Cчитайте всё что находится в "name="')

@client.command(pass_context = True)
@commands.has_role('Ведущий')
async def start(ctx, members:commands.Greedy[discord.Member]):
    #Старт игры
    await ctx.channel.purge(limit=1)
    for member in members:
        if member in recieved and len(recieved) == 8:
            players.append(member)
            await ctx.channel.send('Наступил День, у вас есть 30 секунд для знакомства') #День знакомства
            time.sleep(30)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            await ctx.channel.send('Наступила Ночь, чат заблокирован на 3 минуты, просыпаются мафия и комиссар') #Первая ночь
            time_night.append('Ночь1')
            for member in members:
                if member in players:
                    await member.add_roles(role)
            time.sleep(180)
            if len(players) == 7 and len(commissioner)==0: #комиссар убит мафией
                time_day.append('День1')
                time_night.remove('Ночь1')
                await ctx.channel.send('Наступил День, за ночь был убит комиссар. Начинайте голосование(на это 2 минуты)')
                for member in members:
                    if member in players:
                        await member.remove_roles(role)
                to_kill.remove([0],[1])
                limit_use2.remove([0])
                time.sleep(120)
            elif len(players)==7 and len(village)==4: #Мирный убит мафией
                await ctx.channel.send('Наступил День, за ночь был убит мирный житель. Начинайте голосование(на это 2 минуты)')
                time_night.remove('Ночь1')
                time_day.append('День1')
                for member in members:
                    if member in players:
                        await member.remove_roles(role)
                to_kill.remove([0],[1])
                limit_use2.remove([0])
                time.sleep(120)
                if len(players)==6 and len(village)==3: #Мирный посажен в тюрму
                    await ctx.channel.send('Вы посадили за решётку мирного, наступает Ночь просыпаются мафия и комиссар')
                    time_day.remove('День1')
                    time_night.append('Ночь1')
                    for member in members:
                        if member in players:
                            await member.add_roles(role)
                    while len(vote) >= 1:
                        vote.remove([0])
                    time.sleep(180)
                    if len(players)==5 and len(village)==2: #Мафия убила мирного
                        await ctx.channel.send('Наступил День, за ночь был убит мирный житель. Начинайте голосование(на это 2 минуты)')
                        time_night.remove('Ночь1')
                        time_day.append('День1')
                        for member in members:
                            if member in players:
                                await member.remove_roles(role)
                        to_kill.remove([0],[1])
                        limit_use2.remove([0])
                        time.sleep(120)
                        if len(players)==4 and len(village)==1: #Мирный посажен за решётку
                            await ctx.channel.send('Вы посадили за решётку мирного, наступает Ночь просыпаются мафия и комиссар')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==0: #Мирный убит мафией
                                await ctx.channel.send('Ночью был убит последний мирный житель, Мафия выйграла!')
                                for member in members:
                                    if member in recieved or member in players:
                                        await ctx.channel.send(list(players))
                                        await ctx.channel.send(len(players) + ' человек осталось')
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                            elif len(players)==3 and len(commissioner)==0: #комиссар убит мафией
                                await ctx.channel.send('Ночью был убит комиссар, Мафия выйграла!')
                                for member in members:
                                    if member in recieved or member in players:
                                        await ctx.channel.send(list(players))
                                        await ctx.channel.send(len(players) + ' человек осталось')
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        elif len(players)==4 and len(commissioner)==0: #комиссар посажен в тюрму
                            await ctx.channel.send('Вы посадили за решётку комиссара, наступает Ночь просыпаеться мафия')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            to_kill.remove([0],[1])
                            limit_use2.remove([0])
                            time.sleep(120)
                            if len(players)==3 and len(village)==1: #Мирный убит мафией
                                await ctx.channel.send('Ночью был убит последний мирный житель, Мафия выйграла!')
                                for member in members:
                                    if member in recieved or member in players:
                                        await ctx.channel.send(list(players))
                                        await ctx.channel.send(len(players) + ' человек осталось')
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        elif len(players)==4 and len(mafia)==1: #Мафиозник посажен в тюрму
                            await ctx.channel.send('Вы посадили за решётку мафиозника, Наступает ночь просыпается мафия!')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==1: #Мирный убит мафией
                                await ctx.channel.send('Ночью был убит мирный, наступает день, начинайте голосование')
                                time_day.remove('День1')
                                time_night.append('Ночь1')
                                while len(vote) >= 1:
                                    vote.remove([0])
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                time.sleep(180)
                                if len(players)==2 and len(village)==0: #Мирный посажен
                                    ctx.channel.send('Последний мирный был посажен, мафия выйграла')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(mafia)==0: #Мафиозник посажен
                                    ctx.channel.send('Последний мафиози был посажен, мирные выйграли')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(commissioner)==0: #комиссар посажен
                                    ctx.channel.send('Последний мирный житель был посажен, мафия выйграла')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #Мирные не согласовались
                                    await ctx.channel.send('''```
                                    Игроки не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            elif len(players)==3 and len(commissioner)==0: #комиссар убит мафией
                                ctx.channel.send('Ночью был убит комиссар, наступает день начинайте голосование')
                                time_day.append('День1')
                                time_night.remove('Ночь1')
                                for member in members:
                                    if member in players:
                                        await member.add_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                                if len(players)==2 and len(mafia)==0: #Мафия посажена
                                    ctx.channel.send('Вся мафия была посажена, мирные победили!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(village)==1: #Мирный посажен
                                    ctx.channel.send('Последний мирный был посажен, мафия выйграла!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #Игроки не согласовались
                                    await ctx.channel.send('''```
                                    Игроки не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        else: #Жители не согласовались
                            await ctx.channel.send('''```
                            Игроки не согласовались, игра окончена```''')
                            for member in members:
                                if member in recieved or member in players:
                                    if member in players:
                                        players.remove(member)
                                    elif member in recieved:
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
                    elif len(players)==5 and len(commissioner)==0: #комиссар убит мафией
                        await ctx.channel.send('Ночью был убит комиссар, наступает день, начинайте голосовать(на это 2 минуты)')
                        time_night.remove('Ночь1')
                        time_day.append('День1')
                        for member in members:
                            if member in players:
                                await member.remove_roles(role)
                        to_kill.remove([0],[1])
                        limit_use2.remove([0])
                        time.sleep(120)
                        if len(players)==4 and len(village)==2: #Мирного посадили за решётку
                            await ctx.channel.send('Вы посадили за решётку мирного, наступает Ночь просыпается мафия')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==1: #Мирного убила мафия
                                await ctx.channel.send('Ночью был убит последний мирный житель, Мафия выйграла!')
                                for member in members:
                                    if member in recieved or member in players:
                                        await ctx.channel.send(list(players))
                                        await ctx.channel.send(len(players) + ' человек осталось')
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        elif len(players)==4 and len(mafia)==1: #Мафиозника посадили за решётку
                            await ctx.channel.send('Вы посадили за решётку мафиозника, наступает ночь, просыпается мафия')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(commissioner)==0: #комиссар убит мафией
                                await ctx.channel.send('Ночью был убит комиссар, наступает день, начинайте голосовать(на это 2 минуты)')
                                time_night.remove('Ночь1')
                                time_day.append('День1')
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                                if len(players)==2 and len(village)==1: #Мирного посадили
                                    ctx.channel.send('Вы посадили последнего мирного жителя, мафия выйграла!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(mafia)==0: #Мафию посадили
                                    ctx.channel.send('Вы посадили последнего мафиозника, жители выйграли')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #Не согласовались жители
                                    await ctx.channel.send('''```
                                    Игроки не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            elif len(players)==3 and len(village)==2: #ЖИтель убит мафией
                                ctx.channel.send('Ночью был убит мирный житель, наступает день начинайте голосовать')
                                time_night.remove('Ночь1')
                                time_day.append('День1')
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                                if len(players)==2 and len(village)==1: #Мирного посадили
                                    ctx.channel.send('Вы посадили последнего мирного, мафия выйграла')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(mafia)==0: #Мафиозника посадили
                                    ctx.channel.send('Вы посадили последнего мафиозника, мирные выйграли')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(commissioner)==0: #комиссара посадили
                                    ctx.channel.send('Вы посадили последнего мирного, мафия выйграла')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #Жители не согласовались
                                    await ctx.channel.send('''```
                                    Мафию не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            else: #Мафия не согласовались
                                await ctx.channel.send('''```
                                Мафию не согласовались, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        else: #Мирные не согласовались
                            await ctx.channel.send('''```
                            Игроки не согласовались, игра окончена```''')
                            for member in members:
                                if member in recieved or member in players:
                                    if member in players:
                                        players.remove(member)
                                    elif member in recieved:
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
                    else: #Мафия не согласовалась
                        await ctx.channel.send('''```
                        Мафия никого не выбрала, игра окончена```''')
                        for member in members:
                            if member in recieved or member in players:
                                if member in players:
                                    players.remove(member)
                                elif member in recieved:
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
                elif len(players)==6 and len(commissioner)==0: #комиссар посажен в тюрму
                    ctx.channel.send('Вы посадили в тюрму комиссара, наступает ночь просыпается мафия')
                    time_day.remove('День1')
                    time_night.append('Ночь1')
                    while len(vote) >= 1:
                        vote.remove([0])
                    for member in members:
                        if member in players:
                            await member.add_roles(role)
                    time.sleep(180)
                    if len(players)==5 and len(village)==3: #Житель убит мафией
                        ctx.channel.send('Ночью был убит мирный, наступает день, начинайте голосование')
                        time_night.remove('Ночь1')
                        time_day.append('День1')
                        for member in members:
                            if member in players:
                                await member.remove_roles(role)
                        to_kill.remove([0],[1])
                        limit_use2.remove([0])
                        time.sleep(120)
                        if len(players)==4 and len(village)==2: #Жителя посадили
                            ctx.channel.send('Вы посадили мирного, наступает ночь просыпается мафия')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==1: #Жителя убили
                                ctx.channel.send('Ночью убили последнего мирного жителя, мафия выйграла')
                                for member in members:
                                    if member in recieved or member in players:
                                        await ctx.channel.send(list(players))
                                        await ctx.channel.send(len(players) + ' человек осталось')
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        elif len(players)==4 and len(mafia)==1: #Мафия посажена
                            ctx.channel.send('Вы посадили мафиозника, наступает ночь, просыпается мафия')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==2: #Мирного убила мафия
                                ctx.channel.send('Ночью был убит мирный, наступает день, начинайте голосовать')
                                time_night.remove('Ночь1')
                                time_day.append('День1')
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                                if len(players)==2 and len(village)==1: #Мирного посадили
                                    ctx.channel.send('Вы посадили последнего мирного, мафия выйграла')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(mafia)==0: #Мафиозника посадили
                                    ctx.channel.send('Вы посадили последнего мафиозника, мирные выйграли!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #ИГроки не согласовались
                                    await ctx.channel.send('''```
                                    Игроки не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        else: #Мафия не согласовалась
                            await ctx.channel.send('''```
                            Мафия никого не выбрала, игра окончена```''')
                            for member in members:
                                if member in recieved or member in players:
                                    if member in players:
                                        players.remove(member)
                                    elif member in recieved:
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
                    else: #Мафия не согласовалась
                        await ctx.channel.send('''```
                        Мафия никого не выбрала, игра окончена```''')
                        for member in members:
                            if member in recieved or member in players:
                                if member in players:
                                    players.remove(member)
                                elif member in recieved:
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
                elif len(players)==6 and len(mafia)==1: #Мафиозник посажен в тюрму
                    ctx.channel.send('Вы посадили в тюрму мафиозника, наступает ночь просыпается мафия и комиссар')
                    time_day.remove('День1')
                    time_night.append('Ночь1')
                    while len(vote) >= 1:
                        vote.remove([0])
                    for member in members:
                        if member in players:
                            await member.add_roles(role)
                    time.sleep(180)
                    if len(players)==5 and len(commissioner)==0: #комиссар убит мафией
                        ctx.channel.send('Ночью был убит комиссар, наступает день начинайте голосование')
                        time_night.remove('Ночь1')
                        time_day.append('День1')
                        for member in members:
                            if member in players:
                                await member.remove_roles(role)
                        to_kill.remove([0],[1])
                        limit_use2.remove([0])
                        time.sleep(120)
                        if len(players)==4 and len(mafia)==0: #Мафиозник посажен в тюрму
                            ctx.channel.send('Вы посадили последнего мафиози, мирные выйграли!')
                            for member in members:
                                if member in recieved or member in players:
                                    await ctx.channel.send(list(players))
                                    await ctx.channel.send(len(players) + ' человек осталось')
                                    if member in players:
                                        players.remove(member)
                                    elif member in recieved:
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
                        elif len(players)==4 and len(village)==3: #Мирный посажен в тюрму
                            ctx.channel.send('Вы посадили мирного, наступает ночь просыпается мафия')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==2: #Мирный убит мафией
                                ctx.channel.send('Ночью был убит мирный, наступает день, начинайте голосовать')
                                time_night.remove('Ночь1')
                                time_day.append('День1')
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                                if len(players)==2 and len(village)==1: #Мирный посажен
                                    ctx.channel.send('Последний мирный был посажен, мафия выйграла')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(mafia)==0: #Мафия посажена
                                    ctx.channel.send('Последний мафиози был посажен, мирные победили')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #Мирные не согласовались
                                    await ctx.channel.send('''```
                                    Игроки не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        else: #Мирные не согласовались
                            await ctx.channel.send('''```
                            Игроки не согласовались, игра окончена```''')
                            for member in members:
                                if member in recieved or member in players:
                                    if member in players:
                                        players.remove(member)
                                    elif member in recieved:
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
                    elif len(players)==5 and len(village)==3: #Мирный убит мафией
                        ctx.channel.send('Ночью был убит мирный, наступает день, начинайте голосование')
                        time_night.remove('Ночь1')
                        time_day.append('День1')
                        for member in members:
                            if member in players:
                                await member.remove_roles(role)
                        to_kill.remove([0],[1])
                        limit_use2.remove([0])
                        time.sleep(120)
                        if len(players)==4 and len(village)==2: #Мирный посажен
                            ctx.channel.send('Вы посадили мирного, наступает ночь')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==1: #Мирный убит мафией
                                ctx.channel.send('Ночью был убит мирный житель, наступает день, начинайте голосовать')
                                time_night.remove('Ночь1')
                                time_day.append('День1')
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                            elif len(players)==3 and len(commissioner)==0: #комиссар убит мафией
                                ctx.channel.send('Ночью был убит мирный житель, наступает день, начинайте голосовать')
                                time_night.remove('Ночь1')
                                time_day.append('День1')
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                                if len(players)==2 and len(village)==0: #Мирный посажен
                                    ctx.channel.send('Вы посадили последнего мирного жителя, мафия победила!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(mafia)==1: #Мафия посажена
                                    ctx.channel.send('Вы посадили мафиозника, мафия победила!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #Мирные не согласовались
                                    await ctx.channel.send('''```
                                    Игроки не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        elif len(players)==4 and len(commissioner)==0: #комиссар посажен
                            ctx.channel.send('Вы посадили комиссара, наступает ночь')
                            time_day.remove('День1')
                            time_night.append('Ночь1')
                            while len(vote) >= 1:
                                vote.remove([0])
                            for member in members:
                                if member in players:
                                    await member.add_roles(role)
                            time.sleep(180)
                            if len(players)==3 and len(village)==2: #Мирный убит мафией
                                ctx.channel.send('Ночью был убит мирный, наступает день, начинайте голосовать')
                                time_night.remove('Ночь1')
                                time_day.append('День1')
                                for member in members:
                                    if member in players:
                                        await member.remove_roles(role)
                                to_kill.remove([0],[1])
                                limit_use2.remove([0])
                                time.sleep(120)
                                if len(players)==2 and len(village)==1: #Мирного посадили
                                    ctx.channel.send('Вы посадили последнего мирного, Мафия выйграла!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                elif len(players)==2 and len(mafia)==0: #Мафию посадили
                                    ctx.channel.send('Вы посадили последнего мафиози, мирные выйграли!')
                                    for member in members:
                                        if member in recieved or member in players:
                                            await ctx.channel.send(list(players))
                                            await ctx.channel.send(len(players) + ' человек осталось')
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                                else: #Игроки не согласовались
                                    await ctx.channel.send('''```
                                    Игроки не согласовались, игра окончена```''')
                                    for member in members:
                                        if member in recieved or member in players:
                                            if member in players:
                                                players.remove(member)
                                            elif member in recieved:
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
                            else: #Мафия не согласовалась
                                await ctx.channel.send('''```
                                Мафия никого не выбрала, игра окончена```''')
                                for member in members:
                                    if member in recieved or member in players:
                                        if member in players:
                                            players.remove(member)
                                        elif member in recieved:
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
                        elif len(players)==4 and len(mafia)==0: #Мафиозник посажен
                            ctx.channel.send('Вы посадили последнего мафиозника, мирные выйграли!')
                            for member in members:
                                if member in recieved or member in players:
                                    await ctx.channel.send(list(players))
                                    await ctx.channel.send(len(players) + ' человек осталось')
                                    if member in players:
                                        players.remove(member)
                                    elif member in recieved:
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
                        else: #Игроки не согласовалис
                            await ctx.channel.send('''```
                            Игроки не согласовались, игра окончена```''')
                            for member in members:
                                if member in recieved or member in players:
                                    if member in players:
                                        players.remove(member)
                                    elif member in recieved:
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
                    else: #Мафия не согласовалась
                        await ctx.channel.send('''```
                        Мафия никого не выбрала, игра окончена```''')
                        for member in members:
                            if member in recieved or member in players:
                                if member in players:
                                    players.remove(member)
                                elif member in recieved:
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
                else: #Игроки не согласовались
                    await ctx.channel.send('''```
                    Игроки не согласовались, игра окончена```''')
                    for member in members:
                        if member in recieved or member in players:
                            if member in players:
                                players.remove(member)
                            elif member in recieved:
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
            else: #Мафия - афк или не согласовалась
                await ctx.channel.send('''```
                Мафия никого не выбрала, игра окончена```''')
                for member in members:
                    if member in recieved or member in players:
                        if member in players:
                            players.remove(member)
                        elif member in recieved:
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
        else:
            await ctx.channel.send('Кто-то из вашего списка не получил роль; недостаточно игроков для начала игры')

@client.command(pass_context = True)
@commands.has_role('Ведущий')
async def quickstart(ctx,members:commands.Greedy[discord.Member]):
    await ctx.channel.purge(limit=1)
    for member in members:
        if member in recieved2 and len(recieved2) == 4:
            players2.append(member)
            await ctx.channel.send('Наступил День, у вас есть 30 секунд для знакомства') #День знакомства
            time.sleep(30)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            await ctx.channel.send('Наступила Ночь, чат заблокирован на 3 минуты, просыпаются мафия и комиссар') #Первая ночь
            time_night2.append('Ночь1')
            for member in members:
                if member in players2:
                    await member.add_roles(role)
            time.sleep(180)
            if len(players2)==3 and len(commissioner2)==0: #Мафия убила комиссара
                await ctx.channel.send('Ночью был убит комиссар, наступает день начинайте голосвать')
                time_night2.remove('Ночь1')
                time_day2.append('День1')
                for member in members:
                    if member in players2:
                        await member.remove_roles(role)
                to_kill2.remove([0],[1])
                limit_use4.remove([0])
                time.sleep(120)
                if len(players2)==2 and len(village2)==1:
                    await ctx.channel.send('Вы посадили последнего мирного жителя, мафия выйграла')
                    await ctx.channel.send(list(players2))
                    await ctx.channel.send(len(players2) + ' человек осталось')
                    for member in members:
                        if member in recieved2 or member in players2:
                            if member in players2:
                                players2.remove(member)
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
                        elif member in recieved2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
                elif len(players2)==2 and len(mafia2)==0:
                    await ctx.channel.send('Вы посадили мафиозника, мирные выйграли!')
                    await ctx.channel.send(list(players2))
                    await ctx.channel.send(len(players2) + ' человек осталось')
                    for member in members:
                        if member in recieved2 or member in players2:
                            if member in players2:
                                players2.remove(member)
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
                                    if member in to_kill:
                                        to_kill2.remove(member)
                                    if member in limit_use2:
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
                                    if member in to_kill:
                                        to_kill2.remove(member)
                                    if len(time_night2)==1:
                                        time_night2.remove([0])
                                    elif len(time_day2)==1:
                                        time_day2.remove([0])
                                    if member in vote2:
                                        vote2.remove(member)
                            elif member in recieved2:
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
                                    if member in to_kill:
                                        to_kill2.remove(member)
                                    if member in limit_use2:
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
                                    if member in to_kill:
                                        to_kill2.remove(member)
                                    if len(time_night2)==1:
                                        time_night2.remove([0])
                                    elif len(time_day2)==1:
                                        time_day2.remove([0])
                                    if member in vote2:
                                        vote2.remove(member)
                else: #Игроки не согласовались
                    await ctx.channel.send('''```
                    Игроки не согласовались, игра окончена```''')
                    for member in members:
                        if member in recieved2 or member in players2:
                            if member in players2:
                                players2.remove(member)
                            elif member in recieved2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
            elif len(players2)==3 and len(village2)==1: #Мафия убила жителя
                await ctx.channel.send('Ночью был убит мирный житель, наступает день начинайте голосвать')
                time_night2.remove('Ночь1')
                time_day2.append('День1')
                for member in members:
                    if member in players:
                        await member.remove_roles(role)
                to_kill2.remove([0],[1])
                limit_use4.remove([0])
                time.sleep(120)
                if len(players2)==2 and len(village)==0: #Посадили мирного
                    await ctx.channel.send('Вы посадили последнего мирного жителя, мафия выйграла')
                    await ctx.channel.send(list(players2))
                    await ctx.channel.send(len(players2) + ' человек осталось')
                    for member in members:
                        if member in recieved2 or member in players2:
                            if member in players2:
                                players2.remove(member)
                            elif member in recieved2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
                elif len(players)==2 and len(commissioner2)==0: #Посадили комиссара
                    await ctx.channel.send('Вы посадили последнего мирного жителя, мафия выйграла')
                    await ctx.channel.send(list(players2))
                    await ctx.channel.send(len(players2) + ' человек осталось')
                    for member in members:
                        if member in recieved2 or member in players2:
                            if member in players2:
                                players2.remove(member)
                            elif member in recieved2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
                elif len(players2)==2 and len(mafia2)==0: #Посадили мафиози
                    await ctx.channel.send('Вы посадили мафиозника, мирные выйграли!')
                    await ctx.channel.send(list(players2))
                    await ctx.channel.send(len(players2) + ' человек осталось')
                    for member in members:
                        if member in recieved2 or member in players2:
                            if member in players2:
                                players2.remove(member)
                            elif member in recieved2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
                else: #Игроки не согласовались
                    await ctx.channel.send('''```
                    Игроки не согласовались, игра окончена```''')
                    for member in members:
                        if member in recieved2 or member in players2:
                            if member in players2:
                                players2.remove(member)
                            elif member in recieved2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
            else: #мафия не согласовалась
                await ctx.channel.send('''```
                Мафия никого не выбрала, игра окончена```''')
                for member in members:
                    if member in recieved2 or member in players2:
                        if member in players2:
                            players2.remove(member)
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
                        elif member in recieved2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if member in limit_use2:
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
                                if member in to_kill:
                                    to_kill2.remove(member)
                                if len(time_night2)==1:
                                    time_night2.remove([0])
                                elif len(time_day2)==1:
                                    time_day2.remove([0])
                                if member in vote2:
                                    vote2.remove(member)
        else:
            await ctx.channel.send('Кто-то кого вы вписали не получил роль либо недостаточно игроков для начала игры')
 
@client.command(pass_context = True)

async def kill(ctx,member:discord.Member):
    #Голосовать за уб-во(мафия)
    await ctx.channel.purge(limit=1)
    ctx.channel.send('Прежде чем убивать, согласуйтесь!')
    author = ctx.message.author
    if member in players and author in mafia and member not in mafia and len(time_night)==1 and len(to_kill)<2 and author in players:
        to_kill.append(discord.Member)
        await ctx.channel.send('Вы успешно проголосовали!')
        if to_kill.count(member) == 2 or len(mafia)==1 and to_kill.count(discord.Member)==1:
            players.remove(member)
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
        else:
            await ctx.channel.send('Голосование не согласовано!')
    else:
        await ctx.send('Такой человек вне игры; вы не мафия; вы голосуете за вашего союзника; ещё не ночь; вы пытаетесь убить ещё людей')

@client.command(pass_context = True)
async def quickkill(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    ctx.channel.send('Прежде чем убивать, согласуйтесь!')
    author = ctx.message.author
    if member in players2 and author in mafia2 and member not in mafia2 and len(time_night2)==1 and len(to_kill2)<1 and author in players2:
        to_kill2.append(discord.Member)
        await ctx.channel.send('Вы успешно проголосовали!')
        if len(to_kill2)==1:
            players2.remove(member)
            recieved2.remove(member)
            role = discord.utils.get(ctx.message.guild.roles, name='mafiamute')
            for rolesm in member.roles:
                    if rolesm == role:
                        await member.remove_roles(role) 
            if member in commissioner2:
                commissioner2.remove(member)
                for rolesm in member.roles:
                    if rolesm == role:
                        await member.remove_roles(role)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia4')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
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
    if author in commissioner and author in players and member in players and limit_use2.count(author) < 1 and len(time_night)==1:
        limit_use2.append(author)
        if member in mafia:
            await ctx.channel.send('Это мафия')
        elif member in commissioner:
            await ctx.channel.send('Нельзя проверить себя!')
        else:
            await ctx.channel.send('Это мирный житель')
    else:
        await ctx.channel.send('Вы не комиссар; такого человека нет; вы пытаетесь проверить более 1 игрока; сейчас не ночь')

@client.command(pass_context = True)
async def define_member2(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author = ctx.message.author
    if author in commissioner2 and author in players2 and member in players2 and limit_use4.count(author) < 1 and len(time_night2)==1:
        limit_use4.append(author)
        if member in mafia2:
            await ctx.channel.send('Это мафия')
        elif member in commissioner2:
            await ctx.channel.send('Нельзя проверить себя!')
        else:
            await ctx.channel.send('Это мирный житель')
    else:
        await ctx.channel.send('Вы не комиссар; такого человека нет; вы пытаетесь проверить более 1 игрока; сейчас не ночь')

@client.command(pass_context = True)

async def vote_member(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if author in players and member in players and len(time_day)==1 and author != member and len(vote) <7 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >= 4:
            if member in players:
                players.remove(member)
            elif member in recieved:
                recieved.remove(member)
            if member in mafia:
                mafia.remove(member)
                channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                await channel1.set_permissions(member, read_messages=False, send_messages=False)
            elif member in commissioner:
                commissioner.remove(member)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
    elif author in players and member in players and len(time_day)==1 and author != member and len(vote) <6 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=3:
            if member in players:
                players.remove(member)
            elif member in recieved:
                recieved.remove(member)   
            if member in mafia:
                mafia.remove(member)
                channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                await channel1.set_permissions(member, read_messages=False, send_messages=False)
            elif member in commissioner:
                commissioner.remove(member)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
    elif author in players and member in players and len(time_day)==1 and author != member and len(vote) <5 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=3:
            if member in players:
                players.remove(member)
            elif member in recieved:
                recieved.remove(member)      
            if member in mafia:
                mafia.remove(member)
                channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                await channel1.set_permissions(member, read_messages=False, send_messages=False)
            elif member in commissioner:
                commissioner.remove(member)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
    elif author in players and member in players and len(time_day)==1 and author != member and len(vote) <4 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=2:
            if member in players:
                players.remove(member)
            elif member in recieved:
                recieved.remove(member)      
            if member in mafia:
                mafia.remove(member)
                channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                await channel1.set_permissions(member, read_messages=False, send_messages=False)
            elif member in commissioner:
                commissioner.remove(member)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
    elif author in players and member in players and len(time_day)==1 and author != member and len(vote) <3 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=2:
            if member in players:
                players.remove(member)
            elif member in recieved:
                recieved.remove(member)      
            if member in mafia:
                mafia.remove(member)
                channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                await channel1.set_permissions(member, read_messages=False, send_messages=False)
            elif member in commissioner:
                commissioner.remove(member)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
    elif author in players and member in players and len(time_day)==1 and author != member and len(vote) <2 and len(village) != 0 or len(commissioner) !=0:
        vote.append(member)
        if vote.count(member) >=2:
            if member in players:
                players.remove(member)
            elif member in recieved:
                recieved.remove(member)
            if member in mafia:
                mafia.remove(member)
                channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia1')
                await channel1.set_permissions(member, read_messages=False, send_messages=False)
            elif member in commissioner:
                commissioner.remove(member)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia2')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
    else:
        ctx.channel.send('Вы вне игры; данный игрок вне игры; сейчас нельзя голосовать; нельзя голосовать за себя; недостаточно игроков для голосования; жителей - 0 или комиссаров - 0')

@client.command(pass_context = True)
async def vote_member2(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    author=ctx.message.author
    if author in players2 and member in players2 and len(time_day2)==1 and author != member and len(vote2) <3 and len(village2) != 0 or len(commissioner2) !=0:
        vote2.append(member)
        if vote2.count(member) >=2:
            if member in players2:
                players2.remove(member)
            elif member in recieved2:
                recieved2.remove(member)      
            if member in mafia2:
                mafia2.remove(member)
                channel1=discord.utils.get(client.get_all_channels(),  name='🦹mafia3')
                await channel1.set_permissions(member, read_messages=False, send_messages=False)
            elif member in commissioner2:
                commissioner.remove(member)
                channel2=discord.utils.get(client.get_all_channels(),  name='🕵mafia4')
                await channel2.set_permissions(member, read_messages=False, send_messages=False)
    else:
        ctx.channel.send('Вы вне игры; данный игрок вне игры; сейчас нельзя голосовать; нельзя голосовать за себя; недостаточно игроков для голосования; жителей - 0 или комиссаров - 0')
@client.command(pass_context = True)
@commands.has_permissions(administrator=True)
async def end(ctx,members:commands.Greedy[discord.Member]):
    await ctx.channel.purge(limit=1)
    for member in members:
        if member in recieved or member in players:
            if member in players:
                players.remove(member)
            elif member in recieved:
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

@client.command(pass_context = True)
@commands.has_permissions(administrator=True)
async def end2(ctx,members:commands.Greedy[discord.Member]):
    await ctx.channel.purge(limit=1)
    for member in members:
        if member in recieved2 or member in players2:
            if member in players2:
                players2.remove(member)
            elif member in recieved2:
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

@client.command(pass_context = True)
@commands.has_permissions(administrator=True)
async def del_member(ctx,member:discord.Member):
    await ctx.channel.purge(limit=1)
    if member in recieved or member in players:
        if member in players:
            players.remove(member)
        elif member in recieved:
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
    if member in recieved2 or member in players2:
        if member in players2:
            players2.remove(member)
        elif member in recieved2:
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

@client.command(pass_context = True)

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

token = os.environ.get('BOT_TOKEN')
client.run(token)
