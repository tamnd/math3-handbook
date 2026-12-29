---
title: Exercises
---

::: exercise exr:fing-freivalds-two {level=1}
Let $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ and $C = \begin{pmatrix} 2 & 3 \\ 4 & 6 \end{pmatrix}$. Run the test of @alg:fing-freivalds with all four vectors $r \in \{0, 1\}^2$. For which $r$ does it reject? Compare the share of rejecting vectors with @thm:fing-freivalds.
:::

::: exercise exr:fing-freivalds-sharp {level=1}
Let $AB$ and $C$ differ in exactly one entry. Show that the test of @alg:fing-freivalds, with $r$ uniform in $\{0, 1\}^n$, accepts with probability exactly $\frac{1}{2}$. So the bound of @thm:fing-freivalds cannot be improved for vectors with entries $0$ and $1$.
:::

::: exercise exr:fing-ten-seven {level=1}
Compute the fingerprint of the string $10110$ at the point $3$ modulo $7$ by Horner's rule, as in the code of @sec:fing-fingerprints. Find one other string of $5$ bits with the same fingerprint at this point.
:::

::: exercise exr:fing-edmonds-c6 {level=1}
Let $G$ be the cycle of length $6$ with the edges $u_1 v_1$, $u_1 v_3$, $u_2 v_1$, $u_2 v_2$, $u_3 v_2$, $u_3 v_3$. Write its Edmonds matrix and $\det E(G)$. Is the determinant at all values $1$ also nonzero? Explain why this does not contradict @pit:fing-all-ones.
:::

::: exercise exr:fing-fooling-le {level=1}
Let $\mathrm{LE}(x, y) = 1$ if $x \le y$ as numbers written with $3$ bits, and $0$ otherwise. Find a fooling set of $8$ pairs for $\mathrm{LE}$, in the sense of the proof of @prop:fing-equality-lower. Conclude that every deterministic protocol for $\mathrm{LE}$ on $3$ bits costs at least $4$ bits.
:::

::: exercise exr:fing-freivalds-k {level=2}
Let $A$, $B$ and $C$ have integer entries, and change @alg:fing-freivalds so that each $r_j$ is uniform in $\{1, \dots, k\}$. Show that the test accepts a wrong $C$ with probability at most $\frac{1}{k}$.
:::

::: exercise exr:fing-multisets {level=2}
Alice has a list $a_1, \dots, a_n$ and Bob has a list $b_1, \dots, b_n$ of numbers from $\{1, \dots, U\}$. They want to know whether the two lists are the same up to order. Let $p > U$ be a prime, and compare $\prod_i (r - a_i)$ and $\prod_i (r - b_i)$ modulo $p$ for a random $r \in \mathbb{F}_p$. Show that the test never errs when the lists agree up to order, and that otherwise it errs with probability at most $(n - 1)/p$.
:::

::: exercise exr:fing-double-exponent {level=2}

1. Give a circuit of size $s$ in one variable whose polynomial has degree exactly $2^{s-1}$.
2. Give a circuit of size $s \ge 2$ without variables whose value is $2^{2^{s-2}}$. How many bits does this number have?
3. Compute the value of your circuit of part 2 for $s = 6$ modulo $7$, gate by gate.
:::

::: exercise exr:fing-singletons {level=2}
Let $\mathcal{F}$ be the family of the $m \ge 2$ sets $\{1\}, \dots, \{m\}$, with weights uniform in $\{1, \dots, N\}$ and $N \ge m$.

1. Show that the least weight is taken by one element only with probability $\frac{m}{N^m} \sum_{k=1}^{N-1} k^{m-1}$.
2. Use the convexity of $x \mapsto x^{m-1}$ to show that this probability lies between $1 - \frac{m}{2N}$ and $\bigl(1 - \frac{1}{2N}\bigr)^m$.
3. Show that the probability of a tie lies between $\frac{3m}{8N}$ and $\frac{m}{2N}$. Compare with @thm:fing-isolation.
:::

::: exercise exr:fing-mvv-exercise {level=2}
Take $K_{3,3}$ with the weights $w = \begin{pmatrix} 1 & 2 & 3 \\ 3 & 1 & 2 \\ 2 & 3 & 1 \end{pmatrix}$. Find the weights of the six perfect matchings, $\det B$ and $W$. Compute the nine minors, and run line 5 of @alg:fing-mvv. Does it find the matching of minimum weight?
:::

::: exercise exr:fing-compute {level=2 compute=true}
Write a program that counts the weight vectors $w \in \{1, \dots, N\}^9$ for which $K_{3,3}$ has exactly one perfect matching of minimum weight, for $N = 9$, $18$ and $36$. Give the exact shares and compare them with the bound $1 - 9/N$ of @thm:fing-isolation. A loop over all $N^9$ vectors is too slow for $N = 36$; find a shortcut.
:::

::: exercise exr:fing-three-matrices {level=2}
Give a test in the style of @alg:fing-freivalds that checks $ABC = D$ for $n \times n$ matrices in $O(n^2)$ steps. Prove that it accepts a wrong $D$ with probability at most $\frac{1}{2}$.
:::

