import os
from google.cloud import vision

def recognize_image(image_path):
    """Detects labels in the image using your new account credentials."""
    client = vision.ImageAnnotatorClient()

    with open(image_path, 'rb') as image_file:
        content = image_file.read()

    image = vision.Image(content=content)
    response = client.label_detection(image=image)
    labels = response.label_annotations

    print(f'\nResults for {image_path}:')
    for label in labels:
        print(f"{label.description} ({label.score:.1%})")
        
        if label.description == "Gun":
            print("Careful!")

if __name__ == '__main__':
    my_test_images = ['duck-rabbit.jpg', 'chihuahua.jpg', 'sunglasses.jpg']
    
    for img in my_test_images:
        if os.path.exists(img):
            recognize_image(img)
        else:
            print(f"File {img} not found! Check the name.")