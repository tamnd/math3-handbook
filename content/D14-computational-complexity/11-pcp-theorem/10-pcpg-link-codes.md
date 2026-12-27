---
title: "Link: codes with local tests"
---

This section is for the readers of D5 Coding Theory. The later chapters do not depend on it.

## Test and correct {#sec:pcpg-link-codes link=D5}

The tables of the linear functions on $\mathbb{F}_2^k$ are the words of the Hadamard code (@def:rmc-hadamard-code), with length $2^k$ and dimension $k$. So @sec:pcpg-linearity is a section on this code. Two properties were used, and they answer different questions.

- *Local test.* Is the received word near *some* word of the code? By @thm:pcpg-blr three letters are enough.
- *Local decoding.* The received word is near a word of the code. Which letter has this word at a given place, or which bit has its message? By @lem:pcpg-correct and @prop:rmc-local two letters are enough.

Say that a code $C$ of length $M$ has a *local test* with $q$ letters and the strength $\rho > 0$ if there is a random choice of $q$ places and an answer for the letters there such that each word of $C$ is always accepted and a word at the relative distance $\eta$ from $C$ is rejected with probability at least $\rho \, \eta$. In these words @thm:pcpg-blr says: the Hadamard code has a local test with $3$ letters and the strength $1$, for each $k$. The price is the length. A message of $20$ bits becomes a word with more than a million letters.

A tester in the sense of @def:pcpg-tester gives such codes, too, up to a small error.

::: proposition prop:pcpg-tester-code (A code from a tester) {lean="none: assignment testers are not in Mathlib"}
Let $C_0 \subseteq \{0, 1\}^k$ be a code with at least one word, and let an assignment tester with $q \geq 2$ bits and the strength $\rho \leq 1$ be given. For each $\tau > 0$ there are a number $M$ and a code $C$ with one word $(a, a, \dots, a, \pi_a)$ for each $a \in C_0$, with $M$ copies of $a$, such that the following holds. The added part $\pi_a$ is at most the part $\tau$ of the word. A random test with $q$ letters accepts all words of $C$, and it rejects a word at the relative distance $\eta$ from $C$ with probability at least $\frac{\rho}{2} (\eta - \tau)$.
:::

::: proof
Take the tester for a circuit that accepts exactly $C_0$. For $a \in C_0$ let $\pi_a$ be an added proof of length $N$ that satisfies all constraints for $a$, and choose $M \geq \frac{N}{\tau k}$. For a word $(b_1, \dots, b_M, \pi)$ the test tosses a coin. On heads it takes a uniform $i \leq M$ and a uniform place $j \leq k$, and it compares the letters of $b_1$ and $b_i$ at $j$. On tails it checks a uniform constraint of the tester on $(b_1, \pi)$.

Let $\alpha$ be the mean relative distance between $b_i$ and $b_1$, and let $\alpha'$ be the relative distance from $b_1$ to a nearest word $a \in C_0$. The test rejects with probability at least $\frac12 (\alpha + \rho \alpha') \geq \frac{\rho}{2} (\alpha + \alpha')$. Replace all $b_i$ by $a$ and $\pi$ by $\pi_a$. This changes at most the part $\alpha + \alpha'$ of the letters in the copies, and the last part is at most the part $\tau$ of all letters. So $\eta \leq \alpha + \alpha' + \tau$.
:::

So a constant number of questions can test a code whose words begin with long repetitions of the words of *any* code $C_0$. The relative distance of $C$ is at least $1 - \tau$ times the one of $C_0$. With our tester from @lem:pcpg-tester the part $\pi_a$ is exponentially long, and $M$ is large. A tester with short added proofs gives a short code with a local test. In 2008, E. Ben-Sasson and M. Sudan gave codes that map $n$ bits to $n \cdot \mathrm{polylog}(n)$ bits and have a test with $\mathrm{polylog}(n)$ questions [@bensassonsudan2008].

::: check chk:pcpg-link-codes
1. How many letters has a word of the Hadamard code for a message of $30$ bits?
2. In the proof of @prop:pcpg-tester-code the repetition makes $\pi_a$ a small part of the word. What could happen without it?
:::
