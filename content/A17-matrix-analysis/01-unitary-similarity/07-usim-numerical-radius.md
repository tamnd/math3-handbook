---
title: The numerical radius
---

The spectral radius $\rho(A)$ is the largest size of an eigenvalue, and the operator norm $\lVert A \rVert$ is the largest stretch of a unit vector. For a normal matrix they agree. For the nilpotent $N$ of @ex:usim-nilpotent-disc they are $0$ and $1$. The numerical range gives a third number, which sits between them and keeps some of the good properties of both.

## Definition and bounds

::: definition def:usim-numerical-radius (Numerical radius) {lean="none: Mathlib has no numerical range"}
The **numerical radius** of $A \in M_n$ is
$$ w(A) = \max \{ |z| : z \in W(A) \} = \max_{\lVert x \rVert = 1} |\langle x, Ax \rangle| . $$
:::

The maximum exists because $W(A)$ is compact (@prop:usim-range-basic). The eigenvalues lie in $W(A)$, so $\rho(A) \le w(A)$, and unitary similarity does not change $w(A)$. For each $z$, $|z|$ is the largest of the numbers $\operatorname{Re}(e^{-i\theta}z)$, so @prop:usim-support gives a formula that a computer can use:
$$ w(A) = \max_{z \in W(A)} \max_\theta \operatorname{Re}(e^{-i\theta}z) = \max_\theta \lambda_1(H_\theta) . $$ {#eq:usim-radius-support}
The function `Radius` of `examples/A17/numrange` takes the maximum over $m$ equally spaced angles. This lies between $w(A)\cos(\pi/m)$ and $w(A)$.

::: proposition prop:usim-radius (The numerical radius is a norm) {lean="none: Mathlib has no numerical range"}
The map $A \mapsto w(A)$ is a norm on $M_n$, and for every $A \in M_n$
$$ \tfrac12 \lVert A \rVert \le w(A) \le \lVert A \rVert . $$ {#eq:usim-radius-bounds}
The upper bound is an equality for each normal matrix, and the lower bound is an equality for $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.
:::

::: proof
Upper bound. For a unit vector $x$, the Cauchy-Schwarz inequality gives $|\langle x, Ax \rangle| \le \lVert x \rVert \lVert Ax \rVert \le \lVert A \rVert$.

Lower bound. Write $A = H + iK$ with the Hermitian matrices $H = (A + A^*)/2$ and $K = (A - A^*)/(2i)$. In the notation of @eq:usim-h-theta, $H = H_0$ and $K = H_{\pi/2}$. For a unit vector $x$, $\langle x, H_\theta x \rangle = \operatorname{Re}(e^{-i\theta}\langle x, Ax \rangle)$ lies in $[-w(A), w(A)]$. So each eigenvalue of the Hermitian matrix $H_\theta$ lies in this interval. The norm of a Hermitian matrix is the largest size of an eigenvalue (condition 6 of @thm:usim-normal-list), so $\lVert H \rVert \le w(A)$ and $\lVert K \rVert \le w(A)$. Hence $\lVert A \rVert \le \lVert H \rVert + \lVert K \rVert \le 2w(A)$.

Norm. If $w(A) = 0$, then $A = 0$ by the lower bound. Also $w(\alpha A) = |\alpha| w(A)$, and $|\langle x, (A + B)x \rangle| \le w(A) + w(B)$ for unit $x$ gives the triangle inequality.

Equality. If $A$ is normal, then $\lVert A \rVert = \rho(A) \le w(A)$ by condition 6 of @thm:usim-normal-list. For $N$, $\lVert N \rVert = 1$ and $w(N) = \tfrac12$ by @ex:usim-nilpotent-disc.
:::

The norm $w$ is not submultiplicative: $w(NN^*) = w\bigl( \operatorname{diag}(1, 0) \bigr) = 1$, but $w(N)\,w(N^*) = \tfrac14$. For the powers of one matrix the inequality holds.

## The power inequality

::: theorem thm:usim-power (The power inequality) {lean="none: Mathlib has no numerical range"}
For every $A \in M_n$ and every integer $k \ge 1$,
$$ w(A^k) \le w(A)^k . $$
:::

We give the short proof of Pearcy [@pearcy1966]. It turns $w(A) \le 1$ into a condition on the inverses of $I - zA$, and then it averages over the roots of unity.

::: lemma lem:usim-radius-resolvent (The numerical radius and inverses) {lean="none: Mathlib has no numerical range"}
Let $A \in M_n$. Then $w(A) \le 1$ if and only if, for every $z \in \mathbb{C}$ with $|z| < 1$, the matrix $I - zA$ is invertible and
$$ \operatorname{Re} \langle x, (I - zA)^{-1}x \rangle \ge 0 \quad \text{for all } x \in \mathbb{C}^n . $$
:::

::: proof
For $|z| < 1$ and $y \in \mathbb{C}^n$,
$$ \operatorname{Re} \langle y, (I - zA)y \rangle = \lVert y \rVert^2 - \operatorname{Re}\bigl( z \langle y, Ay \rangle \bigr) . $$ {#eq:usim-resolvent-form}
If $x = (I - zA)y$, then $\langle x, (I - zA)^{-1}x \rangle = \langle (I - zA)y, y \rangle$ is the conjugate of $\langle y, (I - zA)y \rangle$, so the two have the same real part.

Let $w(A) \le 1$. Then @eq:usim-resolvent-form is at least $(1 - |z|)\lVert y \rVert^2 > 0$ for $y \ne 0$. So $I - zA$ is invertible, and the real parts are $\ge 0$.

Conversely, let $y$ be a unit vector with $\langle y, Ay \rangle = re^{i\varphi}$, $r > 0$, and put $z = te^{-i\varphi}$ with $0 < t < 1$. Then @eq:usim-resolvent-form equals $1 - tr$, and by the remark it is $\ge 0$. So $tr \le 1$ for all $t < 1$, hence $r \le 1$, and $w(A) \le 1$.
:::

::: lemma lem:usim-roots-of-unity (An average over the roots of unity) {lean="none: a helper for one proof"}
Let $k \ge 1$ and $\omega = e^{2\pi i/k}$. As polynomials in $u$,
$$ \prod_{l=0}^{k-1} (1 - \omega^l u) = 1 - u^k , \qquad \frac{1}{k} \sum_{j=0}^{k-1} \prod_{l \ne j} (1 - \omega^l u) = 1 . $$
:::

::: proof
Both sides of the first identity have degree $k$, the value $1$ at $u = 0$, and the $k$ distinct roots $\omega^{-l}$. So they are equal. Fix $j$. Since $(\omega^j u)^k = u^k$, we have $1 - u^k = (1 - \omega^j u) \sum_{m=0}^{k-1} \omega^{jm}u^m$. Divide the first identity by $1 - \omega^j u$: the product over $l \ne j$ is $\sum_{m=0}^{k-1} \omega^{jm}u^m$. For $1 \le m \le k - 1$, $\omega^m \ne 1$ and $\sum_j \omega^{jm} = (1 - \omega^{mk})/(1 - \omega^m) = 0$. So the average over $j$ keeps only the term $m = 0$, which is $1$.
:::

::: proof (Proof of the power inequality)
If $A = 0$ there is nothing to prove. Otherwise put $B = A/w(A)$, so that $w(B) = 1$, and it is enough to show $w(B^k) \le 1$.

Let $|\zeta| < 1$, and choose $z$ with $z^k = \zeta$. Then $|\omega^j z| < 1$, so each $I - \omega^j zB$ is invertible by @lem:usim-radius-resolvent. Put $u = zB$ in @lem:usim-roots-of-unity; the identities stay true, because all the factors are polynomials in $B$. The first gives $\prod_l (I - \omega^l zB) = I - \zeta B^k$, so $I - \zeta B^k$ is invertible. Multiply the second by $(I - \zeta B^k)^{-1}$; by the first, each product over $l \ne j$ becomes $(I - \omega^j zB)^{-1}$:
$$ (I - \zeta B^k)^{-1} = \frac{1}{k} \sum_{j=0}^{k-1} (I - \omega^j zB)^{-1} . $$
For each $x$ and $j$, $\operatorname{Re} \langle x, (I - \omega^j zB)^{-1}x \rangle \ge 0$ by @lem:usim-radius-resolvent. So $\operatorname{Re} \langle x, (I - \zeta B^k)^{-1}x \rangle \ge 0$. This holds for every $|\zeta| < 1$, and the lemma for $B^k$ gives $w(B^k) \le 1$.
:::

The theorem has a use in numerical analysis. A scheme $u_{m+1} = Au_m$ is stable when the powers $A^k$ stay bounded. If $w(A) \le 1$, then @eq:usim-radius-bounds and the power inequality give $\lVert A^k \rVert \le 2\,w(A^k) \le 2\,w(A)^k \le 2$ for all $k \ge 1$.

::: check chk:usim-numerical-radius
1. Find $w(A)$ for $A = \operatorname{diag}(1, -2, i)$.
2. Let $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$. Find $w(A)$ with @prop:usim-ellipse and $\lVert A \rVert$ with @prop:man-norm-formulas, and compare them with @eq:usim-radius-bounds.
3. Show that $w(A^*) = w(A)$.
:::
