import discord
import os
import re
import json
import youtube_dl
import urllib.parse, urllib.request
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class DJ(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['stop'])
    async def стоп(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    ctx.guild.voice_client.stop()
                    emb = discord.Embed(title="🔇 **Бот остановил музыку!**",colour= discord.Color.red()) 
                    await ctx.send(embed=emb)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:   
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    @commands.command(aliases=['pause'])
    async def пауза(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    ctx.guild.voice_client.pause()
                    emb = discord.Embed(title="🔇 **Бот поставил музыку на паузу!**",colour= discord.Color.red()) 
                    await ctx.send(embed=emb)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('❌ **Для начала включите элемент DJ в настройках!**')
    @commands.command(aliases=['continue','resume'])
    async def продолжить(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    ctx.guild.voice_client.resume()
                    emb = discord.Embed(title="✅ **Бот возобновил музыку!**",colour=discord.Color.green()) 
                    await ctx.send(embed=emb)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    @commands.command(aliases=['skip'])
    async def скип(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    emb = discord.Embed(title= f"✅ **Скипаю...**",colour=discord.Color.green())
                    if len(json_data[0][str(ctx.guild.id)][1]['musics'])>1:
                        ctx.guild.voice_client.stop()
                        if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
                            os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                            with open(filename, mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                                except:
                                    print('Ошибка №0 команда скип')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                        else:
                            with open(filename, mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                                except:
                                    print('Ошибка №1 команда скип')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            await ctx.send(embed=emb)
                            ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                            ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                    else:
                        ctx.guild.voice_client.stop()
                        os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                        with open(filename, mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                            except:
                                print('Ошибка №2 команда скип')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(embed=emb)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    @commands.command(aliases=['отключить','отключись'])
    async def disconnect(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    emb = discord.Embed(title= "🔕 **Бот отключен!**",colour=discord.Color.red())
                    if ctx.guild.voice_client!=None:
                        await ctx.guild.voice_client.disconnect()
                        await ctx.send(embed=emb)
                        with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['musics']=[]
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
                            os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    @commands.command(aliases=['подключись','джоин'])
    async def join(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    channel = ctx.author.voice.channel
                    emb0 = discord.Embed(title= "❌ **Ошибка подключения бота!**",colour=discord.Color.red())
                    emb1 = discord.Embed(title= f"✅ **Бот подключён к {ctx.author.voice.channel}!**",colour=discord.Color.green())
                    emb2 = discord.Embed(title= f"✅ **Бот перемещён в {ctx.author.voice.channel}!**",colour=discord.Color.green())
                    if ctx.guild.voice_client!=None:
                        try:
                            await ctx.guild.voice_client.move_to(channel)
                            await ctx.send(embed=emb2)
                        except:
                            await ctx.send(embed=emb0)
                    else:
                        await channel.connect(timeout=120.0)
                        await ctx.send(embed=emb1)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    def cleaner(self,ctx):
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if ctx.guild.voice_client.is_playing()==False:
            if os.path.isfile(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])):
                os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][0]))
                with open(filename,mode='w') as f:
                    json_data[0][str(ctx.guild.id)][1]['musics'].pop(0)
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                    ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                    ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
    async def adder(self,ctx):
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        for file in os.listdir('./'):
            if file.endswith('.mp3'):
                name = file
                if name not in json_data[0][str(ctx.guild.id)][1]['musics']:
                    with open(filename,mode='w') as f:
                        json_data[0][str(ctx.guild.id)][1]['musics'].append(name)
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb= discord.Embed(title=f":cd: **Бот добавил в очередь {name}!**")
                    await ctx.send(embed=emb)
    @commands.command(aliases=['play','p','п'])
    async def плей(self,ctx, *, search: str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    results228 = re.findall('http://www.youtube.com/watch?v=',search)
                    if len(results228)>0:
                        ydl_opts = {
                            'format' : 'bestaudio/best',
                            'noplaylist' : 'True',
                            'postprocessors' : [{
                                'key' : 'FFmpegExtractAudio',
                                'preferredcodec' : 'mp3',
                                'preferredquality' : '192'
                            }],
                            'max_filesize' : 72351744
                        }
                        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                            emb= discord.Embed(title="👀 **Бот ищет это видео!**")
                            await ctx.send(embed=emb)
                            ydl.download([search])
                        await adder(ctx)
                        try:
                            if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                                ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                        except discord.ClientException:
                            await adder(ctx)
                    else:
                        query_string = urllib.parse.urlencode({
                        'search_query': search
                        })
                        htm_contetnt = urllib.request.urlopen(
                            'http://www.youtube.com/results?' + query_string
                        )
                        search_results = re.findall(rf'href="\/watch\?v=(.{11})', htm_contetnt.read().decode())
                        srtf = 'http://www.youtube.com/watch?v=' + search_results[0]
                        ydl_opts = {
                            'format' : 'bestaudio/best',
                            'noplaylist' : 'True',
                            'postprocessors' : [{
                                'key' : 'FFmpegExtractAudio',
                                'preferredcodec' : 'mp3',
                                'preferredquality' : '192'
                            }],
                            'max_filesize' : 72351744
                        }
                        with youtube_dl.YoutubeDL(ydl_opts) as ydl:
                            emb= discord.Embed(title="👀 **Бот ищет это видео!**")
                            await ctx.send(embed=emb)
                            ydl.download([srtf])
                        await adder(ctx)
                        try:
                            if len(json_data[0][str(ctx.guild.id)][1]['musics'])>0:
                                ctx.guild.voice_client.play(discord.FFmpegPCMAudio(str(json_data[0][str(ctx.guild.id)][1]['musics'][0])), after = lambda e: cleaner(ctx))
                                ctx.guild.voice_client.source=discord.PCMVolumeTransformer(ctx.guild.voice_client.source,volume=0.5)
                        except discord.ClientException:
                            await adder(ctx)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    @commands.command(aliases=['queue','quene'])
    async def очередь(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    musics=json_data[0][str(ctx.guild.id)][1]['musics']
                    musics2=''
                    for music in musics:
                        if music.endswith('.mp3'):
                            if music!=musics[-1]:
                                that_music=music.split('.mp3')[0]
                                musics2+=f'**{that_music}**\n'
                            else:
                                that_music=music.split('.mp3')[0]
                                musics2+=f'**{that_music}**'
                    emb = discord.Embed(title= f'**Очередь**',colour=discord.Color.purple(),description=f'{musics2} - ваша текущая очередь')
                    await ctx.send(embed=emb)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    @commands.command(aliases=['delete_track','remove_track','rm_track','del_track'])
    async def удалить(self,ctx,number:int=1):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить играющую музыку!**",colour=discord.Color.red())
                    emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от 1 элемента!**",colour=discord.Color.green())
                    if number==0 and ctx.guild.voice_client.is_playing()==True:
                        await ctx.send(embed=emb0)
                    else:
                        os.remove(str(json_data[0][str(ctx.guild.id)][1]['musics'][number]))
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['musics'].pop(number)
                            except:
                                print('Ошибка №0 команда удалить')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        await ctx.send(embed=emb1)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ!')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
    @commands.command()
    async def clear_track(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='w') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on' and json_data[0][str(ctx.guild.id)][0]['premium']=='on':
            if len(json_data[0][str(ctx.guild.id)][1]['DJ'])>0:
                if commands.has_role(json_data[0][str(ctx.guild.id)][1]['DJ']):
                    emb0 = discord.Embed(title= f"❌ **{ctx.author.name} невозможно удалить список, пока играет музыка!**",colour=discord.Color.red())
                    emb1 = discord.Embed(title= f"✅ **{ctx.author.name} вы очистили список от всех элементов!**",colour=discord.Color.green())
                    if ctx.guild.voice_client.is_playing()==False:
                        with open(filename,mode='w') as f:
                            json_data[0][str(ctx.guild.id)][1]['musics'].clear()
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                        for file in os.listdir('./'):
                            if file.endswith('.mp3'):
                                os.remove(str(file))    
                        await ctx.send(embed=emb1)
                    await ctx.send(embed=emb0)
                else:
                    await ctx.send(f'**❌ {ctx.author.mention} недостаточно прав!**')
            else:
                await ctx.send(f'{ctx.author.mention} установите в настройках роль для DJ')
        else:
            await ctx.send('**❌ Для начала включите элемент DJ в настройках!**')
def setup(client):
    client.add_cog(DJ(client))