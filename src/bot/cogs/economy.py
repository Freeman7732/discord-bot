from __future__ import annotations

import discord
from discord.ext import commands

from src.bot.container import BotContainer
from src.services.economy_dtos import (
    AlreadyMarriedError,
    BalanceLimitExceededError,
    CooldownActiveError,
    EconomyDisabledError,
    InfiniteBalanceNotAllowedError,
    InsufficientFundsError,
    InsufficientShopItemsError,
    InvalidAmountError,
    NotMarriedError,
    PermissionDeniedError,
    SelfActionError,
    ShopItemNotFoundError,
)
from src.services.economy_service import EconomyService

BOT_OWNER_ID = 275246622022303754
ECONOMY_DISABLED_MSG = "**❌ Для начала включите элемент ECONOMY в настройках!**"


class EconomyCog(commands.Cog, name="economy"):
    def __init__(self, client: commands.Bot, service: EconomyService) -> None:
        self.client = client
        self._service = service

    def _apply_author(self, emb: discord.Embed, user: discord.abc.User) -> None:
        emb.set_author(name=str(user), icon_url=user.display_avatar.url)

    def _apply_footer(self, emb: discord.Embed) -> None:
        owner = self.client.get_user(BOT_OWNER_ID)
        if owner is not None:
            emb.set_footer(text=str(owner), icon_url=owner.display_avatar.url)

    @staticmethod
    def _apply_guild_thumbnail(emb: discord.Embed, guild: discord.Guild) -> None:
        if guild.icon is not None:
            emb.set_thumbnail(url=guild.icon.url)

    async def _delete_invocation(self, ctx: commands.Context[commands.Bot]) -> None:
        try:
            await ctx.message.delete()
        except discord.HTTPException:
            pass

    async def _send_error(
        self,
        ctx: commands.Context[commands.Bot],
        description: str,
        *,
        delete_after: float = 10.0,
        include_footer: bool = False,
    ) -> None:
        emb = discord.Embed(colour=discord.Color.red(), description=description)
        self._apply_author(emb, ctx.author)
        if include_footer:
            self._apply_footer(emb)
        await ctx.send(embed=emb, delete_after=delete_after)

    async def _send_disabled(self, ctx: commands.Context[commands.Bot]) -> None:
        await ctx.send(ECONOMY_DISABLED_MSG, delete_after=15.0)

    def _permission_error_text(
        self,
        guild: discord.Guild,
        required_role_id: int | None,
    ) -> str:
        if required_role_id is not None:
            role = guild.get_role(required_role_id)
            if role is not None:
                return (
                    f'❌ **Недостаточно прав, необходимо иметь роль "{role.name}" '
                    "или право управления сервером**"
                )
        return "❌ **Недостаточно прав, необходимо иметь право управления сервером**"

    @staticmethod
    def _actor_permissions(member: discord.Member) -> tuple[bool, set[int]]:
        return (
            bool(member.guild_permissions.manage_guild),
            {role.id for role in member.roles},
        )

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message) -> None:
        if message.guild is None or message.author.bot:
            return
        await self._service.award_message_reward(
            message.guild.id,
            message.channel.id,
            message.author.id,
        )

    @commands.command(aliases=["bal", "balance"])
    async def баланс(
        self,
        ctx: commands.Context[commands.Bot],
        member: discord.Member | None = None,
    ) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        target = member or ctx.author
        try:
            dto = await self._service.get_balance(ctx.guild.id, target.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return

        emb = discord.Embed(
            colour=discord.Color.orange(),
            description=f"{dto.display_balance} {dto.currency_symbol}\n #{dto.rank}",
        )
        self._apply_author(emb, target)
        self._apply_guild_thumbnail(emb, ctx.guild)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["give", "pay", "give-money", "givemoney", "give_money"])
    async def дать(
        self,
        ctx: commands.Context[commands.Bot],
        member: discord.Member,
        amount: str,
    ) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        try:
            result = await self._service.transfer(ctx.guild.id, ctx.author.id, member.id, amount)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except SelfActionError:
            await self._send_error(
                ctx,
                "❌ **Не пытайтесь передать деньги самому себе**",
                include_footer=True,
            )
            return
        except InsufficientFundsError:
            await self._send_error(ctx, "❌ **Недостаточно средств**", include_footer=True)
            return
        except BalanceLimitExceededError:
            await self._send_error(
                ctx,
                "❌ **Баланс получателя не может превышать квинтиллион**",
                include_footer=True,
            )
            return
        except InvalidAmountError as err:
            if err.reason == "exceeds_max":
                msg = "❌ **Сумма не должна быть больше квинтиллиона**"
            elif err.reason == "must_be_positive":
                msg = "❌ **Сумма должна быть больше нуля**"
            else:
                msg = '❌ **Сумма перевода должна быть "all" или целым числом**'
            await self._send_error(ctx, msg, include_footer=True)
            return

        if result.transferred_all or result.transferred_infinite:
            desc = (
                f"{ctx.author.mention}\n\n"
                f"✅ {member.mention} **получил все ваши {result.currency_symbol}**"
            )
        else:
            desc = (
                f"{ctx.author.mention}\n\n"
                f"✅ {member.mention} **получил ваши {result.amount} {result.currency_symbol}**"
            )
        emb = discord.Embed(colour=discord.Color.green(), description=desc)
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["add_money", "add-money"])
    async def addmoney(
        self,
        ctx: commands.Context[commands.Bot],
        member: discord.Member,
        amount: str,
    ) -> None:
        if ctx.guild is None or not isinstance(ctx.author, discord.Member):
            return
        await self._delete_invocation(ctx)
        has_manage_guild, role_ids = self._actor_permissions(ctx.author)
        try:
            credited, currency = await self._service.admin_add_money(
                ctx.guild.id,
                member.id,
                amount,
                has_manage_guild=has_manage_guild,
                actor_role_ids=role_ids,
            )
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except PermissionDeniedError as err:
            await self._send_error(
                ctx,
                self._permission_error_text(ctx.guild, err.required_role_id),
            )
            return
        except BalanceLimitExceededError:
            await self._send_error(ctx, "❌ **Баланс не может превышать квинтиллион**")
            return
        except InvalidAmountError as err:
            if err.reason == "exceeds_max":
                msg = "❌ **Сумма должна быть меньше квинтиллиона**"
            elif err.reason == "must_be_positive":
                msg = "❌ **Сумма должна быть больше нуля**"
            else:
                msg = '❌ **Сумма должна быть целым числом или "inf"**'
            await self._send_error(ctx, msg)
            return

        amount_display = "infinity" if credited is None else str(credited)
        emb = discord.Embed(
            colour=discord.Color.green(),
            description=(
                f"{ctx.author.mention}\n\n"
                f"✅ {member.mention} **получил {amount_display} {currency}**"
            ),
        )
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["casino", "bet", "roulette"])
    async def казино(
        self,
        ctx: commands.Context[commands.Bot],
        amount: int,
        slot: str,
    ) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        try:
            result = await self._service.play_casino(ctx.guild.id, ctx.author.id, amount, slot)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except InsufficientFundsError:
            await self._send_error(ctx, "❌ **Сумма должна быть не больше вашего баланса**")
            return
        except BalanceLimitExceededError:
            await self._send_error(ctx, "❌ **Выигрыш превышает лимит баланса в квинтиллион**")
            return
        except InvalidAmountError as err:
            if err.reason == "exceeds_half_max":
                msg = "❌ **Сумма должна быть не больше половины квинтиллиона**"
            elif err.reason == "must_be_positive":
                msg = "❌ **Сумма должна быть больше нуля**"
            else:
                msg = (
                    f'❌ **Вы неверно ввели слот "{slot.lower()}", '
                    "необходимо вводить red или black**"
                )
            await self._send_error(ctx, msg)
            return

        if result.won:
            emb = discord.Embed(
                colour=discord.Color.green(),
                description=(
                    f"{ctx.author.mention}\n\n"
                    f"✅ **Вы выиграли {result.payout} {result.currency_symbol}**"
                ),
            )
            self._apply_author(emb, ctx.author)
            self._apply_guild_thumbnail(emb, ctx.guild)
            self._apply_footer(emb)
            await ctx.send(embed=emb)
        else:
            emb = discord.Embed(
                colour=discord.Color.red(),
                description=f"🚩 {ctx.author.mention} **Неудача! Вы теряете средства**",
            )
            self._apply_author(emb, ctx.author)
            await ctx.send(embed=emb)

    @commands.command(aliases=["work", "working", "заработать"])
    async def работать(self, ctx: commands.Context[commands.Bot]) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        try:
            result = await self._service.work(ctx.guild.id, ctx.author.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except CooldownActiveError as err:
            await self._send_error(
                ctx,
                f"⏳ {ctx.author.mention}, попробуйте через **{err.retry_after_seconds}s**!",
            )
            return
        except InfiniteBalanceNotAllowedError:
            await self._send_error(
                ctx,
                "❌ **Эта команда не доступна с бесконечным балансом**",
            )
            return
        except BalanceLimitExceededError as err:
            await self._send_error(
                ctx,
                f"❌ **Эта команда не доступна с балансом на 1000 {err.currency_symbol} "
                "меньше квинтиллиона**",
            )
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=(
                f"{ctx.author.mention}\n\n"
                f"✅ **Вы заработали {result.reward} {result.currency_symbol}**"
            ),
        )
        self._apply_author(emb, ctx.author)
        self._apply_guild_thumbnail(emb, ctx.guild)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["free", "bonus", "бонус", "daily", "daily-bonus"])
    async def daily_bonus(self, ctx: commands.Context[commands.Bot]) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        try:
            result = await self._service.claim_daily(ctx.guild.id, ctx.author.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except CooldownActiveError as err:
            await self._send_error(
                ctx,
                f"⏳ {ctx.author.mention}, попробуйте через **{err.retry_after_seconds}s**!",
            )
            return
        except InfiniteBalanceNotAllowedError:
            await self._send_error(
                ctx,
                "❌ **Эта команда не доступна с бесконечным балансом**",
            )
            return
        except BalanceLimitExceededError as err:
            await self._send_error(
                ctx,
                f"❌ **Эта команда не доступна с балансом на 10000 {err.currency_symbol} "
                "меньше квинтиллиона**",
            )
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=(
                f"{ctx.author.mention}\n\n"
                f"✅ **Вы заработали {result.reward} {result.currency_symbol}**"
            ),
        )
        self._apply_author(emb, ctx.author)
        self._apply_guild_thumbnail(emb, ctx.guild)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["marry", "жениться"])
    async def брак(
        self,
        ctx: commands.Context[commands.Bot],
        member: discord.Member,
    ) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        config = await self._service.get_guild_config(ctx.guild.id)
        if not config.enabled:
            await self._send_disabled(ctx)
            return
        if member.id == ctx.author.id:
            await self._send_error(ctx, "❌ **Вы не можете вступить в брак с самим собой**")
            return

        prompt = discord.Embed(
            colour=discord.Color.orange(),
            description=(
                f"{ctx.author.mention}\n\n"
                f"⚠ {member.mention} ⚠ **У вас 30 секунд нажать на реакцию ниже!**"
            ),
        )
        self._apply_author(prompt, ctx.author)
        self._apply_guild_thumbnail(prompt, ctx.guild)
        self._apply_footer(prompt)
        prompt_msg = await ctx.send(embed=prompt)
        await prompt_msg.add_reaction("✅")

        def _check(reaction: discord.Reaction, user: discord.abc.User) -> bool:
            return (
                user.id == member.id
                and reaction.message.id == prompt_msg.id
                and str(reaction.emoji) == "✅"
            )

        try:
            await self.client.wait_for("reaction_add", timeout=30.0, check=_check)
        except TimeoutError:
            await ctx.send(f"⛔ {member.mention} **Время вышло**", delete_after=10.0)
            return

        try:
            await self._service.marry(ctx.guild.id, ctx.author.id, member.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except AlreadyMarriedError:
            await self._send_error(ctx, "❌ **Кто-то из вас уже женат**")
            return
        except InsufficientFundsError as err:
            await self._send_error(
                ctx,
                "❌ **Недостаточно средств для вступления в брак, "
                f"необходимо не меньше {err.required} {err.currency_symbol}**",
            )
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=f"✅ **{ctx.author.mention} и {member.mention} успешно поженились**",
        )
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)
        try:
            await prompt_msg.clear_reactions()
        except discord.HTTPException:
            pass

    @commands.command(aliases=["divorce", "развестись"])
    async def развод(self, ctx: commands.Context[commands.Bot]) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        try:
            await self._service.divorce(ctx.guild.id, ctx.author.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except NotMarriedError:
            await self._send_error(ctx, f"❌ {ctx.author.mention} **не женат**")
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=f"✅ {ctx.author.mention} **успешно развёлся**",
        )
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["shopadd", "shop-add", "create-item", "createitem"])
    async def shop_add(
        self,
        ctx: commands.Context[commands.Bot],
        role: discord.Role,
        price: int,
    ) -> None:
        if ctx.guild is None or not isinstance(ctx.author, discord.Member):
            return
        await self._delete_invocation(ctx)
        has_manage_guild, role_ids = self._actor_permissions(ctx.author)
        try:
            item, currency = await self._service.add_shop_item(
                ctx.guild.id,
                role.id,
                role.name,
                price,
                has_manage_guild=has_manage_guild,
                actor_role_ids=role_ids,
            )
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except PermissionDeniedError as err:
            await self._send_error(
                ctx,
                self._permission_error_text(ctx.guild, err.required_role_id),
            )
            return
        except InvalidAmountError as err:
            msg = (
                "❌ **Цена должна быть меньше квинтиллиона**"
                if err.reason == "exceeds_max"
                else "❌ **Цена должна быть больше нуля**"
            )
            await self._send_error(ctx, msg)
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=(
                f'✅ **Роль "{item.role_name}" успешно добавлена в магазин, '
                f"ценой {item.price} {currency}**"
            ),
        )
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["delete-item", "delete-role", "remove-item", "remove-role"])
    async def shop_remove(
        self,
        ctx: commands.Context[commands.Bot],
        *,
        role: discord.Role,
    ) -> None:
        if ctx.guild is None or not isinstance(ctx.author, discord.Member):
            return
        await self._delete_invocation(ctx)
        has_manage_guild, role_ids = self._actor_permissions(ctx.author)
        try:
            await self._service.remove_shop_item(
                ctx.guild.id,
                role.id,
                role.name,
                has_manage_guild=has_manage_guild,
                actor_role_ids=role_ids,
            )
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except PermissionDeniedError as err:
            await self._send_error(
                ctx,
                self._permission_error_text(ctx.guild, err.required_role_id),
            )
            return
        except ShopItemNotFoundError:
            await self._send_error(ctx, f'❌ **В магазине нет роли под названием "{role.name}"**')
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=f'✅ **Роль "{role.name}" успешно удалена из магазина**',
        )
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(
        aliases=["shop-edit", "edit-role", "edit-item", "shopedit", "editrole", "edititem"]
    )
    async def shop_edit(
        self,
        ctx: commands.Context[commands.Bot],
        role: discord.Role,
        price: int,
    ) -> None:
        if ctx.guild is None or not isinstance(ctx.author, discord.Member):
            return
        await self._delete_invocation(ctx)
        has_manage_guild, role_ids = self._actor_permissions(ctx.author)
        try:
            item, currency = await self._service.edit_shop_item(
                ctx.guild.id,
                role.id,
                role.name,
                price,
                has_manage_guild=has_manage_guild,
                actor_role_ids=role_ids,
            )
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except PermissionDeniedError as err:
            await self._send_error(
                ctx,
                self._permission_error_text(ctx.guild, err.required_role_id),
            )
            return
        except ShopItemNotFoundError:
            await self._send_error(ctx, f'❌ **В магазине нет роли под названием "{role.name}"**')
            return
        except InvalidAmountError as err:
            msg = (
                "❌ **Цена должна быть меньше квинтиллиона**"
                if err.reason == "exceeds_max"
                else "❌ **Цена должна быть больше нуля**"
            )
            await self._send_error(ctx, msg)
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=(
                f'✅ **Цена роли "{item.role_name}" успешно изменена '
                f"на {item.price} {currency}**"
            ),
        )
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["shop", "store"])
    async def магазин(self, ctx: commands.Context[commands.Bot]) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        try:
            items, currency = await self._service.list_shop(ctx.guild.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return

        if not items:
            description = "Магазин пуст"
        else:
            lines: list[str] = []
            for item in items:
                resolved = ctx.guild.get_role(item.role_id)
                display_name = resolved.name if resolved is not None else item.role_name
                lines.append(
                    "╋━━━━━━◥◣◆◢◤━━━━━━━╋\n"
                    f"**{currency}{item.price} - {display_name}**\n"
                    "╋━━━━━━◥◣◆◢◤━━━━━━━╋"
                )
            description = "\n".join(lines)

        emb = discord.Embed(
            title=f'**Магазин "{ctx.guild.name}":**',
            colour=discord.Color.blue(),
            description=description,
        )
        self._apply_author(emb, ctx.author)
        await ctx.send(embed=emb)

    @commands.command(aliases=["buy-item", "buy-role", "buyitem", "buyrole"])
    async def buy(
        self,
        ctx: commands.Context[commands.Bot],
        *,
        role: discord.Role,
    ) -> None:
        if ctx.guild is None or not isinstance(ctx.author, discord.Member):
            return
        await self._delete_invocation(ctx)
        try:
            result = await self._service.purchase_role(
                ctx.guild.id,
                ctx.author.id,
                role.id,
                role.name,
            )
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except ShopItemNotFoundError:
            await self._send_error(ctx, f'❌ **Указанной роли "{role.name}" нет в магазине**')
            return
        except InsufficientFundsError:
            await self._send_error(
                ctx,
                f'❌ **Недостаточно средств для покупки роли "{role.name}"**',
            )
            return

        try:
            await ctx.author.add_roles(role)
        except discord.HTTPException:
            if result.charged > 0:
                await self._service.refund_balance(ctx.guild.id, ctx.author.id, result.charged)
            await self._send_error(
                ctx,
                f'❌ **Не удалось выдать роль "{role.name}", средства возвращены**',
            )
            return

        if result.charged > 0:
            desc = (
                f'✅ **Роль "{role.name}" успешно приобретена '
                f"за {result.charged} {result.currency_symbol}**"
            )
        else:
            desc = f'✅ **Роль "{role.name}" успешно приобретена**'
        emb = discord.Embed(colour=discord.Color.green(), description=desc)
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["sell-item", "sell-role"])
    async def sell_role(
        self,
        ctx: commands.Context[commands.Bot],
        *,
        role: discord.Role,
    ) -> None:
        if ctx.guild is None or not isinstance(ctx.author, discord.Member):
            return
        await self._delete_invocation(ctx)
        try:
            await self._service.get_shop_item(ctx.guild.id, role.id, role.name)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except ShopItemNotFoundError:
            await self._send_error(ctx, f'❌ **Указанной роли "{role.name}" нет в магазине**')
            return

        if role not in ctx.author.roles:
            await self._send_error(ctx, f'❌ **Указанной роли "{role.name}" нет у вас**')
            return

        try:
            await ctx.author.remove_roles(role)
        except discord.HTTPException:
            await self._send_error(ctx, f'❌ **Не удалось снять роль "{role.name}"**')
            return

        result = await self._service.sell_role(ctx.guild.id, ctx.author.id, role.id, role.name)
        if result.credited > 0:
            desc = (
                f'✅ **Роль "{role.name}" успешно продана '
                f"за {result.credited} {result.currency_symbol}**"
            )
        else:
            desc = f'✅ **Роль "{role.name}" успешно продана**'
        emb = discord.Embed(colour=discord.Color.green(), description=desc)
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(
        aliases=["open-case", "case", "case-open", "open", "opencase", "caseopen"]
    )
    async def open_case(self, ctx: commands.Context[commands.Bot]) -> None:
        if ctx.guild is None or not isinstance(ctx.author, discord.Member):
            return
        await self._delete_invocation(ctx)
        try:
            result = await self._service.open_case(ctx.guild.id, ctx.author.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return
        except InsufficientShopItemsError:
            await self._send_error(
                ctx,
                "❌ **Магазин должен содержать более одной роли для открытия кейса**",
            )
            return
        except InsufficientFundsError as err:
            await self._send_error(
                ctx,
                f"❌ **Недостаточно средств, необходимо {err.required} {err.currency_symbol}**",
            )
            return

        if result.won_item is None:
            loss_text = (
                f"🚩 {ctx.author.mention} **Неудача! Вы теряете средства**"
                if result.charged > 0
                else f"🚩 {ctx.author.mention} **Неудача!**"
            )
            emb = discord.Embed(colour=discord.Color.red(), description=loss_text)
            self._apply_author(emb, ctx.author)
            await ctx.send(embed=emb)
            return

        role = ctx.guild.get_role(result.won_item.role_id) or discord.utils.get(
            ctx.guild.roles,
            name=result.won_item.role_name,
        )
        if role is None:
            if result.charged > 0:
                await self._service.refund_balance(ctx.guild.id, ctx.author.id, result.charged)
            await self._send_error(
                ctx,
                "❌ **Выигранная роль больше не существует на сервере, средства возвращены**",
            )
            return

        try:
            await ctx.author.add_roles(role)
        except discord.HTTPException:
            if result.charged > 0:
                await self._service.refund_balance(ctx.guild.id, ctx.author.id, result.charged)
            await self._send_error(
                ctx,
                f'❌ **Не удалось выдать роль "{role.name}", средства возвращены**',
            )
            return

        emb = discord.Embed(
            colour=discord.Color.green(),
            description=f'✅ **Вы выиграли "{role.name}"**',
        )
        self._apply_author(emb, ctx.author)
        self._apply_footer(emb)
        await ctx.send(embed=emb)

    @commands.command(aliases=["profile", "me", "iam", "i-am", "я"])
    async def профиль(self, ctx: commands.Context[commands.Bot]) -> None:
        if ctx.guild is None:
            return
        await self._delete_invocation(ctx)
        try:
            dto = await self._service.get_profile(ctx.guild.id, ctx.author.id)
        except EconomyDisabledError:
            await self._send_disabled(ctx)
            return

        if dto.spouse_user_id is not None:
            spouse = ctx.guild.get_member(dto.spouse_user_id)
            spouse_display = spouse.mention if spouse is not None else f"<@{dto.spouse_user_id}>"
            marital_line = f"Семейное положение: {ctx.author.name} женат на {spouse_display}"
        else:
            marital_line = "Семейное положение: Не женат"

        emb = discord.Embed(
            title=f"**Профиль {ctx.author.name}**",
            colour=discord.Color.green(),
            description=(
                f"**Состояние: {dto.display_balance} {dto.currency_symbol}\n"
                f"{marital_line}**"
            ),
        )
        self._apply_author(emb, ctx.author)
        self._apply_guild_thumbnail(emb, ctx.guild)
        self._apply_footer(emb)
        await ctx.send(embed=emb)


async def setup(client: commands.Bot) -> None:
    container: BotContainer | None = getattr(client, "container", None)
    if container is None:
        container = BotContainer.from_env()
        client.container = container  # type: ignore[attr-defined]
    await client.add_cog(EconomyCog(client, container.economy_service))
