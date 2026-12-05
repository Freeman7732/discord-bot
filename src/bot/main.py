#!/usr/local/bin/python
# coding: utf-8
import discord
import os
import json
from discord.ext import commands
from dotenv import load_dotenv
from src.bot.paths import COGS_DIR, LEGACY_DATA_FILE
filename = str(LEGACY_DATA_FILE)
def something0():
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    for guild in client.guilds:
        if str(guild.id) not in json_data[0]:
            with open(filename, mode='w') as f:
                json_data[0][str(guild.id)]=[{
                    'prefix':'=',
                    'premium':'off',
                    'lvl':'off',
                    'economy':'off',
                    'moderation':'off',
                    'auto-mod':'off',
                    'giveaway':'off',
                    'DJ':'off',
                    'logs':'off',
                    'games':'off'},
                    {},{
                        'bot-commander-role':0,
                        'member-agree':[],
                    }]
                json.dump(json_data,f,indent=2,ensure_ascii=False)
def get_prefix(client, message):
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if message.guild!=None:
        return json_data[0][str(message.guild.id)][0]['prefix']
client = commands.Bot(command_prefix=get_prefix)
client.remove_command('help')
@client.event
async def on_ready():
    something0()
    print('BOT launched')
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей"))
@client.event
async def on_guild_join(guild):
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей!"))
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if guild.id not in json_data[0]:
        with open(filename, mode='w') as f:
            json_data[0][str(guild.id)]=[{
                'prefix':'=',
                'premium':'off',
                'lvl':'off',
                'economy':'off',
                'moderation':'off',
                'auto-mod':'off',
                'giveaway':'off',
                'DJ':'off',
                'logs':'off',
                'games':'off'},
                {},{
                    'bot-commander-role':0,
                    'member-agree':[],
                }]
            json.dump(json_data,f,indent=2,ensure_ascii=False)
@client.event
async def on_guild_remove(guild):
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=f"{len(client.guilds)} серверов | {len(client.users)} людей"))
    with open(filename, mode='r') as f:
        json_data = json.load(f)
    if guild.id in json_data[0]:
        with open(filename, mode='w') as f:
            json_data[0].pop(str(guild.id))
            json.dump(json_data,f,indent=2,ensure_ascii=False)
@client.command()
@commands.is_owner()
async def load(ctx, extensions):
    await ctx.message.delete()
    commands.Bot.load_extension(client,name=f'src.bot.cogs.{extensions}')
    emb=discord.Embed(
        colour=discord.Colour.green(),
        description=f'✅ **Loaded {extensions}**'
    )
    emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
    await ctx.send(embed=emb)
@client.command()
@commands.is_owner()
async def unload(ctx, extensions):
    await ctx.message.delete()
    commands.Bot.unload_extension(client,name=f'src.bot.cogs.{extensions}')
    emb=discord.Embed(
        colour=discord.Colour.green(),
        description=f'✅ **Unloaded {extensions}**'
    )
    emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
    await ctx.send(embed=emb)
@client.command(aliases=['reload'])
@commands.is_owner()
async def reloading(ctx, extensions):
    await ctx.message.delete()
    commands.Bot.reload_extension(client,name=f'src.bot.cogs.{extensions}')
    emb=discord.Embed(
        colour=discord.Colour.green(),
        description=f'✅ **Reloaded {extensions}**'
    )
    emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
    await ctx.send(embed=emb)
@client.command(aliases=['add-premium','premium'])
@commands.is_owner()
async def add_premium(ctx,guild:discord.Guild):
    await ctx.message.delete()
    with open(filename, mode='r') as f:
        json_data=json.load(f)
    if guild.get_member(client.user.id)!=None:
        with open(filename, mode='w') as f:
            try:
                json_data[0][str(guild.id)][0]['premium']='on'
            except:
                print('Ошибка №0 команда add-premium')
            else:
                json.dump(json_data,f,indent=2,ensure_ascii=False)
        emb=discord.Embed(
            colour=discord.Colour.green(),
            description=f'✅ **Премиум успешно включен в "{guild.name}"**'
        )
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb)
    else:
        emb=discord.Embed(
            colour=discord.Colour.green(),
            description=f'❌ **В "{guild.name}" нет бота, пригласите, чтобы включить премиум**'
        )
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
        await ctx.send(embed=emb)
