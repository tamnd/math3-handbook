---
title: Plancherel and inversion
---

The inversion formula has an integral over $\hat G$, so it needs a Haar measure there. By @prop:pont-gelfand the group $\hat G$ is an LCA group and has one, up to a factor. The formula itself fixes the factor.

::: theorem thm:pont-inversion (Inversion on $G$)
Let $G$ be an LCA group with the Haar measure $dx$. There is exactly one Haar measure $d\chi$ on $\hat G$ such that every $f \in L^1(G)$ with $\hat f \in L^1(\hat G)$ satisfies
$$ f(x) = \int_{\hat G} \hat f(\chi) \, \chi(x) \, d\chi $$ {#eq:pont-inversion}
for almost every $x \in G$, and for every $x$ if $f$ is continuous.
:::

The measure $d\chi$ is the dual measure of $dx$. If we replace $dx$ by $c \, dx$, then $\hat f$ is multiplied by $c$, so $d\chi$ is replaced by $c^{-1} d\chi$.

::: theorem thm:pont-plancherel (Plancherel's theorem on $G$)
Let $G$ be an LCA group, and give $\hat G$ the dual measure. If $f \in L^1(G) \cap L^2(G)$, then $\hat f \in L^2(\hat G)$ and
$$ \int_G |f(x)|^2 \, dx = \int_{\hat G} |\hat f(\chi)|^2 \, d\chi . $$ {#eq:pont-plancherel}
The map $f \mapsto \hat f$ extends in exactly one way to a unitary operator from $L^2(G)$ onto $L^2(\hat G)$.
:::

We prove both theorems for the four groups of Section 10.1. For general $G$ we only state them, with the source [@weil1940].

::: proof (The four groups)
Existence and Plancherel's theorem, group by group:

- $G = \mathbb{R}^n$ with $dx$. The dual measure is $d\xi$, by @thm:ftr-inversion and @thm:plch-plancherel.
- $G = \mathbb{T}$ with $\frac{d\theta}{2\pi}$. The dual measure is counting measure on $\mathbb{Z}$. If $\sum |\hat f(n)| < \infty$, then $f(\theta) = \sum_n \hat f(n) e^{in\theta}$ by @thm:fser-absolute-convergence. Plancherel's theorem is Parseval's identity with the theorem of Riesz and Fischer (@thm:ltwo-riesz-fischer).
- $G = \mathbb{Z}$ with counting measure. The dual measure is $\frac{d\theta}{2\pi}$. For $f \in \ell^1(\mathbb{Z})$ the series $\hat f(\theta) = \sum_n f(n) e^{-in\theta}$ converges uniformly, and integration term by term gives $f(m) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \hat f(\theta) e^{im\theta} \, d\theta$. The function $\hat f(-\theta)$ has the coefficients $f(n)$, so $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ by Parseval's identity. The operator $f \mapsto \hat f$ on $\ell^2(\mathbb{Z})$ is the inverse of the unitary operator of @thm:ltwo-riesz-fischer, followed by $\theta \mapsto -\theta$. So it is unitary and onto.
- $G = \mathbb{Z}/N\mathbb{Z}$ with counting measure. The dual measure has the mass $\frac1N$ at each point. Indeed $\sum_{k=0}^{N-1} e^{2\pi i (j - l) k/N}$ is $N$ for $j = l$ and $0$ otherwise, so $\frac1N \sum_k \hat f(k) e^{2\pi i jk/N} = f(j)$. The same relation gives $\frac1N \sum_k |\hat f(k)|^2 = \sum_j |f(j)|^2$.

The dual measure is unique. Any other Haar measure on $\hat G$ is $c \, d\chi$, and @eq:pont-inversion for it and one $f \ne 0$ gives $c = 1$. The extension is unique since $L^1(G) \cap L^2(G)$ is dense in $L^2(G)$.
:::

In general one starts from Bochner's theorem on $G$. For $f \in C_c(G)$ the function $f * f^*$ is positive definite by @eq:pont-square, so it is given by a finite measure $\nu_f$ on $\hat G$. The transform of $f * f^*$ is $|\hat f|^2$. One shows that $d\nu_f = |\hat f|^2 \, d\chi$ with one Haar measure $d\chi$ for all $f$. Then @eq:pont-measure at $x = 0$ is @eq:pont-plancherel. The proof of @thm:pont-bochner used inversion only on $\mathbb{R}^n$, from Chapter 5, so there is no circle.

## The factors in the four cases

The rule is now one sentence: a factor $c$ on the group is a factor $c^{-1}$ on the dual. @fig:pont-scalings shows the pairs of measures. For $\mathbb{R}$ with the characters written as $e^{ix\xi}$ the dual measure is $\frac{d\xi}{2\pi}$, since $\xi$ is then $2\pi$ times our coordinate. If $\mathbb{Z}/N\mathbb{Z}$ has total mass $1$, then $\hat f$ is the mean of Chapter 9, and the dual measure is counting measure. The inversion formula of Chapter 9 has no factor for that reason.

::: figure fig:pont-scalings {fig=n8-pont-scalings width=0.95}
Haar measures and their duals. Each bar gives the mass of a point of a discrete group, or the density with respect to $dx$, $d\theta$ or $d\xi$. Left: the measures of the groups $\mathbb{R}$, $\mathbb{T}$, $\mathbb{Z}$, $\mathbb{Z}/8\mathbb{Z}$, and $\mathbb{Z}/8\mathbb{Z}$ with total mass $1$. Right: the dual measures, on $\mathbb{R}$, $\mathbb{Z}$, $\mathbb{T}$ and twice on $\mathbb{Z}/8\mathbb{Z}$.
:::

A finite group is compact and discrete, and the scaling can also be placed between the two. Let each point of $\mathbb{Z}/N\mathbb{Z}$ have the mass $h = N^{-1/2}$. The dual measure has the mass $\frac{1}{Nh} = h$, so both groups carry the same measure. With the point $j$ at $x_j = jh$ and the character $\chi_k$ at $\xi_k = kh$, where $-\frac N2 \le j, k < \frac N2$, we have $e^{2\pi i jk/N} = e^{2\pi i x_j \xi_k}$. So
$$ \hat f(k) = h \sum_j f(x_j) \, e^{-2\pi i x_j \xi_k} $$ {#eq:pont-scaled}
is a Riemann sum with step $h$ for the transform on $\mathbb{R}$, over an interval of length $\sqrt N$. As $N$ grows, the step tends to $0$ and the interval to $\mathbb{R}$.

::: algorithm alg:pont-scaling (The transform on $\mathbb{Z}/N\mathbb{Z}$ scaled to $\mathbb{R}$)
1. input: a function $f$ on $\mathbb{R}$ and an even $N$. Let $h = N^{-1/2}$.
2. For $-\frac N2 \le j < \frac N2$ store the sample $f(jh)$ at the index $j \bmod N$.
3. For $-\frac N2 \le k < \frac N2$ compute $h$ times the transform of the samples at $k$.
4. output: the approximations of $\hat f(kh)$.
:::

```go file=examples/N8/lca/lca.go region=scaling
h := 1 / math.Sqrt(float64(n))
y := make([]complex128, n)
for j := -n / 2; j < n/2; j++ {
    y[(j+n)%n] = f(float64(j) * h)
}
for k := -n / 2; k < n/2; k++ {
    out[k+n/2] = complex(h, 0) * at(y, (k+n)%n)
}
```

For the Gaussian $e^{-\pi x^2}$ and $N = 16$ the largest error at the points $\xi_k$ is $2.7 \cdot 10^{-6}$, and for $N = 64$ it is below $10^{-14}$. So the transform on $\mathbb{R}$ is a limit of transforms on finite groups, and the measures of both sides converge with it.

::: check chk:pont-plancherel
1. The Haar measure of $\mathbb{T}$ is changed to $d\theta$, with total mass $2\pi$. What is the dual measure on $\mathbb{Z}$?
2. Write @eq:pont-plancherel for $G = \mathbb{Z}$ and $f(n) = 2^{-|n|}$, and find the value of both sides.
3. Which mass $h$ of the points of $\mathbb{Z}/100\mathbb{Z}$ makes the dual measure equal to the measure itself?
:::
