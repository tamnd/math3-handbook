---
title: Functionals that attain their norm
---

On the unit ball of $L^p$ with $1 < p < \infty$, each bounded functional has a maximum, at the norming function of @prop:refl-holder-norm. This section shows that the same holds in each reflexive space. In $c_0$, in $\ell^1$ and in $C[0, 1]$ it fails, and with it the existence of nearest points.

## Reflexive spaces

::: proposition prop:refl-attain (Norms are attained)
Let $X$ be a reflexive space, and let $\varphi \in X^*$. Then there is an $x \in X$ with $\lVert x \rVert \le 1$ and $\varphi(x) = \lVert \varphi \rVert$.
:::

::: proof
If $\varphi = 0$, take $x = 0$. Otherwise apply part 2 of @thm:hahn-norming in the normed space $X^*$ to the vector $\varphi$. It gives a $\Phi \in X^{**}$ with $\lVert \Phi \rVert = 1$ and $\Phi(\varphi) = \lVert \varphi \rVert$. Since $X$ is reflexive, $\Phi = J x$ for some $x \in X$, and $\lVert x \rVert = \lVert \Phi \rVert = 1$ by @prop:hahn-bidual-isometry. So $\varphi(x) = (J x)(\varphi) = \Phi(\varphi) = \lVert \varphi \rVert$.
:::

::: lean prop:refl-attain
:::

In 1964 James proved the converse for Banach spaces [@james1964]. If each bounded functional on a Banach space attains its norm on the unit ball, then the space is reflexive. The proof is long, and this book does not give it. The direction proved above is enough to show that some spaces are not reflexive.

In $c_0$ let $a_k = 2^{-k}$. The functional $\varphi_a(x) = \sum_k 2^{-k} x_k$ has the norm $\lVert a \rVert_1 = 1$. Let $x^{(n)}$ have the first $n$ terms equal to $1$ and the rest $0$. Then $\varphi_a(x^{(n)}) = 1 - 2^{-n}$, so the supremum $1$ is approached, but no $x$ in the unit ball of $c_0$ has $\varphi_a(x) = 1$ (@ex:bsp-no-nearest). In $\ell^1$ let $b_k = 1 - 1/k$. The functional $\varphi_b$ has the norm $\lVert b \rVert_\infty = 1$, and $|\varphi_b(x)| < \lVert x \rVert_1$ for each $x \ne 0$. Both facts come from @exr:bop-dual-c0-attain. By @prop:refl-attain, this proves again that $c_0$ and $\ell^1$ are not reflexive.

For $C[0, 1]$ let
$$ \varphi(f) = \int_0^{1/2} f(t) \, dt - \int_{1/2}^1 f(t) \, dt . $$
Then $|\varphi(f)| \le \int_0^1 |f| \le \lVert f \rVert_\infty$. For $n \ge 1$ let $h_n$ be $1$ on $[0, \frac12 - \frac1{2n}]$, $-1$ on $[\frac12 + \frac1{2n}, 1]$, and linear between. Then $\lVert h_n \rVert_\infty = 1$ and $\varphi(h_n) = 1 - \frac1{2n}$, so $\lVert \varphi \rVert = 1$. Suppose $\lVert f \rVert_\infty \le 1$ and $\varphi(f) = 1$. Then
$$ \int_0^{1/2} (1 - f) + \int_{1/2}^1 (1 + f) = 1 - \varphi(f) = 0 , $$
and both integrands are continuous and $\ge 0$. So $f = 1$ on $[0, \frac12]$ and $f = -1$ on $[\frac12, 1]$, which fails at $\frac12$. The functional $\varphi$ does not attain its norm. @fig:refl-not-attained shows the two cases.

::: figure fig:refl-not-attained {fig=n7-refl-not-attained width=0.9}
Left: the values $\varphi_a(x^{(n)}) = 1 - 2^{-n}$ in $c_0$ for $n = 1, \dots, 8$, below the norm $1$. Right: the functions $h_n$ in $C[0, 1]$ for $n = 1, 2, 4$, and the step function that is $1$ on $[0, \frac12)$ and $-1$ on $[\frac12, 1]$, which is not continuous.
:::

## Nearest points in a kernel

A functional that does not attain its norm gives a closed subspace without nearest points.

