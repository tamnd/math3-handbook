---
title: The analytic form
---

The norm of an extension is controlled by the inequality $F(x) \le \lVert f \rVert \lVert x \rVert$. The right side is not linear in $x$, but it keeps two properties of a linear function: it is subadditive, and it is homogeneous for positive factors. Hahn and Banach found that these two properties are all the proof needs. The notes of N3 promised the theorems of Hahn and Banach, and this section proves the first of them.

## Sublinear functionals

::: definition def:hahn-sublinear (Sublinear functional)
Let $X$ be a real vector space. A **sublinear functional** on $X$ is a map $p \colon X \to \mathbb{R}$ with
$$ p(x + y) \le p(x) + p(y) \quad \text{and} \quad p(t x) = t \, p(x) $$
for all $x, y \in X$ and all real $t \ge 0$.
:::

::: lean def:hahn-sublinear
:::

A seminorm on $X$ is a map $p \colon X \to [0, \infty)$ with $p(x + y) \le p(x) + p(y)$ and $p(t x) = |t| \, p(x)$. It is like a norm, but $p(x) = 0$ is allowed for $x \ne 0$. Each seminorm is sublinear, so each norm is sublinear. Each linear functional is sublinear. On $\mathbb{R}^n$ the map $p(x) = \max(x_1, \dots, x_n)$ is sublinear, and it takes negative values. On $\ell^\infty$ the map $p(x) = \limsup_k x_k$ is sublinear, since the upper limit of a sum is at most the sum of the upper limits. A sum of two sublinear functionals is sublinear, and so is their maximum.

Each sublinear $p$ has $p(0) = 0$, by $t = 0$. From $0 = p(x - x) \le p(x) + p(-x)$ we get $-p(-x) \le p(x)$. A linear $F$ with $F \le p$ also has $F(x) = -F(-x) \ge -p(-x)$. So
$$ -p(-x) \le F(x) \le p(x) \quad \text{for all } x . $$
For a norm this says $|F(x)| \le \lVert x \rVert$. The graph of a sublinear $p$ on $\mathbb{R}^2$ is a convex cone with its vertex at the origin. A linear $F$ with $F \le p$ has a plane through the origin as its graph, and this plane lies below the cone, as in @fig:hahn-sublinear.

::: figure fig:hahn-sublinear {fig=n7-hahn-sublinear width=0.6}
The graph of the sublinear functional $p(x, y) = \lVert (x, y) \rVert_2$ is a cone, and the graph of the linear functional $F(x, y) = 0.5 x + 0.3 y$ is a plane. The plane lies below the cone, since $F(x, y) \le \sqrt{0.34} \, \lVert (x, y) \rVert_2$, and the two graphs meet only at the origin.
:::

## One step of the extension

The proof extends $f$ by one dimension at a time. The next proposition finds all the values that one step can give.

::: proposition prop:hahn-one-step (One step)
Let $p$ be a sublinear functional on a real vector space $X$, let $M$ be a subspace, and let $f$ be a linear functional on $M$ with $f \le p$ on $M$. Let $x_0 \in X$ with $x_0 \notin M$, and let
$$ a = \sup_{y \in M} \big( f(y) - p(y - x_0) \big) , \qquad b = \inf_{z \in M} \big( p(z + x_0) - f(z) \big) . $$
Then $a$ and $b$ are real numbers with $a \le b$. For real $c$, the functional $F(m + t x_0) = f(m) + t c$ on $M + \mathbb{R} x_0$ has $F \le p$ exactly when $a \le c \le b$.
:::

::: proof
Let $y, z \in M$. Then
$$ f(y) + f(z) = f(y + z) \le p(y + z) = p\big( (y - x_0) + (z + x_0) \big) \le p(y - x_0) + p(z + x_0) . $$
So $f(y) - p(y - x_0) \le p(z + x_0) - f(z)$. The left side does not depend on $z$, and the right side does not depend on $y$. Take the supremum over $y$ and the infimum over $z$. Each side is bounded by a real value of the other, so $a$ and $b$ are real, and $a \le b$.

