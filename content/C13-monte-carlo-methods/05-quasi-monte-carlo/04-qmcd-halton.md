---
title: Van der Corput and Halton
---

The first sequence with discrepancy of order $(\log n)/n$ comes from a trick with digits: write $i$ in base $b$ and mirror its digits at the point. Each new point then falls into the largest gap that the earlier points left.

::: definition def:qmcd-radical-inverse (Radical inverse) {lean="none: defined in the Lean exercise of this chapter from Nat.digits; not in Mathlib"}
Let $b \ge 2$, and let $i = \sum_{k \ge 0} a_k b^k$ with digits $a_k \in \{0, \dots, b - 1\}$, only finitely many of them nonzero. The **radical inverse** of $i$ in base $b$ is

$$ \varphi_b(i) = \sum_{k \ge 0} a_k b^{-k-1} . $$
:::

For example $6 = 110_2$, so $\varphi_2(6) = 0.011_2 = 3/8$. The sum is finite, and it is at most $\sum_k (b - 1) b^{-k-1} < 1$, so $\varphi_b(i) \in [0, 1)$. Different $i$ have different digit strings, so $\varphi_b$ is injective; @exr:qmcd-lean-radical-inverse proves both facts in Lean.

::: definition def:qmcd-van-der-corput (Van der Corput sequence) {lean="none: not in Mathlib"}
The **van der Corput sequence** in base $b$ is $x_i = \varphi_b(i)$, $i = 0, 1, 2, \dots$.
:::

::: definition def:qmcd-halton (Halton sequence) {lean="none: not in Mathlib"}
Let $b_1, \dots, b_d \ge 2$ be pairwise coprime. The **Halton sequence** with these bases is $x_i = (\varphi_{b_1}(i), \dots, \varphi_{b_d}(i))$, $i = 0, 1, 2, \dots$. The usual choice is the first $d$ primes.
:::

## The first points

In base 2 the first eight points are

$$ 0, \ \tfrac{1}{2}, \ \tfrac{1}{4}, \ \tfrac{3}{4}, \ \tfrac{1}{8}, \ \tfrac{5}{8}, \ \tfrac{3}{8}, \ \tfrac{7}{8} . $$

In increasing order they are $(i - 1)/8$ for $i = 1, \dots, 8$, and each lies $1/16$ below the midpoint $(2i - 1)/16$. By @prop:qmcd-one-dimension, $D^*_8 = 1/16 + 1/16 = 1/8$. The program gives $n D^*_n$ for the first $n$ points:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $n D^*_n$ | 1 | 1 | 1.5 | 1 | 1.75 | 1.5 | 1.75 | 1 |

At $n = 2^k$ the points are the multiples of $2^{-k}$, and $n D^*_n = 1$. Between the powers of 2 the value grows a little, and the next result bounds it.

The 12 Halton points in the bases 2 and 3 are the points of @fig:qmcd-local-discrepancy:

$$ \begin{aligned} & (0, 0), \ (\tfrac{1}{2}, \tfrac{1}{3}), \ (\tfrac{1}{4}, \tfrac{2}{3}), \ (\tfrac{3}{4}, \tfrac{1}{9}), \ (\tfrac{1}{8}, \tfrac{4}{9}), \ (\tfrac{5}{8}, \tfrac{7}{9}), \\ & (\tfrac{3}{8}, \tfrac{2}{9}), \ (\tfrac{7}{8}, \tfrac{5}{9}), \ (\tfrac{1}{16}, \tfrac{8}{9}), \ (\tfrac{9}{16}, \tfrac{1}{27}), \ (\tfrac{5}{16}, \tfrac{10}{27}), \ (\tfrac{13}{16}, \tfrac{19}{27}) . \end{aligned} $$

The program gives $D^*_{12} = 0.25$ and $D_2 = 0.0917$.

## The bound in one dimension

The proof rests on one fact about digits. The points that fall into an interval of length $b^{-k}$ with endpoints on the grid $b^{-k} \mathbb{Z}$ have indices in one residue class modulo $b^k$.

::: proposition prop:qmcd-van-der-corput (Discrepancy of the van der Corput sequence) {lean="none: not in Mathlib"}
For the first $n \ge 1$ points of the van der Corput sequence in base $b$,

$$ n D^*_n \le 1 + (b - 1) \Big( \frac{\log n}{\log b} + 1 \Big) . $$

So $D^*_n \le \big( b + \frac{b-1}{\log b} \big) \frac{\log n}{n}$ for $n \ge 3$.
:::

