import requests

def download_image(prompt):
    url = f"https://gen.pollinations.ai/image/{prompt}"
    headers={
        "Authorization": "Bearer sk_leKPTmD5oPP8mXfAr2rgM0jQRUzwXO1Q"
    }

    response = requests.get(url, headers=headers)

    with open('generated_image.jpg', 'wb') as file:
        file.write(response.content)

    print('Gambar diunduh!')

if __name__ == "__main__":
    download_image("pixel art 3D characters like zelda")