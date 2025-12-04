from utils import FileTransfer
import os
from dotenv import load_dotenv
load_dotenv()
ip = os.getenv("HOST")
password= os.getenv("PASSWORD")
user = os.getenv("USER")

ft = FileTransfer(ip, 22, user, password)

ft.sftp_put("README.md","/home/constant/README.md" )