---
title: Exercises
---

::: exercise exr:macw-repetition {level=1}
Find the weight enumerators of the repetition code of length 3 over $\mathbb{F}_2$ and over $\mathbb{F}_3$. Compute those of the dual codes with @thm:macw-identity, and check the binary one by a list.
:::

::: exercise exr:macw-even-four {level=1}
Compute the probability of an undetected error for the binary code of all words of even weight of length 4. What is it at $p = 1/2$?
:::

::: exercise exr:macw-k2 {level=1}
Let $n = 4$ and $q = 2$. Compute $K_2(i)$ for $i = 0, \dots, 4$. Use it to count the words of weight 2 in the dual of $\{0000, 1111\}$.
:::

::: exercise exr:macw-undetected-dual {level=2}
Let $C$ be a binary linear code of length $n$, and let $(A'_i)$ be the weight distribution of $C^{\perp}$. Prove that $P_{\mathrm{ud}}(C, p) = |C^{\perp}|^{-1} \sum_i A'_i (1 - 2p)^i - (1 - p)^n$. Compute $P_{\mathrm{ud}}$ for the $[127, 120, 3]$ Hamming code and $p = 0.001$.
:::

::: exercise exr:macw-dual-sum {level=2}
Let $x \in \mathbb{F}_q$. Prove that $\sum_{a \in \mathbb{F}_q} \chi_a(x)$ is $q$ for $x = 0$ and 0 for $x \ne 0$.
:::

::: exercise exr:macw-coset {level=2}
Let $C$ be a binary linear code of length $n$, and let $b \in \mathbb{F}_2^n$. Prove that
$$ \sum_{u \in C} x^{n - \operatorname{wt}(b + u)} y^{\operatorname{wt}(b + u)} = \frac{1}{|C^{\perp}|} \sum_{v \in C^{\perp}} (-1)^{b \cdot v} (x + y)^{n - \operatorname{wt}(v)} (x - y)^{\operatorname{wt}(v)} . $$ {#eq:macw-coset}
:::

::: exercise exr:macw-symmetry {level=2}
Prove that $K_k(n) = (-1)^k \binom{n}{k}$ for every $q$, and that $K_k(n - i) = (-1)^k K_k(i)$ for $q = 2$ and $0 \le i \le n$. Deduce from @thm:macw-krawtchouk that $C^{\perp}$ has only even weights if the binary code $C$ contains $11\dots1$.
:::

::: exercise exr:macw-lean {level=2 lean=true}
In Lean 4 with Mathlib, let $\psi$ be an additive character of a finite field $F$ with values in $\mathbb{C}$, and let $\psi \ne 0$. Prove that $\sum_x \psi(x) = 0$, by `AddChar.sum_eq_zero_iff_ne_zero`.
:::

::: exercise exr:macw-mds-length {level=3}
Let $C$ be a linear MDS code over $\mathbb{F}_q$ with length $n$ and dimension $k$, where $2 \le k \le n$. Prove from the formula for $A_{d+1}$ that $d \le q$, that is, $n \le q + k - 1$. What does the dual code give?
:::

::: exercise exr:macw-constant-weight {level=3}
Let $C \ne \{0\}$ be a linear code of length $n \ge 2$ over $\mathbb{F}_q$ in which all nonzero words have the same weight $w$. Suppose that $C^{\perp}$ has minimum distance at least 3. Prove with the power moments that $|C| = (q - 1)n + 1$. Which code is $C^{\perp}$?
:::

::: exercise exr:macw-ternary {level=3}
Let $C$ be a self-dual code of length $n$ over $\mathbb{F}_3$. Its weights are divisible by 3, and $n$ is divisible by 4. Gleason also proved that $W_C = \sum_{j=0}^{m} c_j \psi^{n/4-3j} \eta^j$ with $m = \lfloor n/12 \rfloor$, $\psi = x^4 + 8xy^3$ and $\eta = y^3 (x^3 - y^3)^3$. Prove that $d \le 3 \lfloor n/12 \rfloor + 3$. Which code of Chapter 3 has equality?
:::

::: exercise exr:macw-half {level=3}
Let $q = 2$, $d \ge 1$ and $n = 2d$. Show that $\beta = 1 + K_1 + \frac{1}{d} K_2$ equals $\frac{2}{d} (X - d)(X - 2d)$. Deduce that $A_2(2d, d) \le 4d$. Name a code with equality for $d = 4$.
:::

::: exercise exr:macw-golay-punctured {level=3}
1. Prove that $\mathcal{G}_{23}^{\perp}$ consists of the words $x$ with $(x, 0) \in \mathcal{G}_{24}$. Find its weight distribution from the fact that $\mathcal{G}_{23}$ has $d = 7$.
2. Prove that $\mathcal{G}_{23}$ consists of these words and their complements. Find its weight distribution.
3. Find the weight distributions of $\mathcal{G}_{11}^{\perp}$ and $\mathcal{G}_{11}$ in a similar way.
:::

::: exercise exr:macw-lloyd {level=3}
Let $C \ne \mathbb{F}_q^n$ be a perfect linear code over $\mathbb{F}_q$ with radius $t$.

1. Prove that $L_t(\operatorname{wt}(v)) = 0$ for every nonzero $v \in C^{\perp}$. Sum $\chi(v \cdot w)$ over all $w \in \mathbb{F}_q^n$.
2. Deduce that $C^{\perp}$ has at most $t$ different nonzero weights. Show that there is no $[90, 78, 5]$ binary code.
:::

::: exercise exr:macw-compute {level=3 compute=true}
Solve the linear program for $A_2(n, d)$ with $d \in \{4, 6, 8\}$ and $d \le n \le 24$ in exact fractions, and check each certificate. Compare the results with @fig:cbd-opening for $n \le 9$, and with the upper bounds in Brouwer's table [@brouwer2026]. For which $(n, d)$ is the integer part equal to the best upper bound?
:::

::: exercise exr:macw-paper {level=4 source=macwilliams1963}
Let $C$ be an $[n, k]_q$ code with weight distributions $(A_i)$ and $(A'_i)$ of $C$ and $C^{\perp}$.

1. Let $T$ be a set of $r$ positions. Let $C_T$ be the set of the codewords of $C$ that are 0 on $T$, and $D_T$ the set of the words of $C^{\perp}$ that are 0 outside $T$. Prove that $\dim C_T = k - r + \dim D_T$.
2. Deduce, without characters, that for $0 \le r \le n$
$$ \sum_{i=0}^{n} \binom{n - i}{r} A_i = q^{k-r} \sum_{i=0}^{n} \binom{n - i}{n - r} A'_i . $$ {#eq:macw-paper}
3. Deduce @thm:macw-identity from these equations. Then find the main theorem of the paper, and translate its notation into ours.
:::
