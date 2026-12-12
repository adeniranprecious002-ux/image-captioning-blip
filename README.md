# Image Captioning with BLIP

Generates captions for images using Hugging Face's BLIP model.

## Files
- `image_cap.py`: caption a single image
- `image_captioning_app.py`: Gradio web app for uploading an image and getting a caption
- `automate_url_captioner.py`: scrapes a webpage, captions every image, saves to `captions.txt`

## Setup
    python3 -m venv my_env
    source my_env/bin/activate
    pip install -r requirements.txt

## Run
    python3 image_captioning_app.py
    python3 automate_url_captioner.py

## Demo
![Image captioning app](screenchot/demo-screenshot.png)

Deployed on IBM Cloud Code Engine using Gradio and Salesforce BLIP. The `myapp/` folder contains the Dockerfile and app code used for deployment.

## Credit
Based on the IBM Skills Network guided project "Give Meaningful Names to Your Photos with AI" (Apache 2.0).