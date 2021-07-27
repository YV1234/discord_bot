from itertools import cycle
from discord import Intents
TOKEN = 'ODY2NDI3NjU4MjE2ODAwMjU2.YPSZow.aTj1iERjKJM6zeqy3xtAEM_t7K0'
import discord as d
import discord.ext
from discord.ext import commands, tasks
intents = Intents.all()
client = discord.ext.commands.Bot(command_prefix='v!')
game = cycle(['Ready for your order sir', 'Fall guys ultimate knockout', 'Lavi the king', 'Vish the legend'])


@client.event
async def on_ready():
    change_bot_status.start()
    print("I'm online sir")


@discord.ext.tasks.loop(seconds=10)
async def change_bot_status():
    await client.change_presence(activity=d.Game(next(game)))


@client.command()
async def nuke(ctx, channel: d.TextChannel):
    mbed = d.Embed(
        title='Success',
        description=f"Channel {channel} has been deleted",
    )
    if ctx.author.guild_permissions.manage_channels:
        await channel.delete()
        await ctx.send(embed=mbed)

@client.command()
async def command(ctx):
    for member in ctx.guild.members:
        print(member)

@nuke.error
async def nuke_error(ctx, error):
    if isinstance(error, discord.ext.commands.MissingRequiredArgument):
        await ctx.send('Please mention a channel')


@client.command()
async def create(ctx, channelName):
    guild = ctx.guild
    mbed = d.Embed(
        title='Success',
        description=f"Channel {channelName} has been created",
    )
    if ctx.author.guild_permissions.manage_channels:
        await guild.create_text_channel(name='{}'.format(channelName))
        await ctx.send(embed=mbed)
    else:
        await ctx.send("You don't have the permission to manage channels")


@create.error
async def create_error(ctx, error):
    if isinstance(error, discord.ext.commands.MissingRequiredArgument):
        await ctx.send('Please mention the name of the new channel')


@client.command(alieses=['Clear', 'CLEAR', 'Clear'])
async def clear(ctx, amount=1):
    if ctx.author.guild_permissions.manage_messages:
        await ctx.channel.purge(limit=amount + 1)
    else:
        await ctx.send("You don't have the permission to manage messages.")


@client.command(aliases=['Kick', 'KICK', 'kic', 'Kic', ' kick', ' KICK', ' kic', ' Kic'])
async def kick(ctx, member: d.Member, *, reason=None):
    kick_mbed = d.Embed(
        title='Success',
        description=f'{member} was kicked from the server')
    if ctx.author.guild_permissions.kick_members:
        await member.kick(reason=reason)
        await ctx.send(embed=kick_mbed)
    else:
        await ctx.send("You don't have the permission to kick members")


@kick.error
async def kick_error(ctx, error):
    if isinstance(error, discord.ext.commands.MissingRequiredArgument):
        await ctx.send('Please mention a valid user')


@client.command(aliases=['Ban', 'BAN', ' Ban', ' ban', ' BAN'])
async def ban(ctx, member: d.Member, *, reason=None):
    ban_mbed = d.Embed(
        title='Success',
        description=f'{member} was banned from the server')
    if ctx.author.guild_permissions.ban_members:
        await member.ban(reason=reason)
        await ctx.send(embed=ban_mbed)
    else:
        await ctx.send("You don't have the permission to ban members")


@ban.error
async def ban_error(ctx, error):
    if isinstance(error, discord.ext.commands.MissingRequiredArgument):
        await ctx.send('Please mention a valid user')


@client.command(alieses=['UNBAN', 'Unban'])
async def unban(ctx, user: d.User):
    guild = ctx.guild
    mbed_unban = d.Embed(
        title='Success',
        description=f'{user} was unbanned'
    )
    if ctx.author.guild_permissions.ban_members:
        await ctx.send(embed=mbed_unban)
        await guild.unban(user=user)
    else:
        await ctx.send("You don't have the permission to unban members")


@unban.error
async def unban_error(ctx, error):
    if isinstance(error, discord.ext.commands.MissingRequiredArgument):
        await ctx.send('Please mention a valid user')


@client.command()
async def commands(ctx):
    mbed = d.Embed(
        title='Commands',
        description='Create <new channel name> - creates new channel.\n'
                    '___________________________________________\n'
                    '  nuke <channel name> - deletes channel.\n'
                    '___________________________________________\n'
                    '   ban <member> - bans a specified member.\n'
                    '___________________________________________\n'
                    '  kick <member> - kicks a specified member.\n'
                    '___________________________________________\n'
                    ' clear <amount> - deletes specified amount of messages.\n'
                    '___________________________________________\n'
                    ' unban <member> - unbans a specified member.\n'
                    '___________________________________________'
    )
    await ctx.send(embed=mbed)


client.run(TOKEN)
