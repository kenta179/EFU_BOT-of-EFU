import discord
from discord import app_commands
from discord.ext import commands

# 🔑 BOTトークン
TOKEN = "MTQxNjIxMTQ3NzA1MTg2NzIyOA.GR6B_O.5pP-dTQenPvAvvgcK7mp7AEhxJF3EgLA5oTZxk"

# BOTの設定
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# BOT起動時の処理
@bot.event
async def on_ready():
    print(f"✅ {bot.user} でログインしました！")
    try:
        synced = await bot.tree.sync()
        print(f"✅ スラッシュコマンド {len(synced)} 件同期完了！")
    except Exception as e:
        print(f"⚠️ エラー: {e}")

# /reportコマンド
@bot.tree.command(name="report", description="ユーザーを報告します")
@app_commands.describe(user="報告対象のユーザー", reason="報告理由")
async def report(interaction: discord.Interaction, user: discord.User, reason: str):
    # 報告チャンネルを探す（reportsチャンネルを作ってね！）
    report_channel = discord.utils.get(interaction.guild.text_channels, name="reports")
    if report_channel:
        await report_channel.send(
            f"🔔 **報告:** {user.mention} が報告されました\n📄 理由: {reason}\n👤 報告者: {interaction.user.mention}"
        )
    await interaction.response.send_message("✅ 報告を送信しました！", ephemeral=True)

# BOT起動
bot.run(TOKEN)