::: proof
*Step 1.* Call $E = [c b^{-k}, (c + 1) b^{-k})$ with $k \ge 0$ and $0 \le c < b^k$ an elementary interval of level $k$. We show that $\varphi_b(i) \in E$ exactly when $i \equiv r \pmod{b^k}$ for one $r$ that depends on $E$. Let $i = \sum_l a_l b^l$. Then

$$ \varphi_b(i) = \sum_{l < k} a_l b^{-l-1} + b^{-k} \varphi_b(\lfloor i/b^k \rfloor) , $$

and the last term lies in $[0, b^{-k})$. So $\lfloor b^k \varphi_b(i) \rfloor = \sum_{l < k} a_l b^{k-1-l}$. This number depends only on $i \bmod b^k = \sum_{l < k} a_l b^l$, and it is that residue with its $k$ digits in reverse order. Reversal is a bijection of $\{0, \dots, b^k - 1\}$, so $\varphi_b(i) \in E$ exactly when $i \bmod b^k$ is the reversal $r$ of $c$. Among $0, \dots, n - 1$, a residue class modulo $M$ has $\lfloor n/M \rfloor$ or $\lceil n/M \rceil$ members. So the number of points in $E$ differs from $n \lambda(E) = n b^{-k}$ by less than $1$.

*Step 2.* Let $m = \max(1, \lceil \log n/\log b \rceil)$, so $b^m \ge n$ and $m < \log n/\log b + 1$ or $m = 1$. A number $v \in [0, 1)$ with $b^m v \in \mathbb{Z}$ has $m$ digits $v = \sum_{k=1}^m v_k b^{-k}$, and $[0, v)$ is the disjoint union of $v_k$ elementary intervals of level $k$ for $k = 1, \dots, m$, at most $(b - 1) m$ in all. For $v = 1$, $[0, 1)$ is one interval of level $0$. By Step 1, $\lvert A([0, v)) - nv \rvert \le (b - 1) m$ for all such $v$.

*Step 3.* Let $u \in [0, 1]$, $v = \lfloor b^m u \rfloor b^{-m}$ and $w = \min(1, v + b^{-m})$. Then $[0, v) \subseteq [0, u) \subseteq [0, w)$ and $w - v \le b^{-m} \le 1/n$. Step 2 applies to $v$ and to $w$, so

$$ A([0, u)) \ge A([0, v)) \ge nv - (b - 1) m \ge nu - 1 - (b - 1) m , $$

and in the same way $A([0, u)) \le nw + (b - 1)m \le nu + 1 + (b - 1) m$. So $n \lvert \delta(u) \rvert \le 1 + (b - 1) m$, and the bound on $m$ gives the first claim. For $n \ge 3$, $\log n \ge 1$, so $1 + (b - 1) \le b \log n$, which gives the second claim.
:::

The test of the program checks the bound at each $n \le 2^{12}$ in the bases 2 and 3. At $n = 10^4$, for example, $n D^*_n = 3.420$, while the bound is $15.29$. The constant is not the best one, but the order $(\log n)/n$ is what matters here. @exr:qmcd-halton-one-dim proves the sharper bound $n D^*_n \le s_b(n)$, the sum of the digits of $n$ in base $b$.

## Halton points

In $d$ dimensions the same proof works coordinate by coordinate. The new point is that a box made of elementary intervals in different bases is still hit by one residue class, because the bases are coprime.

::: theorem thm:qmcd-halton-bound (Discrepancy of the Halton sequence) {lean="none: not in Mathlib"}
For the first $n \ge 1$ points of the Halton sequence with pairwise coprime bases $b_1, \dots, b_d$,

$$ n D^*_n \le d + \prod_{j=1}^d (b_j - 1) \Big( \frac{\log n}{\log b_j} + 1 \Big) . $$
:::

::: proof
*Plan.* For a box $[0, u)$, approximate each $u_j$ from below and from above by sums of numbers $c b_j^{-k}$. Each product of elementary intervals $\prod_j [c_j b_j^{-k_j}, (c_j + 1) b_j^{-k_j})$ is hit by the indices of one residue class modulo $\prod_j b_j^{k_j}$, by the Chinese remainder theorem. So its count is off by less than $1$. Count the boxes in the approximation.

