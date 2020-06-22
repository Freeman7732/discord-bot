#!/usr/local/bin/python
# coding: utf-8
import discord
import json
import random
import asyncio
from collections import Counter
from discord.ext import commands,tasks
from discord.ext.commands import BucketType
filename='all_data.json'

class economy(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.Cog.listener()
    async def on_message(self,message):
        author=message.author
        try:
            with open(filename, mode='r') as f:
                json_data = json.load(f)
        except json.JSONDecodeError:
            print('!!!!СРОЧНО ПРЕДПРИМИТЕ МЕРЫ, ПО НЕИЗВЕСТНОЙ ПРИЧИНЕ ФАЙЛ С ДАННЫМИ СТЁРСЯ!!!!')
        else:
            if str(message.guild.id) in json_data[0]:
                if json_data[0][str(message.guild.id)][0]['economy']=='on':
                    if len(json_data[0][str(message.guild.id)][1]['economy']['money_on_channnels'])>0 and len(json_data[0][str(message.guild.id)][1]['economy']['money_off_channnels'])>0:
                        if str(message.channel.id) in json_data[0][str(message.guild.id)][1]['economy']['money_on_channnels'] and str(message.guild.id) not in json_data[0][str(message.guild.id)][1]['economy']['money_off_channnels']:
                            if str(author.id) not in json_data[0][str(message.guild.id)][1]['economy']['limit1'] and not author.bot:
                                if json_data[0][str(message.guild.id)][1]['economy']['balance']!='inf':
                                    summa = json_data[0][str(message.guild.id)][1]['economy']['balance'][str(author.id)]+random.randint(15,25)
                                    Quintillion=10**18
                                    with open(filename,mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['limit1'].append(str(author.id))
                                        except:
                                            print('Ошибка №0')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    if summa<=Quintillion:
                                        with open(filename, mode='w') as f:
                                            try:
                                                json_data[0][str(message.guild.id)][1]['economy']['balance'][str(author.id)]=summa
                                            except:
                                                print('Ошибка №1')
                                            else:
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                        await asyncio.sleep(60)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(message.guild.id)][1]['economy']['limit1'].remove(str(author.id))
                                            except:
                                                print('Ошибка №2')
                                            else:
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    else:
                                        with open(filename, mode='w') as f:
                                            try:
                                                json_data[0][str(message.guild.id)][1]['economy']['balance'][str(author.id)]=Quintillion
                                            except:
                                                print('Ошибка №3')
                                            else:
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                                        await asyncio.sleep(60)
                                        with open(filename,mode='w') as f:
                                            try:
                                                json_data[0][str(message.guild.id)][1]['economy']['limit1'].remove(str(author.id))
                                            except:
                                                print('Ошибка №4')
                                            else:
                                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                    else:
                        if str(author.id) not in json_data[0][str(message.guild.id)][1]['economy']['limit1'] and not author.bot:
                            if json_data[0][str(message.guild.id)][1]['economy']['balance']!='inf':
                                summa = json_data[0][str(message.guild.id)][1]['economy']['balance'][str(author.id)]+random.randint(15,25)
                                Quintillion=10**18
                                with open(filename,mode='w') as f:
                                    try:
                                        json_data[0][str(message.guild.id)][1]['economy']['limit1'].append(str(author.id))
                                    except:
                                        print('Ошибка №5')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                if summa<=Quintillion:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['balance'][str(author.id)]=summa
                                        except:
                                            print('Ошибка №6')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await asyncio.sleep(60)
                                    with open(filename,mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['limit1'].remove(str(author.id))
                                        except:
                                            print('Ошибка №7')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                else:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['balance'][str(author.id)]=Quintillion
                                        except:
                                            print('Ошибка №7')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await asyncio.sleep(60)
                                    with open(filename,mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['limit1'].remove(str(author.id))
                                        except:
                                            print('Ошибка №8')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
    @commands.command(aliases=['set-currency','установить валюту','установить-валюту','set currency'])
    @commands.has_permissions(manage_server=True)
    async def валюта(self,ctx,currency:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            with open(filename,mode='w') as f:
                try:
                    json_data[0][str(ctx.guild.id)][1]['economy']['value']=currency
                except:
                    print('Ошибка №9')
                else:
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'✅**{ctx.author.name} успешно установил валюту на {currency}')
        else:
            await ctx.send('❌** Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['set-start-balance','set start balance','установить-начальный-баланс','установить начальный баланс'])
    async def ssb(self,ctx,integer:int):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            with open(filename,mode='w') as f:
                try:
                    json_data[0][str(ctx.guild.id)][1]['economy']['start-balance']=integer
                except:
                    print('Ошибка №10')
                else:
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'✅**{ctx.author.name} успешно установил стартовый баланс на {integer}')
        else:
            await ctx.send('❌** Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['бал','bal','balance'])
    async def баланс(self,ctx,member:discord.Member=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if member!=None:
                member_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]
                value = json_data[0][str(ctx.guild.id)][1]['value']
                emb = discord.Embed(title=f'**Баланс** {member.name}', colour=discord.Color.dark_green(), description=f'{member_balance} {value}')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
            elif member==None:
                member_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(ctx.author.id)]
                value = json_data[0][str(ctx.guild.id)][1]['value']
                emb = discord.Embed(title=f'**Баланс** {ctx.author.name}', colour=discord.Color.dark_green(), description=f'{member_balance} {value}')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['give','pay','отдать'])
    async def дать(self,ctx,member:discord.Member,number:str):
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
            Quintillion=10**18
            if author_balance!='inf':
                if number not in ['inf','infinite']:
                    if member != author and int(number)<=author_balance and int(number)>0:
                        emb = discord.Embed(title=f'**{author.name} отдал деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{member_balance+int(number)} {value} - новый баланс данного человека!')
                        if member_balance+int(number)>=Quintillion:
                            with open(filename, mode='w') as f:
                                author_balance -= int(number)
                                member_balance = Quintillion
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send(embed=emb)
                        else:
                            with open(filename, mode='w') as f:
                                author_balance -= int(number)
                                member_balance += int(number)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send(embed=emb)
            elif author_balance=='inf':
                if number in ['inf','infinite']:
                    if member != author:
                        emb = discord.Embed(title=f'**{author.name} отдал деньги {member.name}**', colour=discord.Color.dark_green(), description=f'inf {value} - новый баланс данного человека!')
                        with open(filename, mode='w') as f:
                            author_balance = 0
                            member_balance = 'inf'
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(embed=emb)
                else:
                    if member != author and int(number)>0:
                        emb = discord.Embed(title=f'**{author.name} отдал деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{member_balance+int(number)} {value} - новый баланс данного человека!')
                        if member_balance+int(number)>=Quintillion:
                            with open(filename, mode='w') as f:
                                member_balance = Quintillion
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send(embed=emb)
                        else:
                            with open(filename, mode='w') as f:
                                member_balance = member_balance+int(number)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['добавить','add_money'])
    @commands.has_permissions(administrator=True)
    async def addmoney(self,ctx,member:discord.Member,number:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            member_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(member.id)]
            value = json_data[0][str(ctx.guild.id)][1]['value']
            Quintillion=10**18
            if number.lower() not in ['inf','infinite']:
                if int(number)>0:
                    if member_balance+number<=Quintillion:
                        with open(filename, mode='w') as f:
                            member_balance += int(number)
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(title=f'**{ctx.author.name} добавил деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{member_balance} {value} - новый баланс данного человека!')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await ctx.send(embed=emb)
                    else:
                        with open(filename, mode='w') as f:
                            member_balance = Quintillion
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(title=f'**{ctx.author.name} добавил деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{Quintillion} {value} - новый баланс данного человека!')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await ctx.send(embed=emb)
            elif number.lower() in ['inf','infinite']:
                with open(filename, mode='w') as f:
                    member_balance = 'inf'
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb = discord.Embed(title=f'**{ctx.author.name} добавил деньги {member.name}**', colour=discord.Color.dark_green(), description=f'{member_balance} {value} - новый баланс данного человека!')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['casino','bet','ставка'])
    async def казино(self,ctx,number:int,slot:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            value = json_data[0][str(ctx.guild.id)][1]['value']
            Quintillion=10**18
            if number<=author_balance and number>0:
                if slot.lower() in ['red','красный','красное'] or slot.lower() in ['black','чёрный','чёрное']:
                    with open(filename, mode='w') as f:
                        author_balance -= number
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    if slot.lower()==random.choice(['red','black']):
                        if author_balance+number*2<=Quintillion:
                            with open(filename, mode='w') as f:
                                author_balance += number*2
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb = discord.Embed(title=f'**{author.name} выйграл(-a) казино', colour=discord.Color.dark_green(), description=f'{number*2} {value}')
                            emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                            emb.set_thumbnail(url=ctx.guild.icon_url)
                            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                            await ctx.send(embed=emb)
                        else:
                            with open(filename, mode='w') as f:
                                author_balance = Quintillion
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb = discord.Embed(title=f'**{author.name} выйграл(-a) казино', colour=discord.Color.dark_green(), description=f'{Quintillion} {value}')
                            emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                            emb.set_thumbnail(url=ctx.guild.icon_url)
                            emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                            await ctx.send(embed=emb)
                    else:
                        await ctx.send(f'**🚩 {author.mention} Вы теряете свои средства!**')
                else:
                    await ctx.send('❌ **На данный момент доступны слоты: red и black**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['work','раб','working','заработать'])
    @commands.cooldown(1,21600,type=BucketType.user)
    async def работать(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            value = json_data[0][str(ctx.guild.id)][1]['value']
            Quintillion=10**18
            if author_balance!='inf':
                if author_balance+random.randint(100,1000)<=Quintillion:
                    with open(filename, mode='w') as f:
                        author_balance += random.randint(100,1000)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title=f'**{author.name} заработал(-a)**', colour=discord.Color.dark_green(), description=f'{random.randint(100,1000)} {value}!')
                    emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
                else:
                    with open(filename, mode='w') as f:
                        author_balance = Quintillion
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(title=f'**{author.name} заработал(-a)**', colour=discord.Color.dark_green(), description=f'{Quintillion} {value}!')
                    emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyComunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['free','bonus','бонус'])
    @commands.cooldown(1,86400,type=BucketType.user)
    async def халява(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            value = json_data[0][str(ctx.guild.id)][1]['value']
            Quintillion=10**18
            if author_balance+random.randint(1000,10000)<=Quintillion:
                with open(filename, mode='w') as f:
                    author_balance += random.randint(1000,10000)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb = discord.Embed(title=f'**{author.name} получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description=f'{random.randint(1000,10000)} {value}!')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
            else:
                with open(filename, mode='w') as f:
                    author_balance = Quintillion
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb = discord.Embed(title=f'**{author.name} получил(-a) дневной бонус**', colour=discord.Color.dark_green(), description=f'{Quintillion} {value}')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['добавить_бизнес','доб_бизнес','append_buisness'])
    @commands.has_permissions(administrator=True)
    async def business_add(self,ctx,price:int,income:int,*,name:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            with open(filename, mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['business'][name] = []
                json_data[0][str(ctx.guild.id)][1]['business'][name].insert(0,price)
                json_data[0][str(ctx.guild.id)][1]['business'][name].insert(1,income)
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'**{ctx.author.mention} добавил бизнес под названием {name} с прибылью {income} и ценой {price} ✅!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['rm_business','business_rm','биз_уд','удалить_бизнес'])
    @commands.has_permissions(administrator=True)
    async def business_remove(self,ctx,*,name:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if name in json_data[0][str(ctx.guild.id)][1]['business']:
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business'].pop(name)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'**{ctx.author.mention} успешно удлали бизнес под названием {name} ✅!**')
            else:
                await ctx.send(f'{ctx.author.mention} такого бизнеса нет')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['ed_business','business_ed','биз_ред','редактировать_бизнес'])
    @commands.has_permissions(administrator=True)
    async def business_edit(self,ctx,price:int,income:int,*,name:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if name in json_data[0][str(ctx.guild.id)][1]['business']:
                current_business=json_data[0][str(ctx.guild.id)][1]['business'][name]
                with open(filename,mode='w') as f:
                    current_business.remove(current_business[0])
                    current_business.remove(current_business[1])
                    current_business.insert(0,price)
                    current_business.insert(1,income)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'**{ctx.author.mention} изменил бизнес под названием {name} ✅!**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} Вы не можете изменить бизнес под названием {name} т.к. его нет в списке бизнесов!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['business'])
    async def бизнесы(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            c = Counter(json_data[0][str(ctx.guild.id)][1]['business']).most_common()
            i2=''
            for i in c:
                if i!=c[-1]:
                    i2+=f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{i[0]}** - **{i[1]} {value}**\n╋━━━━━━◥◣◆◢◤━━━━━━━╋\n'
                else:
                    i2+=f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{i[0]}** - **{i[1]} {value}**\n╋━━━━━━◥◣◆◢◤━━━━━━━╋'
            emb=discord.Embed(title=f'**Бизнесы {ctx.guild.name}**',colour=discord.Color.orange(),description=f'{i2}')
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['buy_business','купить_бизнес'])
    async def приобрести(self,ctx,*,name:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            if author_balance>=json_data[0][str(ctx.guild.id)][1]['business'][name][0] and json_data[0][str(ctx.guild.id)][1]['business_owners'][str(author.id)]==None:
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business_owners'][str(author.id)]=name
                    author_balance-=json_data[0][str(ctx.guild.id)][1]['business'][name][0]
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                @tasks.loop(hours=24)
                async def start1():
                    with open(filename, mode='r') as f:
                        json_data = json.load(f)
                    if str(author.guild.id) in json_data[0] and json_data[0][str(author.guild.id)][0]['economy']=='on':
                        author_balance = json_data[0][str(author.guild.id)][1]['balance'][str(author.id)]
                        author_business = json_data[0][str(author.guild.id)][1]['business_owners'][str(author.id)]
                        Quintillion=10**18
                        if str(author.id) in json_data[0][str(author.guild.id)][1]['business_owners']:
                            сумма2=author_balance+random.randint(1,json_data[0][str(ctx.guild.id)][1]['business'][author_business][1])
                            if сумма2<=Quintillion:
                                with open(filename, mode='w') as f:
                                    author_balance=сумма2
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            else:
                                with open(filename, mode='w') as f:
                                    author_balance=Quintillion
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                start1.start()
            else:
                await ctx.send('**❌ У вас недостаточно средств, либо у вас уже есть бизнес!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['sell_business','продать_бизнес'])
    async def продать(self,ctx,*,name:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            if str(author.id) in json_data[0][str(ctx.guild.id)][1]['business_owners']:
                with open(filename, mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['business_owners'][str(author.id)]=None
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                Quintillion=10**18
                сумма3=author_balance>=json_data[0][str(ctx.guild.id)][1]['business'][name][0]//3
                if сумма3<=Quintillion:
                    with open(filename, mode='w') as f:
                        author_balance=сумма3
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{author.mention} **вернул** {сумма3} **{value}! ✅**')
                else:
                    with open(filename, mode='w') as f:
                        author_balance=Quintillion
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'{author.mention} ** вернул {Quintillion} {value}! ✅**')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} У вас нет бизнеса!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['marry'])
    async def брак(self,ctx,member:discord.Member):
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
                if author_balance!='inf' and member_balance!='inf':
                    if author_balance>=2000 and member_balance>=2000 and author_marry==None and member_marry==None:
                        emb = discord.Embed(title=f'**{author.name} женится**', colour=discord.Color.dark_green(), description=f'**{author.name} предложил поженится {member.name}\nУ {member.name} 30 секунд нажать на реакцию ниже!**')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        message2 = await ctx.send(embed=emb)
                        emoji = '✅'
                        await message2.add_reaction(emoji)
                        try:
                            react, user = await self.client.wait_for('reaction_add', timeout= 30.0, check= lambda react, user: user == member and react.message==message2 and react.emoji=='✅')
                        except asyncio.TimeoutError:
                            with open(filename, mode='w') as f:
                                author_marry=None
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('Время вышло',delete_after=5.0)
                        else:
                            with open(filename, mode='w') as f:
                                author_balance -= 2000
                                member_balance -= 2000
                                author_marry=str(member.id)
                                member_marry=str(author.id)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('**Вы успешно поженились ✅!**')
                            for reaction in message2.reactions:
                                await message2.remove_reaction(reaction)
                    else:
                        value=json_data[0][str(ctx.guild.id)][1]['value']
                        await ctx.send(f'**❌ Вы не можете вступить в брак с балансом ниже 2к {value}, либо кто-то из вас уже женат)**')
                elif author_balance=='inf' and member_balance!='inf':
                    if member_balance>=2000 and author_marry==None and member_marry==None:
                        emb = discord.Embed(title=f'**{author.name} женится**', colour=discord.Color.dark_green(), description=f'**{author.name} предложил поженится {member.name}\nУ {member.name} 30 секунд нажать на реакцию ниже!**')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        message2 = await ctx.send(embed=emb)
                        emoji = '✅'
                        await message2.add_reaction(emoji)
                        try:
                            react, user = await self.client.wait_for('reaction_add', timeout= 30.0, check= lambda react, user: user == member and react.message==message2 and react.emoji=='✅')
                        except asyncio.TimeoutError:
                            with open(filename, mode='w') as f:
                                author_marry=None
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('Время вышло',delete_after=5.0)
                        else:
                            with open(filename, mode='w') as f:
                                member_balance -= 2000
                                author_marry=str(member.id)
                                member_marry=str(author.id)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('**Вы успешно поженились ✅!**')
                            for reaction in message2.reactions:
                                await message2.remove_reaction(reaction)
                    else:
                        value=json_data[0][str(ctx.guild.id)][1]['value']
                        await ctx.send(f'**❌ Вы не можете вступить в брак с человеком, чей баланс ниже 2к {value}, либо кто-то из вас уже женат)**')
                elif author_balance!='inf' and member_balance=='inf':
                    if author_balance>=2000 and author_marry==None and member_marry==None:
                        emb = discord.Embed(title=f'**{author.name} женится**', colour=discord.Color.dark_green(), description=f'**{author.name} предложил поженится {member.name}\nУ {member.name} 30 секунд нажать на реакцию ниже!**')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        message2 = await ctx.send(embed=emb)
                        emoji = '✅'
                        await message2.add_reaction(emoji)
                        try:
                            react, user = await self.client.wait_for('reaction_add', timeout= 30.0, check= lambda react, user: user == member and react.message==message2 and react.emoji=='✅')
                        except asyncio.TimeoutError:
                            with open(filename, mode='w') as f:
                                author_marry=None
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('Время вышло',delete_after=5.0)
                        else:
                            with open(filename, mode='w') as f:
                                author_balance -= 2000
                                author_marry=str(member.id)
                                member_marry=str(author.id)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('**Вы успешно поженились ✅!**')
                            for reaction in message2.reactions:
                                await message2.remove_reaction(reaction)
                    else:
                        value=json_data[0][str(ctx.guild.id)][1]['value']
                        await ctx.send(f'**❌ Вы не можете вступить в брак с балансом ниже 2к {value}, либо кто-то из вас уже женат)**')
                elif author_balance=='inf' and member_balance=='inf':
                    if author_marry==None and member_marry==None:
                        emb = discord.Embed(title=f'**{author.name} женится**', colour=discord.Color.dark_green(), description=f'**{author.name} предложил поженится {member.name}\nУ {member.name} 30 секунд нажать на реакцию ниже!**')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        message2 = await ctx.send(embed=emb)
                        emoji = '✅'
                        await message2.add_reaction(emoji)
                        try:
                            react, user = await self.client.wait_for('reaction_add', timeout= 30.0, check= lambda react, user: user == member and react.message==message2 and react.emoji=='✅')
                        except asyncio.TimeoutError:
                            with open(filename, mode='w') as f:
                                author_marry=None
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('Время вышло',delete_after=5.0)
                        else:
                            with open(filename, mode='w') as f:
                                author_marry=str(member.id)
                                member_marry=str(author.id)
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send('**Вы успешно поженились ✅!**')
                            for reaction in message2.reactions:
                                await message2.remove_reaction(reaction)
                    else:
                        value=json_data[0][str(ctx.guild.id)][1]['value']
                        await ctx.send(f'**❌ Вы не можете вступить в брак кто-то из вас уже женат**')
            else:
                await ctx.send(f'**❌ Вы не можете вступить в брак с самим собой**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['divorce'])
    async def развод(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_marry=json_data[0][str(ctx.guild.id)][1]['marry'][str(author.id)]
            if author!=None:
                user = ctx.guild.get_member(author_marry)
                with open(filename, mode='w') as f:
                    author_marry=None
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'** {author.name} успешно развёлся с {user.mention}**')
            else:
                await ctx.send(f'**🚩 {ctx.author.mention} Вы не женаты 🚩**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['s_add','шоп_адд','добавить_роль'])
    @commands.has_permissions(administrator=True)
    async def shop_add(self,ctx,role:discord.Role,price:int):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['value']
            with open(filename,mode='w') as f:
                json_data[0][str(ctx.guild.id)][1]['shop'][role.name]=price
                json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(f'{ctx.author.mention} добавил роль {role.name} в магазин за {price} {value}')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['s_rm','шоп_ремув','удалить_роль'])
    @commands.has_permissions(administrator=True)
    async def shop_remove(self,ctx,role:discord.Role):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if role.name in json_data[0][str(ctx.guild.id)][1]['shop']:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['shop'].pop(role.name)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} удалил роль {role.name} из магазина')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} такой роли не существует в магазине!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['s_ed','шоп_эд','изменить_роль','редактировать_шоп'])
    @commands.has_permissions(administrator=True)
    async def shop_edit(self,ctx,role:discord.Role,price:int):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if role.name in json_data[0][str(ctx.guild.id)][1]['shop']:
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['shop'][role.name]=price
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} удалил роль {role.name} из магазина')
            else:
                await ctx.send(f'**❌ {ctx.author.mention} такой роли не существует в магазине!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['shop'])
    async def магазин(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['value']
            c = Counter(json_data[0][str(ctx.guild.id)][1]['shop']).most_common()
            i2=''
            for i in c:
                if i!=c[-1]:
                    i2+=f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{i[0]}**: **{i[1]} {value}**\n╋━━━━━━◥◣◆◢◤━━━━━━━╋\n'
                else:
                    i2+=f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{i[0]}**: **{i[1]} {value}**\n╋━━━━━━◥◣◆◢◤━━━━━━━╋'
            emb = discord.Embed(title=f'**Магазин {ctx.guild.name}**',colour=discord.Color.orange(),description=f'{i2}')
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['buy_role','купить_роль'])
    async def купить(self,ctx,*,role=discord.Role):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_balance=json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            if role.name in json_data[0][str(ctx.guild.id)][1]['shop']:
                if author_balance!='inf':
                    if author_balance>=json_data[0][str(ctx.guild.id)][1]['shop'][role.name]:
                        with open(filename, mode='w') as f:
                            author_balance -= json_data[0][str(ctx.guild.id)][1]['shop'][role.name]
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await author.add_roles(role)
                        await ctx.send(f'**Вы успешно приобрели {role.name} !**')
                    else:
                        await ctx.send(f'**❌ У вас недостаточно средств для покупки роли под названием {role.name}!**')
                elif author_balance=='inf':
                    await author.add_roles(role)
                    await ctx.send(f'**Вы успешно приобрели {role.name} !**')
            else:
                await ctx.send('**❌ Такой роли нет! **')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['sell_role'])
    async def продать_роль(self,ctx,*,name1=None):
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
                role=discord.utils.get(ctx.guild.roles,name=name1)
                if role in author.roles:
                    if author_balance!='inf':
                        summary6 = author_balance+json_data[0][str(ctx.guild.id)][1]['shop'][name1]//3
                        Quintillion=10**18
                        if summary6<=Quintillion:
                            with open(filename, mode='w') as f:
                                author_balance += json_data[0][str(ctx.guild.id)][1]['shop'][name1]//3
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await author.remove_roles(role)
                            await ctx.send(f'**Вы успешно продали {name1} и вернули {shop0//3} {value}**✅')
                        else:
                            with open(filename, mode='w') as f:
                                author_balance = Quintillion
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                    elif author_balance=='inf':
                        await author.remove_roles(role)
                        await ctx.send(f'**Вы успешно продали {name1} **✅')
            else:
                await ctx.send('**❌ Такой роли нет!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['open_case'])
    async def открыть_кейс(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_balance = json_data[0][str(ctx.guild.id)][1]['balance'][str(author.id)]
            shop228 = json_data[0][str(ctx.guild.id)][1]['shop']
            if author_balance!='inf':
                if author_balance>=15000:
                    with open(filename, mode='w') as f:
                        author_balance -= 15000
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send('**С вашего счёта снято 15000 монет, ждите прокрутки барабана!✅**')
                    if random.randint(1,15)==15:
                        for (key, value) in shop228.items():
                            if value == max(shop228.values()):
                                role = discord.utils.get(ctx.guild.roles, name=key)
                        await author.add_roles(role)
                        await ctx.send(f'**{author.name} тебе выпал {role.name}✅**')
                    elif random.randint(1,30)==30:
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
            elif author_balance=='inf':
                await ctx.send('**Ждите прокрутки барабана!✅**')
                if random.randint(1,15)==15:
                    for (key, value) in shop228.items():
                        if value == max(shop228.values()):
                            role = discord.utils.get(ctx.guild.roles, name=key)
                    await author.add_roles(role)
                    await ctx.send(f'**{author.name} тебе выпал {role.name}✅**')
                elif random.randint(1,30)==30:
                    shop228.values().sort()
                    shop228.values().pop()
                    for (key, value) in shop228.items():
                        if value == random.choice(shop228.values()):
                            role = discord.utils.get(ctx.guild.roles, name=key)
                    if role in ctx.guild.roles:
                        await author.add_roles(role)
                        await ctx.send(f'**{author.mention} тебе выпал {role} ✅**')
                else:
                    await ctx.send('**🚩 Вам не повезло!**')
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['profile'])
    async def профиль(self,ctx):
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
                user=ctx.guild.get_member(author_marry)
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: {author.name} женат на {user.mention}\nВладеет бизнесом: {author_business}')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
            elif author_marry!=None:
                user=ctx.guild.get_member(author_marry)
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: {author.name} женат на {user.mention}\nНе имеет бизнеса')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
            elif author_business!=None:
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: Не  женат\nВладеет бизнесом: {author_business}')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
            else:
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.dark_green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: Не женат\nНе имеет бизнеса')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
def setup(client):
    client.add_cog(economy(client))