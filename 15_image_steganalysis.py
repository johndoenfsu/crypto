# Experiment 15: Image Steganalysis
# Aim: Use a chi-square statistical heuristic to compare two images for possible LSB steganography.
# Procedure:
# 1. Load image1.png and image2.png or generate controlled test images if missing.
# 2. Calculate the chi-square statistic for neighboring even/odd pixel-value pairs.
# 3. Report the lower-scoring image as suspected stego, not a definitive detection.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('PIL') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'pillow'])

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('numpy') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'numpy'])


from PIL import Image
import numpy as np
import os

if not all(os.path.exists(f) for f in ["image1.png","image2.png"]):
    a=np.random.default_rng(42).integers(0,128,(256,256),dtype=np.uint8)*2
    b=a|np.random.default_rng(43).integers(0,2,a.shape,dtype=np.uint8)
    Image.fromarray(a).save("image1.png")
    Image.fromarray(b).save("image2.png")

def score(f):
    a=np.array(Image.open(f).convert("L")).flatten()
    h=np.bincount(a,minlength=256).astype(float)
    x,y=h[::2],h[1::2]
    return np.sum((x-y)**2/(x+y+1e-9))

a,b=score("image1.png"),score("image2.png")
print("Image 1 score:",a)
print("Image 2 score:",b)
print("Suspected stego:", "image1.png" if a<b else "image2.png")