@client.event
async def on_message(message):
    if message.channel!=discord.DMChannel:
        await client.process_commands(message)
    if client.user.mentioned_in(message) and message.guild!=None and message.mention_everyone==False:
        if message.content==f'<@!{client.user.id}>':
            with open(filename,mode='r') as f:
                json_data=json.load(f)
            emb=discord.Embed(
                colour=discord.Colour.from_rgb(255, 255, 0),
                description=f'**Префикс бота в "{message.guild.name}": **`{json_data[0][str(message.guild.id)][0]["prefix"]}`'
            )
            emb.set_author(name=f'{message.author.name}#{message.author.discriminator}',icon_url=message.author.avatar_url)
            emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
            await message.channel.send(embed=emb)
@client.event
async def on_command_error(ctx,error):
    author=ctx.author
    if isinstance(error, commands.CommandOnCooldown):
        emoji=client.get_emoji(727919178547462214)
        emb = discord.Embed(description=f'**{emoji} {author.mention}, ошибка попробуйте через {error.retry_after:.0f}s !**', colour=discord.Color.dark_green())
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingRequiredArgument):
        emoji=client.get_emoji(727919178547462214)
        emb = discord.Embed(description=f'**{emoji} {author.mention}, вы попроустили необходимый аргумент {error.param.name}!**', colour=discord.Color.red())
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingPermissions):
        emoji=client.get_emoji(727919178547462214)
        missing = [perm.replace('_', ' ').replace('guild', 'server').title() for perm in error.missing_perms]
        if len(missing) > 2:
            fmt = '{}, and {}'.format(", ".join(missing[:-1]), missing[-1])
        else:
            fmt = ' and '.join(missing)
        emb = discord.Embed(description=f'**{emoji} {author.mention}, вам недостаёт прав: {fmt}!**', colour=discord.Color.red())
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingRole):
        emoji=client.get_emoji(727919178547462214)
        emb = discord.Embed(description=f'**{emoji} {author.mention}, вам недостаёт роли {error.missing_role!r}!**', colour=discord.Color.red())
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.MissingAnyRole):
        emoji=client.get_emoji(727919178547462214)
        missing = ["'{}'".format(role) for role in error.missing_roles]
        if len(missing) > 2:
            fmt = '{}, or {}'.format(", ".join(missing[:-1]), missing[-1])
        else:
            fmt = ' or '.join(missing)
        emb = discord.Embed(description=f'**{emoji} {author.mention}, вам недостаёт роли {fmt}!**', colour=discord.Color.red())
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb,delete_after=10.0)
    elif isinstance(error, commands.CommandNotFound):
        emoji=client.get_emoji(727919178547462214)
        unknown_command=str(error).split('"')[1]
        emb = discord.Embed(description=f'**{emoji} {author.mention}, прописанная вами команда "{unknown_command}" не найдена!**', colour=discord.Color.red())
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb,delete_after=10.0)
    else:
        emoji=client.get_emoji(727919178547462214)
        emb=discord.Embed(description=f'{emoji} {error}')
        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}', icon_url=ctx.author.avatar_url)
        emb.set_footer(text=f'{client.get_user(275246622022303754).name}#{client.get_user(275246622022303754).discriminator}',icon_url=client.get_user(275246622022303754).avatar_url)
        await ctx.send(embed=emb,delete_after=10.0)
def load_all_cogs() -> None:
    for path in sorted(COGS_DIR.glob("*.py")):
        if path.name.startswith("_"):
            continue
        commands.Bot.load_extension(client, name=f"src.bot.cogs.{path.stem}")


def main() -> None:
    load_dotenv()
    token = os.environ.get("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN environment variable is not set")
    load_all_cogs()
    client.run(token)


if __name__ == "__main__":
    main()
