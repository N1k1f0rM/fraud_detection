import boto3
from config import AWS_KEY, AWS_SECRET, DATA_DIR
import logging
from pathlib import Path
from tqdm import tqdm
import botocore
from botocore.client import Config
from typing import List
import shutil
import os

logging.basicConfig(level=logging.INFO)


files_dir = Path(DATA_DIR)
datas = [i for i in files_dir.iterdir()]

session = boto3.session.Session()
s3 = session.client(
    service_name='s3',
    endpoint_url='https://s3.twcstorage.ru',
    aws_access_key_id=AWS_KEY,
    aws_secret_access_key=AWS_SECRET,
    region_name='ru-1',
    config=Config(s3={'addressing_style': 'path'})
)


def upload_data(data: List[str]) -> None:
    for i in tqdm(datas):
        try:
            key = "fraud_data/" + str(i.name)
            s3.upload_file(Filename=str(i), Bucket="a114142a-datas", Key=key)
            logging.info(f"Uploaded {i} to {key}")
        except Exception as e:
            logging.error(f"Error uploading {i}: {e}")


def get_data(prefix: str) -> str:

    script_path = os.path.abspath(__file__)
    script_dir = os.path.dirname(script_path)
    new_folder = os.path.join(script_dir, "data")

    os.makedirs(new_folder, exist_ok=True)

    return new_folder
