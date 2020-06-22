import discord
import os
import re
import json
import time
import random
import typing
import asyncio
import requests
import youtube_dl
from datetime import datetime
from collections import Counter
import urllib.parse, urllib.request
from discord.ext import commands,tasks
from discord.ext.commands import BucketType
filename='all_data.json'

class customization(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['p','п','префикс'])
    @commands.has_permissions(manage_server=True)
    async def prefix(self,ctx,new_prefix:str=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if new_prefix!=None:
            with open(filename, mode='w') as f:
                try:
                    json_data[0][str(ctx.guild.id)][0]['prefix']=new_prefix
                except:
                    print('Ошибка №0 customization.py')
                else:
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            await ctx.send(embed=discord.Embed(colour=discord.Color.green(),description=f'✅ **{new_prefix} - новый префикс**'))
        else:
            await ctx.send(embed=discord.Embed(colour=discord.Color.purple(),description='♻️ **{} - текущий префикс'.format(json_data[0][str(ctx.guild.id)][0]['prefix'])))
    @commands.command(aliases=['bot-commander','управляющий','командир','bot commander'])
    @commands.has_permissions(administrator=True)
    async def bot_commander(self,ctx,enable_or_disable:str,role:discord.Role=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if enable_or_disable in ['enable','вкл','включить'] and role!=None:
            if json_data[0][str(ctx.guild.id)][1]['bot-commander-role']==0:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['bot-commander-role']=role.id
                    except:
                        print('Ошибка №1 customization.py')
                    else:
                        json_dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **{role.mention} установлена как роль управлающего ботом**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
        elif enable_or_disable in ['disable','выкл','выключить'] and role==None:
            if json_data[0][str(ctx.guild.id)][1]['bot-commander-role']!=0:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['bot-commander-role']=0
                    except:
                        print('Ошибка №2 customization.py')
                    else:
                        json_dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Роль управляющего ботом успешно сброшена**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
    @commands.command(aliases=['member-agree','member agree','верефикация','подтверждение'])
    @commands.has_permissions(manage_server=True)
    async def member_agree(self,ctx,enable_or_disable:str,channel:discord.TextChannel=None,role:discord.Role=None):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if enable_or_disable in ['enable','вкл','включить'] and channel!=None and role!=None:
            if len(json_data[0][str(ctx.guild.id)][1]['member-agree'])==0:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['member-agree'].insert(0,channel.id)
                        json_data[0][str(ctx.guild.id)][1]['member-agree'].insert(1,role.id)
                    except:
                        print('Ошибка №3 customization.py')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **{channel.mention} установлен как канал подтверждений, {role.mention} установлена как роль за прохождение проверки**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
        elif enable_or_disable in ['disable','выкл','выключить'] and channel==None and role==None:
            if len(json_data[0][str(ctx.guild.id)][1]['member-agree'])>0:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['member-agree'].clear()
                    except:
                        print('Ошибка №4 customization.py')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Канал подтверждений и роль за подтверждение успешно сброшены**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)