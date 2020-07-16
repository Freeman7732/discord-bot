import discord
import json
import requests
import googletrans
from typing import Optional
from googletrans import Translator
from discord.ext import commands
filename='all_data.json'

class useful(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['information','информация','инфо'])
    async def info(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        emb = discord.Embed(
            title='**Информация о боте**',
            colour=discord.Colour.orange(),
            description=(
                f'**Создатель бота:**\n{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}\n'
                f'**Язык на котором написан бот:**\n[Python 3.8.2](https://www.python.org/)\n'
                f'**Библиотека на которой написан бот:**\n[discord.py](https://pypi.org/project/discord.py/)\n'
                f'**Support Server:**\n[HC-Bot Support Server Official](https://discord.gg/YhFA4E4)\n'
                f'**Invite Link:**\n[{self.client.user.name}](https://discord.com/api/oauth2/authorize?client_id=682484467272908809&permissions=8&scope=bot)'
            )
        )
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        await ctx.send(embed=emb)
    @commands.command(aliases=['сервер'])
    async def server(self,ctx):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        embed = discord.Embed(
            title=f"**{ctx.guild.name}**",
            colour=discord.Color.orange(),
            description=(
                f"⏲️ **Сервер создали:** {ctx.guild.created_at.strftime('%Y-%m-%d')}\n"
                f"🏳️ **Регион:** {Translator().translate(str(ctx.guild.region),src='en',dest='ru').text}\n"
                f"👑 **Глава сервера:** {ctx.guild.owner.name}\n"
                f"⚙️ **Ботов:** {len([m for m in ctx.guild.members if m.bot])}\n"
                f"🟢 **Онлайн:** {len(list(filter(lambda x: x.status == discord.Status.online, ctx.guild.members)))}\n"
                f"🟡 **Не активны:** {len(list(filter(lambda x: x.status == discord.Status.idle, ctx.guild.members)))}\n"
                f"🔴 **Не беспокоить:** {len(list(filter(lambda x: x.status == discord.Status.dnd, ctx.guild.members)))}\n"
                f"⚫ **Оффлайн:** {len(list(filter(lambda x: x.status == discord.Status.offline, ctx.guild.members)))}\n"
                f"🛡️ **Уровень верификации:** {ctx.guild.verification_level}\n"
                f"🎹 **Всего каналов:** {len(ctx.guild.channels)}\n"
                f"🔊 **Голосовых каналов:** {len(ctx.guild.voice_channels)}\n"
                f"⌨️ **Текстовых каналов:** {len(ctx.guild.text_channels)}\n"
                f"💼 **Всего ролей:** {len(ctx.guild.roles)}\n"
                f"🙂 **Людей на сервере:** {ctx.guild.member_count}\n"
            ),
            timestamp=ctx.message.created_at
        )
        embed.set_thumbnail(url=ctx.guild.icon_url)
        embed.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
        embed.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}')
        await ctx.send(embed=embed)
    @commands.command(aliases=['user'])
    async def юзер(self,ctx,member:Optional[discord.Member]):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        if member!=None:
            emb = discord.Embed(title=f'**Информация о пользователе "{member.display_name}":**',colour=discord.Color.orange())
            emb.add_field(name='',value='Основная информация')
            emb.description=(
                f'**Имя пользователя:** {member.name} ({member.display_name})'
                f'**Статус:** {member.status}'
                f'**Высшая роль:** {member.top_role.name}'
                f'**Присоединился:** {member.joined_at.strftime("%Y-%m-%d")}'
                f'**Дата регистрации:** {member.created_at.strftime("%Y-%m-%d")}'
            )
            emb.set_thumbnail(url=member.avatar_url)
            emb.set_footer(text=f'ID: {member.id}')
            await ctx.send(embed=emb)
        elif member==None:
            author = ctx.author
            emb = discord.Embed(title=f'**Информация о пользователе "{author.display_name}":**',colour=discord.Color.orange())
            emb.add_field(name='',value='Основная информация')
            emb.description=(
                f'**Имя пользователя:** {author.name} ({author.display_name})'
                f'**Статус:** {author.status}'
                f'**Высшая роль:** {author.top_role.name}'
                f'**Присоединился:** {author.joined_at.strftime("%Y-%m-%d")}'
                f'**Дата регистрации:** {author.created_at.strftime("%Y-%m-%d")}'
            )
            emb.set_thumbnail(url=author.avatar_url)
            emb.set_footer(text=f'ID: {author.id}')
            await ctx.send(embed=emb)
    @commands.command(aliases=['avatar'])
    async def аватар(self,ctx,member:Optional[discord.Member]):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        if member!=None:
            emb = discord.Embed(title=f'Аватар **{member.display_name}**:',colour=discord.Color.orange())
            emb.set_image(url=member.avatar_url)
            await ctx.send(embed=emb)
        elif member==None:
            emb = discord.Embed(title=f'Аватар **{ctx.author.display_name}**:',colour=discord.Color.orange())
            emb.set_image(url=ctx.author.avatar_url)
            await ctx.send(embed=emb)
    @commands.command(aliases=['covid'])
    async def ковид(self,ctx,country:str):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        if Translator().detect(country).lang=='ru':
            for item in json.loads(requests.get("https://corona.lmao.ninja/v2/countries").text):
                if item['country'] == Translator().translate(country,src='ru',dest='en'):
                    embed = discord.Embed(title=f'COVID-19 в {country}',colour = discord.Color.orange())
                    embed.add_field(name='Выздоровело:',          value=f'{item["recovered"]} человек')
                    embed.add_field(name='Заболело:',        value=f'{item["cases"]} человек')
                    embed.add_field(name='Летальных исходов:',        value=f'{item["deaths"]} человек')
                    embed.add_field(name='Проведено тестов:',    value=f'{item["tests"]} на человек')
                    embed.set_thumbnail(url=item["countryInfo"]['flag'])
                    await ctx.send(embed=embed)
        elif Translator().detect(country).lang=='en':
            for item in json.loads(requests.get("https://corona.lmao.ninja/v2/countries").text):
                if item['country'] == country:
                    embed = discord.Embed(title=f'COVID-19 в {country}',colour = discord.Color.orange())
                    embed.add_field(name='Выздоровело:',          value=f'{item["recovered"]} человек')
                    embed.add_field(name='Заболело:',        value=f'{item["cases"]} человек')
                    embed.add_field(name='Летальных исходов:',        value=f'{item["deaths"]} человек')
                    embed.add_field(name='Проведено тестов:',    value=f'{item["tests"]} на человек')
                    embed.set_thumbnail(url=item["countryInfo"]['flag'])
                    await ctx.send(embed=embed)
def setup(client):
    client.add_cog(useful(client))
