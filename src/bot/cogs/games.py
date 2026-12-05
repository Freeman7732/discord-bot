#!/usr/local/bin/python
# coding: utf-8
import discord
import json
import random
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class games(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.Cog.listener()
    async def on_message(self,message):
        author=message.author
        msg = message.content.lower()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if str(message.guild.id) in json_data[0]:
            if msg in json_data[0][str(message.guild.id)][1]['games']['guess'] and json_data[0][str(message.guild.id)][0]['games']=='on':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(message.guild.id)][1]['games']['guess'].remove(msg)
                    except:
                        print('Ошибка №0 ивент on_message')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb = discord.Embed(title = '✨**Победитель!**✨',description = f"{author.mention}, Угадал слово.",colour = discord.Colour.green())
                emb.set_footer(text="Данное слово удаленно из списка.")
                await message.channel.send(embed=emb)
    @commands.command(aliases=['single-phrase','одиночная-фраза','одиночная фраза'])
    @commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
    async def одиночная_фраза(self,ctx, *, arg):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['games']['guess'])<15:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['games']['guess'].append(arg.lower())
                    except:
                        print('Ошибка №0 команда одиночная-фраза')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.orange(),
                    description='✴️ **{} - ваши текущие загадки!**'.format(json_data[0][str(ctx.guild.id)][1]['games']['guess'])
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description='❌ **Слишком много загадок!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['lot-of-words','много-слов','много слов'])
    @commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
    async def много_слов(self,ctx, *args):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['games']['guess'])<15 and len(args)+len(json_data[0][str(ctx.guild.id)][1]['games']['guess'])<15:
                with open(filename, mode='w') as f:
                    try:
                        for arg in args:
                            json_data[0][str(ctx.guild.id)][1]['games']['guess'].append(arg.lower())
                    except:
                        print('Ошибка №0 команда много-слов')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.orange(),
                    description='✴️ **{} - ваши текущие загадки!**'.format(json_data[0][str(ctx.guild.id)][1]['games']['guess'])
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description='❌ **Слишком много загадок!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['clear-riddle','очистить-загадки','очистить загадки'])
    @commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
    async def очистить_загадки(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            with open(filename, mode='w') as f:
                try:
                    for i in json_data[0][str(ctx.guild.id)][1]['games']['guess']:
                        json_data[0][str(ctx.guild.id)][1]['games']['guess'].remove(i)
                except:
                    print('Ошибка №0 команда очистить-загадки')
                else:
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb=discord.Embed(
                colour=discord.Color.green(),
                description=f'✅ **Список успешно стёрт**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['clear-lot-of-words','очистить-много-слов','очистить много слов'])
    @commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
    async def очистить_много_слов(self,ctx, *args):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            with open(filename, mode='w') as f:
                try:
                    for arg in args:
                        if arg.lower() in json_data[0][str(ctx.guild.id)][1]['games']['guess']:
                            json_data[0][str(ctx.guild.id)][1]['games']['guess'].remove(arg.lower())
                except:
                    print('Ошибка №0 команда очистить-много-слов')
                else:
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb=discord.Embed(
                colour=discord.Color.green(),
                description=f'✅ **Вы успешно удалили {args}**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['clear-phrase','очистить-фразу','очистить фразу'])
    @commands.has_any_role(670337141745778688,'🤔Ведущий "Угадай-ка"')
    async def очистить_фразу(self,ctx, *, arg):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if arg.lower() in json_data[0][str(ctx.guild.id)][1]['games']['guess']:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['games']['guess'].remove(arg.lower())
                    except:
                        print('Ошибка №0 очистить-фразу')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Вы успешно удалили {arg.lower()}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description=f'❌ **{arg.lower()} вне списка!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['start','begin'])
    @commands.has_any_role(686912849041424385,'👱🏿Ведущий "Крестики-нолики"')
    async def начать(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            emb = discord.Embed(title='Крестики-нолики', colour=discord.Color.blue())
            emb.add_field(name='Набор игроков (до 2)', value='Сыграем? Кликните эмоцию ниже, чтобы вступить в игру. ✅')
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
            message01 = await ctx.send(embed = emb)
            await message01.add_reaction('✅')
            @commands.Cog.listener()
            async def on_raw_reaction_add(payload):
                user = self.client.get_user(payload.user_id)
                channel = self.client.get_channel(payload.channel_id)
                if payload.message_id==message01.id and str(payload.emoji)=='✅' and not user.bot:
                    if random.randint(1,2)==1 and json_data[0][str(ctx.guild.id)][1]['games']['player1']=='':
                        json_data[0][str(ctx.guild.id)][1]['games']['player1']=user.name
                        await channel.send(f'**{user.name} - играющий за крестик!**')
                    elif random.randint(1,2)==2 and json_data[0][str(ctx.guild.id)][1]['games']['player2']=='':
                        json_data[0][str(ctx.guild.id)][1]['games']['player2']=user.name
                        await channel.send(f'**{user.name} - играющий за нолик!**')
            @commands.Cog.listener()
            async def on_raw_reaction_remove(payload):
                user = self.client.get_user(payload.user_id)
                channel = self.client.get_channel(payload.channel_id)
                if payload.message_id==message01.id and str(payload.emoji)=='✅' and not user.bot:
                    if user.name==json_data[0][str(ctx.guild.id)][1]['games']['player1']:
                        json_data[0][str(ctx.guild.id)][1]['games']['player1']=''
                        await channel.send(f'**{user.name} - играющий за крестик удалён!**')
                    if user.name==json_data[0][str(ctx.guild.id)][1]['games']['player2']:
                        json_data[0][str(ctx.guild.id)][1]['games']['player2']=''
                        await channel.send(f'**{user.name} - играющий за нолик удалён!**')
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['ход-крестик','ход-крестика','ход крестика','ход крестик'])
    async def ходкрестик(self,ctx,move=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if author.name == json_data[0][str(ctx.guild.id)][1]['games']['player1']:
                turn = 'X'
                game = True
                while game:
                    if move == '':
                        break
                    elif json_data[0][str(ctx.guild.id)][1]['games']['TheBoard'][move] != ' ':
                        message = await ctx.send('**❌ Ошибка  ** {} **- здесь!**'.format(json_data[0][str(ctx.guild.id)][1]['games']['TheBoard'][move]))
                        await message.edit(content=' **📍 Поменяйте ваш ход! **',delete_after=10.0)
                        break
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['games']['TheBoard'][move] = turn
                        except:
                            print('Ошибка №0 команда ход-крестик')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
                    f'''
                    |{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topM']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR']}|\n
                    |{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midL']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM']}|\n
                    |{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowL']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR']}|
                    ''')
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                    await ctx.send(embed=emb)
                    if 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topM'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR'] or 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midL'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midR'] or 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM']:
                        await ctx.send('{} выйграл'.format(json_data[0][str(ctx.guild.id)][1]['games']['player1']))
                    elif 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midL'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowL'] or 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topM'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM'] or 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midR'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR']:
                        await ctx.send('{} выйграл'.format(json_data[0][str(ctx.guild.id)][1]['games']['player1']))
                    elif 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR'] or 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'X'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowL']:
                        await ctx.send('{} выйграл'.format(json_data[0][str(ctx.guild.id)][1]['games']['player1']))
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description=f'❌ **Вы не первый игрок!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['ход-нолик','ход-нолика','ход нолика','ход нолик'])
    async def ходнолик(self,ctx,move=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if author.name == json_data[0][str(ctx.guild.id)][1]['games']['player2']:
                turn = 'O'
                game = True
                while game:
                    if move == '':
                        break
                    elif json_data[0][str(ctx.guild.id)][1]['games']['TheBoard'][move] != ' ':
                        await ctx.send('**❌ Ошибка ** ' + json_data[0][str(ctx.guild.id)][1]['games']['TheBoard'][move] + '** - здесь!**')
                        await ctx.send(' **📍 Поменяйте ваш ход!**')
                        break
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['games']['TheBoard'][move] = turn
                        except:
                            print('Ошибка №0 команда ход-нолик')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title='**Крестики-нолики**', colour=discord.Color.dark_blue(),description=
                    f'''
                    |{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topM']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR']}|\n
                    |{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midL']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM']}|\n
                    |{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowL']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM']}|{json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR']}|
                    ''')
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                    await ctx.send(embed=emb)
                    if 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topM'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR'] or 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midL'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midR'] or 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM']:
                        await ctx.send('{} выйграл'.format(json_data[0][str(ctx.guild.id)][1]['games']['player2']))
                    elif 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midL'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowL'] or 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topM'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowM'] or 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midR'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR']:
                        await ctx.send('{} выйграл'.format(json_data[0][str(ctx.guild.id)][1]['games']['player2']))
                    elif 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topL'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowR'] or 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['topR'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['midM'] and 'O'==json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']['lowL']:
                        await ctx.send('{} выйграл'.format(json_data[0][str(ctx.guild.id)][1]['games']['player2']))
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description=f'❌ **Вы не второй игрок!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['end','complete'])
    @commands.has_any_role(686912849041424385,'👱🏿Ведущий "Крестики-нолики"')
    async def завершить(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            if json_data[0][str(ctx.guild.id)][1]['games']['player1']!='' and json_data[0][str(ctx.guild.id)][1]['games']['player2']!='':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['games']['player1']=''
                        json_data[0][str(ctx.guild.id)][1]['games']['player2']=''
                    except:
                        print('Ошибка №0 команда завершить')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Играюшие очищены!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                message = await ctx.send(embed=emb)
                with open(filename, mode='w') as f:
                    try:
                        for move in json_data[0][str(ctx.guild.id)][1]['games']['TheBoard']:
                            json_data[0][str(ctx.guild.id)][1]['games']['TheBoard'][move] = ' '
                    except:
                        print('Ошибка №1 команда завершить')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Ячейки очищены!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await message.edit(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description=f'❌ **Слишком мало игроков для стирания списка!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
    @commands.command(aliases=['rules'])
    async def правила(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['games']=='on':
            emb = discord.Embed(title='**Правила крестики-нолики**', colour=discord.Color.red(), description='Игра на 2 игрока, один играет за крестик, другой за нолик, \nпобеду можно засчитать только при вертикальном , горизонтальном или диагональном пересечении 3 одинаковых единиц')
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
            emb.set_image(url='https://i.absurdopedia.net/thumb/c/ca/XO3.png/300px-XO3.png')
            emb.set_thumbnail(url='https://2.bp.blogspot.com/-EdTXGeagmLU/VK8XQP_TspI/AAAAAAAAB9o/lqnJLY7PlCQ/s1600/%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%B8%D0%BA-%D0%BD%D0%BE%D0%BB%D0%B8%D0%BA.jpg')
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент GAMES в настройках!**')
def setup(client):
    client.add_cog(games(client))