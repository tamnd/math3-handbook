---
title: Applications
---

The Stone-Weierstrass theorem turns a question of density into two questions about points. This section gives four answers of this kind.

## Several variables

::: corollary cor:sw-several-variables (Polynomials in several variables)
Let $K$ be a compact subset of $\mathbb{R}^n$. Each $f \in C(K)$ is a uniform limit on $K$ of polynomials in $x_1, \dots, x_n$.
:::

::: proof
The polynomials in $n$ variables form an algebra that contains $1$. If $x \ne y$ in $K$, then $x_j \ne y_j$ for some $j$, and the coordinate function $x_j$ separates $x$ from $y$. Apply @thm:sw-stone-weierstrass.
:::

The same argument works on a product of two compact metric spaces $K$ and $L$, which is compact by @prop:cpt-product-two. The sums
$$ \sum_{j=1}^{m} f_j(x) g_j(y) \qquad (f_j \in C(K), \ g_j \in C(L)) $$
form an algebra in $C(K \times L)$ that contains $1$. For $(x, y) \ne (x', y')$, either $x \ne x'$ and the product $(s, t) \mapsto d(s, x) \cdot 1$ separates the two points, or $y \ne y'$ and $(s, t) \mapsto 1 \cdot d(t, y)$ does. So each continuous function of two variables is a uniform limit of such sums. @exr:sw-products uses this to change the order of integration.

## The space C(K) is separable

::: corollary cor:sw-separable (The space $C(K)$ is separable)
For each compact metric space $K$, the space $C(K)$ is separable.
:::

::: proof
By @prop:cpt-separable the space $K$ has a countable dense set $\{a_1, a_2, \dots\}$. Let $\varphi_k(x) = d(x, a_k)$. Let $A$ be the algebra of the polynomials in finitely many of the $\varphi_k$, with a constant term. It contains $1$. For $x \ne y$, put $r = d(x, y)$ and choose $a_k$ with $d(x, a_k) < r/2$. Then $d(y, a_k) \ge r - d(x, a_k) > r/2$, so $\varphi_k(x) < \varphi_k(y)$. By @thm:sw-stone-weierstrass, $A$ is dense in $C(K)$.

Let $A_{\mathbb{Q}}$ be the set of the polynomials in the $\varphi_k$ with rational coefficients. It is countable, as a countable union of countable sets. Each element of $A$ is a uniform limit of elements of $A_{\mathbb{Q}}$, since we can change one coefficient at a time by a small amount, and each $\varphi_k$ is bounded on $K$. So $A_{\mathbb{Q}}$ is dense in $C(K)$.
:::

::: lean cor:sw-separable
:::

The space $\ell^\infty$ of the bounded sequences is the space $C_b(\mathbb{N})$ of the bounded continuous functions on $\mathbb{N}$, and it is not separable (@thm:mtop-linf-not-separable). The set $\mathbb{N}$ is not compact, so this agrees with @cor:sw-separable. For $C[a, b]$ there is a shorter proof: the polynomials with rational coefficients are dense (@ex:mtop-separable-spaces).

## Moments

The numbers $\int_a^b g(x) x^k \, dx$ for $k = 0, 1, 2, \dots$ are the moments of $g$. They determine a continuous function.

::: proposition prop:sw-moments (A continuous function is determined by its moments)
Let $g \in C[a, b]$ with $\int_a^b g(x) x^k \, dx = 0$ for all $k \ge 0$. Then $g = 0$.
:::

::: proof
By linearity, $\int_a^b g p = 0$ for each polynomial $p$. Choose polynomials $p_n$ with $\lVert g - p_n \rVert_\infty \to 0$. Then
$$ \int_a^b g^2 = \int_a^b g (g - p_n) \le (b - a) \lVert g \rVert_\infty \lVert g - p_n \rVert_\infty \to 0 . $$
So $\int_a^b g^2 = 0$. If $g(x_0) \ne 0$ for some $x_0$, the continuous function $g^2$ is positive at $x_0$, and its integral is positive by @prop:ri-positive-integral. So $g = 0$.
:::

## Exponential sums

Let $C[0, \infty]$ be the space of the continuous functions $f$ on $[0, \infty)$ that have a finite limit $f(\infty)$ at $\infty$, with the norm $\lVert f \rVert_\infty = \sup_{x \ge 0} |f(x)|$. The substitution $t = e^{-x}$ maps $[0, \infty)$ onto $(0, 1]$. For $f \in C[0, \infty]$, put $g(t) = f(-\ln t)$ for $0 < t \le 1$ and $g(0) = f(\infty)$. Then $g \in C[0, 1]$, and $\lVert g \rVert_\infty = \lVert f \rVert_\infty$. Polynomials in $t$ correspond to the exponential sums
$$ \sum_{k=0}^{n} c_k e^{-kx} . $$
By Weierstrass's theorem for $g$, each $f \in C[0, \infty]$ is a uniform limit on $[0, \infty)$ of exponential sums. @exr:sw-exponentials uses this for the integrals $\int_0^\infty f(x) e^{-sx} \, dx$.

In each of these applications the work was to check two conditions on points. The theorem gives no formula for the approximating functions and no rate of convergence. The next section asks for the best approximation of a given degree.

::: check chk:sw-applications
1. Show that $\{ (x, y) : x^2 + y^2 \le 1 \}$ is compact, and name an algebra that is dense in its space of continuous functions.
2. Let $g \in C[0, 1]$ with $\int_0^1 g(x) x^{2k} \, dx = 0$ for all $k \ge 0$. Show that $g = 0$.
3. Which function of $C[0, \infty]$ corresponds to $g(t) = t^2$ in the substitution $t = e^{-x}$?
:::
