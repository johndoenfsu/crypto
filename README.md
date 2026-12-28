# Applied Cryptography Laboratory

MSCS26-PC-101L | 15 Python practicals

Each numbered Python script includes its aim and procedure as comments.

## Run
Python 3.9+ is recommended (prefer a current supported Python version).
Install the dependencies once (optional: scripts also install missing packages):

```sh
python -m pip install -r requirements.txt
python 05_aes_128.py
```

Run one script at a time. Experiments 2, 3 and 8 ask for input.
Experiment 5 creates input.txt if missing. Experiment 14 accepts input.png
or generates a sample image. Experiment 15 accepts image1.png and image2.png
or generates controlled sample images. Generated files are written in the
current working directory.

These are educational demonstrations, not production cryptography.
RSA-1024, toy Diffie-Hellman parameters, simplified IBE and raw blind RSA
are not suitable for production deployment. Image steganalysis is heuristic.