Let $m_j = \max(1, \lceil \log n/\log b_j \rceil)$, so $b_j^{m_j} \ge n$. For $u \in [0, 1]^d$ let $v_j = \lfloor b_j^{m_j} u_j \rfloor b_j^{-m_j}$ and $w_j = \min(1, v_j + b_j^{-m_j})$, and let $V = [0, v)$ and $W = [0, w)$. Then $V \subseteq [0, u) \subseteq W$.

By Step 2 of the proof of @prop:qmcd-van-der-corput, each $[0, v_j)$ is a disjoint union of at most $(b_j - 1) m_j$ elementary intervals in base $b_j$. Multiply out: $V$ is a disjoint union of at most $\Pi = \prod_j (b_j - 1) m_j$ boxes $E = \prod_j E_j$, with $E_j$ of level $k_j$. By Step 1 of that proof, $\varphi_{b_j}(i) \in E_j$ exactly when $i \equiv r_j \pmod{b_j^{k_j}}$. The moduli $b_j^{k_j}$ are pairwise coprime, so by the Chinese remainder theorem the $d$ conditions together say $i \equiv r \pmod{M}$ for one $r$, with $M = \prod_j b_j^{k_j}$. So the count of $E$ differs from $n/M = n \lambda(E)$ by less than $1$, and $\lvert A(V) - n \lambda(V) \rvert \le \Pi$. The same holds for $W$.

The volumes satisfy $\lambda(W) - \lambda(V) \le \sum_j (w_j - v_j) \le \sum_j b_j^{-m_j} \le d/n$, by the inequality $\lvert \prod_j u_j - \prod_j w_j \rvert \le \sum_j \lvert u_j - w_j \rvert$ for numbers in $[0, 1]$. So

$$ A([0, u)) \ge A(V) \ge n \lambda(V) - \Pi \ge n \lvert u \rvert_\times - d - \Pi , $$

and in the same way $A([0, u)) \le n \lvert u \rvert_\times + d + \Pi$. Last, $m_j \le \log n/\log b_j + 1$.
:::

For $d = 1$ the theorem gives the bound of @prop:qmcd-van-der-corput. For the 12 points above, it gives $12 D^*_{12} \le 31.91$, while the true value is $12 D^*_{12} = 3$. The bound is far from sharp at small $n$, but it has the right form. Halton introduced these points in 1960 [@halton1960]. Smaller constants are known, and Atanassov found bounds whose constant even decreases with $d$ [@dick2013, Section 2.12].

::: definition def:qmcd-low-discrepancy (Low-discrepancy sequence) {lean="none: not in Mathlib"}
A sequence in $[0, 1)^d$ is a **low-discrepancy sequence** when there is a constant $C$ with $D^*_n \le C (\log n)^d/n$ for all $n \ge 2$.
:::

For $n \ge 3$ the theorem gives $n D^*_n \le d (\log n)^d + \prod_j (b_j - 1)(1/\log b_j + 1) (\log n)^d$, so Halton sequences are low-discrepancy sequences. With the Koksma-Hlawka inequality, the Halton rule has the error $O((\log n)^d/n)$ for each $f$ of bounded variation, deterministically.

## When the bases are large

The constant grows like $\prod_j b_j$, and the $d$-th prime is about $d \log d$. The bound says nothing useful in dimension 20 until $n$ is astronomically large. The points show why. For $i < 47$ the coordinates in the bases 47 and 53 are $i/47$ and $i/53$, so the first 47 points of this projection lie on a line through $0$. @fig:qmcd-halton-projections shows 256 points: in the bases 2 and 3 the program gives $D^*_{256} = 0.0188$, and in the bases 47 and 53 it gives $0.0891$.

::: figure fig:qmcd-halton-projections {fig=c13-qmcd-halton-projections width=0.85}
The first 256 Halton points projected on two coordinates. Left: the bases 2 and 3. Right: the bases 47 and 53, the 15th and 16th primes, where the points lie on a few lines.
:::

::: pitfall pit:qmcd-halton-high-bases (Halton points in high dimension)
In high dimension the first points of a Halton sequence lie on lines in many two-dimensional projections. If the integrand depends mostly on two such coordinates, a run with a few thousand points can be worse than Monte Carlo. Skip the first points, permute the digits, or use the nets and lattices of the next sections.
:::

::: check chk:qmcd-halton

1. Compute $\varphi_3(5)$ and $\varphi_2(12)$.
2. Why must the bases of a Halton sequence be coprime? What goes wrong for the bases 2 and 4?
3. For which $n$ does the van der Corput sequence in base 2 have $n D^*_n = 1$?
:::
