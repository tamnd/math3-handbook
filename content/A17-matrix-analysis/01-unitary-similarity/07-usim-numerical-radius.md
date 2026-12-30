---
title: The numerical radius
---

The spectral radius $\rho(A)$ is the largest size of an eigenvalue, and the operator norm $\lVert A \rVert$ is the largest stretch of a unit vector. For a normal matrix they agree. For the nilpotent $N$ of @ex:usim-nilpotent-disc they are $0$ and $1$. The numerical range gives a third number, which sits between them and keeps some of the good properties of both.

## Definition and bounds

::: definition def:usim-numerical-radius (Numerical radius) {lean="none: the numerical range of a matrix is not in Mathlib"}
The **numerical radius** of $A \in M_n$ is
$$ w(A) = \max \{ |z| : z \in W(A) \} = \max_{\lVert x \rVert = 1} |\langle x, Ax \rangle| . $$
:::

The maximum exists because $W(A)$ is compact (@prop:usim-range-basic). The eigenvalues lie in $W(A)$, so $\rho(A) \le w(A)$. Unitary similarity does not change $W(A)$, so it does not change $w(A)$. The supporting lines give a formula that a computer can use. For each $z$, $|z|$ is the largest of the numbers $\operatorname{Re}(e^{-i\theta}z)$, so by @prop:usim-support
$$ w(A) = \max_{z \in W(A)} \max_\theta \operatorname{Re}(e^{-i\theta}z) = \max_\theta \lambda_1(H_\theta) . $$ {#eq:usim-radius-support}
The function `Radius` of the package `examples/A17/numrange` takes the largest support value over a grid of angles. This gives a lower bound for $w(A)$. For $m$ equally spaced angles each $z \in W(A)$ is within the angle $\pi/m$ of a grid direction, so the bound is at least $w(A)\cos(\pi/m)$.

::: proposition prop:usim-radius (The numerical radius is a norm) {lean="none: the numerical range of a matrix is not in Mathlib"}
The map $A \mapsto w(A)$ is a norm on $M_n$, and for every $A \in M_n$
$$ \tfrac12 \lVert A \rVert \le w(A) \le \lVert A \rVert . $$ {#eq:usim-radius-bounds}
The upper bound is an equality for each normal matrix, and the lower bound is an equality for $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.
:::

::: proof
Upper bound. For a unit vector $x$, the Cauchy-Schwarz inequality gives $|\langle x, Ax \rangle| \le \lVert x \rVert \lVert Ax \rVert \le \lVert A \rVert$.

Lower bound. Write $A = H + iK$ with the Hermitian matrices $H = (A + A^*)/2$ and $K = (A - A^*)/(2i)$. In the notation of @eq:usim-h-theta, $H = H_0$ and $K = H_{\pi/2}$. For a unit vector $x$, $\langle x, H_\theta x \rangle = \operatorname{Re}(e^{-i\theta}\langle x, Ax \rangle)$ lies in $[-w(A), w(A)]$. So each eigenvalue of the Hermitian matrix $H_\theta$ lies in this interval. The norm of a Hermitian matrix is the largest size of an eigenvalue (@prop:spec-normal-norm), so $\lVert H \rVert \le w(A)$ and $\lVert K \rVert \le w(A)$. Hence $\lVert A \rVert \le \lVert H \rVert + \lVert K \rVert \le 2w(A)$.

Norm. If $w(A) = 0$, then $\lVert A \rVert = 0$ by the lower bound, so $A = 0$. For $\alpha \in \mathbb{C}$, $W(\alpha A) = \alpha W(A)$ gives $w(\alpha A) = |\alpha| w(A)$. For a unit vector $x$,
$$ |\langle x, (A + B)x \rangle| \le |\langle x, Ax \rangle| + |\langle x, Bx \rangle| \le w(A) + w(B) , $$
so $w(A + B) \le w(A) + w(B)$.

Equality. If $A$ is normal, then $\lVert A \rVert = \rho(A)$ by @prop:spec-normal-norm, and $\rho(A) \le w(A) \le \lVert A \rVert$. For $N$ we have $\lVert N \rVert = 1$ and $w(N) = \tfrac12$ by @ex:usim-nilpotent-disc.
:::

The two bounds say that $w$ and $\lVert \cdot \rVert$ are equivalent norms with the constants $1$ and $2$. The norm $w$ is not submultiplicative. With $N$ as above,
$$ w(NN^*) = w\bigl( \operatorname{diag}(1, 0) \bigr) = 1 > \tfrac14 = w(N)\,w(N^*) . $$
So $w(AB) \le w(A)w(B)$ fails in general. For the powers of one matrix the inequality holds, and that is the subject of the rest of this section.

## The power inequality

::: theorem thm:usim-power (The power inequality) {lean="none: the numerical range of a matrix is not in Mathlib"}
For every $A \in M_n$ and every integer $k \ge 1$,
$$ w(A^k) \le w(A)^k . $$
:::

We give the short proof of Pearcy [@pearcy1966]. It turns the condition $w(A) \le 1$ into a condition on the inverses of $I - zA$, and then it averages over the roots of unity.

::: lemma lem:usim-radius-resolvent (The numerical radius and inverses) {lean="none: the numerical range of a matrix is not in Mathlib"}
Let $A \in M_n$. Then $w(A) \le 1$ if and only if, for every $z \in \mathbb{C}$ with $|z| < 1$, the matrix $I - zA$ is invertible and
$$ \operatorname{Re} \langle x, (I - zA)^{-1}x \rangle \ge 0 \quad \text{for all } x \in \mathbb{C}^n . $$
:::

::: proof
For $|z| < 1$ and $y \in \mathbb{C}^n$,
$$ \operatorname{Re} \langle y, (I - zA)y \rangle = \lVert y \rVert^2 - \operatorname{Re}\bigl( z \langle y, Ay \rangle \bigr) . $$ {#eq:usim-resolvent-form}
If $I - zA$ is invertible and $x = (I - zA)y$, then $\langle x, (I - zA)^{-1}x \rangle = \langle (I - zA)y, y \rangle$ is the complex conjugate of $\langle y, (I - zA)y \rangle$. So the two numbers have the same real part.

Let $w(A) \le 1$ and $|z| < 1$. Then $|z\langle y, Ay \rangle| \le |z|\lVert y \rVert^2$, so @eq:usim-resolvent-form is at least $(1 - |z|)\lVert y \rVert^2$. This is positive for $y \ne 0$, so $(I - zA)y \ne 0$, and $I - zA$ is invertible. By the remark above, $\operatorname{Re} \langle x, (I - zA)^{-1}x \rangle \ge 0$ for each $x$.

Conversely, assume the condition, and let $y$ be a unit vector with $\langle y, Ay \rangle = re^{i\varphi}$, $r > 0$. For $0 < t < 1$ put $z = te^{-i\varphi}$. By the remark above with $x = (I - zA)y$, @eq:usim-resolvent-form is at least $0$, and it equals $1 - tr$. So $tr \le 1$ for all $t < 1$, and $r \le 1$. Hence $w(A) \le 1$.
:::

::: lemma lem:usim-roots-of-unity (An average over the roots of unity) {lean="none: the identity is not in Mathlib in this form"}
Let $k \ge 1$ and $\omega = e^{2\pi i/k}$. As polynomials in $u$,
$$ \prod_{l=0}^{k-1} (1 - \omega^l u) = 1 - u^k , \qquad \frac{1}{k} \sum_{j=0}^{k-1} \prod_{l \ne j} (1 - \omega^l u) = 1 . $$
:::

::: proof
Both sides of the first identity have degree $k$ and the value $1$ at $u = 0$. The left side vanishes at the $k$ distinct numbers $\omega^{-l}$, and these are the roots of $1 - u^k$. Two polynomials of degree $k$ with the same $k$ distinct roots are multiples of each other, and the value at $0$ makes the factor $1$.

Let $p(u)$ be the left side of the second identity. It has degree at most $k - 1$. At $u = \omega^{-m}$, each product with $j \ne m$ contains the factor $1 - \omega^m\omega^{-m} = 0$. So
$$ p(\omega^{-m}) = \frac{1}{k} \prod_{l \ne m} (1 - \omega^{l-m}) = \frac{1}{k} \prod_{s=1}^{k-1} (1 - \omega^s) . $$
Divide the first identity by $1 - u$: $\prod_{s=1}^{k-1}(1 - \omega^s u) = 1 + u + \dots + u^{k-1}$. At $u = 1$ this gives $\prod_{s=1}^{k-1}(1 - \omega^s) = k$. So $p = 1$ at $k$ distinct points. A polynomial of degree at most $k - 1$ with this property is the constant $1$.
:::

::: proof (Proof of the power inequality)
If $w(A) = 0$, then $A = 0$ and there is nothing to prove. Otherwise put $B = A/w(A)$, so that $w(B) = 1$. Since $w$ is a norm, it is enough to show $w(B^k) \le 1$.

Let $|\zeta| < 1$, and choose $z$ with $z^k = \zeta$. Then $|z| = |\zeta|^{1/k} < 1$, so $|\omega^j z| < 1$ for each $j$. By @lem:usim-radius-resolvent each matrix $I - \omega^j zB$ is invertible. Substitute $u = zB$ in @lem:usim-roots-of-unity. The identities stay true, because all the factors are polynomials in $B$ and commute. The first identity gives $\prod_l (I - \omega^l zB) = I - \zeta B^k$, so $I - \zeta B^k$ is invertible. Multiply the second identity by $(I - \zeta B^k)^{-1}$. Each product $\prod_{l \ne j}(I - \omega^l zB)$ becomes $(I - \omega^j zB)^{-1}$, and
$$ (I - \zeta B^k)^{-1} = \frac{1}{k} \sum_{j=0}^{k-1} (I - \omega^j zB)^{-1} . $$
For each $x$, @lem:usim-radius-resolvent gives $\operatorname{Re} \langle x, (I - \omega^j zB)^{-1}x \rangle \ge 0$ for each $j$. So $\operatorname{Re} \langle x, (I - \zeta B^k)^{-1}x \rangle \ge 0$. This holds for every $|\zeta| < 1$, and the lemma, applied to $B^k$, gives $w(B^k) \le 1$.
:::

The theorem has a use in numerical analysis. A scheme that steps from $u_m$ to $u_{m+1} = Au_m$ is stable when the powers $A^k$ stay bounded. The spectral radius cannot show this by itself, as $N$ shows: $\rho(N) = 0$ but $\lVert N \rVert = 1$. If $w(A) \le 1$, then @eq:usim-radius-bounds and the power inequality give
$$ \lVert A^k \rVert \le 2\,w(A^k) \le 2\,w(A)^k \le 2 \quad (k \ge 1) . $$
So a bound on one number, $w(A)$, bounds all the powers.

::: check chk:usim-numerical-radius
1. Find $w(A)$ for $A = \operatorname{diag}(1, -2, i)$.
2. Let $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$. Find $w(A)$ with @prop:usim-ellipse and $\lVert A \rVert$ with @prop:man-norm-formulas, and compare them with @eq:usim-radius-bounds.
3. Show that $w(A^*) = w(A)$.
:::
