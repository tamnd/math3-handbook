---
title: Matrices close to the identity
---

Let two sets of generators of a sheaf be given, one near a box $K'$ and one near a box $K''$. On $K' \cap K''$ a matrix takes one set to the other. If this matrix is a product $c'c''$ with $c'$ holomorphic near $K'$ and $c''$ near $K''$, we can correct both sets so that they agree. The lemma of Cartan says that such a product always exists.

A *closed box* $K \subseteq \mathbb{C}^m$ is a product of $2m$ closed intervals, one for each of the real coordinates $\operatorname{Re} z_1, \operatorname{Im} z_1, \dots, \operatorname{Im} z_m$. Intervals of length $0$ are allowed. For $r > 0$ let $N_r(K)$ be the open box in which each interval $[a, b]$ of $K$ is replaced by $(a - r, b + r)$. Each neighborhood of $K$ contains some $N_r(K)$, since $K$ is compact. *Near $K$* means: on some neighborhood of $K$.

In this section $K'$ and $K''$ are closed boxes with the same intervals but in one real coordinate. There the intervals are $[a, b]$ and $[b', c]$ with $a \le b' \le b \le c$. So $K' \cap K''$ and $K' \cup K''$ are boxes too, as in @fig:stei-boxes, and
$$ N_r(K') \cap N_r(K'') = N_r(K' \cap K'') . $$ {#eq:stei-boxes}

::: figure fig:stei-boxes {fig=n15-stei-boxes width=0.9}
Two boxes in the plane of $z_1$ with a common slab, and the enlarged boxes. The integral of Cauchy runs over the edge of the dashed rectangle. Its left side gives a function on the right box. The other three sides give a function on the left box.
:::

## The additive problem

We measure matrices by the operator norm, so that $|AB| \le |A||B|$.

::: lemma lem:stei-additive (Splitting a sum) {lean="none: rests on the integral formula of Cauchy on a rectangle"}
There is a constant $C \ge 1$ that depends only on $K' \cap K''$ with the following property. Let $0 < \eta < s \le 1$, and let $g$ be a holomorphic function with values in the $p \times p$ matrices on $N_s(K' \cap K'')$ with $|g| \le \varepsilon$. Then there are holomorphic $a'$ on $N_{s - \eta}(K')$ and $a''$ on $N_{s - \eta}(K'')$ with $g = a' + a''$ on $N_{s - \eta}(K' \cap K'')$ and $|a'|, |a''| \le C\varepsilon/\eta$.
:::

::: proof
Let the special coordinate be $\operatorname{Re} z_1$. If it is $\operatorname{Im} z_1$, use the coordinate $-iz_1$. The projection of $K' \cap K''$ to the plane of $z_1$ is a rectangle with the interval $[b', b]$ for $\operatorname{Re} z_1$. Let $R$ be this rectangle, enlarged by $s - \eta/2$ on each side, as in @fig:stei-boxes. By Cauchy's formula in the first variable
$$ g(z) = \frac{1}{2\pi i}\int_{\partial R} \frac{g(\zeta, z_2, \dots, z_m)}{\zeta - z_1} \, d\zeta , \qquad z \in N_{s - \eta}(K' \cap K'') . $$ {#eq:stei-cauchy}
Let $a''(z)$ be the part of the integral over the left side of $R$, where $\operatorname{Re}\zeta = b' - s + \eta/2$, and $a'(z)$ the part over the other three sides. On $N_{s - \eta}(K'')$ we have $\operatorname{Re} z_1 > b' - s + \eta$, so $z_1$ has at least the distance $\eta/2$ from the left side, and $a''$ is holomorphic there. On $N_{s - \eta}(K')$ we have $\operatorname{Re} z_1 < b + s - \eta$, and $\operatorname{Im} z_1$ has at least the distance $\eta/2$ from the top and the bottom. So $a'$ is holomorphic there. Let $\ell$ be the length of $\partial R$ for $s = 1$ and $\eta = 0$. Both integrals are at most $\frac{1}{2\pi} \cdot \ell \cdot \varepsilon \cdot \frac{2}{\eta}$ in norm. So $C = \ell/\pi$ works, and $C \ge 8/\pi > 1$.
:::

