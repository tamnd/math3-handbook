---
title: Hermite functions
---

Section 6.2 found that $e^{-\pi x^2}$ and $x e^{-\pi x^2}$ are eigenvectors of the transform, with eigenvalues $1$ and $-i$. This section finds a complete orthonormal system of eigenvectors. Then $\mathcal{F}$ acts on $L^2(\mathbb{R})$ as a diagonal matrix with the entries $1, -i, -1, i$, repeated.

## Hermite polynomials

The Hermite polynomials are given by Rodrigues' formula
$$ H_n(y) = (-1)^n e^{y^2} \frac{d^n}{dy^n} e^{-y^2} , \qquad n \ge 0 . $$ {#eq:plch-rodrigues}
Differentiate $(-1)^n \frac{d^n}{dy^n} e^{-y^2} = H_n(y) e^{-y^2}$ once more and multiply by $-e^{y^2}$. This gives
$$ H_{n+1}(y) = 2y H_n(y) - H_n'(y) . $$ {#eq:plch-hermite-step}
By induction, $H_n$ is a real polynomial of degree $n$ with leading coefficient $2^n$, and $H_n(-y) = (-1)^n H_n(y)$. The first five are
$$ H_0 = 1 , \quad H_1 = 2y , \quad H_2 = 4y^2 - 2 , \quad H_3 = 8y^3 - 12y , \quad H_4 = 16y^4 - 48y^2 + 12 . $$

We also need $H_n' = 2n H_{n-1}$ for $n \ge 1$. It holds for $n = 1$. Suppose it holds for some $n \ge 1$. Differentiating @eq:plch-hermite-step and using @eq:plch-hermite-step at $n - 1$,
$$ H_{n+1}' = 2H_n + 2y H_n' - H_n'' = 2H_n + 2n \big( 2y H_{n-1} - H_{n-1}' \big) = 2(n+1) H_n . $$
So it holds for all $n \ge 1$, and @eq:plch-hermite-step becomes the three-term recurrence
$$ H_{n+1}(y) = 2y H_n(y) - 2n H_{n-1}(y) . $$ {#eq:plch-hermite-recurrence}

::: definition def:plch-hermite (Hermite functions)
For $n \ge 0$, the $n$th **Hermite function** is
$$ h_n(x) = H_n(\sqrt{2\pi} \, x) \, e^{-\pi x^2} . $$
:::

::: lean def:plch-hermite
:::

Each $h_n$ is a polynomial times a Gaussian, so it lies in $\mathcal{S}(\mathbb{R})$. With $y = \sqrt{2\pi} \, x$ we have $\pi x^2 = \frac{y^2}{2}$, so $h_n(x) = H_n(y) e^{-y^2/2}$, and $h_0(x) = e^{-\pi x^2}$.

## Orthogonality and the transform

Let $m \le n$. Substitute $y = \sqrt{2\pi} \, x$, insert @eq:plch-rodrigues for $H_n$, and integrate by parts $n$ times. The boundary terms are polynomials times $e^{-y^2}$, which vanish at $\pm\infty$. So
$$ \langle h_m, h_n \rangle = \frac{1}{\sqrt{2\pi}} \int H_m(y) H_n(y) e^{-y^2} \, dy = \frac{1}{\sqrt{2\pi}} \int \Big( \frac{d^n}{dy^n} H_m(y) \Big) e^{-y^2} \, dy . $$
For $m < n$ the $n$th derivative of $H_m$ is $0$. For $m = n$ it is the constant $2^n n!$, and $\int e^{-y^2} dy = \sqrt{\pi}$. Hence the $h_n$ are orthogonal, with
$$ \lVert h_n \rVert_2^2 = 2^{n - 1/2} \, n! , \qquad e_n = \frac{h_n}{\lVert h_n \rVert_2} . $$ {#eq:plch-hermite-norm}
@fig:plch-hermite shows $e_0$ to $e_4$.

The eigenvector property comes from an operator that raises the index. For $g \in \mathcal{S}(\mathbb{R})$ let $C g(x) = x g(x) - \frac{1}{2\pi} g'(x)$. By the rules for derivatives and moments in @prop:ftr-derivative, the transform of $g'$ is $2\pi i \xi \hat g$, and the transform of $x g$ is $\frac{i}{2\pi} \hat g'$. Hence
$$ \widehat{C g}(\xi) = \frac{i}{2\pi} \hat g'(\xi) - i \xi \hat g(\xi) = -i \, C \hat g(\xi) . $$ {#eq:plch-ladder}

::: proposition prop:plch-hermite-transform (Transforms of Hermite functions) {lean="none: Mathlib has no Hermite functions"}
For every $n \ge 0$, $\hat h_n = (-i)^n h_n$.
:::

::: proof
With $y = \sqrt{2\pi} \, x$ we have $\frac{1}{2\pi} \frac{d}{dx} = \frac{1}{\sqrt{2\pi}} \frac{d}{dy}$, so $C = \frac{1}{\sqrt{2\pi}} (y - \frac{d}{dy})$. By @eq:plch-hermite-step,
$$ C h_n = \frac{1}{\sqrt{2\pi}} \big( 2y H_n(y) - H_n'(y) \big) e^{-y^2/2} = \frac{1}{\sqrt{2\pi}} \, h_{n+1} . $$
We use induction on $n$. For $n = 0$, $\hat h_0 = h_0$ is the transform of the Gaussian. If $\hat h_n = (-i)^n h_n$, then by @eq:plch-ladder
$$ \hat h_{n+1} = \sqrt{2\pi} \, \widehat{C h_n} = -i \sqrt{2\pi} \, C \hat h_n = (-i)^{n+1} \sqrt{2\pi} \, C h_n = (-i)^{n+1} h_{n+1} . $$
:::

::: figure fig:plch-hermite {fig=n8-plch-hermite width=0.95}
The normalized Hermite functions $e_0, \dots, e_4$ on $[-3, 3]$. The function $e_n$ has $n$ zeros and the parity of $n$. At $0$ the even ones take the values $1.1892$, $-0.8409$ and $0.7282$.
:::

::: theorem thm:plch-hermite-basis (The Hermite basis) {lean="none: Mathlib has no Hermite functions and no Hermite basis of L2 of the line"}
The functions $e_0, e_1, e_2, \dots$ form a [[complete-orthonormal-system|complete orthonormal system]] of $L^2(\mathbb{R})$.
:::

::: proof
They are orthonormal by @eq:plch-hermite-norm. Let $f \in L^2(\mathbb{R})$ with $\langle h_n, f \rangle = 0$ for all $n$. Since $H_n$ has degree $n$ and leading coefficient $2^n$, each power $x^k$ is a combination of $H_0(\sqrt{2\pi} x), \dots, H_k(\sqrt{2\pi} x)$. So $\int x^k \varphi(x) \, dx = 0$ for all $k \ge 0$, where $\varphi(x) = f(x) e^{-\pi x^2}$.

Fix $\xi$. The partial sums of $e^{-2\pi i x \xi} = \sum_k \frac{(-2\pi i x \xi)^k}{k!}$ are bounded by $e^{2\pi |x \xi|}$. By the Cauchy-Schwarz inequality,
$$ \int |f(x)| e^{-\pi x^2 + 2\pi |x \xi|} \, dx \le \lVert f \rVert_2 \Big( \int e^{-2\pi x^2 + 4\pi |x \xi|} \, dx \Big)^{1/2} < \infty . $$
So dominated convergence allows us to integrate the series term by term, and $\hat \varphi(\xi) = \sum_k \frac{(-2\pi i \xi)^k}{k!} \int x^k \varphi(x) \, dx = 0$. The function $\varphi$ is integrable, so $\varphi = 0$ almost everywhere by @cor:ftr-injective. Hence $f = 0$ almost everywhere, and the system is complete by @def:hilb-complete-system.
:::

::: corollary cor:plch-eigenvalues (The transform is diagonal) {lean="none: Mathlib has no Hermite basis and no spectral decomposition of the transform"}
For $f \in L^2(\mathbb{R})$,
$$ \mathcal{F} f = \sum_{n=0}^{\infty} (-i)^n \langle e_n, f \rangle \, e_n . $$
The eigenvalues of $\mathcal{F}$ are $1, -i, -1, i$ (@fig:plch-eigenvalues). The eigenspace of $(-i)^k$ is the closed span of the $e_n$ with $n \equiv k \pmod 4$, and $L^2(\mathbb{R})$ is the orthogonal sum of the four eigenspaces. Moreover $\mathcal{F}^4 = I$, and $\mathcal{F}^2 f(x) = f(-x)$.
:::

::: proof
By @thm:hilb-parseval, $f = \sum \langle e_n, f \rangle e_n$. Apply the continuous linear map $\mathcal{F}$ and @prop:plch-hermite-transform. Then $\langle e_n, \mathcal{F} f \rangle = (-i)^n \langle e_n, f \rangle$. If $\mathcal{F} f = \lambda f$ with $f \ne 0$, choose $n$ with $\langle e_n, f \rangle \ne 0$; comparing coefficients gives $\lambda = (-i)^n$. Each of the four values is taken, by $e_0, e_1, e_2, e_3$. And $\mathcal{F} f = (-i)^k f$ exactly when $\langle e_n, f \rangle = 0$ for all $n \not\equiv k \pmod 4$. Since $(-i)^{4n} = 1$, $\mathcal{F}^4 f = f$. Finally $(-i)^{2n} = (-1)^n$ and $e_n(-x) = (-1)^n e_n(x)$, so $\mathcal{F}^2 f = \sum \langle e_n, f \rangle e_n(-x) = f(-x)$.
:::

::: figure fig:plch-eigenvalues {fig=n8-plch-eigenvalues width=0.6}
The four eigenvalues $1, -i, -1, i$ of $\mathcal{F}$ on the unit circle, each with the Hermite functions in its eigenspace. The transform turns each $e_n$ by the angle $-\frac{n\pi}{2}$.
:::

By @exr:plch-oscillator the $h_n$ are also eigenfunctions of the harmonic oscillator $-\frac{d^2}{dx^2} + 4\pi^2 x^2$, which commutes with $\mathcal{F}$.

## Computing Hermite functions

For large $n$ and $|y|$ the polynomial $H_n(y)$ overflows in floating point and $e^{-y^2/2}$ underflows, so their product cannot be formed, even where $e_n$ has moderate size. Divide @eq:plch-hermite-recurrence by $(2^{n+1} (n+1)!)^{1/2}$ instead. With $u_n = H_n(y) e^{-y^2/2} / (2^n n!)^{1/2}$ it becomes
$$ u_{n+1} = \sqrt{\tfrac{2}{n+1}} \, y \, u_n - \sqrt{\tfrac{n}{n+1}} \, u_{n-1} , \qquad e_n(x) = 2^{1/4} \, u_n(\sqrt{2\pi} \, x) , $$
by @eq:plch-hermite-norm. The numbers $u_n$ stay of moderate size.

::: algorithm alg:plch-hermite (Hermite functions by the normalized recurrence)
1. input: a number $n \ge 1$ of functions and a point $x$
2. let $y = \sqrt{2\pi} \, x$, $u_{-1} = 0$ and $u_0 = e^{-y^2/2}$
3. for $k = 0, \dots, n-2$, let $u_{k+1} = \sqrt{2/(k+1)} \, y \, u_k - \sqrt{k/(k+1)} \, u_{k-1}$
4. return $e_k(x) = 2^{1/4} u_k$ for $k = 0, \dots, n-1$
:::

```go file=examples/N8/plancherel/plancherel.go region=hermite
y := math.Sqrt(2*math.Pi) * x
prev, cur := 0.0, math.Exp(-y*y/2)
for k := 0; k < n; k++ {
    e[k] = math.Pow(2, 0.25) * cur
    next := math.Sqrt(2/float64(k+1))*y*cur - math.Sqrt(float64(k)/float64(k+1))*prev
    prev, cur = cur, next
}
```

The Compute exercise uses the algorithm to check orthonormality and @prop:plch-hermite-transform for the first $20$ functions.

::: check chk:plch-hermite
1. Compute $H_2$ from $H_1$ by @eq:plch-hermite-step, and $H_3$ by @eq:plch-hermite-recurrence.
2. What is $\lVert h_2 \rVert_2^2$?
3. Let $f = e_1 + e_3$. Compute $\mathcal{F} f$, and decide whether $f$ is an eigenvector.
:::
