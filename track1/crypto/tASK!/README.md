# Task 1: MessBot

<p align="center">
  <img src="thali.png" alt="the same mess meal, served again" width="300"><br>
  <em>same nonce(nse), different day</em>
</p>

Esha has moved on from Aliya and Bhuvan (for now). Her new obsession is **MessBot**, the hostel's "end-to-end encrypted" announcement bot. It only tells paying residents what's for dinner.

Esha hung around the mess for a day and captured every broadcast: [`broadcasts.txt`](./broadcasts.txt), one ciphertext per line, in hex. She also found the bot's developer on a forum, asking why their code "works but feels off":

```python
from Crypto.Cipher import AES

KEY   = open("key.bin", "rb").read()  # nice try
NONCE = b"messbot!"

def broadcast(msg: str) -> bytes:
    return AES.new(KEY, AES.MODE_CTR, nonce=NONCE).encrypt(msg.encode())
```

Rumour has it that one of the broadcasts holds the secret recipe for Thursday's paneer, in the format `CSC{...}`.

Help Esha read every announcement, and get the recipe.

**Submit:** the flag, all the decrypted broadcasts, your code, and a short write-up covering what went wrong, how you exploited it, and how you'd fix MessBot.
