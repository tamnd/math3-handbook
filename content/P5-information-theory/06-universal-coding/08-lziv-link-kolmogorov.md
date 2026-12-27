---
title: The shortest program in F5
---

## Mean length of the shortest program {#sec:lziv-link-shortest-program link=F5}

F5 measures one string $x$ without any law. Its number $C(x)$ is the length of the shortest input with which a fixed universal machine writes $x$. By its @thm:kolm-invariance no other machine is better by more than a constant $c_M$, which does not depend on $x$. This is a perfect universal code with one fault: F5 proves that no program computes $C(x)$. How does it compare with the codes of this chapter?

Let $X_1, X_2, \ldots$ be flips of a coin with the chance $\theta$. We show that $\frac1n \, \mathbb{E} \, C(X^n) \to h(\theta)$.

*Upper bound.* Let $M$ be the machine that reads $E(n)$, then the arithmetic code word for the estimator of @sec:lziv-kt, and writes the text. All numbers in it are fractions, so $M$ exists, and it does not contain $\theta$. By @thm:lziv-kt the mean number of bits that it reads is at most $n h(\theta) + \frac12 \log n + 3$ plus the length of $E(n)$. The invariance theorem adds $c_M$.

*Lower bound.* Give each text $x^n$ its shortest input $p$, and put $E(\lvert p \rvert + 1)$ before it. Different texts have different inputs, so these words form a prefix-free code. By @thm:srcd-entropy-bound its mean length is at least $H(X^n) = n h(\theta)$. An input is never longer than $n$ plus a constant, by @prop:kolm-upper of F5. So the words $E(\lvert p \rvert + 1)$ add at most about $\log n + 2 \log \log n$ bits.

So for coins the entropy is the mean size of the shortest program for each letter, up to terms of the size $\frac{\log n}n$. The same proof works for chains with @prop:lziv-contexts. For a single text $C(x)$ can be far smaller than all costs of this chapter. A short program writes the binary numbers from 1 to 65535 one after the other. In @sec:lziv-parsing the Lempel-Ziv code made this text longer.
