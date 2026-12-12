from PIL import Image
from transformers import AutoProcessor, BlipForConditionalGeneration

processor = AutoProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

image = Image.open("test_image.jpeg").convert("RGB")
inputs = processor(images=image, text="the image of", return_tensors="pt")
outputs = model.generate(**inputs, max_length=50)
print(processor.decode(outputs[0], skip_special_tokens=True))