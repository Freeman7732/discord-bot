import discord
import json
from typing import Optional
from discord.ext import commands
filename='all_data.json'

class customization(commands.Cog):
    def __init__(self,client):
        self.client=client
    @commands.command(aliases=['p','п','префикс'])
    async def prefix(self,ctx,new_prefix:Optional[str]):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if new_prefix!=None:
            if len(new_prefix)<=3:
                if ctx.author.guild_permissions.manage_guild==True:
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][0]['prefix']=new_prefix
                        except:
                            print('Ошибка №0 команда prefix')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Color.green(),
                        description=f'✅ `{json_data[0][str(ctx.guild.id)][0]["prefix"]}`** - новый префикс**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description='❌ **Недостаточно прав, необходимо иметь право управление сервером**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description=f'❌ **Длина префикса не должна превышать 3 символа!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            emb=discord.Embed(
                colour=discord.Colour.from_rgb(255, 255, 0),
                description=f'**Текущий префикс в {ctx.guild.name}:** `{json_data[0][str(ctx.guild.id)][0]["prefix"]}`'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
            await ctx.send(embed=emb)
    @commands.command(aliases=['bot-commander','управляющий','командир','командер'])
    @commands.has_permissions(administrator=True)
    async def botcommander(self,ctx,enable_or_disable:str,role:Optional[discord.Role]):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if enable_or_disable.lower() in ['enable','вкл','включить']:
            if role!=None:
                if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][2]['bot-commander-role']=role.id
                        except:
                            print('Ошибка №0 команда bot_commander')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Color.green(),
                        description=f'✅ "{role.mention}" **установлена как роль управлающего ботом**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).mention}" уже установлена как роль командующего, отключите её прежде чем включать новую**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Укажите роль, которая будет отвечать за командующего ботом**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        elif enable_or_disable.lower() in ['disable','выкл','выключить']:
            if json_data[0][str(ctx.guild.id)][1]['bot-commander-role']!=0:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][2]['bot-commander-role']=0
                    except:
                        print('Ошибка №1 команда bot_commander')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Роль управляющего ботом успешно сброшена**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Роль командующего не задана, для начала установите её, прежде чем отключать**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            emb=discord.Embed(
                colour=discord.Colour.red(),
                description=f'❌ **Введённый вами параметр "{enable_or_disable.lower()}" не подходит, попробуйте Enable,Disable**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            await ctx.send(embed=emb,delete_after=15.0)
    '''
    @commands.command(aliases=['member-agree','member agree','верефикация','подтверждение'])
    @commands.has_permissions(manage_guild=True)
    async def member_agree(self,ctx,enable_or_disable:str,channel:discord.TextChannel=None,role:discord.Role=None):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if enable_or_disable.lower() in ['enable','вкл','включить'] and channel!=None and role!=None:
            if len(json_data[0][str(ctx.guild.id)][1]['member-agree'])==0:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][2]['member-agree'].insert(0,channel.id)
                        json_data[0][str(ctx.guild.id)][2]['member-agree'].insert(1,role.id)
                    except:
                        print('Ошибка №0 команда member_agree')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **{channel.mention} установлен как канал подтверждений, {role.mention} установлена как роль за прохождение проверки**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
            else:
                channel=self.client.get_channel(json_data[0][str(ctx.guild.id)][2]['member-agree'][0])
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description='❌ **Для начала выключите {} как канал подтверждений!**'.format(channel.mention)
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
        elif enable_or_disable.lower() in ['disable','выкл','выключить'] and channel==None and role==None:
            if len(json_data[0][str(ctx.guild.id)][1]['member-agree'])>0:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][2]['member-agree'].clear()
                    except:
                        print('Ошибка №1 команда member_agree')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Канал подтверждений и роль за подтверждение успешно сброшены**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Color.red(),
                    description='❌ **Для начала включите определённый канал, как канал подтверждений!**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb)
    '''
    @commands.command(aliases=['вкл','включить'])
    @commands.has_permissions(manage_guild=True)
    async def enable(self,ctx,module:str):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if module.lower() in ['lvl','лвл','levels','level','левел']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['lvl']=='off':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['lvl']='on'
                        json_data[0][str(ctx.guild.id)][1]['lvl']={}
                        json_data[0][str(ctx.guild.id)][1]['lvl']['user_data']={}
                        json_data[0][str(ctx.guild.id)][1]['lvl']['limit0']=[]
                        json_data[0][str(ctx.guild.id)][1]['lvl']['exp_on_channels']=[]
                        json_data[0][str(ctx.guild.id)][1]['lvl']['exp_off_channels']=[]
                        json_data[0][str(ctx.guild.id)][1]['lvl']['lvl_roles']={}
                        for user in ctx.guild.members:
                            if not user.bot:
                                json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id]=[]
                                json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id].insert(0,0)
                                json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id].insert(1,0)
                    except:
                        print('Ошибка №0 команда enable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модуль LvL включен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модуль LvL уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['economy','экономика','экономи','economics']:
            if json_data[0][str(ctx.guild.id)][0]['economy']=='off':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['economy']='on'
                        json_data[0][str(ctx.guild.id)][1]['economy']={}
                        json_data[0][str(ctx.guild.id)][1]['economy']['value']='💎'
                        json_data[0][str(ctx.guild.id)][1]['economy']['start-balance']=0
                        json_data[0][str(ctx.guild.id)][1]['economy']['main']={'balance':{},'marry':{}}
                        json_data[0][str(ctx.guild.id)][1]['economy']['shop']={}
                        json_data[0][str(ctx.guild.id)][1]['economy']['limit']=[]
                        json_data[0][str(ctx.guild.id)][1]['economy']['disabled-money-channels']=[]
                        for member in ctx.guild.members:
                            if not member.bot:
                                json_data[0][str(ctx.guild.id)][1]['economy']['main']['balance'][str(member.id)]=0
                    except:
                        print('Ошибка №1 команда enable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Экономический модуль включен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Экономический модуль уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        elif module.lower() in ['moderation','модерация','mod','мод']:
            if json_data[0][str(ctx.guild.id)][0]['moderation']=='off':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['moderation']='on'
                        json_data[0][str(ctx.guild.id)][1]['moderation']={}
                        json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']=0
                        json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']=0
                        json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']=0
                    except:
                        print('Ошибка №2 команда enable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модерационный модуль включен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модерационный модуль уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        elif module.lower() in ['auto-mod','automod','автомод','авто-мод','auto_mod','авто_мод']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['auto-mod']=='off':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['auto-mod']='on'
                        json_data[0][str(ctx.guild.id)][1]['ignore-guilds']=[]
                    except:
                        print('Ошибка №3 команда enable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Авто-модерационный модуль включен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Авто-модерационный модуль уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['giveaway','гивэвей','раздачи','giveaways']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['giveaway']=='off':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['giveaway']='on'
                        json_data[0][str(ctx.guild.id)][1]['участники']=[]
                        json_data[0][str(ctx.guild.id)][1]['winners_count']=0
                    except:
                        print('Ошибка №4 команда enable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                if discord.utils.find(lambda role: role.name=='Giveaways', ctx.guild.roles)==None:
                    await ctx.guild.create_role(name='Giveaways',reason='For giveaways')
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модуль рулеток включен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модуль рулеток уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['dj','дж','диджей']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['DJ']=='off':
                if json_data[0][str(ctx.guild.id)][0]['premium']=='on':
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][0]['DJ']='on'
                            json_data[0][str(ctx.guild.id)][1]['musics']=[]
                            json_data[0][str(ctx.guild.id)][1]['DJ']=0
                        except:
                            print('Ошибка №5 команда enable')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Color.green(),
                        description=f'✅ **Диджейский модуль включен в {ctx.guild.name}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Ваш сервер не преобрёл премиум, для включения диджейского модуля**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Диджейский модуль уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['logs','логи','log','лог']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['logs']=='off':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['logs']='on'
                        json_data[0][str(ctx.guild.id)][0]['log_channels']={}
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['join-leave']=[655077252853399592]
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['standart']=[655071977815408640]
                    except:
                        print('Ошибка №6 команда enable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модуль логгирования включен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модуль логгирования уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['games','игры','game','game']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['games']=='off':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['games']='on'
                        json_data[0][str(ctx.guild.id)][1]['games']={
                            'guess':[],
                            'player1':'',
                            'player2':'',
                            'TheBoard':{
                                'topL':' ', 'topM':' ', 'topR':' ',
                                'midL':' ', 'midM':' ', 'midR':' ',
                                'lowL':' ', 'lowM':' ', 'lowR':' '
                            }
                        }
                    except:
                        print('Ошибка №7 команда enable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                if discord.utils.find(lambda role: role.name=='🤔Ведущий "Угадай-ка"',ctx.guild.roles)==None:
                    await ctx.guild.create_role(name='🤔Ведущий "Угадай-ка"',colour=discord.Color.blue(),reason='For games')
                if discord.utils.find(lambda role: role.name=='👱🏿Ведущий "Крестики-нолики"',ctx.guild.roles)==None:
                    await ctx.guild.create_role(name='👱🏿Ведущий "Крестики-нолики"',colour=discord.Color.red(),reason='For games') 
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Игровой модуль включен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Игровой модуль уже включен, если хотите выключить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}disable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        else:
            emb=discord.Embed(
                colour=discord.Colour.red(),
                description=f'❌ **Введённый вами модуль "{module.lower()}" не подходит, попробуйте Economy,LvL,Moderation,AutoMod,Giveaway,DJ,Logs,Games**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            await ctx.send(embed=emb,delete_after=15.0)
    @commands.command(aliases=['выкл','выключить'])
    @commands.has_permissions(manage_guild=True)
    async def disable(self,ctx,module:str):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if module.lower() in ['lvl','лвл','levels','level','левел']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['lvl']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('lvl')
                    except:
                        print('Ошибка №0 команда disable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модуль  LvL выключен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модуль  LvL уже выключен, если хотите включить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['economy','экономика','экономи','economics']:
            if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['economy']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('economy')
                    except:
                        print('Ошибка №1 команда disable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Экономический модуль выключен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Экономический уже выключен, если хотите включить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        elif module.lower() in ['moderation','модерация','mod','мод']:
            if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
                with open(filename, mode='w') as f:
                    try:
                            json_data[0][str(ctx.guild.id)][0]['moderation']='off'
                            json_data[0][str(ctx.guild.id)][1].pop('moderation')
                    except:
                        print('Ошибка №2 команда disable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модерационный модуль выключен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модерационный уже выключен, если хотите включить используйте "{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable"**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        elif module.lower() in ['auto-mod','automod','автомод','авто-мод','auto_mod','авто_мод']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['auto-mod']=='on':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['auto-mod']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('ignore-guilds')
                    except:
                        print('Ошибка №3 команда disable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Авто-модерационный модуль выключен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Авто-модерационный модуль уже выключен, если хотите включить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['giveaway','гивэвей','раздачи']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['giveaway']=='on':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['giveaway']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('участники')
                        json_data[0][str(ctx.guild.id)][1].pop('winners_count')
                    except:
                        print('Ошибка №3 команда disable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модуль раздач выключен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модуль раздач уже выключен, если хотите включить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['dj','дж','диджей']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['DJ']=='on':
                if json_data[0][str(ctx.guild.id)][0]['premium']=='on':
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][0]['DJ']='off'
                            json_data[0][str(ctx.guild.id)][1].pop('musics')
                            json_data[0][str(ctx.guild.id)][1].pop('DJ')
                        except:
                            print('Ошибка №4 команда disable')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Color.green(),
                        description=f'✅ **Диджейский модуль выключен в {ctx.guild.name}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **В {ctx.guild.name} не преобретён премиум для включения диджейского модуля**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
                    await ctx.send(f'{ctx.author.mention} для начала преобретите премиум')
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Диджейский модуль уже выключен, если хотите включить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['logs','логи','log','лог']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['logs']=='on':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['logs']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('log_channels')
                    except:
                        print('Ошибка №5 команда disable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Модуль логгирования выключен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Модуль логгирования уже выключен, если хотите включить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
            '''
        elif module.lower() in ['games','игры','game','game']:
            '''
            if json_data[0][str(ctx.guild.id)][0]['games']=='on':
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][0]['games']='off'
                        json_data[0][str(ctx.guild.id)][1].pop('games')
                    except:
                        print('Ошибка №6 команда disable')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Color.green(),
                    description=f'✅ **Игровой модуль выключен в {ctx.guild.name}**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Игровой модуль уже выключен, если хотите включить используйте `{json_data[0][str(ctx.guild.id)][0]["prefix"]}enable`**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0
            '''
        else:
            emb=discord.Embed(
                colour=discord.Colour.red(),
                description=f'❌ **Введённый вами модуль "{module.lower()}" не подходит, попробуйте Economy,LvL,Moderation,AutoMod,Giveaway,DJ,Logs,Games**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
            await ctx.send(embed=emb,delete_after=15.0)
    @commands.command(aliases=['мод-роль','mod-role'])
    @commands.has_permissions(administrator=True)
    async def mod_role(self,ctx,enable_or_disable:str,role:Optional[discord.Role]):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if enable_or_disable.lower() in ['enable','вкл','включить']:
                if role!=None:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']==0:
                        with open(filename, mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']=role.id
                            except:
                                print('Ошибка №0 команда mod-role')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb = discord.Embed(
                            colour=discord.Color.green(),
                            description=f'✅ **"{role.mention}" установлена как роль модерации**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ **Роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][1]["moderation"]["Moderation-Role"]).mention}" уже установлена, как модерационная, для начала выключите её, чтобы включить новую**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Укажите роль, которая будет отвечать за модерацию**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            elif enable_or_disable.lower() in ['disable','выкл','выключить']:
                if json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']!=0:
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['moderation']['Moderation-Role']=0
                        except:
                            print('Ошибка №1 команда mod-role')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Color.green(),
                        description=f'✅ **Модерационная роль выключена в {ctx.guild.name}**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Роль модерации не включена, для начала включите, прежде чем выключить**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Введённый параметр "{enable_or_disable.lower()}" не подходит, попробуйте Enable, Disable**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['mute-role','muted-role','mute_role'])
    @commands.has_permissions(manage_roles=True)
    async def muted_role(self,ctx,create_or_set:str,role_to_set:Optional[discord.Role]):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data=json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if create_or_set.lower() in ['create','enable','summon','создать','включить']:
                role = discord.utils.get(ctx.guild.roles,name='⛔Muted')
                if role==None:
                    role_ = await ctx.guild.create_role(
                        name='⛔Muted',
                        reason='Для мутов'
                    )
                    await role_.edit(colour=discord.Colour.from_rgb(44,44,44))
                    for channel in ctx.guild.text_channels:
                        await channel.set_permissions(role_,send_messages=False)
                    with open(filename,mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']=role_.id
                        except:
                            print('Ошибка №0 команда muted-role')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Colour.green(),
                        description=f'✅ {role_.mention} **Установлена как роль мута**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']!=role.id:
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']=role.id
                            except:
                                print('Ошибка №0 команда muted-role')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb=discord.Embed(
                            colour=discord.Colour.green(),
                            description=f'✅ {role.mention} **Установлена как роль мута**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ {role.mention} **Уже установлена как роль мута**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
            elif create_or_set.lower() in ['set','задать','установить']:
                if role_to_set.id!=json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']:
                    with open(filename,mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['moderation']['Muted-Role']=role_to_set.id
                        except:
                            print('Ошибка №1 команда muted-role')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Colour.green(),
                        description=f'✅ {role_to_set.mention} **Установлена как роль мута**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ {role_to_set.mention} **Уже установлена как роль мута**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description=f'❌ **Введённый параметр "{create_or_set.lower()}" не подходит, попробуйте Create или Set'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['mod-log','log-mod','мод-лог','лог-мод','logs-mod','mod-logs','мод-логи','логи-мод'])
    @commands.has_permissions(manage_guild=True)
    async def mod_log(self,ctx,enable_or_disable:str,channel:Optional[discord.TextChannel]):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data=json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['moderation']=='on':
            if enable_or_disable.lower() in ['enable','вкл','включить','install','установить']:
                if channel!=None:
                    if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']!=channel.id:
                        with open(filename,mode='w') as f:
                            try:
                                json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']=channel.id
                            except:
                                print('Ошибка №0 команда mod-log')
                            else:
                                json.dump(json_data,f,indent=2,ensure_ascii=False)
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'✅ {channel.mention} **Установлен как канал, для мод-логов**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                        await ctx.send(embed=emb)
                    else:
                        emb=discord.Embed(
                            colour=discord.Colour.red(),
                            description=f'❌ {channel.mention} **Уже установлен как канал мод-логов**'
                        )
                        emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Не указан канал, куда будут отправляться мод-логи**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            elif enable_or_disable.lower() in ['disable','выкл','выключить','удалить','delete']:
                if json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']!=0:
                    with open(filename,mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['moderation']['mod-log-channel']=0
                        except:
                            print('Ошибка №0 команда mod-log')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'✅ **Канал мод-логов сброшен**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Не задан канал для отправки мод-логов, установите его, прежде чем удалять**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('**❌ Для начала включите элемент Moderation в настройках!**',delete_after=15.0)
    @commands.command(aliases=['set-currency','установить_валюту','установить-валюту','set_currency'])
    async def валюта(self,ctx,currency:Optional[str]):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if currency!=None:
                if len(currency)<=3:
                    if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                        if ctx.author.guild_permissions.manage_guild==True:
                            with open(filename,mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['value']=currency
                                except:
                                    print('Ошибка №0 команда set-currency')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb=discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **Валюта успешно изменена на {currency}**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право управления сервером**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.manage_guild==True:
                            with open(filename,mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['value']=currency
                                except:
                                    print('Ошибка №1 команда set-currency')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb=discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **Валюта успешно изменена на {currency}**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).mention}" или право управления сервером**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Длина валюты не должна превышать 3 символа**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.orange(),
                    description=f'⚠ **Текущая валюта в "{ctx.guild.name}":** `{json_data[0][str(ctx.guild.id)][1]["economy"]["value"]}`'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
        else:
            await ctx.send('❌** Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['set-start-balance','set_start_balance','установить-начальный-баланс','установить_начальный_баланс','установитьначальныйбаланс'])
    async def setstartbalance(self,ctx,amount:Optional[int]):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if amount!=None:
                Quintillion=10**18
                if amount<=Quintillion and amount>=0:
                    if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                        if ctx.author.guild_permissions.manage_guild==True:
                            with open(filename,mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['start-balance']=amount
                                except:
                                    print('Ошибка №0 команда set-start-balance')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb=discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **Стартовый баланс успешно установлен на {amount} {json_data[0][str(ctx.guild.id)][1]["economy"]["value"]}**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь право управления сервером**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                    else:
                        if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.manage_guild==True:
                            with open(filename,mode='w') as f:
                                try:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['start-balance']=amount
                                except:
                                    print('Ошибка №1 команда set-start-balance')
                                else:
                                    json.dump(json_data,f,indent=2,ensure_ascii=False)
                            emb=discord.Embed(
                                colour=discord.Colour.green(),
                                description=f'✅ **Стартовый баланс успешно установлен на {amount} {json_data[0][str(ctx.guild.id)][1]["economy"]["value"]}**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                            await ctx.send(embed=emb)
                        else:
                            emb=discord.Embed(
                                colour=discord.Colour.red(),
                                description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).mention}" или право управления сервером**'
                            )
                            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=emb,delete_after=10.0)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Стартовый баланс не должен превышать квинтиллион и быть больше нуля**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.orange(),
                    description=f'⚠ **Текущий стартовый баланс в "{ctx.guild.name}":** `{json_data[0][str(ctx.guild.id)][1]["economy"]["start-balance"]}`'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
        else:
            await ctx.send('❌** Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    @commands.command(aliases=['disable-money-channels','disable_money_channels','оключить-деньги-каналы','отключить_деньги_каналы','отключитьденьгиканалы','о-д-к','d-m-c'])
    async def disablemoneychannels(self,ctx,channel:discord.TextChannel):
        await ctx.message.delete()
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if json_data[0][str(ctx.guild.id)][2]['bot-commander-role']==0:
                if ctx.author.guild_permissions.manage_channels==True:
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['economy']['disabled-money-channels'].append(channel.id)
                        except:
                            print('Ошибка №0 команда disable-money-channels')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Colour.green(),
                        description=f'✅ **В {channel.mention} успешно отключена прибавка денег**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь право управления каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
            else:
                if ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']) in ctx.author.roles or ctx.author.guild_permissions.manage_channels==True:
                    with open(filename, mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['economy']['disabled-money-channels'].append(channel.id)
                        except:
                            print('Ошибка №0 команда disable-money-channels')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Colour.green(),
                        description=f'✅ **В {channel.mention} успешно отключена прибавка денег**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description=f'❌ **Недостаточно прав, необходимо иметь роль "{ctx.guild.get_role(json_data[0][str(ctx.guild.id)][2]["bot-commander-role"]).name}" или право управления каналами**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}',icon_url=ctx.author.avatar_url)
                    await ctx.send(embed=emb,delete_after=10.0)
        else:
            await ctx.send('❌** Для начала включите элемент ECONOMY в настройках!**',delete_after=15.0)
    '''
    @commands.command(aliases=['лог_сеттингс','настройки_логов','настроить_логи'])
    @commands.has_permissions(manage_guild=True)
    async def logs_settings(self,ctx,element:str,channel:discord.TextChannel):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['logs']=='on':
            if element.lower() in ['hello-goodbye','привет-пока','member-join','member-leave','join-leave']:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['hello-goodbye'].append(channel.id)
                    except:
                        print('Ошибка №0 команда logs-settings')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно изменили канал логов привет-пока!')
            elif element.lower in ['basic-logs','обычные-логи','standart','стандарт']:
                with open(filename, mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['log_channels']['basic-logs'].append(channel.id)
                    except:
                        print('Ошибка №1 команда logs-settings')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно изменили канал обычных логов!')
            else:
                await ctx.send(f'{ctx.author.mention} на данный момент доступны опции "standart","join-leave" и значение "channel"!')
        else:
            await ctx.send('**❌ Для начала включите элемент LOGS в настройках!**')
    @commands.command(aliases=['ignore-guilds','ignore guilds'])
    @commands.has_permissions(manage_guild=True)
    async def ignore_guilds(self,ctx,guild:discord.Guild):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['mod-automod']=='on':
            with open(filename, mode='w') as f:
                try:
                    json_data[0][str(ctx.guild.id)][1]['ignore-guilds'].append(guild.id)
                except:
                    print('Ошибка №0 команда ignore-guilds')
                else:
                    json.dump(json_data,f,indent=2,ensure_ascii=False)
            emb=discord.Embed(
                colour=discord.Colour.green(),
                description=f'✅ **{guild.name} успешно занесена в список игнорируемых серверов**'
            )
            emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}')
            emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
            await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент MOD-AUTOMOD в настройках!**')
    @commands.command(aliases=['custom_roles','настроить_роли','настройка_ролей','set_roles','set-roles'])
    @commands.has_permissions(manage_guild=True)
    async def roles_settings(self,ctx,module:str,role:discord.Role,number:int=None):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['DJ']=='on':
            if module.lower() in ['dj','диджей','дж']:
                with open(filename,mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['DJ']=role.id
                    except:
                        print('Ошибка №0 команда set-roles')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                emb=discord.Embed(
                    colour=discord.Colour.green(),
                    description=f'✅ **Роль {role.name} успешно установлена, как роль DJ-я'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}')
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description='❌ **На данный момент доступен модуль "DJ" в котором можно указать параметр "role"**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}')
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
        elif json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
            if module.lower() in ['lvl_roles','roles_lvl','лвл_роли','роли_лвл','lvl_role','лвл_роль','lvl-roles','roles-lvl','лвл-роли','роли-лвл','lvl-role','лвл-роль']:
                if int(number)<=100 and int(number)>0:
                    with open(filename,mode='w') as f:
                        try:
                            json_data[0][str(ctx.guild.id)][1]['lvl']['lvl_roles'][int(number)]=role.id
                        except:
                            print('Ошибка №1 команда set-roles')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    emb=discord.Embed(
                        colour=discord.Colour.green(),
                        description=f'✅ **Роль {role.name} успешно установлена, как роль за {number} лвл'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}')
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
                else:
                    emb=discord.Embed(
                        colour=discord.Colour.red(),
                        description='❌ **Указанное вами число больше ста либо меньше нуля, что противоречит лимитам лвла**'
                    )
                    emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}')
                    emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                    await ctx.send(embed=emb)
            else:
                emb=discord.Embed(
                    colour=discord.Colour.red(),
                    description='❌ **На данный момент доступен модуль "lvl-Role" в котором можно указать параметр "role" и под. параметр "number"**'
                )
                emb.set_author(name=f'{ctx.author.name}#{ctx.author.discriminator}')
                emb.set_footer(text=f'{self.client.get_user(275246622022303754).name}#{self.client.get_user(275246622022303754).discriminator}',icon_url=self.client.get_user(275246622022303754).avatar_url)
                await ctx.send(embed=emb)
        else:
            await ctx.send('**❌ Для начала включите элемент LvL или DJ в настройках!**')
    @commands.command(aliases=['custom_channels','настроить_каналы','настройка_каналов','set_channels'])
    @commands.has_permissions(manage_guild=True)
    async def channel_settings(self,ctx,element:str,channel:discord.TextChannel):
        await ctx.message.delete()
        with open(filename,mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
            if element.lower() in ['nonexp_channels','noexp_channels']:
                with open(filename,mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['exp_off_channels'].append(channel.id)
                    except:
                        print('Ошибка №0 команда set-channels')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал не дающий exp!')
            elif element.lower() in ['exp_channels','expon_channels']:
                with open(filename,mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['exp_on_channels'].append(channel.id)
                    except:
                        print('Ошибка №1 команда set-channels')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал дающий exp!')
            else:
                await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "CHANNEL" и значения "NONexp_channels","exp_channels"!')
        elif json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if element.lower() in ['nonmoney_channels','nomoney_channels']:
                with open(filename,mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['economy']['money_off_channels'].append(channel.id)
                    except:
                        print('Ошибка №2 команда set-channels')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал не дающий деньги!')
            elif element.lower() in ['money_channels','moneypon_channels']:
                with open(filename,mode='w') as f:
                    try:
                        json_data[0][str(ctx.guild.id)][1]['economy']['money_on_channels'].append(channel.id)
                    except:
                        print('Ошибка №3 команда set-channels')
                    else:
                        json.dump(json_data,f,indent=2,ensure_ascii=False)
                await ctx.send(f'{ctx.author.mention} вы успешно добавили канал {channel.name} как канал дающий деньги!')
            else:
                await ctx.send(f'{ctx.author.mention} на данный момент доступна опция "CHANNEL" и значения "NONmoney_channels","money_channels"!')
        else:
            await ctx.send('**❌ Для начала включите элемент LVL или ECONOMY в настройках!**')
    @commands.command(aliases=['restart'])
    async def перезапустить(self,ctx,module:str):
        await ctx.message.delete()
        author = ctx.author
        with open(filename, mode='r') as f:
            json_data = json.load(f)
        if json_data[0][str(ctx.guild.id)][0]['lvl']=='on':
            if module.lower() in ['лвлы','lvls','levels','левелы','лвл']:
                if commands.has_permissions(manage_guild=True) or commands.has_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']):
                    with open(filename, mode='w') as f1:
                        try:
                            for member in ctx.guild.members:
                                if member.id in json_data[0][str(ctx.guild.id)][1]['lvl']['user_data']:
                                    json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][member.id].pop()
                                    json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][member.id].pop()
                                    json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id].insert(0,0)
                                    json_data[0][str(ctx.guild.id)][1]['lvl']['user_data'][user.id].insert(1,0)
                                json_data[0][str(ctx.guild.id)][1]['lvl']['limit0'].clear()
                        except:
                            print('Ошибка №0 команда перезапустить')
                        else:
                            json.dump(json_data,f1,indent=2,ensure_ascii=False)
                    await ctx.send(f'🚩{author.name} перезапустил лвлы! 🚩')
        elif json_data[0][str(ctx.guild.id)][0]['economy']=='on':
            if module.lower() in ['экономику','economy','экономика']:
                if commands.has_permissions(manage_guild=True) or commands.has_role(json_data[0][str(ctx.guild.id)][2]['bot-commander-role']):
                    with open(filename, mode='w') as f:
                        try:
                            for member in ctx.guild.members:
                                if member.id in json_data[0][str(ctx.guild.id)][1]['economy']['user_data']:
                                    json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][member.id].pop()
                                    json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][member.id].pop()
                                    json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][member.id].pop()
                                    json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][member.id].insert(0,0)
                                    json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][member.id].insert(1,None)
                                    json_data[0][str(ctx.guild.id)][1]['economy']['user_data'][member.id].insert(2,None)
                                json_data[0][str(ctx.guild.id)][1]['economy']['limit1'].clear()
                        except:
                            print('Ошибка №1 команда перезапустить')
                        else:
                            json.dump(json_data,f,indent=2,ensure_ascii=False)
                    await ctx.send(f'🚩{author.name} перезапустил экономику! 🚩')
        else:
            await ctx.send('**❌ Для начала включите элементы ECONOMY и LVL в настройках!**')
    '''
def setup(client):
    client.add_cog(customization(client))
