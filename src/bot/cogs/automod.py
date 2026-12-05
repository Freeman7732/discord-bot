#!/usr/local/bin/python
# coding: utf-8
import discord
import json
import asyncio
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class automod(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.Cog.listener()
    async def on_message(self,message):
        author=message.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if str(message.guild.id) in json_data[0]:
            if json_data[0][str(message.guild.id)][0]['auto-mod']=='on':
                invite = await self.client.fetch_invite(message.content)
                if invite.guild!=message.guild and invite.guild.id not in json_data[0][str(message.guild.id)][1]['ignore-guilds']:
                    await message.delete()
                    await message.channel.send(f'**🚩 {author.mention} запрещено использовать приглашения на другой сервер!**',delete_after=10.0)
                    role = discord.utils.get(message.guild.roles,name='HC_Muted')
                    if author.id not in json_data[0][str(message.guild.id)][1]['muted']:
                        await author.add_roles(role)
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(message.guild.id)][1]['muted'].append(author.id)
                            except:
                                print('Ошибка №0 automod.py')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await author.send(f'**🚩{author.mention} вас замутили на 1 час за использование приглашений на другой сервер!**')
                        await asyncio.sleep(3600)
                        await author.remove_roles(role)
    @commands.Cog.listener()
    async def on_message_edit(self,before,after):
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(after.guild.id)][0]['auto-mod']=='on':
            invite=await self.client.fetch_invite(after.content)
            if invite.guild!=after.guild and invite.guild.id not in json_data[0][str(after.guild.id)][1]['ignore-guilds']:
                await after.delete()
                await after.channel.send(f'**🚩 {after.author.mention} запрещено использовать приглашения на другой сервер!**',delete_after=10.0)
                role = discord.utils.get(after.guild.roles,name='HC_Muted')
                if str(after.author.id) not in json_data[0][str(after.guild.id)][1]['muted']:
                    await after.author.add_roles(role)
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(after.guild.id)][1]['muted'].append(str(after.author.id))
                        except:
                            print('Ошибка №1 automod.py')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await after.author.send(f'**🚩{after.author.mention} вас замутили на 1 час за использование приглашений на другой сервер!**')
                    await asyncio.sleep(3600)
                    await after.author.remove_roles(role)
def setup(client):
    client.add_cog(automod(client))