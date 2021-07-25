import asyncio
import datetime

import discord as d
from discord.ext import commands
import json
from discord.ext.commands import bot
import os
import random
from discord.utils import get

TOKEN = 'ODY4ODk4MjUyMTgxODk3MzA2.YP2Wjg.9AB0Lt4J_QVzN62gJL9HhtX4j4Y'
client = commands.Bot(command_prefix='?')


def get_member(discordname):
    for guild in client.guilds:
        for member in guild.members:
            if member.name == discordname:
                return member


@client.event
async def on_ready():
    print('I am online')


@client.command()
async def invites(ctx, user: d.Member = None):
    if user is None:
        user = ctx.author
    else:
        user = user
    total_invites = 0
    for i in await ctx.guild.invites():
        if i.inviter == user:
            total_invites += i.uses
    await ctx.send(
        f"{user.name} has invited {total_invites} member{'' if total_invites == 1 else 's'}! <a:emoji_1:868909434829668403>")
    if 2 <= total_invites < 5:
        print(f'member is {user} type {type(user)}')
        role = get(ctx.guild.roles, name="2 invites")
        print("role: ", role.name)
        await user.add_roles(role)
        print("done")
    elif total_invites >= 5:
        print(f'member is {user} type {type(user)}')
        role = get(ctx.guild.roles, name="5 invites")
        print("role: ", role.name)
        await user.add_roles(role)
        print("done")
class stock_commands:
    def __init__(self):
        self.counter_fortnite = 0
        self.counter_sptify = 0
@client.command()
async def stock(ctx, *,type = None):
    pass

client.run(TOKEN)
