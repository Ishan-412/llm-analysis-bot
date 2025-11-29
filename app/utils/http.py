import requests


def get(url: str):
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.text


def post(url: str, json_data: dict):
    resp = requests.post(url, json=json_data)
    resp.raise_for_status()
    return resp.json()
