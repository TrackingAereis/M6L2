import discord
import os
import asyncio
from config import TOKEN
from logic import download_image 

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'======= BOT ONLINE =======')
    print(f'We have logged in as {client.user}')
    print(f'==========================')

@client.event
async def on_message(message):
    # Mengabaikan pesan jika pesan tersebut dikirim oleh bot itu sendiri
    if message.author == client.user:
        return

    # 1. HANDLER START/HELP DENGAN DESKRIPSI BOT
    if message.content.startswith('$start') or message.content.startswith('$help'):
        # 2. MEMBUAT BOT SEOLAH-OLAH SEDANG MENGETIK
        async with message.channel.typing():
            await asyncio.sleep(1) # Efek jeda mengetik selama 1 detik agar terasa natural
            
            deskripsi = (
                f"👋 Halo {message.author.mention}! Selamat datang di **AI Image Generator Bot**.\n\n"
                "Bot ini dapat mengubah imajinasi teks kamu menjadi gambar keren menggunakan AI.\n\n"
                "**Daftar Perintah yang Tersedia:**\n"
                "➡️ `$help` atau `$start` - Menampilkan menu panduan ini.\n"
                "➡️ `$hello` - Menyapa bot.\n"
                "➡️ `$image [deskripsi gambar]` - Membuat gambar berdasarkan perintahmu.\n\n"
                "*Contoh penggunaan:* `$image a cute orange cat wearing a wizard hat, digital art`"
            )
            await message.channel.send(deskripsi)
        return

    # Perintah dasar $hello
    if message.content.startswith('$hello'):
        async with message.channel.typing():
            await asyncio.sleep(0.5)
            await message.channel.send(f'Hello {message.author.mention}!')
        return

    # Perintah $image [prompt]
    if message.content.startswith('$image '):
        prompt = message.content[7:].strip()
        
        if not prompt:
            async with message.channel.typing():
                await message.channel.send('⚠️ Tolong masukkan deskripsi gambar! Contoh: `$image cute cat`')
            return

        # 4. MENGIRIM PESAN "SEDANG MEMBUAT GAMBAR..."
        status_message = await message.channel.send(f'🎨 *Sedang memproses gambar untuk:* `{prompt}`... Mohon tunggu sebentar.')

        try:
            # 2. MEMBUAT BOT SEOLAH-OLAH SEDANG MENGETIK (Saat AI sedang bekerja mendownload)
            async with message.channel.typing():
                # Menjalankan fungsi dari logic.py untuk mendownload gambar ke hardisk
                download_image(prompt)

            # Memeriksa apakah file 'generated_image.jpg' sukses tercipta di folder komputer
            if os.path.exists('generated_image.jpg'):
                
                # Membuka dan mengirim file gambar ke Discord
                with open('generated_image.jpg', 'rb') as f:
                    discord_file = discord.File(f, filename="ai_generated.jpg")
                    
                    await message.channel.send(
                        content=f"✨ **Ini hasil gambar kamu!**\n*Prompt:* `{prompt}`\n*Diminta oleh:* {message.author.mention}",
                        file=discord_file
                    )
                
                # 4. MENGHAPUS PESAN "SEDANG MEMBUAT GAMBAR..." SETELAH BERHASIL
                await status_message.delete()
                
                # 3. MENGHAPUS GAMBAR DARI FOLDER KOMPUTER SETELAH DIKIRIM UNTUK MENGHEMAT RUANG
                os.remove('generated_image.jpg')
                print("[Sistem] Gambar lama di folder komputer berhasil dihapus otomatis untuk menghemat ruang!")
                
            else:
                await status_message.edit(content="❌ Gagal mendeteksi file gambar yang diunduh dari server AI.")
                
        except Exception as e:
            print(f"[Bot Error] Terjadi kesalahan: {e}")
            await status_message.edit(content="⚠️ Terjadi kesalahan saat memproses atau mengirim gambar.")

client.run(TOKEN)