::: exercise exr:fing-tutte-mvv {level=3}
Let $G$ be a graph with the vertices $1, \dots, n$ and positive integer weights $w(ij)$ on its edges, with exactly one perfect matching $M$ of minimum weight $W$. Let $B$ be the Tutte matrix of $G$ with $2^{w(ij)}$ in place of $x_{ij}$. Show that $2^{2W}$ is the largest power of $2$ that divides $\det B$. Use these steps.

1. A permutation $\sigma$ gives a nonzero term in @eq:det-formula only if each of its cycles follows edges of $G$. A cycle of length $2$ uses one edge twice.
2. Let $\sigma$ have a cycle of odd length, and reverse the first such cycle, in the order of its least vertex. Show that this gives a permutation with the same sign and the opposite product. So these terms cancel in pairs.
3. A permutation with only cycles of even length splits into two perfect matchings $M_1$ and $M_2$, and its term is $\pm 2^{w(M_1) + w(M_2)}$.
4. Only the permutation of the $2$-cycles of $M$ gives the exponent $2W$.
:::

::: exercise exr:fing-less-equal {level=3}
Alice has a number $x$ and Bob has a number $y$, both with $n \ge 2$ bits. Give a randomized protocol that decides whether $x \le y$ with $O(\log^2 n)$ bits and error at most $\frac{1}{3}$. Hint: find the longest common prefix by binary search, and test each prefix with a fingerprint modulo a prime $p$ with $n^3 < p \le 2n^3$. Give the number of rounds and bits for $n = 10^6$.
:::

::: exercise exr:fing-private-coins {level=3}
In a protocol with private coins, Alice and Bob each have their own random bits, and the other one cannot see them. Let such a protocol compute $\mathrm{EQ}$ on $n$ bits with cost $c$ and error at most $\frac{1}{3}$ on every input. Show that $c \ge \frac{1}{2} \log_2 n$ for $n \ge 256$. Use these steps.

1. For a leaf $\ell$, the probability that the run on $(x, y)$ ends at $\ell$ is $a_\ell(x) \, b_\ell(y)$, where $a_\ell$ depends only on Alice's coins and $b_\ell$ only on Bob's coins.
2. The tree has $L \le 2^c$ leaves. Round each $a_\ell(x)$ to the nearest multiple of $\frac{1}{6L}$. If $x \ne x'$ give the same rounded vector, show that the run on $(x, x')$ outputs $1$ with probability at least $\frac{1}{2}$.
3. Conclude that $2^n \le (6L + 1)^L$, then that $n \le 2^c (c + 3)$, and finish.
:::

::: exercise exr:fing-lovasz-rank {level=4}
Let $G$ be a bipartite graph with $n$ vertices on each side and the largest matching size $\nu(G)$. Show that the rank of $E(G)$ over the field of rational functions in the $x_{ij}$ is $\nu(G)$, and turn this into a randomized algorithm for a largest matching. Use these steps.

1. If a $k \times k$ minor of $E(G)$ is not the zero polynomial, then $G$ has a matching of size $k$.
2. A matching of size $\nu(G)$ gives a $\nu(G) \times \nu(G)$ minor that is not the zero polynomial.
3. With random values from $\mathbb{F}_p$, the rank of the matrix is never larger than $\nu(G)$, and it is $\nu(G)$ with probability at least $1 - \nu(G)/p$.
4. Find the rows and columns of a nonsingular $\nu(G) \times \nu(G)$ submatrix. Use them and the test of @sec:fing-matching-test to find a largest matching with polynomially many determinants.

Compare with @thm:gmx-lovasz-rank, which states the same fact for the Tutte matrix of any graph.
:::

::: exercise exr:fing-lean {level=2 lean=true}
Prove in Lean the counting fact behind @thm:fing-freivalds: over `ZMod 2`, a nonzero vector $d$ of length $n$ has a dot product $0$ with exactly $2^{n-1}$ vectors $r$.

```lean
import Mathlib

open Finset

theorem card_dot_zero (n : ℕ) (d : Fin n → ZMod 2) (hd : d ≠ 0) :
    (univ.filter (fun r : Fin n → ZMod 2 => d ⬝ᵥ r = 0)).card = 2 ^ (n - 1) := by
  sorry
```
:::

## Talk about it

- A friend says that a test that can err is no proof. When is a test with error below $2^{-60}$ more trustworthy than a long computation without random bits? Think of the error rate of the hardware.
- Freivalds' test, the fingerprint test and the matching test all evaluate one polynomial at one random point. For each, name the polynomial, its degree, its variables and the set of points.
- *Teach it.* Explain the isolation lemma at a blackboard in ten minutes. Start with the threshold of one element, and say why the bound does not depend on the size of the family.
- Project: run @alg:fing-mvv on random bipartite graphs with $N = m$, $2m$ and $4m$, and with seeds. Record the share of runs that find a matching, and compare it with $1 - m/N$.