Each vector of $M + \mathbb{R} x_0$ has exactly one form $m + t x_0$ with $m \in M$, since $x_0 \notin M$. So $F$ is well defined and linear. The condition $F \le p$ says that $f(m) + t c \le p(m + t x_0)$ for all $m \in M$ and all real $t$. For $t = 0$ this is $f \le p$ on $M$, which holds. For $t > 0$, divide by $t$ and let $z = m/t$. The condition becomes $f(z) + c \le p(z + x_0)$ for all $z \in M$, that is, $c \le b$. For $t < 0$, divide by $s = -t > 0$ and let $y = m/s$. The condition becomes $f(y) - c \le p(y - x_0)$ for all $y \in M$, that is, $c \ge a$. So $F \le p$ exactly when $a \le c \le b$.
:::

::: lean prop:hahn-one-step
:::

For the opening example, take $X = \mathbb{R}^2$, $M$ the first axis, $f(t, 0) = t$, $x_0 = (0, 1)$ and $p$ the norm. With $z = y = (t, 0)$ the two bounds are
$$ b = \inf_t \big( p(t, 1) - t \big) , \qquad a = \sup_t \big( t - p(t, -1) \big) . $$
For $\lVert \cdot \rVert_1$ we get $p(t, 1) - t = |t| + 1 - t \ge 1$, with equality for $t \ge 0$, so $b = 1$, and in the same way $a = -1$. For $\lVert \cdot \rVert_2$ we get $\sqrt{t^2 + 1} - t > 0$, with the limit $0$ as $t \to \infty$, so $b = 0$. In the same way $a = 0$. @fig:hahn-one-step shows the two curves.

::: figure fig:hahn-one-step {fig=n7-hahn-one-step width=0.95}
The upper curve is $p(t, 1) - t$ and the lower curve is $t - p(t, -1)$, for $\lVert \cdot \rVert_1$ on the left and $\lVert \cdot \rVert_2$ on the right. The allowed values of $c$ lie above the lower curve and below the upper curve for all $t$. For $\lVert \cdot \rVert_1$ they form the band $[-1, 1]$. For $\lVert \cdot \rVert_2$ the two curves tend to $0$ from the two sides, and only $c = 0$ is left.
:::

## Computing one step

In $\mathbb{R}^n$, a sublinear functional of the form $p(x) = \max_j \langle u_j, x \rangle$ with finitely many vectors $u_1, \dots, u_r$ is called polyhedral. The norms $\lVert \cdot \rVert_1$ and $\lVert \cdot \rVert_\infty$ are polyhedral. For example, $\lVert x \rVert_1$ on $\mathbb{R}^2$ is the maximum of $\pm x_1 \pm x_2$. For a polyhedral $p$ and a line $M = \mathbb{R} m$, the interval of @prop:hahn-one-step has a finite formula.

Let $f(t m) = t \varphi$. Let $a_j = \langle u_j, m \rangle - \varphi$ and $b_j = \langle u_j, x_0 \rangle$. Then
$$ p(t m + x_0) - t \varphi = \max_j (a_j t + b_j) , \qquad t \varphi - p(t m - x_0) = - \max_j (a_j t - b_j) . $$
So both ends of the interval are the minimum of a function $g(t) = \max_j (a_j t + \beta_j)$, with $\beta_j = b_j$ for $b$ and $\beta_j = -b_j$ for $-a$. The condition $f \le p$ on $M$ says that $t \varphi \le \max_j \langle u_j, m \rangle t$ for all real $t$. So some $a_j \ge 0$ and some $a_k \le 0$.

The function $g$ is convex and piecewise linear, with a largest slope $\ge 0$ and a smallest slope $\le 0$. So it is bounded below and attains its minimum at some point $t_*$. At $t_*$ the pieces that reach the value $g(t_*)$ contain one of slope $\ge 0$ and one of slope $\le 0$, since otherwise a small move of $t$ lowers $g$. If one of them has slope $0$, then $g(t_*) = \beta_j$. Otherwise a rising piece $j$ and a falling piece $k$ cross at $t_*$, and $g(t_*)$ is their common value
$$ v_{jk} = \frac{a_j \beta_k - a_k \beta_j}{a_j - a_k} . $$
Conversely $g \ge \beta_j$ for each $j$ with $a_j = 0$, and $g \ge v_{jk}$ for each pair with $a_j > 0 > a_k$, since the maximum of the two pieces is smallest at their crossing. So $\min g$ is the largest of these numbers.

