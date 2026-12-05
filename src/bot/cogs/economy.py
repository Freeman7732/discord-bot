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
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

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
                                randomed=random.randint(15,25)
                                summa = json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+randomed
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
                                            json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+=randomed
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
                            randomed=random.randint(15,25)
                            summa = json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+randomed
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
                                        json_data[0][str(message.guild.id)][1]['economy']['main']['balance'][str(author.id)]+=randomed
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
    @commands.command(aliases=['bal','balance'])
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
    @commands.command(aliases=['give','pay','give-money','givemoney','give_money'])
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
    @commands.command(aliases=['add_money','add-money'])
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
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['casino','bet','roulette'])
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
    @commands.command(aliases=['work','working','заработать'])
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
    @commands.command(aliases=['free','bonus','бонус','daily','daily-bonus'])
    @commands.cooldown(1,86400,type=BucketType.user)
    async def daily_bonus(self,ctx):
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
            value=json_data[0][str(ctx.guild.id)][1]['economy']['value']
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
    @commands.command(aliases=['divorce','развестись'])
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
                    description=f'❌ {author.mention} **не женат**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['shopadd','shop-add','create-item','createitem'])
    async def shop_add(self,ctx,role:discord.Role,price:int):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['economy']['value']
            if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                if ctx.author.guild_permissions.manage_guild==True:
                    with open(filename,mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]=price
                        except:
                            print('Ошибка №0 команда create-item')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(
                        colour=discord.Color.green(), 
                        description=f'✅ **Роль "{role.name}" успешно добавлена в магазин, ценой {price} {value}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь право управление сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.manage_guild==True:
                    with open(filename,mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]=price
                        except:
                            print('Ошибка №1 команда create-item')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb = discord.Embed(
                        colour=discord.Color.green(), 
                        description=f'✅ **Роль "{role.name}" успешно добавлена в магазин, ценой {price} {value}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).name}" или право управление сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['delete-item','delete-role','remove-item','remove-role'])
    async def shop_remove(self,ctx,*,role:discord.Role):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                if ctx.author.guild_permissions.manage_guild==True:
                    if role.name in json_data[0][str(ctx.guild.id)][1]['economy']['shop']:
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['shop'].pop(role.name)
                            except:
                                print('Ошибка №0 команда delete-item')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Роль "{role.name}" успешно удалена из магазина**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb = discord.Embed(
                            colour=discord.Color.red(), 
                            description=f'❌ **В магазине нет роли под названием "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь право управление сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.manage_guild==True:
                    if role.name in json_data[0][str(ctx.guild.id)][1]['economy']['shop']:
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['shop'].pop(role.name)
                            except:
                                print('Ошибка №1 команда delete-item')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Роль "{role.name}" успешно удалена из магазина**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb = discord.Embed(
                            colour=discord.Color.red(), 
                            description=f'❌ **В магазине нет роли под названием "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).name}" или право управление сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['shop-edit','edit-role','edit-item','shopedit','editrole','edititem'])
    async def shop_edit(self,ctx,role:discord.Role,price:int):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['economy']['value']
            if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                if ctx.author.guild_permissions.manage_guild==True:
                    if role.name in json_data[0][str(ctx.guild.id)][1]['economy']['shop']:
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['shop'].pop(role.name)
                                json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]=price
                            except:
                                print('Ошибка №0 команда edit-item')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Цена роли "{role.name}" успешно изменена на {price} {value}**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb = discord.Embed(
                            colour=discord.Color.red(), 
                            description=f'❌ **В магазине нет роли под названием "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь право управление сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.manage_guild==True:
                    if role.name in json_data[0][str(ctx.guild.id)][1]['economy']['shop']:
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['shop'].pop(role.name)
                                json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]=price
                            except:
                                print('Ошибка №1 команда edit-item')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Цена роли "{role.name}" успешно изменена на {price} {value}**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb = discord.Embed(
                            colour=discord.Color.red(), 
                            description=f'❌ **В магазине нет роли под названием "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).name}" или право управление сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['shop','store'])
    async def магазин(self,ctx):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['economy']['value']
            c = Counter(json_data[0][str(ctx.guild.id)][1]['economy']['shop']).most_common()
            fully_shop=''
            for i in c:
                if i!=c[-1]:
                    fully_shop+=f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{value}{i[1]} - {i[0]}**\n╋━━━━━━◥◣◆◢◤━━━━━━━╋\n'
                else:
                    fully_shop+=f'╋━━━━━━◥◣◆◢◤━━━━━━━╋\n**{value}{i[1]} - {i[0]}**\n╋━━━━━━◥◣◆◢◤━━━━━━━╋'
            emb = discord.Embed(
                title=f'**Магазин "{ctx.guild.name}":**',
                colour=discord.Color.blue(),
                description=f'{fully_shop}')
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['buy-item','buy-role','buyitem','buyrole'])
    async def buy(self,ctx,*,role=discord.Role):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['economy']['value']
            if role.name in json_data[0][str(ctx.guild.id)][1]['economy']['shop']:
                if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                    if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]>=json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]:
                        with open(filename, mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]-=json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]
                            except:
                                print('Ошибка №0 команда buy-item')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await author.add_roles(role)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Роль "{role.name}" успешно преобретена за {json_data[0][str(ctx.guild.id)][1]["economy"]["shop"][role.name]} {value}**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb = discord.Embed(
                            colour=discord.Color.red(), 
                            description=f'❌ **Недостаточно средств для покупки роли "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                elif json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]=='inf':
                    await author.add_roles(role)
                    emb = discord.Embed(
                        colour=discord.Color.green(), 
                        description=f'✅ **Роль "{role.name}" успешно преобретена**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
            else:
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ **Указанной роли "{role.name}" нет в магазине**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['sell-item','sell-role'])
    async def sell_role(self,ctx,*,role:discord.Role):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['economy']['value']
            if role.name in json_data[0][str(ctx.guild.id)][1]['economy']['shop']:
                if role in author.roles:
                    if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                        Quintillion=10**18
                        if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]+json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]<=Quintillion:
                            with open(filename, mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]+=json_data[0][str(ctx.guild.id)][1]['economy']['shop'][role.name]
                                except:
                                    print('Ошибка №0 команда sell-item')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await author.remove_roles(role)
                            emb = discord.Embed(
                                colour=discord.Color.green(), 
                                description=f'✅ **Роль "{role.name}" успешно продана за {json_data[0][str(ctx.guild.id)][1]["economy"]["shop"][role.name]} {value}**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            await author.remove_roles(role)
                            emb = discord.Embed(
                                colour=discord.Color.green(), 
                                description=f'✅ **Роль "{role.name}" успешно продана**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                    elif json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]=='inf':
                        await author.remove_roles(role)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Роль "{role.name}" успешно продана**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                else:
                    emb = discord.Embed(
                        colour=discord.Color.red(), 
                        description=f'❌ **Указанной роли "{role.name}" нет у вас**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ **Указанной роли "{role.name}" нет в магазине**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['open-case','case','case-open','open','opencase','caseopen'])
    async def open_case(self,ctx):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            value=json_data[0][str(ctx.guild.id)][1]['economy']['value']
            shop=json_data[0][str(ctx.guild.id)][1]['economy']['shop']
            if len(shop.keys())>1:
                if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]!='inf':
                    if json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]>=15000:
                        with open(filename, mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]-=15000
                            except:
                                print('Ошибка №0 команда open-case')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        if random.randint(1,30) in range(20,31):
                            for (key, value) in shop.items():
                                if value == max(shop.values()):
                                    role = discord.utils.get(ctx.guild.roles, name=key)
                            await author.add_roles(role)
                            emb = discord.Embed(
                                colour=discord.Color.green(), 
                                description=f'✅ **Вы выйграли "{role.name}"**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        elif random.randint(1,70) in range(21,71):
                            new_shop=shop.values()
                            new_shop.remove(max(new_shop))
                            for (key, value) in shop.items():
                                if value == random.choice(new_shop):
                                    role = discord.utils.get(ctx.guild.roles, name=key)
                            await author.add_roles(role)
                            emb = discord.Embed(
                                colour=discord.Color.green(), 
                                description=f'✅ **Вы выйграли "{role.name}"**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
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
                            description=f'❌ **Недостаточно средств, необходимо 15000 {value}**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                elif json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]=='inf':
                    if random.randint(1,30) in range(20,31):
                        for (key, value) in shop.items():
                            if value == max(shop.values()):
                                role = discord.utils.get(ctx.guild.roles, name=key)
                        await author.add_roles(role)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Вы выйграли "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    elif random.randint(1,70) in range(21,71):
                        new_shop=shop.values()
                        new_shop.remove(max(new_shop))
                        for (key, value) in shop.items():
                            if value == random.choice(new_shop):
                                role = discord.utils.get(ctx.guild.roles, name=key)
                        await author.add_roles(role)
                        emb = discord.Embed(
                            colour=discord.Color.green(), 
                            description=f'✅ **Вы выйграли "{role.name}"**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb = discord.Embed(
                            colour=discord.Color.red(), 
                            description=f'🚩 {author.mention} **Не удача!**'
                        )
                        emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                        await ctx.send(embed=emb)
            else:
                emb = discord.Embed(
                    colour=discord.Color.red(), 
                    description=f'❌ **Магазин должен содержать более одной роли для открытия кейса**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}',icon_url=author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['profile','me','iam','i-am','я'])
    async def профиль(self,ctx):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            author_balance = json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(author.id)]
            value = json_data[0][str(ctx.guild.id)][1]['value']
            author_marry = json_data[0][str(ctx.guild.id)][1]['economy']['main']['marry'][str(author.id)]
            if author_marry!=None:
                user=ctx.guild.get_member(author_marry)
                emb = discord.Embed(
                    title=f'**Профиль {author.name}**', 
                    colour=discord.Color.green(), 
                    description=f'**Состояние: {author_balance} {value}\nСемейное положение: {author.name} женат на {user.mention}**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb = discord.Embed(
                    title=f'**Профиль {author.name}**', 
                    colour=discord.Color.green(), 
                    description=f'**Состояние: {author_balance} {value}\nСемейное положение: Не женат**'
                )
                emb.set_author(name=f'{author.name}#{author.discriminator}', icon_url=author.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}', icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
def setup(client):
    client.add_cog(economy(client))
