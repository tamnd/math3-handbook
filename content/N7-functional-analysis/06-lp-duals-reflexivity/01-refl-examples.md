---
title: Functionals given by functions
---

Hölder's inequality turns each function of $L^q$ into a bounded functional on $L^p$. This section computes the norm of this functional, and it finds the unit vector where the functional attains its norm.

Let $1 \le p \le \infty$ and $g \in L^q(\mu)$. For $f \in L^p(\mu)$ let
$$ \varphi_g(f) = \int f g \, d\mu . $$
By @thm:lsp-holder the product $f g$ is integrable, and $|\varphi_g(f)| \le \lVert g \rVert_q \lVert f \rVert_p$. So $\varphi_g$ is a bounded functional on $L^p(\mu)$ with $\lVert \varphi_g \rVert \le \lVert g \rVert_q$, and the map $g \mapsto \varphi_g$ from $L^q$ to $(L^p)^*$ is linear. For the counting measure on $\mathbb{N}$ it is the map $b \mapsto \varphi_b$ of Chapter 3.

## The norming function

::: definition def:refl-norming (Norming function)
Let $1 < p < \infty$, and let $f \in L^p(\mu)$ with $f \ne 0$. The norming function of $f$ is
$$ u_f = \frac{|f|^{p - 1} \operatorname{sgn} f}{\lVert f \rVert_p^{p - 1}} , $$
where $\operatorname{sgn} f$ is $1$, $0$ or $-1$ at the points where $f$ is positive, zero or negative.
:::

::: lean def:refl-norming
:::

Since $(p - 1) q = p$, we have $|u_f|^q = |f|^p / \lVert f \rVert_p^p$ and $f u_f = |f|^p / \lVert f \rVert_p^{p - 1}$. We integrate and get
$$ \lVert u_f \rVert_q = 1 , \qquad \varphi_{u_f}(f) = \int f u_f \, d\mu = \lVert f \rVert_p . $$
So $\varphi_{u_f}$ is a norming functional of $f$ in the sense of @thm:hahn-norming, and here it has a formula. For $p = 2$ the norming function is the unit vector $f / \lVert f \rVert_2$, as in the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet). The definition also applies to $g \in L^q$ with $p$ and $q$ exchanged, and then $u_g \in L^p$.

Hölder's inequality is an equality exactly when $f g \ge 0$ and $|f|^p$ and $|g|^q$ are in proportion, by the case of equality in @thm:lsp-holder. The pair $f$ and $u_f$ has both properties, since $|u_f|^q = |f|^p / \lVert f \rVert_p^p$. @fig:refl-holder-equality shows such a pair, and a pair that is not in proportion.

::: figure fig:refl-holder-equality {fig=n7-refl-holder-equality width=0.9}
The function $f(t) = 2 - 3t$ of $L^3[0, 1]$ and two functions $g$ with $f g \ge 0$. Left: $g = u_f$. The curves $|f|^3$ and $|g|^{3/2}$ are in proportion, and $\int_0^1 f g = \lVert f \rVert_3 \lVert g \rVert_{3/2}$. Right: $g = f$. The curves are not in proportion, and $\int_0^1 f g < \lVert f \rVert_3 \lVert g \rVert_{3/2}$.
:::

## The norm of $\varphi_g$

::: proposition prop:refl-holder-norm (The norm of a functional given by a function)
Let $1 \le p \le \infty$ and $g \in L^q(\mu)$. For $p = 1$ let $\mu$ be $\sigma$-finite. Then $\lVert \varphi_g \rVert = \lVert g \rVert_q$. For $1 < p < \infty$ and $g \ne 0$, the norm is attained on the unit sphere of $L^p$ exactly at $f = u_g$.
:::

::: proof
Hölder's inequality gives $\lVert \varphi_g \rVert \le \lVert g \rVert_q$, and we may let $g \ne 0$.

Let $1 < p < \infty$. Then $\lVert u_g \rVert_p = 1$ and $\varphi_g(u_g) = \lVert g \rVert_q$. Conversely, let $\lVert f \rVert_p = 1$ and $\int f g \, d\mu = \lVert g \rVert_q$. Then both steps of $\int f g \le \int |f g| \le \lVert f \rVert_p \lVert g \rVert_q$ are equalities. The first one gives $f g \ge 0$ almost everywhere. The second gives $|f|^p = |g|^q / \lVert g \rVert_q^q$ almost everywhere, by the case of equality in @thm:lsp-holder. So $|f| = |u_g|$, and $f$ has the sign of $g$. Hence $f = u_g$.

