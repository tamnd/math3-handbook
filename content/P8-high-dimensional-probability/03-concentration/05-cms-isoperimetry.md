---
title: Isoperimetry
---

Which set of measure $\frac12$ has the smallest neighborhoods? If we know the answer, we know the concentration function. For the sphere and for Gauss space the answer is known, and the sets are as simple as possible. The two theorems of this section are stated without proof in the text. @exr:cms-two-point proves the first one.

::: theorem thm:cms-sphere-isoperimetry (Isoperimetry on the sphere) {lean="none: not in Mathlib"}
Let $n \ge 2$, let $A \subseteq S^{n-1}$ be a Borel set with $0 < \sigma_{n-1}(A) < 1$, and let $B = \{ \xi : \langle \xi, u \rangle \ge s \}$ have the same measure as $A$. Then $\sigma_{n-1}(A_t) \ge \sigma_{n-1}(B_t)$ for every $t > 0$.
:::

Here $s \in (-1, 1)$, and $B$ is a cap for $s \ge 0$ and the complement of an open cap for $s < 0$. Paul Lévy found the theorem, and Erhard Schmidt proved it in full [@schmidt1948; @levy1951]. For Gauss space the best sets are half-spaces.

::: theorem thm:cms-gauss-isoperimetry (Gaussian isoperimetric inequality) {lean="none: not in Mathlib"}
Let $A \subseteq \mathbb{R}^n$ be a Borel set with $\gamma^n(A) = \Phi(a)$ for some $a \in \mathbb{R}$. Then $\gamma^n(A_t) \ge \Phi(a + t)$ for every $t > 0$.
:::

This is the **Gaussian isoperimetric inequality** of Borell and of Sudakov and Tsirelson [@borell1975; @sudakovtsirelson1974]. For the half-space $\{ x_1 \le a \}$ it is an equality, because the neighborhood is $\{ x_1 < a + t \}$. The original proofs start from @thm:cms-sphere-isoperimetry in a very high dimension and project the sphere to $\mathbb{R}^n$ as in @thm:rvd-maxwell. @fig:cms-isoperimetry compares three sets with the measure $\frac12$.

::: figure fig:cms-isoperimetry {fig=p8-cms-isoperimetry width=1.0 panels=3}
Three sets in the plane with $\gamma^2(A) = \frac12$ (dark) and their neighborhoods $A_{1/2}$ (light). (a) The half-plane $x_1 \le 0$: $\gamma^2(A_{1/2}) = \Phi(\frac12) = 0.691$. (b) The strip $\lvert x_1 \rvert \le 0.674$: $0.760$. (c) The two half-planes $\lvert x_1 \rvert \ge 0.674$: $0.861$.
:::

The name comes from the boundary. When $t$ is small, the measure of $A_t \setminus A$ is about $t$ times a weighted length of the boundary, or a weighted area in higher dimension. So among the sets with a given measure the half-spaces have the smallest boundary. In the same way the [[isoperimetric-inequality|isoperimetric inequality]] in the plane says that a disc has the least length of the boundary for its area.

## Sets with half of the measure

::: proposition prop:cms-half-measure (Neighborhoods of large sets) {lean="none: it needs the isoperimetric theorems"}
Let $t > 0$.

1. If $A \subseteq \mathbb{R}^n$ is a Borel set with $\gamma^n(A) \ge \frac12$, then $\gamma^n(A_t) \ge \Phi(t) \ge 1 - \frac12 e^{-t^2/2}$.
2. If $n \ge 2$ and $A \subseteq S^{n-1}$ is a Borel set with $\sigma_{n-1}(A) \ge \frac12$, then $\sigma_{n-1}(A_t) \ge 1 - e^{-nt^2/4}$.
:::

::: proof
1. If $\gamma^n(A) = 1$, then $A$ is dense and $A_t = \mathbb{R}^n$. If not, $\gamma^n(A) = \Phi(a)$ with $a \ge 0$, so $\gamma^n(A_t) \ge \Phi(a + t) \ge \Phi(t)$. For the second inequality put $x = t + y$:
$$ 1 - \Phi(t) = \frac1{\sqrt{2\pi}} \int_0^\infty e^{-(t + y)^2/2} \, dy \le e^{-t^2/2} \, \frac1{\sqrt{2\pi}} \int_0^\infty e^{-y^2/2} \, dy = \frac12 e^{-t^2/2} . $$

