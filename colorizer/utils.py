import cv2
import numpy as np
import os
import urllib.request
import shutil
from django.conf import settings

MODEL_DIR = os.path.join(os.path.dirname(__file__), 'model_data')
PROTOTXT = os.path.join(MODEL_DIR, 'colorization_deploy_v2.prototxt')
MODEL = os.path.join(MODEL_DIR, 'colorization_release_v2.caffemodel')
POINTS = os.path.join(MODEL_DIR, 'pts_in_hull.npy')

def download_file(url, filepath):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'})
    with urllib.request.urlopen(req) as response, open(filepath, 'wb') as out_file:
        shutil.copyfileobj(response, out_file)

def check_and_download_models():
    if not os.path.exists(MODEL_DIR):
        os.makedirs(MODEL_DIR)

    if not os.path.exists(PROTOTXT):
        print("Downloading prototxt...")
        url = "https://raw.githubusercontent.com/richzhang/colorization/caffe/models/colorization_deploy_v2.prototxt"
        download_file(url, PROTOTXT)

    if not os.path.exists(POINTS):
        print("Downloading points...")
        url = "https://raw.githubusercontent.com/richzhang/colorization/caffe/resources/pts_in_hull.npy"
        download_file(url, POINTS)

    if not os.path.exists(MODEL):
        print("Downloading model (this may take a while)...")
        url = "https://www.dropbox.com/s/dx0qvhhp5hbcx7z/colorization_release_v2.caffemodel?dl=1"
        download_file(url, MODEL)

def colorize_image(image_path):
    check_and_download_models()

    # Load the model
    net = cv2.dnn.readNetFromCaffe(PROTOTXT, MODEL)
    pts = np.load(POINTS)

    # Add the cluster centers as 1x1 convolutions to the model
    class8 = net.getLayerId("class8_ab")
    conv8 = net.getLayerId("conv8_313_rh")
    pts = pts.transpose().reshape(2, 313, 1, 1)
    net.getLayer(class8).blobs = [pts.astype("float32")]
    net.getLayer(conv8).blobs = [np.full([1, 313], 2.606, dtype="float32")]

    # Read the image
    image = cv2.imread(image_path)
    scaled = image.astype("float32") / 255.0
    lab = cv2.cvtColor(scaled, cv2.COLOR_BGR2LAB)

    resized = cv2.resize(lab, (224, 224))
    L = cv2.split(resized)[0]
    L -= 50

    net.setInput(cv2.dnn.blobFromImage(L))
    ab = net.forward()[0, :, :, :].transpose((1, 2, 0))

    ab = cv2.resize(ab, (image.shape[1], image.shape[0]))

    L = cv2.split(lab)[0]
    colorized = np.concatenate((L[:, :, np.newaxis], ab), axis=2)

    colorized = cv2.cvtColor(colorized, cv2.COLOR_LAB2BGR)
    colorized = np.clip(colorized, 0, 1)

    colorized = (255 * colorized).astype("uint8")

    # Save the result
    filename = os.path.basename(image_path)
    result_path = os.path.join(settings.MEDIA_ROOT, 'colorized', filename)
    cv2.imwrite(result_path, colorized)

    return f'colorized/{filename}'