::: algorithm alg:hahn-one-step (One step for a polyhedral sublinear functional)
1. given vectors $u_1, \dots, u_r$ in $\mathbb{R}^n$, a vector $m \ne 0$, a number $\varphi$ with $\min_j \langle u_j, m \rangle \le \varphi \le \max_j \langle u_j, m \rangle$, and $x_0 \notin \mathbb{R} m$
2. let $a_j = \langle u_j, m \rangle - \varphi$ and $b_j = \langle u_j, x_0 \rangle$ for each $j$
3. for numbers $\beta_j$, let $\mu(\beta)$ be the largest of the $\beta_j$ with $a_j = 0$ and of the $v_{jk}$ with $a_j > 0 > a_k$
4. return the interval $[-\mu(-b), \mu(b)]$
:::

```go file=examples/N7/hahnbanach/hahnbanach.go region=infmax
best := math.Inf(-1)
for j := range a {
    if a[j] == 0 {
        best = math.Max(best, b[j])
    }
    for k := range a {
        if a[j] > 0 && a[k] < 0 {
            // the value where the rising piece j meets the falling piece k
            best = math.Max(best, (a[j]*b[k]-a[k]*b[j])/(a[j]-a[k]))
        }
    }
}
return best
```

```go file=examples/N7/hahnbanach/hahnbanach.go region=onestep
a := make([]float64, len(u))
b := make([]float64, len(u))
nb := make([]float64, len(u))
for j, uj := range u {
    var um, ux float64
    for i := range uj {
        um += uj[i] * m[i]
        ux += uj[i] * x0[i]
    }
    a[j], b[j], nb[j] = um-phi, ux, -ux
}
hi = infMax(a, b)   // inf over t of p(t m + x0) - t phi
lo = -infMax(a, nb) // sup over t of t phi - p(t m - x0)
return lo, hi
```

For the opening example with $\lVert \cdot \rVert_1$, the four vectors $(\pm 1, \pm 1)$, $m = (1, 0)$, $\varphi = 1$ and $x_0 = (0, 1)$ give the interval $[-1, 1]$. With $\lVert \cdot \rVert_\infty$, the four vectors $(\pm 1, 0)$ and $(0, \pm 1)$ give $[0, 0]$. Both agree with @ex:hahn-plane. The program uses each pair of pieces once, so it takes about $r^2$ steps.

## The theorem

The one-step extension never fails, since its interval is never empty. To reach all of $X$ we need infinitely many steps in general, and Zorn's lemma (@thm:fld-zorn) puts them together.

::: theorem thm:hahn-dominated (Hahn-Banach theorem)
Let $p$ be a sublinear functional on a real vector space $X$, let $M$ be a subspace of $X$, and let $f$ be a linear functional on $M$ with $f \le p$ on $M$. Then there is a linear functional $F$ on $X$ with $F = f$ on $M$ and $F \le p$ on $X$.
:::

::: proof
Let $\mathcal{P}$ be the set of the pairs $(N, g)$, where $N$ is a subspace with $M \subseteq N$, and $g$ is a linear functional on $N$ with $g = f$ on $M$ and $g \le p$ on $N$. Write $(N, g) \preceq (N', g')$ when $N \subseteq N'$ and $g' = g$ on $N$. This is a partial order on $\mathcal{P}$, and $(M, f) \in \mathcal{P}$.

Let $\mathcal{C}$ be a chain in $\mathcal{P}$. If $\mathcal{C}$ is empty, $(M, f)$ is an upper bound. Otherwise let $N_1$ be the union of the subspaces $N$ of the pairs in $\mathcal{C}$. Any two vectors of $N_1$ lie in one subspace $N$ of the chain, since the chain is totally ordered. So $N_1$ is a subspace. For $x \in N_1$ let $g_1(x) = g(x)$ for any pair $(N, g)$ of the chain with $x \in N$. Two such pairs are comparable, so they give the same value. In the same way $g_1$ is linear, $g_1 = f$ on $M$, and $g_1 \le p$. So $(N_1, g_1) \in \mathcal{P}$ is an upper bound of $\mathcal{C}$.

By Zorn's lemma, $\mathcal{P}$ has a maximal element $(N, g)$. Suppose $N \ne X$, and let $x_0 \in X$ with $x_0 \notin N$. @prop:hahn-one-step extends $g$ to $N + \mathbb{R} x_0$ below $p$. This gives a larger element of $\mathcal{P}$, which contradicts the maximality. So $N = X$, and $F = g$ is the functional we want.
:::

::: lean thm:hahn-dominated
:::

@thm:hahn-dominated is the **Hahn-Banach theorem** in its analytic form. The proof gives no formula for $F$, and in general $F$ is not unique.

## Separable spaces

When $X$ is a separable normed space, countably many steps are enough, and Zorn's lemma is not needed.

