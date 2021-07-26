import discord as d
from discord.ext import commands
import random
from discord.utils import get
import datetime

intents = d.Intents()
intents.all()

TOKEN = 'ODY4ODk4MjUyMTgxODk3MzA2.YP2Wjg.9AB0Lt4J_QVzN62gJL9HhtX4j4Y'
client = commands.Bot(command_prefix='?')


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
    if total_invites >= 5:
        print(f'member is {user} type {type(user)}')
        role = get(ctx.guild.roles, name="5 invites")
        print("role: ", role.name)
        await user.add_roles(role)
        print("done")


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
                    add_valo.write('\n')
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
            role = get(ctx.guild.roles, name="2 invites")
            role_2 = get(ctx.guild.roles, name="5 invites")

            if role in ctx.author.roles or role_2 in ctx.author.roles:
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
                    except:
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


stock_input = stock_commands()
stock_input.add_to_stock()
stock_input.check_stock()
stock_input.gen_account()
client.run(TOKEN)
