from PIL import Image
def grayscale(image):
    return image.convert("L")

def sepia(imagepath, outputpath):

    image = Image.open(imagepath)


    gray_image = grayscale(image)

    sepiaimage = gray_image.convert("RGB")

    width, height = sepiaimage.size
    pixels = sepiaimage.load()

    for i in range(width):
        for j in range(height):
            gray_value = pixels[i, j][0]

            #sepia transformation
            tr = int(gray_value * 0.393 + gray_value * 0.769 + gray_value * 0.189)
            tg = int(gray_value * 0.349 + gray_value * 0.686 + gray_value * 0.168)
            tb = int(gray_value * 0.272 + gray_value * 0.534 + gray_value * 0.131)

            # Color range
            tr = min(tr, 255)
            tg = min(tg, 255)
            tb = min(tb, 255)


            pixels[i, j] = (tr, tg, tb)

        # Saves the new image
        sepiaimage.save(outputpath)

    if __name__ == "__main__":
        input_path = "smokey.jpg" # Replace with the path
        output_path = "outputsepiaimage.jpg" # Output path for the new image
        sepia(input_path, output_path)
        print(f"Sepia image saved to {output_path}")
        
