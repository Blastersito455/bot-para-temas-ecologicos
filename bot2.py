import discord
import random
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')
@bot.command()
async def consejo_medio_ambiente(ctx):
    consejos = [
        "Apaga las luces cuando no las estés usando.",
        "Usa transporte público o comparte el coche.",
        "Recicla y reutiliza materiales siempre que sea posible.",
        "Planta árboles y cuida las áreas verdes.",
        "Reduce el consumo de agua en casa.",
        "no tires basura en la calle.",
        "usa bien los botes de basura."
    ]
    consejo = random.choice(consejos)
    await ctx.send(consejo)

@bot.command(name="video_ambiente")
async def video_ambiente(ctx):
    # Lista de vídeos (pon aquí los enlaces que quieras)
    videos = [
        "https://www.youtube.com/watch?v=GgnSeqIdKx4",
        "https://www.youtube.com/watch?v=L8khTn_vy2Q",
        "https://www.youtube.com/watch?v=2pzPmdE8pjo"
    ]

    video = random.choice(videos)

    # Obtener thumbnail de YouTube a partir del id
    vid_id = video.split("v=")[-1].split("&")[0]
    thumb = f"https://i.ytimg.com/vi/{vid_id}/hqdefault.jpg"

    embed = discord.Embed(
        title="Video sobre el medio ambiente",
        description="Un video recomendado sobre medio ambiente.",
        url=video,
        color=0x2ecc71
    )
    embed.set_thumbnail(url=thumb)

    # Envía el embed (Discord también mostrará la vista previa si solo envías el enlace)
    await ctx.send(embed=embed)
    

    embed = discord.Embed(title="Meme sobre el medio ambiente")
    embed.set_image(url=meme)
    await ctx.send(embed=embed)

    # Enviar el enlace en un mensaje separado para que Discord muestre la vista previa
    await ctx.send(meme)
@bot.command()
async def dato_medio_ambiente(ctx):
    datos = [
        "El 71% de la superficie de la Tierra está cubierta por agua, pero solo el 2.5% es agua dulce.",
        "Los árboles pueden absorber hasta 48 libras de dióxido de carbono por año.",
        "El reciclaje de una tonelada de papel puede salvar 17 árboles y 7,000 galones de agua.",
        "El plástico tarda entre 400 y 1,000 años en descomponerse en el medio ambiente.",
        "Cada año se talan aproximadamente 15 mil millones de árboles en todo el mundo."
    ]
    dato = random.choice(datos)
    await ctx.send(dato)

@bot.command()
async def meme(ctx):
    with open("bot medio ambiente/meme2.jpeg", "rb") as f:
        picture = discord.File(f)
        await ctx.send(file=picture)

bot.run("MTQyMjczNTIyNjgwMjc5ODcyMg.GfuAv1.fvJjyu6q16zBIOJs4ksbn0i3nSnqCDSW-VG--U")