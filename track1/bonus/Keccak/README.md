# Keccak

<p align="center">
  <img src="kichak.jpg" alt="Kichak from Chhota Bheem, holding a cricket bat" width="250"><br>
  <em>disappointed; bro never had leg day</em>
</p>

Head over to [zk-golf](https://zk.golf/challenges/gf2-keccak-p800-12-canonical) to view the challenge description. Having some understanding of [zero-knowledge proofs](https://en.wikipedia.org/wiki/Zero-knowledge_proof) may be helpful to work on this task.

Here's a short description of it: under [GF(2)](https://en.wikipedia.org/wiki/GF(2)), we have [R1CS based constraints](https://learn.0xparc.org/materials/circom/additional-learning-resources/r1cs%20explainer/) which are assigned scores based on how many witness variables are used and how many constraints are made (lower the score, the better). There's 0 cost for some operations such as addition (which is XOR in GF(2)), so you can utilize these to an indefinite amount, because they never need a row or variable. These constraints are equivalent to some circuit (or vice-versa). Now, we're trying to construct a circuit for [`Keccak-p[800, 12]`](https://keccak.team/keccak.html), a permutation on an 800-bit state (25 lanes of 32 bits) with the last [12 rounds](https://keccak.team/keccak_specs_summary.html) of Keccak-f[800], not to be confused with SHA-3's Keccak. The goal is to find a better circuit by finding a way to write R1CS constraints with a score lower than 19,200 as that's the current best.

| Where the 19,200 comes from | |
|---|---:|
| ANDs per round (one per state bit, all in χ) | 800 |
| Rounds | × 12 |
| Total ANDs | 9,600 |
| Cost per AND: 1 allocation + 1 constraint (C = I rule) | × 2 |
| **Score to beat** | **19,200** |

The challenge involves writing the constraints in [Clean](https://clean.zksecurity.xyz/) (basically a circuit library in [*Lean 4*](https://lean-lang.org/)), to demonstrate soundness, completeness, and the cost claim. Your task is to try beating this score of 19,200. It's also important that I mention no one has been able to improve this score on the leaderboard in `zk.golf`, so don't beat yourself too hard if you can't make progress. Unlike other tasks, you are not discouraged from using genAI tools to work on this challenge. Again, the point is not only to beat the score, but rather to learn something new along the way, at the end of the day. Also, keep in mind that the initial setup for Clean depends on MathLib, which includes a lot of files (in the order of several GB) and can take quite some time for the initial build.

For this task, you are expected to submit the Clean code for the Keccak circuit if you improved the bound, a list of collaborators you've discussed this challenge with, your chat session with AI tools (in case you've used it), and any results that you may have found (an idea you tried and how it failed/succeeded or an argument (or even better, a proof) for why 19,200 might be optimal).
