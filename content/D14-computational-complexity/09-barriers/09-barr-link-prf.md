---
title: "Link: pseudorandom functions"
---

This section is for the readers of C9 Cryptography. The later chapters do not depend on it.

## From a generator to a family {#sec:barr-link-ggm link=C9}

@thm:barr-razborov-rudich assumes a family of functions with a key. C9 builds such families from generators. A generator $G$ doubles a seed of $\lambda$ bits, and the GGM tree walks from the key down to a leaf, one bit of the input at each level (@alg:owfn-ggm). Take $\lambda = k$, inputs of $k$ bits, and the first bit of the leaf as the value. Then one value costs $k$ runs of $G$. If $G$ runs in polynomial time, @thm:ckts-from-machines gives circuits of polynomial size for $F_k$, so the family is in $\mathrm{P/poly}$.

The security is another matter. In C9 an adversary is efficient and its advantage must be negligible (@def:owfn-prf). @def:barr-family asks for more: tests of size $2^{k^\varepsilon}$, and an advantage below $2^{-k^\varepsilon}$. The exact form of @thm:owfn-ggm gives this from a generator that is as strong. Suppose that no circuit of size $2^{k^\delta}$ has an advantage of $2^{-k^\delta}$ against $G$, for all large $k$. Let a test $C$ of size $S = 2^{k^\varepsilon}$ have the advantage $a \geq 2^{-k^\varepsilon}$. It asks at most $q \leq S$ questions. The distinguisher of the proof has the advantage $a / (qk) \geq 2^{-2k^\varepsilon} / k$. It draws random words, but one choice of them is at least as good as the mean, and we put this choice into the circuit as constants. Its size is $S$ plus $qk$ copies of a circuit for $G$, so $2^{k^\varepsilon}$ times a polynomial in $k$. For $\varepsilon < \delta / 2$ and large $k$ both numbers contradict the assumption on $G$. So the family is pseudorandom against circuits of size $2^{k^\varepsilon}$.

The step from a one-way function to a generator is also in C9 (@prop:owfn-hill). It loses more in the size, but a power $k^\varepsilon$ in the exponent survives. Razborov and Rudich start from a generator, as we do here [@razborovrudich1997].

::: check chk:barr-link-prf
1. Why does the family use only the first bit of a leaf? What would change in @def:barr-family with all $k$ bits?
2. The proof of @thm:owfn-ggm uses random words. Why may a circuit use fixed words in their place?
:::
