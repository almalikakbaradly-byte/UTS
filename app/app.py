from flask import Flask, request
from minio import Minio
import os
import io
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
BUCKET_NAME = os.getenv("BUCKET_NAME", "uploads")

client = Minio(
    MINIO_ENDPOINT,
    access_key=MINIO_ACCESS_KEY,
    secret_key=MINIO_SECRET_KEY,
    secure=False,
)

try:
    if not client.bucket_exists(BUCKET_NAME):
        client.make_bucket(BUCKET_NAME)
except Exception as e:
    print("Warning: could not ensure bucket exists yet:", e)


@app.route("/", methods=["GET"])
def index():
    return "File Manager API: POST /upload, GET /files"


@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return "field 'file' missing", 400
    f = request.files["file"]
    if f.filename == "":
        return "filename empty", 400
    data = f.read()
    size = len(data)
    client.put_object(BUCKET_NAME, f.filename, io.BytesIO(data), size)
    return "uploaded", 201


@app.route("/files", methods=["GET"])
def list_files():
    objects = client.list_objects(BUCKET_NAME)
    items = []
    for obj in objects:
        try:
            url = client.presigned_get_object(BUCKET_NAME, obj.object_name)
        except Exception:
            url = ''
        items.append((obj.object_name, url))
    html = "<h1>Files</h1><ul>"
    for name, url in items:
        if url:
            html += f'<li><a href="{url}" target="_blank">{name}</a></li>'
        else:
            html += f"<li>{name}</li>"
    html += "</ul>"
    return html


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