::: proposition prop:refl-no-nearest (Distance to a kernel)
Let $X$ be a normed space, let $\varphi \in X^*$ with $\varphi \ne 0$, and let $x_0 \in X$ with $\varphi(x_0) \ne 0$. Then
$$ \operatorname{dist}(x_0, \ker \varphi) = \frac{|\varphi(x_0)|}{\lVert \varphi \rVert} , $$ {#eq:refl-kernel-distance}
and some $z \in \ker \varphi$ has $\lVert x_0 - z \rVert = \operatorname{dist}(x_0, \ker \varphi)$ exactly when $\varphi$ attains its norm on the unit ball.
:::

::: proof
For $z \in \ker \varphi$ we have $|\varphi(x_0)| = |\varphi(x_0 - z)| \le \lVert \varphi \rVert \, \lVert x_0 - z \rVert$. So the distance is at least $|\varphi(x_0)| / \lVert \varphi \rVert$. Let $u \in X$ with $\lVert u \rVert \le 1$ and $\varphi(u) \ne 0$, and let $z = x_0 - \frac{\varphi(x_0)}{\varphi(u)} u$. Then $\varphi(z) = 0$ and $\lVert x_0 - z \rVert \le |\varphi(x_0)| / |\varphi(u)|$. Since $|\varphi(u)|$ comes as close to $\lVert \varphi \rVert$ as we like, @eq:refl-kernel-distance holds. If $\varphi(u) = \lVert \varphi \rVert$, this $z$ is a nearest point.

Conversely, let $z \in \ker \varphi$ be a nearest point, and let $d = \lVert x_0 - z \rVert > 0$. Then $u = (x_0 - z)/d$ has $\lVert u \rVert = 1$ and $|\varphi(u)| = |\varphi(x_0)| / d = \lVert \varphi \rVert$. One of $u$ and $-u$ attains the norm.
:::

::: lean prop:refl-no-nearest
:::

In a reflexive space each point has a nearest point in each kernel. For $C[0, 1]$ and the $\varphi$ above, let $x_0(t) = 2 - 4t$. Then $\varphi(x_0) = 1$, so the distance from $x_0$ to $\ker \varphi$ is $1$, and no point of $\ker \varphi$ is at the distance $1$. The proof gives the points $n_k = x_0 - c_k h_k$ of $\ker \varphi$, with $c_k = 1 / \varphi(h_k)$ and $\lVert x_0 - n_k \rVert = c_k \to 1$. @fig:refl-no-nearest shows them.

::: figure fig:refl-no-nearest {fig=n7-refl-no-nearest width=0.8}
The function $x_0(t) = 2 - 4t$ and the points $n_k = x_0 - c_k h_k$ of $\ker \varphi$ in $C[0, 1]$ for $k = 2, 4, 8$. Their distances to $x_0$ are $\frac43$, $\frac87$ and $\frac{16}{15}$. The shaded band holds the functions at the distance at most $1$ from $x_0$, and no $n_k$ lies wholly in it.
:::

## Near-maximizers on $C[0, 1]$

Let $w$ be a step function on $[0, 1]$, and let $\varphi_w(f) = \int_0^1 f w$ on $C[0, 1]$. Then $\lVert \varphi_w \rVert \le \int_0^1 |w|$. The step function $\operatorname{sgn} w$ would attain this bound, but it is not continuous. A mean of $\operatorname{sgn} w$ over short intervals is continuous, and it is close to $\operatorname{sgn} w$ except near the jumps of $w$.

::: algorithm alg:refl-attain (Near-maximizers of a functional on $C[0, 1]$)
1. given a step function $w$ on $[0, 1]$, an integer $n \ge 1$ and a number $m$ of points
2. extend $w$ outside $[0, 1]$ by its values at the ends
3. for each $t$ let $f_n(t)$ be the mean of $\operatorname{sgn} w$ over $[t - \frac1{2n}, t + \frac1{2n}]$
4. return $\int_0^1 |w|$ and $\varphi_w(f_n)$, both by the midpoint rule with $m$ points
:::

```go file=examples/N7/lpdual/lpdual.go region=attain
h := 1 / (2 * float64(n))
total, value := 0.0, 0.0
for j := 0; j < m; j++ {
    t := (float64(j) + 0.5) / float64(m)
    w := step(cuts, vals, t)
    total += math.Abs(w) / float64(m)
    value += sgnMean(cuts, vals, t-h, t+h) * w / float64(m)
}
return total, value
```

Each $f_n$ is continuous with $\lVert f_n \rVert_\infty \le 1$, and $f_n \to \operatorname{sgn} w$ at each point that is not a jump. By dominated convergence $\varphi_w(f_n) \to \int_0^1 |w|$, so $\lVert \varphi_w \rVert = \int_0^1 |w|$. For $w = 1$ on $[0, \frac12)$ and $w = -1$ on $[\frac12, 1]$ the function $f_n$ is the $h_n$ above, and the program returns the gap $\int_0^1 |w| - \varphi_w(f_n) = \frac1{2n}$.

::: check chk:refl-attain
1. In $\ell^2$ let $b = e_1 + e_2$ and $x_0 = e_1$. Find the nearest point to $x_0$ in $\ker \varphi_b$.
2. Does $f \mapsto \int_0^1 t f(t) \, dt$ attain its norm on the unit ball of $C[0, 1]$?
3. For the $\varphi$ of this section, find the distance from $x_0(t) = t$ to $\ker \varphi$ in $C[0, 1]$. Is it attained?
:::
