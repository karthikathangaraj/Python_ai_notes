with open("img.jpeg","rb") as f:
    data=f.read()

print(type(data))
print(data)    
from PIL import Image 

img=Image.open("img.jpeg")
img.show()