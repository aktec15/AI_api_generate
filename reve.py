import requests
import base64
import config


def generate(text, output_path):
    url = 'https://api.reve.com/v1/image/create'
    key = config.reve_token 


    headers = {
        "Authorization": f"Bearer {key}",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    data = {
        "prompt": text,
        "aspect_ratio": "16:9",
        "version": "latest"
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()['image']

    img = base64.b64decode(result)
    with open(output_path,'wb') as f:
        f.write(img)