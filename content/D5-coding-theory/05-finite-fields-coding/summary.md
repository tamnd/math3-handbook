---
title: Summary
---

- A polynomial of degree $m$ over $\mathbb{F}_q$ is primitive when the class of $x$ generates $\mathbb{F}_{q^m}^\times$. There are $\varphi(q^m - 1)/m$ of them. Their registers have the longest period, $q^m - 1$.
- With a generator, products are sums of logarithms, and Zech logarithms give the sums.
- For $\gcd(n, q) = 1$, $x^n - 1$ has one irreducible factor over $\mathbb{F}_q$ for each cyclotomic coset of $q$ modulo $n$. The size of the coset is the degree.
- Each linear map from $\mathbb{F}_{q^m}$ to $\mathbb{F}_q$ is $x \mapsto \operatorname{Tr}(ax)$ for exactly one $a$.
- The transform $V_j = v(\alpha^j)$ is invertible and changes convolutions to products. For words over $\mathbb{F}_q$, $V_{qj} = V_j^q$.
- In Euclid's algorithm for $a$ and $b$ with $\deg a \ge \deg b$, $\deg t_i + \deg r_{i-1} = \deg a$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Z(i)$ | the Zech logarithm of $i$ | @sec:ffc-primitive |
| $K_s$ | the cyclotomic coset of $q$ modulo $n$ that contains $s$ | @sec:ffc-cyclotomic |
| $V_j$ | the entry $j$ of the Fourier transform $V$ of a word $v$ over a finite field, $V_j = v(\alpha^j)$ | @sec:ffc-fourier |
