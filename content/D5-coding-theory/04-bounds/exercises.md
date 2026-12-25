---
title: Exercises
---

::: exercise exr:cbd-singleton-743 {level=1}
Compare the $[7, 4, 3]$ code with the Singleton bound. What is the largest $d$ that the bound allows for $n = 7$ and $k = 4$? Show that no binary linear code reaches it.
:::

::: exercise exr:cbd-hamming-ten {level=1}
Compute the Hamming bounds for $A_2(10, 5)$, $A_2(11, 6)$ and $A_3(10, 5)$. Which of the first two is the better bound for $A_2(10, 5)$?
:::

::: exercise exr:cbd-plotkin-eight {level=1}
Compute the Plotkin bound for $A_2(8, 5)$. Improve it by a change of length, and find a code that meets the new bound.
:::

::: exercise exr:cbd-exact-distance {level=2}
Let $1 \le d \le n$. Prove that there is a code of length $n$ over $q$ letters with $A_q(n, d)$ words and minimum distance exactly $d$.
:::

::: exercise exr:cbd-singleton {level=2}
Prove @thm:cbd-singleton again from @lem:cbd-change-length. For linear codes give a third proof with a check matrix.
:::

::: exercise exr:cbd-hamming {level=2}
Prove that equality holds in the Hamming bound for a code $C$ exactly when every word has distance at most $t$ from exactly one codeword. Prove that such a code with at least two words has minimum distance $2t + 1$, so a perfect code never has an even minimum distance.
:::

::: exercise exr:cbd-mds-dual {level=2}
Prove @prop:cbd-mds-dual without matrices. Suppose that $C^{\perp}$ contains a nonzero word of weight at most $k$, and use an information set of $C$ that contains its support.
:::

::: exercise exr:cbd-binary-mds {level=2}
Let $3 \le d \le n - 1$. Prove that $A_2(n, d) \le 2^{n - d}$, so no binary code meets the Singleton bound here, linear or not. Start with three words of length $d + 1$.
:::

::: exercise exr:cbd-plotkin-even {level=2}
Let $d \le n < 2d$. Prove that $A_2(n, d) \le 2 \lfloor d/(2d - n) \rfloor$. For an odd number $M$ of words, use that a column separates at most $(M^2 - 1)/4$ pairs. Find $A_2(7, 5)$ and $A_2(8, 6)$.
:::

::: exercise exr:cbd-clique {level=2 compute=true}
Compute $A_2(n, 3)$ for $3 \le n \le 7$ with `LargestCode` from `examples/D5/bounds`. Compare the values with the bounds of Singleton, Hamming and Plotkin. Then prove all five upper bounds by hand with $A_2(n, 3) = A_2(n + 1, 4)$, @exr:cbd-plotkin-even and @prop:cbd-plotkin-2d.
:::

::: exercise exr:cbd-lean-singleton {level=2 lean=true}
State and prove the Singleton bound in Lean 4 with Mathlib. Use `Fin q` as the alphabet and `hammingDist`, and apply `Fintype.card_le_of_injective` to the map that keeps the first $n - d + 1$ coordinates.
:::

::: exercise exr:cbd-plotkin {level=3}
Let $C$ be a code with $M \ge 2$ words, with all distances at least $d > \theta n$ and with $M = d/(d - \theta n)$. Prove that any two different words have distance exactly $d$, and that in each coordinate every letter occurs in exactly $M/q$ codewords.
:::

::: exercise exr:cbd-varshamov {level=3}
Let $d \ge 4$ be even, $d \le n$ and $1 \le k \le n - 2$. Prove that a binary $[n, k]$ code with minimum distance at least $d$ exists if $V_2(n - 2, d - 3) < 2^{n - 1 - k}$. Show that this condition is weaker than @eq:cbd-varshamov, and compare the two for $n = 8$, $k = 4$, $d = 4$.
:::

::: exercise exr:cbd-random-linear {level=3}
Let $G$ be a uniformly random $k \times n$ matrix over $\mathbb{F}_q$ and $1 \le d_0 \le n$. Bound the probability that some $m \ne 0$ has $\operatorname{wt}(mG) < d_0$. Deduce that an $[n, k]_q$ code with minimum distance at least $d_0$ exists if $(q^k - 1) V_q(n, d_0 - 1) < q^n$. Is this condition weaker or stronger than the one in @prop:cbd-random-linear?
:::

::: exercise exr:cbd-asymptotic {level=3}
Prove @eq:cbd-large-q for $0 < \delta < 1$ and every $q > 1/(1 - \delta)$, and find $\lim_{q \to \infty} \alpha_q(\delta)$. Prove also that $\alpha_q(\delta) = 0$ for $\theta \le \delta < 1$.
:::

::: exercise exr:cbd-singleton-paper {level=4 source=singleton1964}
Let $C$ be a code of length $n$ over $q$ letters with $q^k$ words and minimum distance $n - k + 1$, linear or not.

1. Prove that in any $k$ positions each word of length $k$ occurs in exactly one codeword.
2. Prove that $n \le q + 1$ if $k = 2$, and $n \le q + k - 1$ if $k \ge 2$.
3. Let $C$ be linear over $\mathbb{F}_q$, and let $d = n - k + 1$. Prove that $C$ has exactly $\binom{n}{d} (q - 1)$ words of weight $d$. Check this for the tetracode.
:::
