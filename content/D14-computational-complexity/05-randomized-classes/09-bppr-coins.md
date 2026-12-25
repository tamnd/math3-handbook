---
title: Do coins help?
---

Freivalds' test tosses $n$ coins, the walk of @thm:bppr-walk tosses more than $n^4$. How many of them are needed? [[derandomization|**Derandomization**]] is the attempt to replace the coins of a machine by a deterministic computation, without much loss of time. When there are few coins, this is easy.

::: proposition prop:bppr-log-coins (A machine with few coins) {lean="none: Mathlib has no machines that toss coins"}
Let $c \geq 1$ be an integer. Let $A$ be a set in $\mathrm{BPP}$, or in $\mathrm{PP}$, that has a machine as in @def:bppr-classes which tosses at most $c \log n + c$ coins on each path, on inputs of length $n \geq 1$. Then $A \in \mathrm{P}$.
:::

::: proof
A step of the machine $M$ tosses a coin if $\delta_0 \neq \delta_1$ there. Let $L$ be the largest integer that is at most $c \log n + c$. A deterministic machine goes through all words $w \in \{0, 1\}^L$. For each $w$ it runs $M$ on $x$ and uses the next letter of $w$ at each step that tosses a coin. It counts the words $w$ for which $M$ accepts.

A path with $j$ coins has the probability $2^{-j}$, and it is the path of exactly $2^{L - j}$ words $w$. So the count divided by $2^L$ is the probability that $M$ accepts $x$. The machine accepts if this is more than $\frac12$. There are at most $2^c n^c$ words, and each run takes polynomial time.
:::

So it is enough to use few coins. A machine that needs a long word $r$ can take it from a short random word, the *seed*, if the long word is still good enough for the machine.

::: example ex:bppr-few-coins (Freivalds' test with few coins)
Let $2^\tau$ be the power of two with $2n \leq 2^\tau < 4n$. Choose one number $a$ from $\{0, \dots, 2^\tau - 1\}$ with $\tau$ coins, and test with $r = (1, a, a^2, \dots, a^{n - 1})$. If $D = AB - C$ has a row that is not $0$, then the entry of $Dr$ for this row is a nonzero polynomial in $a$ of degree at most $n - 1$. It has at most $n - 1$ zeros. So the test misses the error with probability less than $\frac12$.

For $n = 1000$ these are $11$ coins in place of $1000$. The price is that the powers of $a$ have many digits.
:::

Here the seed works because we know what the test does with $r$. For all of $\mathrm{BPP}$ we first fix a polynomial $q$ that bounds the clock of the machine. We want a function that stretches seeds of length $O(\log n)$ to words of length $q(n)$ in polynomial time. *No* machine with the clock $q$ should see the difference to random words. The function may need more time than $q$: a machine with enough time can go through all seeds, and it sees the difference. Suppose that the probability of acceptance changes by at most $\frac{1}{10}$ on each input. Then an error of $\frac13$ becomes at most $\frac13 + \frac1{10} < \frac12$. So the machine with the short seeds still accepts exactly the words of the set with probability more than $\frac12$, and @prop:bppr-log-coins applies in the form for $\mathrm{PP}$. Such a function is called a *pseudorandom generator*. Chapter 6 defines the circuits that must not see the difference, and it shows which hard functions give a generator. The result suggests that $\mathrm{BPP} = \mathrm{P}$.

## Why a proof is hard

One could hope for a proof that $\mathrm{BPP} = \mathrm{P}$ which needs no hard functions. V. Kabanets and R. Impagliazzo showed that this cannot be [@kabanetsimpagliazzo2004, Theorem 4.1]. Even for the one problem $\mathrm{PIT}$, a fast algorithm gives a lower bound for circuits.

We state their theorem in words. A set *has circuits of polynomial size* if for each $n$ a circuit with "and", "or" and "not" gates decides it for the inputs of length $n$. The size of this circuit must be polynomial in $n$. Chapter 6 calls the class of these sets $\mathrm{P/poly}$. The *permanent* of an $n \times n$ matrix is the sum $\sum_\pi x_{1 \pi(1)} \cdots x_{n \pi(n)}$ over all permutations $\pi$. It is the determinant without signs. The third condition speaks of $\mathrm{PIT}$ as in @def:bppr-pit, for circuits over the integers without divisions.

::: theorem thm:bppr-kabanets-impagliazzo (Kabanets and Impagliazzo) {lean="none: stated only; Mathlib has neither the classes nor the circuits"}
At least one of the following three statements is false.

1. Each set in $\mathrm{NEXP}$ has circuits of polynomial size.
2. For each $n$ the permanent of $n \times n$ matrices has an arithmetic circuit over $\mathbb{Q}$ of size polynomial in $n$, where divisions are allowed.
3. $\mathrm{PIT} \in \mathrm{NTIME}(2^{n^\varepsilon})$ for each $\varepsilon > 0$.
:::

We do not prove this. If $\mathrm{BPP} = \mathrm{P}$, then $\mathrm{PIT} \in \mathrm{P}$ by @thm:bppr-pit, so statement 3 is true. Then statement 1 or statement 2 is false. So a proof of $\mathrm{BPP} = \mathrm{P}$ is also a proof that some set in $\mathrm{NEXP}$ has no small circuits, or that the permanent has none. Lower bounds of this kind have been hard to find for decades.

In a manuscript of 24 November 2026, OpenAI claims a lower bound for arithmetic circuits of the permanent that is larger than each polynomial, over each field whose characteristic is not $2$ [@openai2026ap]. On 25 December 2026 this claim had not been refereed. If it is right, then statement 2 is false, and the theorem no longer stands in the way of a proof.

## What is open

On 25 December 2026 these questions were open.

- Is $\mathrm{BPP} = \mathrm{P}$? It was not even known if $\mathrm{BPP} \neq \mathrm{NEXP}$.
- Is $\mathrm{BPP} \subseteq \mathrm{NP}$? By @thm:bppr-sigma-two the answer is yes if $\mathrm{P} = \mathrm{NP}$.
- Is $\mathrm{NP} \subseteq \mathrm{BPP}$? Then $\mathrm{NP} = \mathrm{RP}$ (@exr:bppr-np-in-bpp).
- Does $\mathrm{BPP}$ have a complete set under $\leq_p$?

Most experts expect that coins save only a polynomial factor in the time: the answer to the first two questions is yes, and to the third it is no.

::: check chk:bppr-coins
1. A machine for $A \in \mathrm{RP}$ tosses at most $3 \log n$ coins. How many runs does the deterministic machine of @prop:bppr-log-coins need?
2. A machine tosses $(\log n)^2$ coins and needs time $n^2$. Which bound for the time of a deterministic machine do you get?
3. Suppose that $\mathrm{PIT} \in \mathrm{P}$ is proved. Does $\mathrm{BPP} = \mathrm{P}$ follow?
:::
