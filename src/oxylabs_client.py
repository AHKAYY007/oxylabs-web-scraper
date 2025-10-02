import requests
import json
import os
import time
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

OXYLABS_BASE_URL = "https://realtime.oxylabs.io/v1/queries"

def extract_content(payload):
    if isinstance(payload, dict):
        if 'results' in payload and isinstance(payload['results'], list) and payload['results']:
            first = payload['results'][0]
            if isinstance(first, dict) and 'content' in first:
                return first['content'] or {}

        if 'content' in payload:
            return payload.get('content') or {}

    return payload

def post_query(payload):
    username = os.getenv("OXYLABS_USERNAME")
    password = os.getenv("OXYLABS_PASSWORD")

    response = requests.post(OXYLABS_BASE_URL, auth=(username, password), json=payload)
    response.raise_for_status()

    res = response.json()
    return res

def normalize_product(content):
    category_path = []
    if content.get('category_path'):
        category_path = [cat.strip() for cat in content['category_path'] if cat]
    
    return {
        'asin': content.get('asin'),
        'url': content.get('url'),
        'brand': content.get('brand'),
        'price': content.get('price'),
        'title': content.get('title'),
        'category_path': category_path,
        'categories': content.get('categories', []) or content.get('category', []),
        'images': content.get('images', []),
        'stock': content.get('stock'),
        # 'reviews': content.get('reviews'),
        'rating': content.get('rating'),
        'currency': content.get('currency'),
        'buybox': content.get('buybox', []),
        'product_overview': content.get('product_overview', []),
    }


def scrape_product_details(asin, geo, domain):
    payload = {
        "source": "amazon_product",
        "query": asin,
        "geo_location": geo,
        "domain": domain,
        "parse": True
    }

    raw = post_query(payload)
    content = extract_content(raw)
    normalized = normalize_product(content)
    if not normalized.get('asin'):
        normalized['asin'] = asin
    
    normalized['geo_location'] = geo
    normalized['amazon_domain'] = domain
    
    return normalized