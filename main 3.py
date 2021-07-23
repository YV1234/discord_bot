import asyncio

import discord as d
from discord.ext import commands
import json
from discord.ext.commands import bot
import os
import random

TOKEN = 'ODY3NjgyMzUwODAzNDUxOTA0.YPkqKQ.ENnNbPeLy76o-MyMZXxAdDDassU'
client = commands.Bot(command_prefix='!')


@client.command()
async def טפסים(message):
    Questions = ['**בן כמה אתה?**', '**מה השם שלך בדיסקורד?(עם הקידומת)**',
                 '**אם אתה רואה שתי אנשים רבים בשרת מה אתה עושה?**',
                 '**אם אתה רואה מישהו עם רול יותר גבוה ממך מה אתה עושה?**', '**למה מגיע לך להיות בצוות?**']
    descrip = ''
    counter = 0
    counter_2 = 0
    for question in Questions:
        await message.author.send(question)

        def check(m):
            return m.content and m.author == message.author

        msg = await client.wait_for('message', check=check)
        counter += 1
        descrip += f"{Questions[counter_2]}\n\n{str(counter)}) {msg.content}\n\n"
        counter_2 += 1
    await message.author.send('**סיימת למלא את הטופס ההנהלה בודקת את הטופס שלך** | ✅ ')
    mbed = d.Embed(
        title='טפסי קבלה לצוות',
        colour=d.Colour.green(),
        description=f'{descrip}',
    )
    channel = client.get_channel(868139353669525584)
    await channel.send(embed=mbed)


@client.event
async def on_ready():
    print('I am online')


@client.command()
async def gstart(ctx, time=None, *, prize=None):
    await ctx.channel.purge(limit=1)
    if time is None:
        await ctx.send('Please include a time for the giveaway')
    elif prize is None:
        await ctx.send('Please include a prize for the giveaway')
    mbed = d.Embed(
        title='New Giveaway!', description=f'{ctx.author.mention} is giving away **{prize}**!!',colour=d.Colour.blue()
    )
    time_convert = {'s': 1, 'm': 60, 'h': 3600, 'd': 86400}
    gawtime = int(time[0]) * time_convert[time[-1]]
    mbed.set_footer(text=f'Giveaway ends in {time}')
    gaw_msg = await ctx.send(embed=mbed)
    await gaw_msg.add_reaction("🎉")
    await asyncio.sleep(gawtime)
    new_gawmsg = await ctx.channel.fetch_message(gaw_msg.id)
    users = await new_gawmsg.reactions[0].users().flatten()
    users.pop(users.index(client.user))
    winner = random.choice(users)
    await ctx.send(f'YAYY!!! {winner.mention} has won the giveaway for **{prize}**!!')


client.run(TOKEN)
