---
title: Positive definite functions
---

In @ex:pont-decay the transforms are positive functions. If $\hat f \ge 0$, then $f$ is a sum or an integral of characters with positive weights. This section describes such functions without the transform.

::: definition def:pont-positive-definite (Positive definite function)
Let $G$ be an abelian group. A function $\varphi \colon G \to \mathbb{C}$ is a **positive definite function** if
$$ \sum_{j, k = 1}^{m} \varphi(x_j - x_k) \, z_j \, \overline{z_k} \ge 0 \qquad \text{for all } m \ge 1 , \; x_1, \dots, x_m \in G , \; z_1, \dots, z_m \in \mathbb{C} . $$ {#eq:pont-positive-definite}
:::

So the matrix $(\varphi(x_j - x_k))$ is positive semidefinite for all choices of points. For $m = 1$ this gives $\varphi(0) \ge 0$. The matrices for the points $x, 0$ are Hermitian with determinant at least $0$, so
$$ \varphi(-x) = \overline{\varphi(x)} , \qquad |\varphi(x)| \le \varphi(0) . $$ {#eq:pont-positive-bound}
Every character is positive definite, since the sum is $\big| \sum_j z_j \chi(x_j) \big|^2$. Sums and positive multiples of positive definite functions are positive definite, and so are pointwise limits. For $f \in C_c(G)$ the function $f * f^*$ is positive definite, because
$$ \sum_{j, k} (f * f^*)(x_j - x_k) \, z_j \overline{z_k} = \int_G \Big| \sum_j z_j f(x_j + y) \Big|^2 dy . $$ {#eq:pont-square}

::: proposition prop:pont-positive-measure (Transforms of positive measures)
Let $G$ be an LCA group and $\nu$ a finite positive Radon measure on $\hat G$. Then
$$ \varphi(x) = \int_{\hat G} \chi(x) \, d\nu(\chi) $$ {#eq:pont-measure}
is a continuous positive definite function on $G$ with $\varphi(0) = \nu(\hat G)$.
:::

::: proof
The sum in @eq:pont-positive-definite is $\int_{\hat G} \big| \sum_j z_j \chi(x_j) \big|^2 d\nu(\chi) \ge 0$. For continuity at $x$ let $\varepsilon > 0$, and choose a compact $C \subseteq \hat G$ with $\nu(\hat G \setminus C) < \varepsilon$. The function $(\chi, y) \mapsto \chi(y)$ is continuous on $\hat G \times G$ by @thm:fsp-evaluation. By the tube lemma $x$ has a neighbourhood $U$ with $|\chi(y) - \chi(x)| < \varepsilon$ for $\chi \in C$ and $y \in U$. Hence $|\varphi(y) - \varphi(x)| \le \varepsilon \nu(\hat G) + 2\varepsilon$ on $U$.
:::

::: example ex:pont-positive (Functions on the line)
1. The function $\cos 2\pi a x$ is positive definite, from the measure $\frac12(\delta_a + \delta_{-a})$. So is $e^{-|x|}$, from the density $\frac{2}{1 + 4\pi^2\xi^2}$ of @ex:pont-decay, by inversion.
2. The tent $\max(0, 1 - |x|)$ is $f * f^*$ for $f = 1$ on $[0, 1]$ and $0$ elsewhere, so it is positive definite by the computation @eq:pont-square. Its transform is $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2 \ge 0$.
3. The function $\varphi$ with $\varphi(x) = 1$ for $|x| \le 1$ and $0$ elsewhere is not positive definite. For the points $0, 1, 2$ the matrix is $\begin{pmatrix} 1 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$, with determinant $-1$.
:::

@fig:pont-positive-definite compares items 2 and 3. The transform of the box takes negative values, and this is the obstruction.

::: figure fig:pont-positive-definite {fig=n8-pont-positive-definite width=0.95}
Top: the tent $\max(0, 1 - |x|)$ and its transform $\big( \frac{\sin \pi\xi}{\pi\xi} \big)^2$, which is nowhere negative. Bottom: the box of half width $1$ and its transform $\frac{\sin 2\pi\xi}{\pi\xi}$. The parts below the axis are shaded. The least value is $-0.4345$.
:::

## Bochner's theorem

For $G = \mathbb{Z}$ the converse of @prop:pont-positive-measure is Herglotz's theorem (@thm:ltwo-herglotz). It writes a positive definite sequence as $c_n = \int_{\mathbb{T}} e^{-in\theta} d\mu(\theta)$, and @eq:pont-measure holds with the image $\nu$ of $\mu$ under $\theta \mapsto -\theta$. For $\mathbb{R}^n$ the converse is due to Bochner [@bochner1932].

::: theorem thm:pont-bochner (Bochner's theorem)
Let $\varphi$ be a continuous function on $\mathbb{R}^n$. Then $\varphi$ is positive definite if and only if there is a finite positive Borel measure $\nu$ on $\mathbb{R}^n$ with
$$ \varphi(x) = \int_{\mathbb{R}^n} e^{2\pi i x \cdot \xi} \, d\nu(\xi) \qquad \text{for all } x \in \mathbb{R}^n . $$ {#eq:pont-bochner}
The measure is unique, and $\nu(\mathbb{R}^n) = \varphi(0)$.
:::

::: proof
One direction is @prop:pont-positive-measure. Let $\varphi$ be continuous and positive definite. We may assume $\varphi(0) = 1$, since $\varphi = 0$ if $\varphi(0) = 0$. For $\varepsilon > 0$ let $\varphi_\varepsilon(x) = \varphi(x) e^{-\pi \varepsilon |x|^2}$. This function is continuous and integrable.

Step 1: $\varphi_\varepsilon$ is positive definite. By @thm:ftr-gaussian, $e^{-\pi\varepsilon|x|^2} = \int g(\xi) e^{2\pi i x \cdot \xi} \, d\xi$ with a function $g > 0$. So the sum in @eq:pont-positive-definite for $\varphi_\varepsilon$ is the integral over $\xi$ of $g(\xi)$ times the sum for $\varphi$ with the numbers $z_j e^{2\pi i x_j \cdot \xi}$. These sums are at least $0$.

Step 2: $\hat \varphi_\varepsilon \ge 0$. Let $Q = [0, R]^n$. The double integral
$$ \frac{1}{R^n} \int_Q \int_Q \varphi_\varepsilon(x - y) \, e^{-2\pi i (x - y) \cdot \xi} \, dx \, dy = \int_{\mathbb{R}^n} \varphi_\varepsilon(t) \, e^{-2\pi i t \cdot \xi} \prod_{j=1}^n \max\Big( 0, 1 - \frac{|t_j|}{R} \Big) \, dt $$
is a limit of Riemann sums $\sum_{j,k} \varphi_\varepsilon(x_j - x_k) z_j \overline{z_k}$ with $z_j = c \, e^{-2\pi i x_j \cdot \xi}$, so it is at least $0$. As $R \to \infty$ the right side tends to $\hat \varphi_\varepsilon(\xi)$ by dominated convergence.

Step 3: $\hat\varphi_\varepsilon$ is integrable, with $\int \hat\varphi_\varepsilon = 1$. By the multiplication formula (@thm:ftr-multiplication) and @thm:ftr-gaussian, for $\delta > 0$,
$$ \int_{\mathbb{R}^n} \hat\varphi_\varepsilon(\xi) \, e^{-\pi \delta |\xi|^2} \, d\xi = \int_{\mathbb{R}^n} \varphi_\varepsilon(x) \, \delta^{-n/2} e^{-\pi |x|^2 / \delta} \, dx \le 1 , $$
since $|\varphi_\varepsilon| \le 1$. Let $\delta \to 0$. By monotone convergence $\int \hat\varphi_\varepsilon \le 1$. So inversion (@thm:ftr-inversion) applies to the continuous function $\varphi_\varepsilon$, and
$$ \varphi_\varepsilon(x) = \int_{\mathbb{R}^n} e^{2\pi i x \cdot \xi} \, d\nu_\varepsilon(\xi) , \qquad d\nu_\varepsilon = \hat\varphi_\varepsilon(\xi) \, d\xi . $$ {#eq:pont-regularized}
At $x = 0$ this gives $\nu_\varepsilon(\mathbb{R}^n) = 1$.

Step 4: a limit of the measures. The functionals $g \mapsto \int g \, d\nu_{1/j}$, $j \ge 1$, lie in the unit ball of the dual of $C_0(\mathbb{R}^n)$, which is weak-star compact (@thm:wtop-alaoglu). By @thm:tcpt-fip the closures of the sets $\{\nu_{1/i} : i \ge j\}$ have a common point $\Lambda$. So for finitely many $g \in C_0(\mathbb{R}^n)$ there are arbitrarily large $j$ for which each $\Lambda g$ is as close as we like to $\int g \, d\nu_{1/j}$. In particular $\Lambda g \ge 0$ for $g \ge 0$. By the Riesz theorem (@thm:rmk-riesz) there is a positive measure $\nu$ with $\Lambda g = \int g \, d\nu$ for $g \in C_c(\mathbb{R}^n)$. We have $\nu(\mathbb{R}^n) \le 1$, and so the formula holds on $C_0(\mathbb{R}^n)$.

Step 5: $\nu$ represents $\varphi$. Let $f \in \mathcal{S}(\mathbb{R}^n)$ and $\check f(\xi) = \int f(x) e^{2\pi i x \cdot \xi} \, dx$, a function in $C_0(\mathbb{R}^n)$. By @eq:pont-regularized and Fubini's theorem $\int f \varphi_{1/j} = \int \check f \, d\nu_{1/j}$. The left side tends to $\int f \varphi$, and the right side comes arbitrarily close to $\int \check f \, d\nu$ for arbitrarily large $j$. Hence
$$ \int_{\mathbb{R}^n} f(x) \varphi(x) \, dx = \int_{\mathbb{R}^n} \check f \, d\nu = \int_{\mathbb{R}^n} f(x) \, \psi(x) \, dx , \qquad \psi(x) = \int_{\mathbb{R}^n} e^{2\pi i x \cdot \xi} \, d\nu(\xi) . $$ {#eq:pont-test}
This holds for all $f \in \mathcal{S}(\mathbb{R}^n)$, so $\varphi = \psi$ almost everywhere.

Step 6: no mass escapes. In a weak-star limit mass can move to infinity, so step 4 gives only $\nu(\mathbb{R}^n) \le 1$. But $\varphi$ is continuous, and so is $\psi$ by @prop:pont-positive-measure. So $\varphi = \psi$ everywhere, and at $x = 0$ we get $\nu(\mathbb{R}^n) = \psi(0) = \varphi(0) = 1$.

If two measures represent $\varphi$, then @eq:pont-test shows that they give the same integral to $\check f$ for every $f \in \mathcal{S}(\mathbb{R}^n)$. These functions are all of $\mathcal{S}(\mathbb{R}^n)$, and they are dense in $C_0(\mathbb{R}^n)$. So the measures agree by @thm:rmk-riesz.
:::

Continuity is needed. Let $\varphi(0) = 1$ and $\varphi(x) = 0$ for $x \ne 0$. For distinct points the matrix in @eq:pont-positive-definite is the identity, so $\varphi$ is positive definite. Step 5 gives $\psi = 0$, so all the mass is lost.

The theorem holds for every LCA group $G$: a continuous function is positive definite if and only if it has the form @eq:pont-measure for a finite positive Radon measure $\nu$ on $\hat G$, and $\nu$ is unique. Weil proves it in [@weil1940], and we do not. The proof does not use the theorems of the next section, which rest on it.

## A test on a finite group

On $\mathbb{Z}/N\mathbb{Z}$ the theorem becomes a computation. Let $Z(l) = \sum_j z_j e^{2\pi i jl/N}$. The inversion formula of Chapter 9 gives
$$ \sum_{j, k} f(j - k) \, z_j \overline{z_k} = \frac1N \sum_{l=0}^{N-1} \hat f(l) \, |Z(l)|^2 , \qquad \hat f(l) = \sum_j f(j) e^{-2\pi i jl/N} . $$ {#eq:pont-finite-positive}
Since $z \mapsto Z$ is a bijection of $\mathbb{C}^N$, $f$ is positive definite if and only if $\hat f(l) \ge 0$ for every $l$.

::: algorithm alg:pont-positive (Test of positive definiteness on $\mathbb{Z}/N\mathbb{Z}$)
1. input: the values $f(0), \dots, f(N - 1)$ and a tolerance $\eta \ge 0$.
2. For $l = 0, \dots, N - 1$ compute $\hat f(l)$. If $|\operatorname{Im} \hat f(l)| > \eta$ or $\operatorname{Re} \hat f(l) < -\eta$, return false.
3. output: true.
:::

```go file=examples/N8/lca/lca.go region=positive
for l := range f {
    c := at(f, l)
    if math.Abs(imag(c)) > tol || real(c) < -tol {
        return false
    }
}
return true
```

For $f(j) = e^{-|j|}$ on $\mathbb{Z}/64\mathbb{Z}$, with $|j|$ the distance to $0$, the least value of $\hat f$ is $0.4621$, and the test returns true. For the box $f(j) = 1$ for $|j| \le 8$ and $0$ elsewhere the least value is $-3.5300$, and the test returns false.

::: check chk:pont-positive-definite
1. Show that a positive definite function with $\varphi(0) = 0$ vanishes everywhere.
2. Is $\sin 2\pi x$ positive definite on $\mathbb{R}$?
3. Which measure belongs to the positive definite function $\varphi = 1$ on $\mathbb{R}$?
:::
