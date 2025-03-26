import boto3
from config import AWS_KEY, AWS_SECRET, DATA_DIR, BUCKET
import logging
from pathlib import Path
from tqdm import tqdm
from typing import List
import os

logging.basicConfig(level=logging.INFO)


files_dir = Path(DATA_DIR)
datas = [i for i in files_dir.iterdir()]

session = boto3.session.Session()
s3 = session.client(
    service_name='s3',
    endpoint_url='https://storage.yandexcloud.net',
    aws_access_key_id=AWS_KEY,
    aws_secret_access_key=AWS_SECRET,
)


def upload_data(data: List[str]) -> None:
    for i in tqdm(datas):
        try:
            key = "fraud_data/" + str(i.name)
            s3.upload_file(Filename=str(i), Bucket="datass", Key=key)
            logging.info(f"Uploaded {i} to {key}")
        except Exception as e:
            logging.error(f"Error uploading {i}: {e}")


def get_data(prefix: str) -> str:

    script_path = os.path.abspath(__file__)
    script_dir = os.path.dirname(script_path)
    new_folder = os.path.join(script_dir, "data")

    os.makedirs(new_folder, exist_ok=True)

    objects = s3.list_objects_v2(Bucket=BUCKET, Prefix=prefix)

    for i in tqdm(objects["Contents"]):
        key = i["Key"]
        filename = os.path.basename(key)
        local_filepath = os.path.join(new_folder, filename)
        logging.info(f"Download to {local_filepath}")
        s3.download_file(BUCKET, key, local_filepath)
        logging.info(f"{key} downloaded")

    return new_folder