::: proposition prop:hahn-separable-case (Separable spaces)
Let $X$ be a separable normed space, let $M$ be a subspace, and let $f \in M^*$. Then there is an $F \in X^*$ with $F = f$ on $M$ and $\lVert F \rVert = \lVert f \rVert$. The proof uses no form of the axiom of choice.
:::

::: proof
Let $p(x) = \lVert f \rVert \lVert x \rVert$. Then $p$ is sublinear and $f \le p$ on $M$. Let $(x_n)_{n \ge 1}$ be a dense sequence in $X$. Let $M_0 = M$ and $f_0 = f$, and let $M_n = M_{n-1} + \mathbb{R} x_n$. If $x_n \in M_{n-1}$, let $f_n = f_{n-1}$. Otherwise let $f_n$ be the extension of @prop:hahn-one-step with $c = b$, the upper end of the interval. Then $f_n \le p$ on $M_n$, and $f_n = f_{n-1}$ on $M_{n-1}$.

The union $D$ of the subspaces $M_n$ is a subspace, and the $f_n$ define one linear functional $F_0$ on $D$ with $F_0 \le p$. So $|F_0(x)| \le \lVert f \rVert \lVert x \rVert$ on $D$. The subspace $D$ contains each $x_n$, so it is dense in $X$. By Section 4.1, $F_0$ has an extension $F \in X^*$ with $\lVert F \rVert = \lVert F_0 \rVert \le \lVert f \rVert$. Also $\lVert F \rVert \ge \lVert f \rVert$, since $F$ extends $f$. Each step uses a rule, not a choice, so no form of the axiom of choice enters.
:::

::: lean prop:hahn-separable-case
:::

## Complex spaces

On a complex vector space, a complex linear functional is determined by its real part. With this idea Bohnenblust and Sobczyk carried the theorem over to complex spaces [@bohnenblustsobczyk1938]. Here $p$ must be a seminorm, so that $p(\lambda x) = |\lambda| p(x)$ for all complex $\lambda$.

::: theorem thm:hahn-complex (Complex Hahn-Banach theorem)
Let $X$ be a complex vector space, let $p$ be a seminorm on $X$, let $M$ be a subspace, and let $f$ be a complex linear functional on $M$ with $|f| \le p$ on $M$. Then there is a complex linear functional $F$ on $X$ with $F = f$ on $M$ and $|F| \le p$ on $X$.
:::

::: proof
Regard $X$ and $M$ as real vector spaces. The real part $u = \operatorname{Re} f$ is real linear on $M$, and $u \le |f| \le p$. By @thm:hahn-dominated there is a real linear $U$ on $X$ with $U = u$ on $M$ and $U \le p$. Let
$$ F(x) = U(x) - i \, U(i x) . $$

The map $F$ is additive and real homogeneous, since $U$ is. Also $F(i x) = U(i x) - i U(-x) = i \big( U(x) - i U(i x) \big) = i F(x)$. So $F$ is complex linear. For $x \in M$, the imaginary part of $f(x)$ is $\operatorname{Im} f(x) = - \operatorname{Re} \big( i f(x) \big) = - u(i x)$. So $f(x) = u(x) - i u(i x) = F(x)$.

Let $x \in X$, and write $F(x) = |F(x)| e^{i \theta}$ with real $\theta$. Then $F(e^{-i \theta} x) = |F(x)|$ is real, so it is equal to its real part $U(e^{-i \theta} x)$. Hence
$$ |F(x)| = U(e^{-i \theta} x) \le p(e^{-i \theta} x) = p(x) . $$
:::

::: lean thm:hahn-complex
:::

All the results of the next sections have complex forms, with the same proofs and this theorem in place of @thm:hahn-dominated. We keep to real scalars.

::: check chk:hahn-analytic
1. Which of these maps on $\mathbb{R}^2$ are sublinear: $|x| + 2|y|$, $\max(x, 0)$, $x^2 + y^2$, $|x - y| - x$?
2. Let $p(x, y) = \max(x, y)$ on $\mathbb{R}^2$, let $M$ be the first axis, and let $f(t, 0) = \varphi t$. For which $\varphi$ is $f \le p$ on $M$? For $\varphi = \frac12$ and $x_0 = (0, 1)$, find the interval of @prop:hahn-one-step.
3. In the proof of @thm:hahn-dominated, where do we use that $\mathcal{C}$ is a chain?
:::
