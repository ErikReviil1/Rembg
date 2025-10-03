from rembg import remove
from PIL import Image

input_path = 'Gekko.jpg'
output_path = 'Gekko.png'

input = Image.open(input_path)
output = remove(input)
output.save(output_path)
Image.open(output_path)