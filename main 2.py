import discord as d
from discord.ext import commands, tasks
TOKEN = 'ODY2OTczMDc4MDcxMDE3NDky.YPaVmQ.mHM2IMcu49psmz0GhZQZ6zYuaIM'
client = commands.Bot(command_prefix='.')
client.run(TOKEN)


@client.event
async def on_ready():
    await client.change_presence(status=d.Status.dnd)
    print('Ready to nuke')