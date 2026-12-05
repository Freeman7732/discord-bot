#!/usr/local/bin/python
# coding: utf-8
import discord
import json
import random
import asyncio
from collections import Counter
from discord.ext import commands,tasks
from discord.ext.commands import BucketType
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class lvl(commands.Cog):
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
                if str(message.channel.id) in json_data[0][str(message.guild.id)][1]['exp_on_channels'] and str(message.channel.id) not in json_data[0][str(message.guild.id)][1]['exp_off_channels']:
                    if json_data[0][str(message.guild.id)][0]['lvl']=='on':
                        if json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]!=100 and str(author.id) not in json_data[0][str(message.guild.id)][1]['limit0'] and not author.bot:
                            with open(filename, mode='w') as f:
                                json_data[0][str(message.guild.id)][1]['limit0'].append(str(author.id))
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                            author_lvl=json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]
                            author_exp=json_data[0][str(message.guild.id)][1]['exp'][str(author.id)]
                            result = author_exp+random.randint(15,25)
                            exp0 = 5*author_lvl**2+50*author_lvl+100
                            exp1 = 5*(author_lvl-1)**2+50*(author_lvl-1)+100
                            if result>=exp0 and json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]-1==-1:
                                with open(filename, mode='w') as f:
                                    json_data[0][str(message.guild.id)][1]['lvl'][str(author.id)]+=1
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                                emb = discord.Embed(title='**Поздравляю**', colour=discord.Color.dark_green(), description=f'**Поздравляю, __{author.name}__, ты смог достичь {author_lvl} лвл**')
                                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                                emb.set_thumbnail(url=message.guild.icon_url)
                                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                                await author.send(embed=emb)
                                if str(author_lvl) in json_data[0][str(message.guild.id)][1]['lvl_roles'].keys():
                                    if str(author_lvl)==min(json_data[0][str(message.guild.id)][1]['lvl_roles'].keys()):
                                        role = message.guild.get_role(json_data[0][str(message.guild.id)][1]['lvl_roles'][str(author_lvl)])
                                        await author.add_roles(role)
                                    else:
                                        lvl_roles=json_data[0][str(message.guild.id)][1]['lvl_roles']
                                        role = message.guild.get_role(lvl_roles[str(lvl_roles.keys().index(lvl_roles[str(author_lvl)-1]))])
                                        await author.remove_roles(role)
                                        role2 = message.guild.get_role(lvl_roles[str(author_lvl)])
                                        await author.add_roles(role2)
                            else:
                                with open(filename, mode='w') as f:
                                    author_exp=result
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                                await asyncio.sleep(150)
                                if str(author.id) in json_data[0][str(message.guild.id)][1]['limit0']:
                                    with open(filename, mode='w') as f:
                                        json_data[0][str(message.guild.id)][1]['limit0'].remove(str(author.id))
                                        json.dump(json_data,f,indent=2,ensure_ascii=False)
    @commands.command(aliases=['rank','ранк','r','р'])
    async def ранг(self,ctx,member:discord.Member=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
            if member!=None:
                member_level=json_data[0][str(ctx.guild.id)][1]['lvl'][str(member.id)]
                member_exp=json_data[0][str(ctx.guild.id)][1]['exp'][str(member.id)]
                exp0 = 5*member_level**2+50*member_level+100
                exp1 = 5*(member_level-1)**2+50*(member_level-1)+100
                if member_level-1==-1:
                    emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'{member.mention} лвл - {member_level}, {member_exp}/{exp0}')
                    emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
                else:
                    emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'{member.mention} лвл - {member_level}, {member_exp}/{exp0+exp1}')
                    emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
            elif member==None:
                member_level=json_data[0][str(ctx.guild.id)][1]['lvl'][str(ctx.author.id)]
                member_exp=json_data[0][str(ctx.guild.id)][1]['exp'][str(ctx.author.id)]
                exp0 = 5*member_level**2+50*member_level+100
                exp1 = 5*(member_level-1)**2+50*(member_level-1)+100
                if member_level-1==-1:
                    emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'{ctx.author.mention} лвл - {member_level}, {member_exp}/{exp0}')
                    emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
                else:
                    emb = discord.Embed(title='**Rank**', colour=discord.Color.dark_green(), description=f'{ctx.author.mention} лвл - {member_level}, {member_exp}/{exp0+exp1}')
                    emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                    emb.set_thumbnail(url=ctx.guild.icon_url)
                    emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                    await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент LVL в настройках!**')
    @commands.command(aliases=['lb','leaderboard','лидер','лидерство'])
    async def лидеры(self,ctx,noname=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        if noname.lower() in ['лвл','lvl','exp','xp','level','экспи','икспи','левел']:
            with open(filename,mode='r') as f:
                json_data = json.load(f)
            if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
                c1 = Counter(json_data[0][str(ctx.guild.id)][1]['lvl']).most_common()
                some=''
                for i in c1[:10]:
                    user=self.client.get_user(i[0])
                    if i!=c1[-1]:
                        some+=f'{user.mention} : {i[1]} лвл\n'
                        c1.remove(i)
                    else:
                        some+=f'{user.mention} : {i[1]} лвл'
                        c1.remove(i)
                emb = discord.Embed(title='**TOP ЛВЛ**', colour=discord.Color.green(), description=
                f'{some}')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                message = await ctx.send(embed=emb)
                await message.add_reaction('➡️')
                await message.add_reaction('❌')
                @commands.Cog.listener()
                async def on_raw_reaction_add(payload):
                    user = self.client.get_user(payload.user_id)
                    if payload.message_id==message.id and user==ctx.author and str(payload.emoji)=='➡️':
                        some=''
                        for i in c1[:10]:
                            user=self.client.get_user(i[0])
                            if i!=c1[-1]:
                                some+=f'{user.mention} : {i[1]} лвл\n'
                                c1.remove(i)
                            else:
                                some+=f'{user.mention} : {i[1]} лвл'
                                c1.remove(i)
                        emb = discord.Embed(title='**TOP ЛВЛ**', colour=discord.Color.green(), description=
                        f'{some}')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await message.edit(embed=emb)
                    elif payload.message_id==message.id and user==ctx.author and str(payload.emoji)=='❌':
                        await message.delete()
            else:
                await ctx.send('**❌ Для начала включите элемент LVL в настройках!**')
        elif noname.lower() in ['баланс','balance','bal','бал']:
            with open(filename, mode='r') as f:
                json_data = json.load(f)
            if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
                value = json_data[0][str(ctx.guild.id)][1]['value']
                c = Counter(json_data[0][str(ctx.guild.id)][1]['balance']).most_common(10)
                some=''
                for i in c[:10]:
                    user=self.client.get_user(i[0])
                    if i!=c[-1]:
                        some+=f'{user.mention} : {i[1]} {value}\n'
                        c.remove(i)
                    else:
                        some+=f'{user.mention} : {i[1]} {value}'
                        c.remove(i)
                emb = discord.Embed(title='**TOP БАЛАНС**', colour=discord.Color.green(), description=
                f'{some}')
                emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                emb.set_thumbnail(url=ctx.guild.icon_url)
                emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                message = await ctx.send(embed=emb)
                await message.add_reaction('➡️')
                await message.add_reaction('❌')
                @commands.Cog.listener()
                async def on_raw_reaction_add(payload):
                    user = self.client.get_user(payload.user_id)
                    if payload.message_id==message.id and user==ctx.author and str(payload.emoji)=='➡️':
                        some=''
                        for i in c[:10]:
                            user=self.client.get_user(i[0])
                            if i!=c[-1]:
                                some+=f'{user.mention} : {i[1]} {value}\n'
                                c.remove(i)
                            else:
                                some+=f'{user.mention} : {i[1]} {value}'
                                c.remove(i)
                        emb = discord.Embed(title='**TOP БАЛАНС**', colour=discord.Color.green(), description=
                        f'{some}')
                        emb.set_author(name=self.client.user.name, icon_url=self.client.user.avatar_url)
                        emb.set_thumbnail(url=ctx.guild.icon_url)
                        emb.set_footer(text='HappyCommunity©', icon_url=emb.Empty)
                        await message.edit(embed=emb)
                    elif payload.message_id==message.id and user==ctx.author and str(payload.emoji)=='❌':
                        await message.delete()
            else:
                await ctx.send('**❌ Для начала включите элемент ECONOMY в настройках!**')
def setup(client):
    client.add_cog(lvl(client))