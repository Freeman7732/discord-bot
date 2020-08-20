#!/usr/local/bin/python
# coding: utf-8
import discord
import json
import random
import asyncio
from typing import Optional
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
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if message.guild!=None:
            if json_data[0][str(message.guild.id)][0]['economy']=='on':
                if len(json_data[0][str(message.guild.id)][1]['economy']['disabled-money-channels'])!=0:
                    if message.channel.id not in json_data[0][str(message.guild.id)][1]['economy']['disabled-money-channels']:
                        if author.id not in json_data[0][str(message.guild.id)][1]['economy']['limit'] and not author.bot:
                            if json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                                summa = json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+random.randint(15,25)
                                Quintillion=10**18
                                with open(filename,mode='w') as f:
                                    try:
                                        json_data[0][str(message.guild.id)][1]['economy']['limit'].append(author.id)
                                    except:
                                        print('Ошибка №0 ивент on_message файл economy.py')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                if summa<=Quintillion:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+=random.randint(15,25)
                                        except:
                                            print('Ошибка №1 ивент on_message файл economy.py')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    await asyncio.sleep(60)
                                    with open(filename,mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['limit'].remove(author.id)
                                        except:
                                            print('Ошибка №2 ивент on_message файл economy.py')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                else:
                    if author.id not in json_data[0][str(message.guild.id)][1]['economy']['limit'] and not author.bot:
                        if json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                            summa = json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+random.randint(15,25)
                            Quintillion=10**18
                            with open(filename,mode='w') as f:
                                try:
                                    json_data[0][str(message.guild.id)][1]['economy']['limit'].append(author.id)
                                except:
                                    print('Ошибка №3 ивент on_message файл economy.py')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            if summa<=Quintillion:
                                with open(filename, mode='w') as f:
                                    try:
                                        json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+=random.randint(15,25)
                                    except:
                                        print('Ошибка №4 ивент on_message файл economy.py')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                await asyncio.sleep(60)
                                with open(filename,mode='w') as f:
                                    try:
                                        json_data[0][str(message.guild.id)][1]['economy']['limit'].remove(author.id)
                                    except:
                                        print('Ошибка №5 ивент on_message файл economy.py')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
    @commands.command(aliases=['бал','bal','balance'])
    async def баланс(self,ctx,member:Optional[discord.Member]):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if member!=None:
                member_balance = json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]
                value = json_data[0][str(ctx.guild.id)][1]['economy']['value']
                emb = discord.Embed(
                    colour=discord.Color.orange(), 
                    description=f'{member_balance} {value}\n #{Counter(json_data[0][str(ctx.guild.id)][1]["economy"]["main"]["balance"]).most_common().index(str(member.id))}'
                )
                emb.set_author(name=f'{member.name}#{member.discriminator}', icon_url=member.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                author_balance = json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][str(ctx.author.id)][0]
                value = json_data[0][str(ctx.guild.id)][1]['economy']['value']
                emb = discord.Embed(
                    colour=discord.Color.orange(), 
                    description=f'{author_balance} {value}\n #{Counter(json_data[0][str(ctx.guild.id)][1]["economy"]["main"]["balance"]).most_common().index(str(ctx.author.id))}'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['give','pay','отдать','give-money','givemoney','give_money'])
    async def дать(self,ctx,member:discord.Member,amount:str):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['economy']['value']
            Quintillion=10**18
            if member != author:
                if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]>=int(amount):
                    if int(amount)>0:
                        if int(amount)<=Quintillion:
                            if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                                if amount.lower() not in ['all','everything','every','всё']:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)] -= int(amount)
                                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)] += int(amount)
                                        except:
                                            print('Ошибка №0 команда pay')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb = discord.Embed(
                                        colour=discord.Color.green(), 
                                        description=f'{author.mention}\n\n✅ {member.mention} **получил ваши {int(amount)} {value}**'
                                    )
                                    emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb)
                                elif amount.lower() in ['all','everything','every','всё']:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)] += json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]
                                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)] -= json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]
                                        except:
                                            print('Ошибка №1 команда pay')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb = discord.Embed(
                                        colour=discord.Color.green(), 
                                        description=f'{author.mention}\n\n✅ {member.mention} **получил все ваши {value}**'
                                    )
                                    emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb)
                                else:
                                    emb=discord.Embed(
                                        colour=discord.Color.red(),
                                        description=f'❌ **Сумма перевода должна быть "all" или целым числом**'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    await ctx.send(embed=emb,delete_after=10.0)
                            else:
                                if amount.lower() in ['inf','infinite','infinity','бесконечно','беск','инфинити','инф'] or amount.lower() in ['all','everything','every','всё']:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]=0
                                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]='inf'
                                        except:
                                            print('Ошибка №2 команда pay')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb = discord.Embed(
                                        colour=discord.Color.green(), 
                                        description=f'{author.mention}\n\n✅ {member.mention} **получил все ваши {value}**'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb)
                                else:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]+=int(amount)
                                        except:
                                            print('Ошибка №3 команда pay')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    emb = discord.Embed(
                                        colour=discord.Color.green(), 
                                        description=f'{author.mention}\n\n✅ {member.mention} **получил ваши {int(amount)} {value}**'
                                    )
                                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                    await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Color.red(),
                                description=f'❌ **Сумма не должна быть больше квинтиллона**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb=discord.Embed(
                            colour=discord.Color.red(),
                            description=f'❌ **Сумма должна быть больше нуля**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Color.red(),
                        description=f'❌ **Недостаточно средств**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description=f'❌ **Не пытайтесь передать деньги самому себе**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['добавить','add_money','add-money','добавить-деньги','добавить_деньги'])
    async def addmoney(self,ctx,member:discord.Member,amount:str):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                if ctx.author.guild_permissions.manage_guild==True:
                    value = json_data[0][str(ctx.guild.id)][1]['value']
                    if amount.lower() not in ['inf','infinite','infinity','бесконечно','беск','инфинити','инф']:
                        Quintillion=10**18
                        if int(amount)>0:
                            if int(amount)<=Quintillion:
                                with open(filename, mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]+=int(amount)
                                    except:
                                        print('Ошибка №0 команда add-money')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb = discord.Embed(
                                    colour=discord.Color.green(), 
                                    description=f'{ctx.author.mention}\n\n✅ {member.mention} **получил {int(amount)} {value}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb = discord.Embed(
                                    colour=discord.Color.red(), 
                                    description=f'❌ **Сумма должна быть меньше квинтиллиона**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb = discord.Embed(
                                colour=discord.Color.red(), 
                                description=f'❌ **Сумма должна быть больше нуля**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        with open(filename, mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]='inf'
                            except:
                                print('Ошибка №1 команда add-money')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'{ctx.author.mention}\n\n✅ {member.mention} **получил infinity {value}**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь право управлением сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.manage_guild==True:
                    value = json_data[0][str(ctx.guild.id)][1]['value']
                    if amount.lower() not in ['inf','infinite','infinity','бесконечно','беск','инфинити','инф']:
                        Quintillion=10**18
                        if int(amount)>0:
                            if int(amount)<=Quintillion:
                                with open(filename, mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]+=int(amount)
                                    except:
                                        print('Ошибка №0 команда add-money')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb = discord.Embed(
                                    colour=discord.Color.green(), 
                                    description=f'{ctx.author.mention}\n\n✅ {member.mention} **получил {int(amount)} {value}**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb = discord.Embed(
                                    colour=discord.Color.red(), 
                                    description=f'❌ **Сумма должна быть меньше квинтиллиона**'
                                )
                                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb = discord.Embed(
                                colour=discord.Color.red(), 
                                description=f'❌ **Сумма должна быть больше нуля**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        with open(filename, mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]='inf'
                            except:
                                print('Ошибка №1 команда add-money')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'{ctx.author.mention}\n\n✅ {member.mention} **получил infinity {value}**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).name}" или право управлением сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
    @commands.command(aliases=['casino','bet','ставка','roulette'])
    async def казино(self,ctx,amount:int,slot:str):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            Quintillion=10**18
            if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]>=amount:
                if amount>0:
                    if amount<=Quintillion//2:
                        if slot.lower() in ['red','красный','красное','r','к'] or slot.lower() in ['black','чёрный','чёрное','b','ч']:
                            with open(filename, mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)] -= amount
                                except:
                                    print('Ошибка №0 команда bet')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            if slot.lower()==random.choice(['red','black']):
                                with open(filename, mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)] += amount*2
                                    except:
                                        print('Ошибка №1 команда bet')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb = discord.Embed(
                                    colour=discord.Color.green(), 
                                    description=f'{author.mention}\n\n✅ **Вы выйграли {amount*2} {value}**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                                emb.set_thumbnail(url=ctx.guild.icon_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                            else:
                                emb = discord.Embed(
                                    colour=discord.Color.red(), 
                                    description=f'🚩 {author.mention} **Не удача! Вы теряете средства**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                                await ctx.send(embed=emb)
                        else:
                            emb = discord.Embed(
                                colour=discord.Color.red(), 
                                description=f'❌ **Вы ввели неверно ввели слот "{slot.lower()}", небходимо вводить red или black**'
                            )
                            emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        emb = discord.Embed(
                            colour=discord.Color.red(), 
                            description=f'❌ **Сумма должна быть не больше половины квинтиллиона**'
                        )
                        emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Сумма должна быть больше нуля**'
                    )
                    emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ **Сумма должна быть не больше вашего баланса**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['work','раб','working','заработать','работать'])
    @commands.cooldown(1,21600,type=BucketType.user)
    async def работать(self,ctx):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            Quintillion=10**18
            randomed=random.randint(100,1000)
            if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]+randomed<=Quintillion:
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]+=randomed
                        except:
                            print('Ошибка №0 команда work')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(
                        colour=discord.Color.green(), 
                        description=f'{author.mention}\n\n✅ **Вы заработали {randomed} {value}**'
                    )
                    emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    ctx.command.reset_cooldown()
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Эта команда не доступна с балансом на 1000 {value} меньше квинтиллона**'
                    )
                    emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                ctx.command.reset_cooldown()
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ **Эта команда не доступна с бесконечным балансом**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            ctx.command.reset_cooldown()
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['free','bonus','бонус','daily','дневной'])
    @commands.cooldown(1,86400,type=BucketType.user)
    async def халява(self,ctx):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value = json_data[0][str(ctx.guild.id)][1]['value']
            Quintillion=10**18
            randomed=random.randint(1000,10000)
            if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]+randomed<=Quintillion:
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]+=randomed
                        except:
                            print('Ошибка №0 команда daily')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(
                        colour=discord.Color.green(), 
                        description=f'{author.mention}\n\n✅ **Вы заработали {randomed} {value}**'
                    )
                    emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    ctx.command.reset_cooldown()
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Эта команда не доступна с балансом на 10000 {value} меньше квинтиллона**'
                    )
                    emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                ctx.command.reset_cooldown()
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ **Эта команда не доступна с бесконечным балансом**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            ctx.command.reset_cooldown()
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['marry','жениться'])
    async def брак(self,ctx,member:discord.Member):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['value']
            if member!=author:
                emb = discord.Embed(
                    colour=discord.Color.orange(), 
                    description=f'{author.mention}\n\n⚠ {member.mention} ⚠ У вас 30 секунд нажать на реакцию ниже!**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                message2 = await ctx.send(embed=emb)
                await message2.add_reaction('✅')
                try:
                    react, user = await self.client.wait_for('reaction_add', timeout=30.0, check= lambda react, user: user == member and react.message==message2 and react.emoji=='✅')
                except asyncio.TimeoutError:
                    await ctx.send(f'⛔ {member.mention} **Время вышло**',delete_after=10.0)
                else:
                    if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf' and json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]!='inf':
                        if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]>=2000 and json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]>=2000:
                            if str(author.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'] and str(member.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry']:
                                with open(filename, mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]-=2000
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]-=2000
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(author.id)]=member.id
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(member.id)]=author.id
                                    except:
                                        print('Ошибка №0 команда marry')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb = discord.Embed(
                                    colour=discord.Color.green(), 
                                    description=f'✅ **{author.mention} и {member.mention} успешно поженились**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                                for reaction in message2.reactions:
                                    await message2.remove_reaction(reaction)
                            else:
                                emb = discord.Embed(
                                    colour=discord.Color.red(), 
                                    description=f'❌ **Кто-то из вас уже женат**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb = discord.Embed(
                                colour=discord.Color.red(), 
                                description=f'❌ **Недостаточно средст для вступления в брак, необходимо не меньше 2000 {value}**'
                            )
                            emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    elif json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]=='inf' and json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]!='inf':
                        if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]>=2000:
                            if str(author.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'] and str(member.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry']:
                                with open(filename, mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]-=2000
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(author.id)]=member.id
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(member.id)]=author.id
                                    except:
                                        print('Ошибка №1 команда marry')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb = discord.Embed(
                                    colour=discord.Color.green(), 
                                    description=f'✅ **{author.mention} и {member.mention} успешно поженились**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                                for reaction in message2.reactions:
                                    await message2.remove_reaction(reaction)
                            else:
                                emb = discord.Embed(
                                    colour=discord.Color.red(), 
                                    description=f'❌ **Кто-то из вас уже женат**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb = discord.Embed(
                                colour=discord.Color.red(), 
                                description=f'❌ **Недостаточно средст для вступления в брак, необходимо не меньше 2000 {value}**'
                            )
                            emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    elif json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf' and json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]=='inf':
                        if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]>=2000:
                            if str(author.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'] and str(member.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry']:
                                with open(filename, mode='w') as f:
                                    try:
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]-=2000
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(author.id)]=member.id
                                        json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(member.id)]=author.id
                                    except:
                                        print('Ошибка №2 команда marry')
                                    else:
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb = discord.Embed(
                                    colour=discord.Color.green(), 
                                    description=f'✅ **{author.mention} и {member.mention} успешно поженились**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                                await ctx.send(embed=emb)
                                for reaction in message2.reactions:
                                    await message2.remove_reaction(reaction)
                            else:
                                emb = discord.Embed(
                                    colour=discord.Color.red(), 
                                    description=f'❌ **Кто-то из вас уже женат**'
                                )
                                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                                await ctx.send(embed=emb,delete_after=10.0)
                        else:
                            emb = discord.Embed(
                                colour=discord.Color.red(), 
                                description=f'❌ **Недостаточно средст для вступления в брак, необходимо не меньше 2000 {value}**'
                            )
                            emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    elif json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]=='inf' and json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]=='inf':
                        if str(author.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'] and str(member.id) not in json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry']:
                            with open(filename, mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(author.id)]=member.id
                                    json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(member.id)]=author.id
                                except:
                                    print('Ошибка №3 команда marry')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb = discord.Embed(
                                colour=discord.Color.green(), 
                                description=f'✅ **{author.mention} и {member.mention} успешно поженились**'
                            )
                            emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                            for reaction in message2.reactions:
                                await message2.remove_reaction(reaction)
                        else:
                            emb = discord.Embed(
                                colour=discord.Color.red(), 
                                description=f'❌ **Кто-то из вас уже женат**'
                            )
                            emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ **Вы не можете вступить в брак с самим собой**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['divorce'])
    async def развод(self,ctx):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if str(author.id) in json_data[0][str(ctx.guild.id)][1]['marry']:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['marry'].pop(str(author.id))
                    except:
                        print('Ошибка №0 команда divorce')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb = discord.Embed(
                    colour=discord.Color.green(), 
                    description=f'✅ {author.mention} **успешно развёлся**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ {author.mention} **Вы не женат**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['s_add','шоп_адд','добавить_роль'])
    @commands.has_permissions(administrator=True)
    async def shop_add(self,ctx,role:discord.Role,price:int):
        await ctx.message.delete()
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
        await ctx.message.delete()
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
        await ctx.message.delete()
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
        await ctx.message.delete()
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
        await ctx.message.delete()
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
        await ctx.message.delete()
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
        await ctx.message.delete()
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
        await ctx.message.delete()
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
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: {author.name} женат на {user.mention}\nВладеет бизнесом: {author_business}')
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            elif author_marry!=None:
                user=ctx.guild.get_member(author_marry)
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: {author.name} женат на {user.mention}\nНе имеет бизнеса')
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            elif author_business!=None:
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: Не  женат\nВладеет бизнесом: {author_business}')
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb = discord.Embed(title=f'**Профиль {author.name}**', colour=discord.Color.green(), description=f'Состояние: {author_balance} {value}\nСемейное положение: Не женат\nНе имеет бизнеса')
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
def setup(client):
    client.add_cog(economy(client))