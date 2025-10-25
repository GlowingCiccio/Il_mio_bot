import discord
import random
import string
import os
from discord.ext import commands
# la variabile intents contiene i permessi al bot
intents = discord.Intents.default()
# abilita il permesso a leggere i contenuti dei messaggi
intents.message_content = True
# crea un bot e passa gli indents
bot = commands.Bot(command_prefix="", intents=discord.Intents.all())

# Qui creiamo l'istanza della classe Bot, ovvero l'oggetto che useremo per accedere
# alle sue funzioni. Ad esempio abbiamo visto che la classe Bot contiene il metodo
# event che serve per intercettare l'evento (@bot.event)
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hai fatto l\'accesso come {bot.user}')

@bot.command()
async def ciao(ctx):
    await ctx.send(f'Ciao! Sono un bot {bot.user}!')

@bot.command()
async def mem(ctx):
    with open('immagini/1meme.png', 'rb') as f:
        # Memorizziamo il file della libreria di Discord convertito in questa variabile!
        picture = discord.File(f)
   # Possiamo quindi inviare questo file come parametro!
    await ctx.send(file=picture)

bot.run("")
