import discord
from discord.ext import commands
import asyncio
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

active_timers = {}

@bot.event
async def on_ready():
    synced = await bot.tree.sync()
    print(f"Synced {len(synced)} commands")
    print(bot.user)


def format_time(seconds):
    h = seconds // 3600
    m = (seconds % 3600) // 60
    s = seconds % 60
    return f"{h:02}:{m:02}:{s:02}"


@bot.tree.command(
    name="timer",
    description="Disconnect diri sendiri setelah timer selesai"
)
async def timer(
    interaction: discord.Interaction,
    jam: int = 0,
    menit: int = 0,
    detik: int = 0
):

    if not interaction.user.voice:
        await interaction.response.send_message(
            "❌ Kamu harus berada di voice channel.",
            ephemeral=True
        )
        return

    total = jam * 3600 + menit * 60 + detik

    if total <= 0:
        await interaction.response.send_message(
            "❌ Waktu harus lebih dari 0.",
            ephemeral=True
        )
        return

    embed = discord.Embed(
        title="⏳ Timer Dimulai",
        description=f"Sisa waktu: `{format_time(total)}`",
        color=0x9f78d1
    )

    await interaction.response.send_message(embed=embed)

    msg = await interaction.original_response()

    while total > 0:
        await asyncio.sleep(1)
        total -= 1

        embed.description = f"Sisa waktu: `{format_time(total)}`"

        try:
            await msg.edit(embed=embed)
        except:
            pass

    if interaction.user.voice:
        await interaction.user.move_to(None)

    embed.title = "⏰ Timer Selesai"
    embed.description = f"{interaction.user.mention} telah dikeluarkan dari voice."
    await msg.edit(embed=embed)


@bot.tree.command(
    name="timerall",
    description="Disconnect semua member di voice channel"
)
async def timerall(
    interaction: discord.Interaction,
    jam: int = 0,
    menit: int = 0,
    detik: int = 0
):

    if not interaction.user.voice:
        await interaction.response.send_message(
            "❌ Kamu harus berada di voice channel.",
            ephemeral=True
        )
        return

    voice_channel = interaction.user.voice.channel

    total = jam * 3600 + menit * 60 + detik

    if total <= 0:
        await interaction.response.send_message(
            "❌ Waktu harus lebih dari 0.",
            ephemeral=True
        )
        return

    embed = discord.Embed(
        title="⏳ Timer All Dimulai",
        description=f"Sisa waktu: `{format_time(total)}`",
        color=0x9f78d1
    )

    await interaction.response.send_message(embed=embed)

    msg = await interaction.original_response()

    while total > 0:
        await asyncio.sleep(1)
        total -= 1

        embed.description = f"Sisa waktu: `{format_time(total)}`"

        try:
            await msg.edit(embed=embed)
        except:
            pass

    for member in voice_channel.members:
        try:
            await member.move_to(None)
        except:
            pass

    embed.title = "⏰ Timer All Selesai"
    embed.description = "Semua member telah dikeluarkan dari voice channel."
    await msg.edit(embed=embed)
    
@bot.tree.command(
    name="timeruser",
    description="Disconnect member tertentu setelah timer selesai"
)
async def timeruser(
    interaction: discord.Interaction,
    member1: discord.Member,
    jam: int = 0,
    menit: int = 0,
    detik: int = 0,
    member2: discord.Member = None,
    member3: discord.Member = None,
    member4: discord.Member = None,
    member5: discord.Member = None
):

    total = jam * 3600 + menit * 60 + detik

    if total <= 0:
        await interaction.response.send_message(
            "❌ Waktu harus lebih dari 0.",
            ephemeral=True
        )
        return

    targets = [member1]

    for m in [member2, member3, member4, member5]:
        if m is not None:
            targets.append(m)

    mentions = ", ".join(m.mention for m in targets)

    embed = discord.Embed(
        title="⏳ Timer User Dimulai",
        description=(
            f"Target: {mentions}\n"
            f"Sisa waktu: `{format_time(total)}`"
        ),
        color=0x9f78d1
    )

    await interaction.response.send_message(embed=embed)

    msg = await interaction.original_response()

    remaining = total

    while remaining > 0:
        await asyncio.sleep(1)
        remaining -= 1

        embed.description = (
            f"Target: {mentions}\n"
            f"Sisa waktu: `{format_time(remaining)}`"
        )

        try:
            await msg.edit(embed=embed)
        except:
            pass

    disconnected = []

    for member in targets:
        try:
            if member.voice:
                await member.move_to(None)
                disconnected.append(member.mention)
        except:
            pass

    embed.title = "⏰ Timer User Selesai"

    if disconnected:
        embed.description = (
            "Berhasil mengeluarkan:\n"
            + "\n".join(disconnected)
        )
    else:
        embed.description = "Tidak ada target yang berada di voice channel."

    await msg.edit(embed=embed)

bot.run(TOKEN)