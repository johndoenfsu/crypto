# Experiment 14: Image Steganography
# Aim: Implement LSB replacement and LSB matching on grayscale and colour images and compare MSE.
# Procedure:
# 1. Open input.png or generate a sample image if it is missing.
# 2. Convert the secret message to bits and embed it using both algorithms.
# 3. Save each stego image, extract the message and compare mean squared error.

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
from pathlib import Path

img=Image.open("input.png") if Path("input.png").exists() else Image.fromarray(
    np.random.default_rng(42).integers(0,256,(256,256,3),dtype=np.uint8))
img.convert("RGB").save("original.png")

bits=np.unpackbits(np.frombuffer(b"HELLO",dtype=np.uint8))
n=len(bits)

for mode in ["L","RGB"]:
    im=np.array(img.convert(mode))
    a=im.flatten().astype(int)
    if a.size<n: raise ValueError("Image is too small")

    for method in ["LSB","Matching"]:
        b=a.copy()
        x=b[:n]

        if method=="LSB":
            x[:]=(x&254)|bits
        else:
            r=np.random.choice([-1,1],n)
            r=np.where(x==0,1,np.where(x==255,-1,r))
            x[:]+=r*((x&1)!=bits)

        Image.fromarray(b.reshape(im.shape).astype("uint8")).save(mode+method+".png")
        print(mode,method,"MSE:",np.mean((a-b)**2))
        print("Message:",np.packbits(b[:n]&1).tobytes())
