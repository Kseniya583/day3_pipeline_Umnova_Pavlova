# src/day3_pipeline/parser.py
import requests


def fetch_users(url):
    """
    Загружает пользователей с указанного URL.
    """
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()
