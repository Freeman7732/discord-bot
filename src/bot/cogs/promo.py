import discord
import json
import random
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)
promo = {}
usage_count = []

class promo2(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.Cog.listener()
    async def on_message(self,message):
        author=message.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if str(message.guild.id) in json_data[0]:
            if message.channel.id==716343585611448321 and len(promo.keys())>0 and json_data[0][str(message.guild.id)][0]['economy']=='on':
                if message.content in promo:
                    if usage_count.count(message.content)<promo[message.content][2]:
                        usage_count.append(message.content)
                        if random.randint(1,3)==1:
                            role = discord.utils.get(message.guild.roles,id=promo[message.content][0])
                            await message.author.add_roles(role)
                            await message.channel.send(f'{message.author.mention} посредствам ввода промокода вы получиили роль {role.name}')
                        elif random.randint(1,3)==3:
                            if json_data[0][str(message.guild.id)][1]['economy']['user-data'][str(author.id)][0]!='inf':
                                summa = json_data[0][str(message.guild.id)][1]['economy']['user-data'][str(author.id)][0]+promo[message.content][1]
                                Quintillion=10**18
                                if summa<=Quintillion:
                                    with open(filename, mode='w') as f:
                                        try:
                                            json_data[0][str(message.guild.id)][1]['economy']['user-data'][str(author.id)][0]=summa
                                        except:
                                            print('Ошибка №0 discordbot.py')
                                        else:
                                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                                    value=json_data[0][str(message.guild.id)][1]['economy']['value']
                                    await message.channel.send(f'{message.author.mention} посредством ввода промокода вы получиили {promo[message.content][1]} {value}')
                    else:
                        promo.pop(message.content)
    @commands.command(aliases=['promo'])
    @commands.has_role(702847035153317918)
    async def промо(self,ctx,role=discord.Role,coins_count=0,usage_count=0,promo0=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        if promo0 not in promo and promo0!=None:
            if usage_count>0:
                if coins_count>0:
                    if role!=None and role in ctx.guild.roles:
                        promo[promo0]=[]
                        promo[promo0].insert(0,role.id)
                        promo[promo0].insert(1,coins_count)
                        promo[promo0].insert(2,usage_count)
                        await ctx.send(f'{ctx.author.mention} вы успешно добавили {promo} как промокод!')
                    else:
                        await ctx.send(f'{ctx.author.mention} укажите роль, которая есть на сервере')
                else:
                    await ctx.send(f'{ctx.author.mention} укажите число больше нуля')
            else:
                await ctx.send(f'{ctx.author.mention} укажите число больше нуля')
        else:
            await ctx.send(f'{ctx.author.mention} невозможно добавить {promo}, так как он уже есть в списке')
def setup(client):
    client.add_cog(promo2(client))