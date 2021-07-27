import discord as d
from discord.ext import commands, tasks
import random
from discord.utils import get
import datetime
from discord import Intents
from keep_alive import keep_alive

intents = Intents.all()

TOKEN = 'ODY4ODk4MjUyMTgxODk3MzA2.YP2Wjg.9AB0Lt4J_QVzN62gJL9HhtX4j4Y'
client = commands.Bot(command_prefix='?')


@client.event
async def on_ready():
    print('I am online')


'''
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
    if total_invites >= 5:
        print(f'member is {user} type {type(user)}')
        role = get(ctx.guild.roles, name="5 invites")
        print("role: ", role.name)
        await user.add_roles(role)
        print("done")
'''


class stock_commands:
    def __init__(self):
        self.netflix_file = r"C:\Users\yoavv\Downloads\netflix.txt"
        self.spotify_file = r"C:\Users\yoavv\Downloads\spotify.txt"
        self.valo_file = r"C:\Users\yoavv\Downloads\valo.txt"
        self.steam_file = r"C:\Users\yoavv\Downloads\steam.txt"
        self.counter_netflix = 0
        self.counter_spotify = 0
        self.counter_valo = 0
        self.counter_steam = 0
        self.embed_sent = d.Embed()

    def add_to_stock(self):
        @client.command()
        async def add(ctx, type_account=None, username=None, password=None):
            self.success_embed = d.Embed(
                title='**Account added** <a:emoji_1:868909434829668403>',
                description=f"**{type_account} account added successfully.**",
                colour=d.Colour.green(),
                timestamp=datetime.datetime.utcnow()
            )
            if ctx.author.guild_permissions.administrator:
                if type_account is None:
                    await ctx.send('Please mention the type of the account you wanna add.')
                elif username is None:
                    await ctx.send('Please mention the username of the account.')
                elif password is None:
                    await ctx.send('Please mention the password of the account.')
                elif type_account == 'netflix':
                    add_netflix = open(self.netflix_file, 'a')
                    add_netflix.write(
                        f'{type_account} account Username: {username} Password: {password} \n')
                    add_netflix.close()
                    await ctx.send(embed=self.success_embed)
                elif type_account == 'spotify':
                    add_spotify = open(self.spotify_file, 'a')
                    add_spotify.write(
                        f'{type_account} account Username: {username} Password: {password} \n')
                    add_spotify.close()
                    await ctx.send(embed=self.success_embed)
                elif type_account == 'valorant' or type_account == 'valo':
                    add_valo = open(self.valo_file, 'a')
                    add_valo.write(
                        f'{type_account} account Username: {username} Password: {password} \n')
                    add_valo.close()
                    await ctx.send(embed=self.success_embed)
                elif type_account == 'steam':
                    add_steam = open(self.steam_file, 'a')
                    add_steam.write(
                        f'{type_account} account Username: {username} Password: {password} \n')
                    add_steam.close()
                    await ctx.send(embed=self.success_embed)
                else:
                    await ctx.send('Make sure that all of the variables you wrote are valid.')
            else:
                fail_embed = d.Embed(
                    title='**Error**', description="`You don't have the permissions to use this command!`",
                    colour=d.Colour.red()
                )
                await ctx.send(embed=fail_embed)

    def check_stock(self):
        @client.command()
        async def stock(ctx, type_account=None):
            if type_account is None:
                stock_netflix = stock_commands.check_netflix(self)
                stock_spotify = stock_commands.check_spotify(self)
                stock_valo = stock_commands.check_valo(self)
                stock_steam = stock_commands.check_steam(self)
                stock_all_embed = d.Embed(
                    title=f'**Stock**', description=f'`Valorant - {stock_valo}`\n'
                                                    f'`Netflix - {stock_netflix}`\n'
                                                    f'`Steam - {stock_steam}`\n'
                                                    f'`Spotify - {stock_spotify}`\n'
                )
                stock_all_embed.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                await ctx.send(embed=stock_all_embed)
                self.counter_netflix = 0
                self.counter_valo = 0
                self.counter_steam = 0
                self.counter_spotify = 0
            elif type_account == 'netflix':
                stock_netflix = stock_commands.check_netflix(self)
                print(stock_netflix)
            elif type_account == "spotify":
                stock_spotify = stock_commands.check_spotify(self)
                print(stock_spotify)

            elif type_account == "valorant" or type_account == "valo":
                stock_valo = stock_commands.check_valo(self)
                print(stock_valo)

            elif type_account == "steam":
                stock_steam = stock_commands.check_steam(self)
                print(stock_steam)

    def check_netflix(self):
        stock_netflix = open(self.netflix_file, 'r')
        for line in stock_netflix:
            if line != "\n":
                self.counter_netflix += 1
        stock_netflix.close()
        return int(self.counter_netflix)

    def check_spotify(self):
        stock_spotify = open(self.spotify_file, 'r')
        for line in stock_spotify:
            if line != "\n":
                self.counter_spotify += 1
        stock_spotify.close()
        return int(self.counter_spotify)

    def check_valo(self):
        stock_valo = open(self.valo_file, 'r')
        for line in stock_valo:
            if line != "\n":
                self.counter_valo += 1
        stock_valo.close()
        return int(self.counter_valo)

    def check_steam(self):
        stock_steam = open(self.steam_file, 'r')
        for line in stock_steam:
            if line != "\n":
                self.counter_steam += 1
        stock_steam.close()
        return int(self.counter_steam)

    def gen_account(self):
        @client.command()
        async def gen(ctx, type_account=None, member: d.Member = None):
            role = get(ctx.guild.roles, name="5 invites")
            if role in ctx.guild.roles:
                if member is None:
                    member = ctx.author
                if type_account is None:
                    await ctx.send('Please mention the type of the account you want to gend.')
                if type_account is not None:
                    type_account = type_account.lower()
                if type_account == 'netflix':
                    try:
                        line = open(self.netflix_file).readlines()
                        net_num = stock_commands.check_netflix(self)
                        counter = random.randint(0, net_num)
                        while line[counter] == '\n':
                            counter = random.randint(0, net_num)
                        print(net_num)
                        print(counter)
                        print(line[counter])
                        new_line = list(line[counter].split(' '))
                        print(new_line)
                        mbed_gen_netflix = d.Embed(
                            title=f'**{new_line[0]} {new_line[1]}**',
                            colour=d.Colour.green(),
                            description=f'`{new_line[2]} {new_line[3]}`\n'
                                        f'`{new_line[4]} {new_line[5]}`'
                        )
                        mbed_gen_netflix.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        await member.send(embed=mbed_gen_netflix)
                        del line[counter]
                        new_file = open(self.netflix_file, 'r')
                        lines = new_file.readlines()
                        new_file.close()
                        del lines[counter]
                        new_file = open(self.netflix_file, "w+")
                        for line in lines:
                            new_file.write(line)
                        new_file.close()
                        self.counter_netflix = 0
                        self.mbed_sent = d.Embed(
                            title='Account sent', description='Check your dms please',
                            colour=d.Colour.green()
                        )
                        self.mbed_sent.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        self.mbed_sent.set_thumbnail(url='data:image/jpeg;base64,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')
                        await ctx.send(self.mbed_sent)
                    except:
                        if role in ctx.guild.roles:
                            mbed_no_accounts = d.Embed(
                                title='**Out of stock**', description="`I don't have an account to send you`",
                                colour=d.Colour.red()

                            )
                            mbed_no_accounts.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                            await ctx.send(embed=mbed_no_accounts)
                        self.counter_netflix = 0
                elif type_account == 'steam':
                    try:
                        line = open(self.steam_file).readlines()
                        net_num = stock_commands.check_steam(self)
                        counter = random.randint(0, net_num)
                        while line[counter] == '\n':
                            counter = random.randint(0, net_num)
                        print(net_num)
                        print(counter)
                        print(line[counter])
                        new_line = list(line[counter].split(' '))
                        print(new_line)
                        mbed_gen_steam = d.Embed(
                            title=f'**{new_line[0]} {new_line[1]}**',
                            colour=d.Colour.green(),
                            description=f'`{new_line[2]} {new_line[3]}`\n'
                                        f'`{new_line[4]} {new_line[5]}`'
                        )
                        mbed_gen_steam.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        await member.send(embed=mbed_gen_steam)
                        del line[counter]
                        new_file = open(self.steam_file, 'r')
                        lines = new_file.readlines()
                        new_file.close()
                        del lines[counter]
                        new_file = open(self.steam_file, "w+")
                        for line in lines:
                            new_file.write(line)
                        new_file.close()
                        self.counter_steam = 0
                    except:
                        mbed_no_accounts = d.Embed(
                            title='**Out of stock**', description="`I don't have an account to send you`",
                            colour=d.Colour.red()
                        )
                        mbed_no_accounts.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=mbed_no_accounts)
                        self.counter_steam = 0
                elif type_account == 'spotify':
                    try:
                        line = open(self.spotify_file).readlines()
                        net_num = stock_commands.check_spotify(self)
                        counter = random.randint(0, net_num)
                        while line[counter] == '\n':
                            counter = random.randint(0, net_num)
                        print(net_num)
                        print(counter)
                        print(line[counter])
                        new_line = list(line[counter].split(' '))
                        print(new_line)
                        mbed_gen_spotify = d.Embed(
                            title=f'**{new_line[0]} {new_line[1]}**',
                            description=f'`{new_line[2]} {new_line[3]}`\n'
                                        f'`{new_line[4]} {new_line[5]}`',
                            colour=d.Colour.green()
                        )
                        mbed_gen_spotify.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        await member.send(embed=mbed_gen_spotify)
                        del line[counter]
                        new_file = open(self.spotify_file, 'r')
                        lines = new_file.readlines()

                        new_file.close()
                        del lines[counter]
                        new_file = open(self.spotify_file, "w+")
                        for line in lines:
                            new_file.write(line)
                        new_file.close()
                        self.counter_spotify = 0
                    except:
                        mbed_no_accounts = d.Embed(
                            title='**Out of stock**', description="`I don't have an account to send you`",
                            colour=d.Colour.red()
                        )
                        mbed_no_accounts.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=mbed_no_accounts)
                        self.counter_spotify = 0
                elif type_account == 'valorant' or type_account == 'valo':
                    try:
                        line = open(self.valo_file).readlines()
                        net_num = stock_commands.check_valo(self)
                        counter = random.randint(0, net_num)
                        while line[counter] == '\n':
                            counter = random.randint(0, net_num)
                        print(net_num)
                        print(counter)
                        print(line[counter])
                        new_line = list(line[counter].split(' '))
                        print(new_line)
                        mbed_gen_valo = d.Embed(
                            title=f'**{new_line[0]} {new_line[1]}**',
                            description=f'`{new_line[2]} {new_line[3]}`\n'
                                        f'`{new_line[4]} {new_line[5]}`',
                            colour=d.Colour.green(),
                        )
                        mbed_gen_valo.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        await member.send(embed=mbed_gen_valo)
                        del line[counter]
                        new_file = open(self.valo_file, 'r')
                        lines = new_file.readlines()
                        new_file.close()
                        del lines[counter]
                        new_file = open(self.valo_file, "w+")
                        for line in lines:
                            new_file.write(line)
                        new_file.close()
                        self.counter_valo = 0
                    except:
                        mbed_no_accounts = d.Embed(
                            title='**Out of stock**', description="`I don't have an account to send you`",
                            colour=d.Colour.red()
                        )
                        mbed_no_accounts.set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url)
                        await ctx.send(embed=mbed_no_accounts)
                        self.counter_valo = 0
            else:
                no_invites_mbed = d.Embed(
                    title='**Error**',
                    description='`You have to get more invites in order to get an account!`',
                    colour=d.Colour.red(),
                )
                await ctx.send(embed=no_invites_mbed)
            role = get(ctx.guild.roles, name="5 invites")
            if role in ctx.guild.roles:
                total_invites = 0
                for i in await ctx.guild.invites():
                    if i.inviter == ctx.author:
                        total_invites += i.uses
                total_invites += -5
                if total_invites < 5:
                    await ctx.author.remove_roles(role)
            else:
                total_invites = 0
                for i in await ctx.guild.invites():
                    if i.inviter == ctx.author:
                        total_invites += i.uses
                if total_invites >= 5:
                    await ctx.author.add_roles(role)


@client.command()
async def command(ctx):
    for member in ctx.guild.members:
        print(member)


stock_input = stock_commands()
stock_input.add_to_stock()
stock_input.check_stock()
stock_input.gen_account()
client.run(TOKEN)
