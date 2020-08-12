#!/usr/local/bin/python
# coding: utf-8
import discord
import json
from discord.ext import commands
filename='all_data.json'

class help_command(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['help'])
    async def помощь(self,ctx,):
        def is_me(m):
            return m.author==ctx.author
        await ctx.channel.purge(limit=1,check=is_me)
        with open(filename,mode='r') as f:
            json_data=json.load(f)
        PREFIX=json_data[0][str(ctx.guild.id)][0]['prefix']
        message0 = await ctx.send('Подождите...')
        await message0.add_reaction('⚙️')
        await message0.add_reaction('🤐')
        await message0.add_reaction('🔍')
        await message0.add_reaction('❌')
        emb = discord.Embed(
            title='**Помощь по разделам**',
            colour=discord.Color.red(),
            description=(
                'Узнать подробнее о настройке:\n'
                '➥ ⚙️ кастомизация\n\n'
                'Узнать подробнее об модераторских командах:\n'
                '➥ 🤐 модерация\n\n'
                'Узнать подробнее о других командах:\n'
                '➥ 🔍 полезное\n\n'
            )
        )
        await message0.edit(content=None,embed=emb,delete_after=1800)
        @commands.Cog.listener()
        async def on_raw_reaction_add(payload):
            user = self.client.get_user(payload.user_id)
            if payload.message_id==message0.id and str(payload.emoji)=='⚙️' and user==ctx.author and not user.bot:
                emb = discord.Embed(
                    title='Помощь по экономике',
                    colour=discord.Color.blue(),
                    description=(
                        '**[необязательно],<обязательно>\n'
                        f'{PREFIX}prefix [new prefix] - Поменять/посмотреть префикс бота\n'
                        f'{PREFIX}bot-commander <enable/disable> [role] - Установить командующего ботом (подобно администратору)\n'
                        f'{PREFIX}enable <module> - Включить модуль(доступно: модерация)\n'
                        f'{PREFIX}disable <module> - Выключить модуль(доступно: модерация)\n'
                        f'{PREFIX}mod-role <enable/disable> [role] - Установить роль модераторов на сервере\n'
                        f'{PREFIX}muted-role <create/set> [role] - Установить роль мута на сервере\n'
                        f'{PREFIX}mod-log <enable/disable> [channel] - Установить канал логов модерации\n**'
                    )
                )
                await message0.edit(content=None,embed=emb)
            elif payload.message_id==message0.id and str(payload.emoji)=='🤐' and user==ctx.author and not user.bot:
                emb = discord.Embed(
                    title='Помощь по модераторским командам',
                    colour=discord.Color.blue(),
                    description=(
                        '**[необязательно],<обязательно>\n'
                        f'{PREFIX}mute <member> <duration> [reason] - Замутить человека\n'
                        f'{PREFIX}unmute <member> [reason] - Размутить человека\n'
                        f'{PREFIX}warn <member> [reason] - Предупредить человека\n'
                        f'{PREFIX}ban <member> [reason] - Забанить человека\n'
                        f'{PREFIX}soft-ban <member> [reason] - Кикнуть человека удалив сообщения 7 дневной давности\n'
                        f'{PREFIX}temp-ban <member> <duration> [reason] - Временно забанить человека\n'
                        f'{PREFIX}unban <user> - Разбанить человека\n'
                        f'{PREFIX}kick <member> [reason] - Кикнуть человека\n'
                        f'{PREFIX}voice-kick <member> [reason] - Кикнуть с войса человека\n'
                        f'{PREFIX}lockdown [channel] - Закрыть канал\n'
                        f'{PREFIX}unlock [channel] - Открыть канал\n'
                        f'{PREFIX}slowmode <duration> [channel] - Установить задержку на канале\n'
                        f'{PREFIX}purge <count> [member] - Удалить сообщения в чате\n'
                        f'{PREFIX}mass-role <add/remove> <role-from> <role-to> - Массово удалить/добавить роль тем, кто имеет опр. роль\n'
                        f'{PREFIX}dm <member> - Просмотреть лс между ботом и человеком\n'
                        f'{PREFIX}report <text> - Отправить репорт модерации сервера\n**'
                    )
                )
                await message0.edit(content=None,embed=emb)
            elif payload.message_id==message0.id and str(payload.emoji)=='🔍' and user==ctx.author and not user.bot:
                emb = discord.Embed(
                    title='**Помощь по основным командам**',
                    colour=discord.Color.green(),
                    description=(
                        '**[необязательно],<обязательно>\n'
                        f'{PREFIX}info - Информация о боте\n'
                        f'{PREFIX}server - Информация о сервере\n'
                        f'{PREFIX}user [member] - Информация о пользователе\n'
                        f'{PREFIX}avatar [member] - Аватарка пользователя\n'
                        f'{PREFIX}covid <country> - Ситация с Covid в стране\n'
                    )
                )
                await message0.edit(content=None,embed=emb)
            elif payload.message_id==message0.id and str(payload.emoji)=='❌' and user==ctx.author and not user.bot:
                await message0.delete()
def setup(client):
    client.add_cog(help_command(client))
