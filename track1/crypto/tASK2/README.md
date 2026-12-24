# Task 2: Isha

<p align="center">
  <img src="twilight.jpg" alt="a sky that is half night and half sunrise" width="300"><br>
  <em>everyone belongs to a team</em>
</p>

Esha has had a glow-up. She now goes by **Isha**, has (mostly) stopped stalking people, and has made two new friends: Magreb and Fejar.

She's a little insecure about it tho. Whenever someone asks who she hangs out with these days, she just says *"oh, Dusck and Don"*.

The three of them use **Circle**, a tiny app where everyone belongs to a team. Isha and Magreb are on team **dark**. Fejar is on team **light**, and team light has a private gc. Isha is low-key certain that all they do there is gossip about her.

Circle gives Isha an encrypted session token when she logs in. Its developer was kind enough to publish the source, minus the key: [`circle.py`](./circle.py).

```
nc twilight.kattangalsec.in 1337
```

Circle will ask for your roll number. Use your own: your key, and so your flag, is tied to it.

Get Isha onto team light's gc and find out what they've been saying about her. 

**Submit:** the flag, the decrypted contents of Isha's original token, your code, and a short write-up covering what the server leaks, how you used it to read the token, and how you forged a new one.
