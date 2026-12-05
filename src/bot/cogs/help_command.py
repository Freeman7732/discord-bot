#!/usr/local/bin/python
# coding: utf-8
import discord
import json
from discord.ext import commands
from src.bot.paths import LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)

class help_command(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['help','хелп'])
    async def помощь(self,ctx):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data=json.load(f)
        PREFIX=json_data[0][str(ctx.guild.id)][0]['prefix']
        message = await ctx.send('Подождите...')
        await message.add_reaction('⚙️')
        await message.add_reaction('🤐')
        await message.add_reaction('🔍')
        await message.add_reaction('❌')
        emb = discord.Embed(
            title='**Помощь по разделам**',
            colour=discord.Color.red(),
            description=(
                'Узнать подробнее о кастомизации вашего сервера:\n'
                '➥ ⚙️ кастомизация\n\n'
                'Узнать подробнее об экономике:\n'
                '➥ 💵 экономика\n\n'
                'Узнать подробнее о модераторских командах:\n'
                '➥ 🤐 модерация\n\n'
                'Узнать подробнее о других командах:\n'
                '➥ 🔍 полезное\n\n'
            )
        )
        await message.edit(content=None,embed=emb)
        @commands.Cog.listener()
        async def on_raw_reaction_add(self,payload):
            if payload.message_id==message.id and str(payload.emoji)=='⚙️' and payload.user_id==ctx.author.id:
                emb = discord.Embed(
                    title='Помощь по кастомизации',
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
                await message.edit(content=None,embed=emb)
            elif payload.message_id==message.id and str(payload.emoji)=='🤐' and payload.user_id==ctx.author.id:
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
                        f'{PREFIX}mass-role <add/remove> <role> <role> - Массово удалить/добавить роль тем, кто имеет опр. роль\n'
                        f'{PREFIX}temp-role <member> <role> <duration> - Добавить временную роль человеку'
                        f'{PREFIX}dm <member> - Просмотреть лс между ботом и человеком\n'
                        f'{PREFIX}report <text> - Отправить репорт модерации сервера\n**'
                    )
                )
                await message.edit(content=None,embed=emb)
            elif payload.message_id==message.id and str(payload.emoji)=='🔍' and payload.user_id==ctx.author.id:
                emb = discord.Embed(
                    title='**Помощь по вспомогательным командам**',
                    colour=discord.Color.green(),
                    description=(
                        '**[необязательно],<обязательно>\n'
                        f'{PREFIX}info - Информация о боте\n'
                        f'{PREFIX}server - Информация о сервере\n'
                        f'{PREFIX}user [member] - Информация о пользователе\n'
                        f'{PREFIX}avatar [member] - Аватарка пользователя\n'
                        f'{PREFIX}covid <country> - Ситация с Covid в стране\n**'
                    )
                )
                await message.edit(content=None,embed=emb)
            elif payload.message_id==message.id and str(payload.emoji)=='💵' and payload.user_id==ctx.author.id:
                emb = discord.Embed(
                    title='**Помощь по экономическим командам**',
                    colour=discord.Color.green(),
                    description=(
                        '**[необязательно],<обязательно>\n'
                        f'{PREFIX}balance [member] - Информация о балансе\n'
                        f'{PREFIX}pay <member> <amount> - Передать N-число денег\n'
                        f'{PREFIX}add-money <member> <amount> - Добавить N-число денег\n'
                        f'{PREFIX}bet <amount> <slot> - Поставить деньги на рулетку\n'
                        f'{PREFIX}work - Заработать деньги\n'
                        f'{PREFIX}daily - Дневной денежный бонус\n'
                        f'{PREFIX}marry <member> - Пожениться\n'
                        f'{PREFIX}divorce <member> - Развестись\n'
                        f'{PREFIX}create-role <role> <price> - Создать роль в магазин за цену\n'
                        f'{PREFIX}delete-role <role> - Удалить роль из магазина\n'
                        f'{PREFIX}edit-role <role> <price> - Изменить цену роли в магазине\n'
                        f'{PREFIX}shop - Магазин\n'
                        f'{PREFIX}buy <role> - Купить роль из магазина\n'
                        f'{PREFIX}sell <role> - Продать роль из магазина\n'
                        f'{PREFIX}open-case - Открыть кейс с ролями из магазина\n'
                        f'{PREFIX}profile - Показать свой профиль\n'
                    )
                )
                await message.edit(content=None,embed=emb)
            elif payload.message_id==message.id and str(payload.emoji)=='❌' and payload.user_id==ctx.author.id:
                await message.delete()
def setup(client):
    client.add_cog(help_command(client))