Let $p = \infty$ and $q = 1$. Then $f = \operatorname{sgn} g$ has $\lVert f \rVert_\infty \le 1$ and $\varphi_g(f) = \int |g| \, d\mu = \lVert g \rVert_1$.

Let $p = 1$, $q = \infty$, and $0 < c < \lVert g \rVert_\infty$. The set $A = \{ |g| > c \}$ has $\mu(A) > 0$. Since $\mu$ is $\sigma$-finite, $A$ has a subset $B$ with $0 < \mu(B) < \infty$. Let $f = \mu(B)^{-1} \mathbf{1}_B \operatorname{sgn} g$. Then $\lVert f \rVert_1 = 1$ and $\varphi_g(f) = \mu(B)^{-1} \int_B |g| \, d\mu \ge c$. So $\lVert \varphi_g \rVert \ge c$ for each $c < \lVert g \rVert_\infty$.
:::

::: lean prop:refl-holder-norm
:::

So $g \mapsto \varphi_g$ keeps norms, and it is one to one. For $p = 1$ the hypothesis on $\mu$ is needed, and the norm need not be attained (@exr:refl-l1-not-attained).

::: example ex:refl-infinite-atom (A point of infinite measure)
Let $\Omega = \{ a \}$ with $\mu(\{ a \}) = \infty$. A function $f$ with $\int |f| \, d\mu < \infty$ must have $f(a) = 0$, so $L^1(\mu) = \{ 0 \}$. Each constant lies in $L^\infty(\mu)$, so $L^\infty(\mu)$ is the line $\mathbb{R}$. Each $\varphi_g$ is the functional $0$ on $L^1(\mu)$, and $\lVert \varphi_g \rVert = 0 < \lVert g \rVert_\infty$ for $g \ne 0$.
:::

## The plan of the chapter

The map $g \mapsto \varphi_g$ is an isometry of $L^q$ into $(L^p)^*$, for $p = 1$ when $\mu$ is $\sigma$-finite. The question is whether it is onto. Section 6.2 proves that it is onto for $1 < p < \infty$ and each measure, and Section 6.3 does the same for $p = 1$ and a $\sigma$-finite measure. For $p = \infty$ it is not onto. Section 6.4 then defines reflexive spaces, and Sections 6.5 to 6.7 study them.

For a step function on $[0, 1]$ the norming function is again a step function, and a program can compute it. Let $f$ take the value $f_i$ on the $i$th of $m$ intervals of the length $1 / m$.

::: algorithm alg:refl-norming (The norming function of a step function)
1. given $1 < p < \infty$ and the values $f_1, \dots, f_m$ of a step function $f$, not all $0$
2. let $N = \big( \frac1m \sum_i |f_i|^p \big)^{1/p}$, the norm $\lVert f \rVert_p$
3. for each $i$ let $g_i = (|f_i| / N)^{p - 1} \operatorname{sgn} f_i$, the value of $u_f$ on the $i$th interval
4. return $g_1, \dots, g_m$ and the pairing $\frac1m \sum_i f_i g_i$
:::

```go file=examples/N7/lpdual/lpdual.go region=norming
m := float64(len(f))
n := 0.0
for _, v := range f {
    n += math.Pow(math.Abs(v), p)
}
n = math.Pow(n/m, 1/p)
g := make([]float64, len(f))
pair := 0.0
for i, v := range f {
    g[i] = math.Copysign(math.Pow(math.Abs(v)/n, p-1), v)
    pair += v * g[i] / m
}
return g, pair
```

The pairing equals $N$ up to rounding, which checks the identity $\int f u_f = \lVert f \rVert_p$. For the values of $1 - 2t$ at the midpoints of $1000$ intervals and $p = 3$, the program gives $N \approx 0.62996$, close to $4^{-1/3}$.

::: check chk:refl-examples
1. Find the norming function of $\mathbf{1}_{[0, 1/2]}$ in $L^p[0, 1]$, for $1 < p < \infty$.
2. Let $g(t) = t^2$ on $[0, 1]$. Find the norm of $\varphi_g$ on $L^4[0, 1]$, and the unit vector where it is attained.
3. In @ex:refl-infinite-atom, what is $L^p(\mu)$ for $1 < p < \infty$? Does this contradict @prop:refl-holder-norm?
:::
