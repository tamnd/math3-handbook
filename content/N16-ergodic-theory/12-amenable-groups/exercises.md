---
title: Exercises
---

::: exercise exr:flr-intervals {level=1}
Prove that the intervals $[0, n)$ and the intervals $[n^2, n^2 + n]$ for $n \ge 1$ are two Følner sequences of $\mathbb{Z}$.
:::

::: exercise exr:flr-finite {level=1}
Let $\Gamma$ be a finite group. Find all invariant means on $\Gamma$.
:::

::: exercise exr:flr-sphere {level=1}
How many elements of the free group on $a$ and $b$ have exactly $n$ letters? Compute the size of the ball $B_n$ from this.
:::

::: exercise exr:flr-diagonal {level=1}
What share of the square $[0, n)^2$ does the step $(1, 1)$ change?
:::

::: exercise exr:flr-not-tempered {level=2}
Prove that the intervals $F_n = [n^2, n^2 + n]$ are not a tempered sequence.
:::

::: exercise exr:flr-tempered-subsequence {level=2}
Prove that each Følner sequence has a tempered subsequence.
:::

::: exercise exr:flr-subexponential {level=2}
Let $S$ be a finite set that generates $\Gamma$ and contains the inverse of each of its elements, and let $B_n$ be its balls. Suppose that for each $c > 1$ we have $\lvert B_n \rvert \le c^n$ for all large $n$. Prove that a subsequence of the balls is a Følner sequence.
:::

::: exercise exr:flr-translates {level=2}
Let $(F_n)$ be a Følner sequence, and let $g_1, g_2, \dots$ be any elements of $\Gamma$. Prove that $(F_ng_n)$ is a Følner sequence.
:::

::: exercise exr:flr-two-rotations {level=2}
Let $T_{(i,j)}x = x + i\alpha + j\beta$ on the circle $\mathbb{T}$ with Lebesgue measure. Prove that this action of $\mathbb{Z}^2$ is ergodic exactly if $\alpha$ or $\beta$ is irrational.
:::

::: exercise exr:flr-lamplighter {level=3}
Let $B_n$ be the balls of the lamplighter group for the list $t, t^{-1}, a$. Prove that $\lvert B_{2n} \rvert \ge 2^n$, and that the balls are not a Følner sequence.
:::

::: exercise exr:flr-sl2 {level=3}
Prove that $\mathrm{SL}_2(\mathbb{Z})$ is not amenable. Hint: let $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$. What do the powers of $A$ do to the vectors with $\lvert x \rvert < \lvert y \rvert$?
:::

::: exercise exr:flr-heisenberg {level=3}
Let $\Gamma$ be the group of the upper triangular $3 \times 3$ integer matrices with $1$ on the diagonal. Write $(x, y, z)$ for the one with first row $1, x, z$ and second row $0, 1, y$. Find boxes $0 \le x, y < n$, $0 \le z < h_n$ that are a Følner sequence, and compute the shares for three generators.
:::

::: exercise exr:flr-ledrappier-patterns {level=3}
Prove that the points of Ledrappier's system have exactly $2^{2n-1}$ patterns on the square $[0, n)^2$, each with the same probability. Let $\zeta$ be a finite partition of $X$, and let $\zeta^F$ be the join of the $T_u^{-1}\zeta$ with $u \in F$. Prove that $\frac{1}{n^2} H(\zeta^{[0, n)^2}) \to 0$.
:::

::: exercise exr:flr-uniform {level=3}
Let the amenable group $\Gamma$ act by homeomorphisms on the compact metric space $X$, and suppose that there is only one invariant probability measure $\mu$. Prove for each Følner sequence and each $f \in C(X)$ that $A_{F_n}f \to \int f \, d\mu$ uniformly on $X$.
:::

::: exercise exr:flr-lindenstrauss {level=4 source=lindenstrauss2001}
Let $(F_n)$ be a Følner sequence of $\Gamma$. We say that the weak bound holds if there is a $C$ with $\mu\{ \sup_n A_{F_n}\lvert f \rvert > \lambda \} \le \frac C\lambda \lVert f \rVert_1$ for each action of $\Gamma$ that keeps a probability measure $\mu$, each $f \in L^1(\mu)$ and each $\lambda > 0$.

1. Prove the weak bound if $F_1 \subseteq F_2 \subseteq \cdots$ and $\lvert F_n^{-1}F_n \rvert \le C \lvert F_n \rvert$ for all $n$.
2. Prove @thm:flr-lindenstrauss for each sequence for which the weak bound holds.
:::

::: exercise exr:flr-intermediate {level=4 source=grigorchuk1985}
Let $a$ change the first letter of each finite word in $0$ and $1$. Define $b, c, d$ by $b(0w) = c(0w) = 0a(w)$, $d(0w) = 0w$, $b(1w) = 1c(w)$, $c(1w) = 1d(w)$ and $d(1w) = 1b(w)$. All four keep the empty word. Let $G$ be the group that they generate, with the balls $B_n$. Let $H$ be the subgroup of the elements that keep the first letter of each word. For $g \in H$ we write $g(0w) = 0g_0(w)$ and $g(1w) = 1g_1(w)$.

1. Prove $a^2 = b^2 = c^2 = d^2 = 1$ and $bc = d$, $cd = b$, $db = c$. Prove that $g \mapsto (g_0, g_1)$ is an injective homomorphism from $H$ to $G \times G$, and compute it for $b, c, d, aba, aca, ada$.
2. Let $0 < \eta < 1$ and $\eta^3 + \eta^2 + \eta = 2$. Give the letters $a, b, c, d$ the weights $1 - \eta^3, \eta^3, 1 - \eta^2, 1 - \eta$, and let $\lVert g \rVert$ be the least weight of a word for $g$. Prove $\lVert g_0 \rVert + \lVert g_1 \rVert \le \eta (\lVert g \rVert + 1 - \eta^3)$ for $g \in H$. Deduce that $\lvert B_n \rvert$ grows more slowly than each exponential.
3. Prove that $\lvert B_n \rvert$ grows faster than each power of $n$. Hint: let $N$ be the smallest normal subgroup that contains $b$. Its index is at most $8$, and the image of $H$ contains $N \times N$.
:::

::: exercise exr:flr-shares {level=2 compute=true}
Compute the sizes and the shares of the balls of the lamplighter group for the list $t, t^{-1}, a$ and the radii up to $12$.
:::

::: exercise exr:flr-lean {level=2 lean=true}
Let $n \ge 1$ and $F = [0, n) \subset \mathbb{Z}$. State and prove in Lean that $\lvert (F + 1) \triangle F \rvert / \lvert F \rvert = \frac2n$.
:::

## Talk about it

The balls of the lamplighter group are not a Følner sequence. Does it follow that the group is not amenable? In another group the share for the ball of radius $1000$ is $0.01$. Does it follow that this group is amenable?