2. For $n \ge 2$ the function $r \mapsto \sigma_{n-1}(A \cap \{ \xi_1 \le r \})$ is continuous, because the sets $\{ \xi_1 = r \}$ have the measure $0$. So $A$ contains a set with the measure exactly $\frac12$, and we may assume $\sigma_{n-1}(A) = \frac12$. By @thm:cms-sphere-isoperimetry it is enough to treat the half $B = \{ \xi_1 \le 0 \}$.

A point with $\xi_1 = \sin\varphi$ and $0 \le \varphi \le \frac\pi2$ has the angle $\varphi$ to the nearest point of $B$, so its distance to $B$ is $2 \sin\frac\varphi2$. If this distance is at least $t$, then $t \le \sqrt2$, and
$$ \xi_1 = 2 \sin\tfrac\varphi2 \cos\tfrac\varphi2 \ge t \sqrt{1 - t^2/4} . $$
Here we used that $\sin\varphi$ increases on $[0, \frac\pi2]$. So for $t \le \sqrt2$ the complement of $B_t$ is in the cap with $\varepsilon = t\sqrt{1 - t^2/4}$, and @prop:cms-cap gives
$$ 1 - \sigma_{n-1}(B_t) \le \exp\Big( -\frac{nt^2}2 \Big( 1 - \frac{t^2}4 \Big) \Big) \le e^{-nt^2/4} . $$
For $t > \sqrt2$ the complement is empty.
:::

So the concentration function of Gauss space is known: $\alpha(t) = 1 - \Phi(t)$ in every dimension, with equality for half-spaces. By @prop:cms-equivalence each $1$-Lipschitz function $f$ on $\mathbb{R}^n$ satisfies
$$ \mathbb{P}\big( f(g) \ge Mf + t \big) \le 1 - \Phi(t) \le \tfrac12 e^{-t^2/2} . $$ {#eq:cms-median-sharp}
Around the median no function deviates more than $f(x) = x_1$.

## Comparison with the rotation

@thm:cms-gauss says something about sets too. Let $\gamma^n(A) \ge \frac12$, let $f(x) = d(x, A)$, and let $e = \mathbb{E} f(g)$. On $A$ the function $f$ is $0$, so the lower tail gives $\frac12 \le \mathbb{P}(f(g) \le e - e) \le e^{-2e^2/\pi^2}$. Therefore $e \le \pi \sqrt{\frac12 \log 2} < 1.85$, and the upper tail gives
$$ 1 - \gamma^n(A_t) = \mathbb{P}(f(g) \ge t) \le \exp\Big( -\frac{2(t - 1.85)^2}{\pi^2} \Big) \qquad (t \ge 1.85) . $$ {#eq:cms-sets-from-rotation}

| $t$ | $2$ | $3$ | $4$ | $6$ | $8$ |
| --- | --- | --- | --- | --- | --- |
| $1 - \Phi(t)$, best possible | $0.023$ | $1.3 \cdot 10^{-3}$ | $3.2 \cdot 10^{-5}$ | $9.9 \cdot 10^{-10}$ | $6.2 \cdot 10^{-16}$ |
| @eq:cms-sets-from-rotation | $1.00$ | $0.76$ | $0.39$ | $0.030$ | $4.7 \cdot 10^{-4}$ |

The rotation needs one page and gives the right form, a Gaussian tail without the dimension. Isoperimetry gives the right numbers, but the proof is longer, and it needs the symmetry of the space. Most applications in this volume need only the form.

::: check chk:cms-isoperimetry
1. Compute $\gamma^1(A_t)$ for $A = \{ \lvert x \rvert \ge a \}$ with $\gamma^1(A) = \frac12$ and $t = a$.
2. What is $\sigma_{n-1}(A_t)$ for $t = \sqrt2$, a half $A = \{ \xi_1 \le 0 \}$ and $n \ge 2$?
3. Why does the bound in part 2 of the proposition have the factor $\frac14$ and not $\frac12$?
:::
