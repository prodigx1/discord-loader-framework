import discord
from discord.ext import commands

class Loader():
    def __init__(self, key, name):
        self.key = key
        self.name = name
        self.prefix = ""


        intents = discord.Intents.default()
        intents.message_content = True

        self.bot = commands.Bot(command_prefix=self.prefix, intents=intents)

    async def run(self):
        await self.bot.start(self.key)
  

    async def kill(self):
        await self.bot.close()