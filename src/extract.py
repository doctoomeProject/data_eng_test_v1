import pandas as pd
import os
import requests
import sys

# Ajout du dossier parent au path pour importer config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def download_file(url, dest_path):
    response = requests.get(url, stream=True)
    response.raise_for_status()
    with open(dest_path, 'wb') as file:
        for chunk in response.iter_content(chunk_size=8192):
            file.write(chunk)
    print(f"File downloaded: {dest_path}")

def run_extract(raw_dir="data_eng_test_v1"):
    os.makedirs(raw_dir, exist_ok=True)
    
    for file_name, url in config.SOURCES.items():
        file_path = os.path.join(raw_dir, file_name)
        if not os.path.exists(file_path):
            download_file(url, file_path)

if __name__ == '__main__':
    run_extract()

