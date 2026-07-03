@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # 인증 채널 ID
    VERIFY_CHANNEL_ID = 1521859703116922930

    if message.channel.id == VERIFY_CHANNEL_ID:
        # 관리자 제외
        if message.author.guild_permissions.administrator:
            return

        await message.delete()

        await message.guild.kick(
            message.author,
            reason="인증 채널에 메시지 작성"
        )
        return

    await bot.process_commands(message)