import keras, numpy as np, discord, requests, tensorflow 
from discord.ext import commands
import random
from PIL import Image, ImageOps
from keras.models import load_model

intents = discord.Intents.default()
intents.message_content = True


bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command()        
async def classificar_imagem(ctx):
    if ctx.message.attachments:
        for imagem in ctx.message.attachments:
            # Disable scientific notation for clarity
            np.set_printoptions(suppress=True)

            # Load the model
            model = load_model("./keras_model.h5", compile=False)

            # Load the labels
            class_names = open("./labels.txt", "r").readlines()

            # Create the array of the right shape to feed into the keras model
            # The 'length' or number of images you can put into the array is
            # determined by the first position in the shape tuple, in this case 1
            data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

            # Replace this with the path to your image
            image = Image.open(imagem).convert("RGB")

            # resizing the image to be at least 224x224 and then cropping from the center
            size = (224, 224)
            image = ImageOps.fit(image, size, Image.Resampling.LANCZOS)

            # turn the image into a numpy array
            image_array = np.asarray(image)

            # Normalize the image
            normalized_image_array = (image_array.astype(np.float32) / 127.5) - 1

            # Load the image into the array
            data[0] = normalized_image_array

            # Predicts the model
            prediction = model.predict(data)
            index = np.argmax(prediction)
            class_name = class_names[index]
            confidence_score = prediction[0][index]

            # Print prediction and confidence score
            print("Class:", class_name[2:], end="")
            print("Confidence Score:", confidence_score)
            
            return class_name[2:]
            
    else:
        await ctx.send("Não tem attachments")

@bot.command()
async def receber(ctx):
    if ctx.message.attachments:
        for imagem in ctx.message.attachments:
            await ctx.send("Tem attachments")
            nome_imagem = imagem.filename
            url_imagem = imagem.url
            await imagem.save(f"./imagens/{nome_imagem}")
            await ctx.send(f"Sua imagem é: {classificar_imagem(nome_imagem)}")
    else:
        await ctx.send("Não tem attachments")

@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')

@bot.command()
async def apresentacao(ctx):
    await ctx.send(f"Olá eu sou o bot {bot.user}")


#pillow

            

#TOKEN = 
#LINK DO BICHO = https://discord.com/oauth2/authorize?client_id=1487170685024600129&permissions=8&integration_type=0&scope=bot
#
bot.run('MTQyODgzMjUxMTc4NTU3MDM2NA.GNL7QR.4ZWEtEG8xPoJDK00SHNT0iNOYHF3232DKhcEEM')