The bound becomes worse when we give up less room. The next proof balances this loss with a quadratic gain.

## The multiplicative problem

Let $M = I + a' + a''$ with small $a'$ and $a''$. The product $(I + a')(I + a'')$ differs from $M$ only by $a'a''$. So we divide by the two factors and get
$$ M_1 = (I + a')^{-1}M(I + a'')^{-1} = I - (I + a')^{-1}a'a''(I + a'')^{-1} . $$ {#eq:stei-step}
If $|a'|, |a''| \le \frac12$, the inverses have the norm at most $2$, by the geometric series. Hence $|M_1 - I| \le 4|a'||a''|$. The error becomes a square, and we repeat the step.

::: lemma lem:stei-close (Matrices close to I) {lean="none: rests on lem:stei-additive"}
For each $s \in (0, 1]$ there is $\varepsilon > 0$ with the following property. Let $M$ be a holomorphic matrix on $N_s(K' \cap K'')$ with $|M - I| \le \varepsilon$. Then $M = c'c''$ on $N_{s/2}(K' \cap K'')$, where $c'$ and $c''$ are holomorphic and invertible matrices on $N_{s/2}(K')$ and $N_{s/2}(K'')$.
:::

::: proof
Let $C$ be the constant of @lem:stei-additive, $D = 64C^2/s^2$ and $\varepsilon = 1/(8D)$. In step $k \ge 0$ we give up the room $\eta_k = s/2^{k + 2}$. Let $s_0 = s$ and $s_{k + 1} = s_k - \eta_k$. The sum of all $\eta_k$ is $s/2$, so $s_k > s/2$.

*The iteration.* Let $M_0 = M$. If $M_k$ is known on $N_{s_k}(K' \cap K'')$, let $\varepsilon_k$ be the supremum of $|M_k - I|$. Split $M_k - I = a'_k + a''_k$ by @lem:stei-additive with $\eta = \eta_k$, and let $M_{k + 1} = (I + a'_k)^{-1}M_k(I + a''_k)^{-1}$. We have
$$ |a'_k|, |a''_k| \le \frac{4C}{s}2^k\varepsilon_k , \qquad \varepsilon_{k + 1} \le 4\Bigl(\frac{4C}{s}2^k\varepsilon_k\Bigr)^2 = D \, 4^k\varepsilon_k^2 , $$ {#eq:stei-quadratic}
as long as the first bound is at most $\frac12$. Let $\theta_k = D \, 4^{k + 1}\varepsilon_k$. Then $\theta_{k + 1} \le \theta_k^2$ and $\theta_0 \le \frac12$, so $\theta_k \le 2^{-2^k}$. The first bound is
$$ \frac{4C}{s}2^k\varepsilon_k = \frac{4C}{s} \cdot \frac{2^k\theta_k}{D \, 4^{k + 1}} = \frac{s}{64C} \cdot \frac{\theta_k}{2^k} \le \frac{1}{64} \cdot 2^{-k} . $$
So it is less than $\frac12$ in each step, and the iteration never stops.

*The products.* On $N_{s/2}(K')$ let $c'_k = (I + a'_0)(I + a'_1) \cdots (I + a'_{k - 1})$, and on $N_{s/2}(K'')$ let $c''_k = (I + a''_{k - 1}) \cdots (I + a''_1)(I + a''_0)$. Then
$$ M = c'_kM_kc''_k \qquad \text{on } N_{s/2}(K' \cap K'') . $$ {#eq:stei-products}
We have $|c'_k| \le \prod_j(1 + |a'_j|) \le \exp(\frac{1}{32})$ and $|c'_{k + 1} - c'_k| \le |c'_k||a'_k|$, and the sum of these numbers converges. So $c'_k$ converges uniformly to a holomorphic matrix $c'$. The inverse of $I + a'_k$ is $I + b_k$ with $|b_k| \le 2|a'_k|$. So the inverses of the $c'_k$ converge uniformly too, by the same argument. The product of the two limits is $I$, and $c'$ is invertible. In the same way $c''_k$ converges to an invertible $c''$. Since $M_k \to I$, @eq:stei-products gives $M = c'c''$.
:::

::: example ex:stei-annulus (The iteration on the unit circle)
Let $a'$ stand for the terms $z^k$ with $k \ge 0$ and $a''$ for those with $k < 0$. Then $a'$ is holomorphic on the unit disc and $a''$ on its outside, and we can run the same iteration for matrices on the unit circle.

*A matrix that splits in one step.* Let $M = \begin{pmatrix} 1 & \varepsilon z \\ \varepsilon/z & 1 \end{pmatrix}$. Here $a'$ has the one entry $\varepsilon z$ and $a''$ the one entry $\varepsilon/z$. We get $a'a'' = \begin{pmatrix} \varepsilon^2 & 0 \\ 0 & 0 \end{pmatrix}$, and @eq:stei-step gives
$$ M = \begin{pmatrix} 1 & \varepsilon z \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 - \varepsilon^2 & 0 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 \\ \varepsilon/z & 1 \end{pmatrix} . $$ {#eq:stei-one-step}
The error $\varepsilon$ became $\varepsilon^2$, and the matrix in the middle is constant.

*A matrix that needs more steps.* Let $M = I + \frac15\bigl(zA + z^{-1}B\bigr)$ with $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. The largest value of $|M - I|$ on the circle is $\frac25$, taken for example at $z = e^{i\pi/4}$. By hand $|a'| = |a''| = \frac15$ and $|(I + a')^{-1}| \le \frac54$. So $|M_1 - I| \le \frac{1}{25} \cdot \frac{25}{16} = 0.0625$. The program gives
$$ \varepsilon_0 = 0.4 , \qquad \varepsilon_1 = 0.0557 , \qquad \varepsilon_2 = 0.000438 , \qquad \varepsilon_3 = 2.86 \cdot 10^{-8} . $$ {#eq:stei-errors}
The function `Step` computes one step from the values of $M$ at 64 points of the circle.

```go file=examples/N15/cartan-lemma/circle.go region=step
// Step splits M = I + left + right and divides M by I + left on the left side
// and by I + right on the right side.
func Step(M []Matrix) []Matrix {
    left, right := Split(M)
    next := make([]Matrix, len(M))
    for j := range M {
        x := I.Plus(1, left[j]).Inverse()
        y := I.Plus(1, right[j]).Inverse()
        next[j] = x.Times(M[j]).Times(y)
    }
    return next
}
```

You see these numbers in @fig:stei-iteration. It also shows the errors for the matrix with the rows $(1, 0.2e^z)$ and $(0.2\cos z, 1 + 0.2z)$ on two rectangles with the common side from $-\frac{i}{2}$ to $\frac{i}{2}$. There the program uses the integrals of @lem:stei-additive.
:::

::: figure fig:stei-iteration {fig=n15-stei-iteration width=0.8}
The largest value of $|M_k - I|$ for $k = 0, 1, 2, 3$ on a logarithmic scale, for the two matrices of @ex:stei-annulus. For the matrix on the circle, the numbers of zeros after the decimal point are $0, 1, 3, 7$.
:::

## Each invertible matrix

A matrix that is not close to $I$ is first divided by an entire one. For this we need a theorem of approximation.

::: lemma lem:stei-polynomials (Polynomials on a box) {lean="none: rests on the integral formula of Cauchy on a rectangle"}
Let $K \subseteq \mathbb{C}^m$ be a closed box and $f$ a holomorphic function near $K$. Then $f$ is on $K$ a uniform limit of polynomials in $z_1, \dots, z_m$.
:::

::: proof
Let $S_j$ be the projection of $K$ to the plane of $z_j$, and let $R_j$ be a slightly larger closed rectangle around it, such that $f$ is holomorphic near $R_1 \times \dots \times R_m$. We apply the formula of Cauchy in one variable after the other. For $z \in K$
$$ f(z) = \frac{1}{(2\pi i)^m}\int_{\partial R_1} \cdots \int_{\partial R_m} \frac{f(\zeta)}{(\zeta_1 - z_1) \cdots (\zeta_m - z_m)} \, d\zeta_m \cdots d\zeta_1 . $$
The integrand is uniformly continuous for $\zeta_j \in \partial R_j$ and $z \in K$. So Riemann sums converge to the integral uniformly in $z \in K$. They are linear combinations of products of functions $1/(\zeta_j - z_j)$ with $\zeta_j \in \partial R_j$. Hence it is enough to approximate $1/(\zeta - z)$ on $S = S_j$ by polynomials in $z$, for a fixed $\zeta \notin S$.

Let $S = \{z : s_1 \le \operatorname{Re} z \le s_2, \ s_3 \le \operatorname{Im} z \le s_4\}$, where $s_1 = s_2$ or $s_3 = s_4$ is allowed. The point $\zeta$ breaks one of the four inequalities. So a closed half plane contains $S$ and not $\zeta$. A large disc $|z - c| \le \rho$ with its center $c$ far inside this half plane contains $S$ and not $\zeta$. For $z \in S$ we have $|z - c| \le \rho < |\zeta - c|$, so
$$ \frac{1}{\zeta - z} = \sum_{k \ge 0} \frac{(z - c)^k}{(\zeta - c)^{k + 1}} $$
converges uniformly on $S$. The partial sums are polynomials.
:::

::: lemma lem:stei-cartan (Cartan's lemma) {lean="none: rests on lem:stei-close and lem:stei-polynomials"}
Let $K'$ and $K''$ be closed boxes as above, and let $M$ be a holomorphic invertible $p \times p$ matrix near $K' \cap K''$. Then $M = c'c''$ near $K' \cap K''$, where $c'$ and $c''$ are holomorphic invertible matrices near $K'$ and near $K''$.
:::

This is **Cartan's lemma on holomorphic matrices**.

::: proof
Choose $s \in (0, 1]$ such that $M$ is defined on $N_{2s}(K' \cap K'')$. Let $L$ be the closure of $N_s(K' \cap K'')$, a closed box, and let $z_0$ be its center.

*A product of exponentials.* We join $I$ to $M$ by a path of invertible matrices. First, $\det(I + \tau(M(z_0) - I))$ is a polynomial in $\tau \in \mathbb{C}$ that is $1$ at $\tau = 0$. It has finitely many zeros, and $\tau = 1$ is not one of them. So we can go from $\tau = 0$ to $\tau = 1$ in $\mathbb{C}$ on a path that avoids them. This is a path from $I$ to the constant matrix $M(z_0)$. Then $M(z_0 + t(z - z_0))$, $0 \le t \le 1$, is a path from $M(z_0)$ to $M(z)$, and it is holomorphic in $z$ near $L$. Together they are a continuous family $M_t$ of invertible matrices near $L$. By uniform continuity on $L$ we can choose finitely many parameters $0 = t_0 < \dots < t_k = 1$ such that each $M_{t_{i - 1}}^{-1}M_{t_i}$ has a distance less than $\frac12$ from $I$ on $L$, and so also near $L$. The logarithmic series gives such a matrix the form $\exp(g_i)$ with a holomorphic $g_i$. So
$$ M = \exp(g_1)\exp(g_2) \cdots \exp(g_k) \qquad \text{near } L . $$ {#eq:stei-exponentials}

*Polynomials.* By @lem:stei-polynomials there are matrices $G_i$ of polynomials that are as close to $g_i$ on $L$ as we like. Let $\tilde M = \exp(G_1) \cdots \exp(G_k)$. This matrix is holomorphic on $\mathbb{C}^m$, and it is invertible with the inverse $\exp(-G_k) \cdots \exp(-G_1)$. If the $G_i$ are close enough to the $g_i$, then $|M\tilde M^{-1} - I| \le \varepsilon$ on $L$, with the number $\varepsilon$ of @lem:stei-close. So $M\tilde M^{-1} = c'c''$ and $M = c'(c''\tilde M)$ near $K' \cap K''$.
:::

::: check chk:stei-matrices
1. Multiply the three matrices in @eq:stei-one-step.
2. Let $m = 1$ and let $K' \cap K''$ be the point $0$. Which rectangle is $R$ in the proof of @lem:stei-additive for $s = 1$ and $\eta = \frac12$?
3. Where does the proof of @lem:stei-cartan use that $K' \cap K''$ is a box, and not only a compact set?
:::
