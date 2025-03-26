from dotenv import load_dotenv
import os


load_dotenv()

AWS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
AWS_SECRET = os.getenv("AWS_SECRET_ACCESS_KEY")
DATA_DIR = os.getenv("DATA_DIR")
BUCKET=os.getenv("BUCKET")