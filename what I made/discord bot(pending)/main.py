# appliaction id 1223363513011933269
# public key 5bae51c944707613363ded6150f3137781321bf88a158b4ca3a7873438ec0c14

#token MTIyMzM2MzUxMzAxMTkzMzI2OQ.GTc0FI.BChkke15K_DPrqb_LA2ckBsGMYf0P-lxX4KYHc

import discord

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as', self.user)

    async def on_message(self, message):
        # don't respond to ourselves
        # if message.author == self.user:
        #     return

        # if message.content == 'ping':
        await message.channel.send('pong')

intents = discord.Intents.default()
intents.message_content = True
client = MyClient(intents=intents)
client.run('MTIyMzM2MzUxMzAxMTkzMzI2OQ.GsZVbD.4uqi316n6Om05FFFLDn6w-l7FKLV_h3p0fTsGc')