# Task 3 — Reversing (Hard)

## Category
Reverse Engineering

## Difficulty
Hard

## Objective
`Task3.exe` is a Windows program that grants or denies access based on two
things you type in: an **access code** and a **username**. There is no flag
to find. Your goal is to figure out how the mechanism behind the access granting decision works, 
so that you can make it display **"Access granted."**

## Running it
This is a native Windows executable.
- **On Windows:** run it from a terminal (Command Prompt or PowerShell)
  `cd` to the folder containing `Task3.exe`, then run
  `.\Task3.exe`. Running it from an open shell matters — if the program exits
  on its own, you want the shell still open afterward so you can read
  whatever it printed.
- **On Linux/macOS:** it will not run natively. Use Wine
  (`wine Task3.exe` after installing it via your package manager), or run it
  in a Windows VM.

## What counts as solving it
You should be able to enter the system(access granted) for any username. 
The mechanism should be explained well enough to show your understanding.


