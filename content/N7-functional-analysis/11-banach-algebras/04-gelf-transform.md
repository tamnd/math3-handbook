---
title: The Gelfand transform
---

Each element of $A$ now becomes a continuous function on the compact space $\Delta(A)$. In this section $A$ is again a commutative Banach algebra with unit.

::: definition def:gelf-transform (Gelfand transform)
The **Gelfand transform** of $a \in A$ is the function $\hat{a} \colon \Delta(A) \to \mathbb{C}$, $\hat{a}(\varphi) = \varphi(a)$.
:::

For $A = C(K)$, identify $\Delta(A)$ with $K$ by @prop:gelf-ck-characters. Then $\hat{f}(\delta_s) = f(s)$, so the transform of $f$ is $f$ itself.

::: theorem thm:gelf-transform (Properties of the Gelfand transform)
1. Each $\hat{a}$ is continuous on $\Delta(A)$, and $a \mapsto \hat{a}$ is a homomorphism of algebras from $A$ to $C(\Delta(A))$, with $\hat{1} = 1$.
2. The range of $\hat{a}$ is $\sigma(a)$.
3. $\lVert \hat{a} \rVert_\infty = r(a) \le \lVert a \rVert$.
4. $a$ is invertible if and only if $\hat{a}$ has no zero.
:::

::: proof
For part 1, $\hat{a}$ is continuous by the definition of the weak-star topology. The map $a \mapsto \hat{a}$ is linear, $\widehat{a b}(\varphi) = \varphi(a) \varphi(b) = \hat{a}(\varphi) \hat{b}(\varphi)$, and $\hat{1}(\varphi) = \varphi(1) = 1$.

For part 2, $\hat{a}(\varphi) = \varphi(a) \in \sigma(a)$ by @lem:gelf-character-norm. Let $z \in \sigma(a)$. Then $z - a$ is not invertible, and part 2 of @prop:gelf-maximal gives a character with $\varphi(z - a) = 0$, that is, $\hat{a}(\varphi) = z$.

Part 3 follows from part 2 and @prop:gelf-radius, and part 4 is part 2 with $z = 0$.
:::

So the transform turns the question "is $a$ invertible?" into the question "does $\hat{a}$ vanish?". The transform need not be one to one. Its kernel is the set of the $a$ with $r(a) = 0$, by part 3. The norm of $\hat{a}$ can be smaller than $\lVert a \rVert$. We now compute the transform for the algebras of Section 11.2.

## The algebra of the circle

::: proposition prop:gelf-l1-characters (The characters of $\ell^1(\mathbb{Z})$)
For $w \in \mathbb{T}$, the map $\varphi_w(x) = \sum_{n \in \mathbb{Z}} x_n w^n$ is a character of $\ell^1(\mathbb{Z})$. Each character has this form, and $w \mapsto \varphi_w$ is a homeomorphism of $\mathbb{T}$ onto $\Delta(\ell^1(\mathbb{Z}))$.
:::

::: proof
For $|w| = 1$ the series converges absolutely, and $\varphi_w(x * y) = \varphi_w(x) \varphi_w(y)$ by the grouping of Section 11.1, with $w$ in place of $e^{i t}$. So $\varphi_w$ is a character. Let $\varphi$ be a character, and $w = \varphi(e_1)$. Then $|w| \le \lVert e_1 \rVert_1 = 1$ by @lem:gelf-character-norm. Also $e_1 * e_{-1} = e_0$, so $\varphi(e_{-1}) = 1/w$, and $|1/w| \le 1$. Hence $|w| = 1$, and $\varphi(e_n) = w^n$ for each $n \in \mathbb{Z}$. Each $x \in \ell^1(\mathbb{Z})$ is the sum $\sum_n x_n e_n$, convergent in $\ell^1(\mathbb{Z})$, and $\varphi$ is continuous. So $\varphi(x) = \sum_n x_n w^n = \varphi_w(x)$.

The map $w \mapsto \varphi_w$ is one to one, since $\varphi_w(e_1) = w$. It is continuous for the weak-star topology, since each $w \mapsto \varphi_w(x)$ is a uniform limit of polynomials in $w$ and $1/w$ on $\mathbb{T}$. A continuous bijection of the compact space $\mathbb{T}$ onto the Hausdorff space $\Delta(\ell^1(\mathbb{Z}))$ is a homeomorphism (@thm:tcpt-homeomorphism).
:::

@fig:gelf-circle shows a character as a point $w$ of the circle. The values $\varphi(e_n) = w^n$ fix all the other values.

::: figure fig:gelf-circle {fig=n7-gelf-circle width=0.5}
A character $\varphi$ of $\ell^1(\mathbb{Z})$ is the point $w = \varphi(e_1)$ of the unit circle. The powers $w^n = \varphi(e_n)$ for $n = 1, \dots, 5$ go round the circle, and $w^{-1} = \varphi(e_{-1})$ is the mirror image of $w$.
:::

With $w = e^{i t}$, the transform of $x$ is $\hat{x}(\varphi_{e^{i t}}) = \sum_n x_n e^{i n t}$. So the Gelfand transform of $\ell^1(\mathbb{Z})$ is the Fourier series, and $\Delta(\ell^1(\mathbb{Z}))$ is the circle on which it lives. By part 2 of @thm:gelf-transform, the spectrum of $x$ is the range of its Fourier series. @fig:gelf-transform shows an example.

::: figure fig:gelf-transform {fig=n7-gelf-transform width=0.95}
Left: the element $x = e_1 + \frac12 e_{-2}$ of $\ell^1(\mathbb{Z})$. Right: the range of its transform $e^{i t} + \frac12 e^{-2 i t}$ in the complex plane, which is $\sigma(x)$. The curve winds around $0$, but it does not pass through $0$, so $x$ is invertible.
:::

The spectrum in the figure is the curve, not the region inside it. Since $|e^{i t} + \frac12 e^{-2 i t}| = |e^{3 i t} + \frac12| \ge \frac12$, the transform has no zero.

## Wiener's lemma

::: theorem thm:gelf-wiener (Wiener's lemma)
Let $f(t) = \sum_n c_n e^{i n t}$ with $\sum_n |c_n| < \infty$, and suppose that $f(t) \ne 0$ for each $t \in \mathbb{R}$. Then $1/f(t) = \sum_n d_n e^{i n t}$ with $\sum_n |d_n| < \infty$.
:::

::: proof
Let $x = (c_n) \in \ell^1(\mathbb{Z})$. By @prop:gelf-l1-characters, each character is $\varphi_{e^{i t}}$ for some $t$, and $\hat{x}(\varphi_{e^{i t}}) = f(t) \ne 0$. By part 4 of @thm:gelf-transform, $x$ has an inverse $y = (d_n)$ in $\ell^1(\mathbb{Z})$. Let $g(t) = \sum_n d_n e^{i n t}$. By @eq:gelf-product, $f g$ is the series of $x * y = e_0$, so $f g = 1$ and $g = 1/f$.
:::

The proof never estimated a coefficient of $1/f$. All the analysis is in Gelfand-Mazur, in Zorn's lemma, and in the description of the characters.

## Computing the coefficients

The lemma gives $\sum_n |d_n| < \infty$, and this is what makes the coefficients of $1/f$ computable. Sample $1/f$ at the $N$ points $t_j = 2 \pi j / N$, and put
$$ \tilde{d}_n = \frac{1}{N} \sum_{j = 0}^{N - 1} \frac{e^{-i n t_j}}{f(t_j)} = \sum_{m \in \mathbb{Z}} d_{n + m N} . $$
For the second equality, put $1/f(t_j) = \sum_k d_k e^{i k t_j}$, which converges absolutely, and use that $\frac{1}{N} \sum_j e^{i (k - n) t_j}$ is $1$ if $N$ divides $k - n$ and $0$ otherwise. So for $|n| < N/2$ the error $|\tilde{d}_n - d_n|$ is at most $\sum_{|k| > N/2} |d_k|$, which tends to $0$ as $N \to \infty$.

::: algorithm alg:gelf-inverse (The coefficients of $1/f$)
1. given the finitely many nonzero coefficients $c_n$ of $f$, and a power of two $N$
2. for $j = 0, \dots, N - 1$, compute $f(t_j)$; if some $|f(t_j)| < 10^{-12}$, report that $f$ has a zero
3. apply the fast Fourier transform to the values $1/f(t_j)$, and divide by $N$
4. return $\tilde{d}_n$ for $-N/2 < n \le N/2$
:::

```go file=examples/N7/gelfand/gelfand.go region=inverse
a := make([]complex128, n)
for j := range n {
    t := 2 * math.Pi * float64(j) / float64(n)
    f := complex(0, 0)
    for k, c := range x.C {
        f += complex(c, 0) * cmplx.Exp(complex(0, float64(x.Lo+k)*t))
    }
    if cmplx.Abs(f) < 1e-12 {
        return nil, ErrZero
    }
    a[j] = 1 / f
}
fft(a)
c := make([]complex128, n)
for m := -n/2 + 1; m <= n/2; m++ {
    c[m+n/2-1] = a[(m+n)%n] / complex(float64(n), 0)
}
return c, nil
```

A product of two finite sequences comes from @eq:gelf-product, and it tests the result.

::: algorithm alg:gelf-convolution (The product of two finite sequences)
1. given $x_n$ for $p \le n < p + k$ and $y_m$ for $q \le m < q + l$
2. set $z_n = 0$ for $p + q \le n < p + q + k + l - 1$
3. for each pair $(n, m)$, add $x_n y_m$ to $z_{n + m}$
4. return $z$
:::

```go file=examples/N7/gelfand/gelfand.go region=convolution
z := Seq{Lo: x.Lo + y.Lo, C: make([]float64, len(x.C)+len(y.C)-1)}
for i, a := range x.C {
    for j, b := range y.C {
        z.C[i+j] += a * b
    }
}
return z
```

For $f = 2 + \cos t$ and $N = 64$, the values $\tilde{d}_n$ agree with @eq:gelf-two-plus-cos to within $10^{-12}$. For $N = 8$ the error in $d_0$ is $3.07 \times 10^{-5}$. For $x = e_0 - \frac12 e_1$ and $N = 128$, the first $40$ computed coefficients form a sequence $y$ with $x * y = e_0 - 2^{-40} e_{40}$, to within $10^{-15}$.

## The disc

On the subalgebra $\ell^1(\mathbb{N})$ there are more characters, since $e_1$ has no inverse there.

::: proposition prop:gelf-disc (The characters of $\ell^1(\mathbb{N})$ and of the disc algebra)
1. For $w \in \overline{\mathbb{D}}$, the map $\varphi_w(x) = \sum_{n \ge 0} x_n w^n$ is a character of $\ell^1(\mathbb{N})$. Each character has this form, and $w \mapsto \varphi_w$ is a homeomorphism of $\overline{\mathbb{D}}$ onto $\Delta(\ell^1(\mathbb{N}))$.
2. The characters of $\mathcal{A}(\mathbb{D})$ are the evaluations $f \mapsto f(w)$ at the points $w \in \overline{\mathbb{D}}$, and the same map is a homeomorphism of $\overline{\mathbb{D}}$ onto $\Delta(\mathcal{A}(\mathbb{D}))$.
:::

::: proof
For part 1, the series converges absolutely for $|w| \le 1$, and $\varphi_w$ is multiplicative as in @prop:gelf-l1-characters. Let $\varphi$ be a character, and $w = \varphi(e_1)$. Then $|w| \le 1$, $\varphi(e_n) = w^n$ for $n \ge 0$, and $\varphi = \varphi_w$ by continuity. The rest is as in @prop:gelf-l1-characters, with $\overline{\mathbb{D}}$ in place of $\mathbb{T}$.

For part 2, an evaluation at $w \in \overline{\mathbb{D}}$ is a character. Let $\varphi$ be a character, and $w = \varphi(u)$ for the function $u(z) = z$. Then $|w| \le \lVert u \rVert_\infty = 1$, and $\varphi(p) = p(w)$ for each polynomial $p$. Each $f \in \mathcal{A}(\mathbb{D})$ is a uniform limit of polynomials $p_k$, and $\varphi$ is continuous, so $\varphi(f) = \lim p_k(w) = f(w)$. The map is one to one, since the value at $u$ is $w$. It is continuous by @prop:wtop-dirac for $K = \overline{\mathbb{D}}$, since the restriction to $\mathcal{A}(\mathbb{D})$ keeps weak-star convergence. Apply @thm:tcpt-homeomorphism.
:::

So $e_1$ has the spectrum $\mathbb{T}$ in $\ell^1(\mathbb{Z})$ and $\overline{\mathbb{D}}$ in $\ell^1(\mathbb{N})$. In general, for $x \in \ell^1(\mathbb{N})$ the transform is the power series $\hat{x}(w) = \sum_n x_n w^n$ on the closed disc. Its range is the spectrum of $x$ in $\ell^1(\mathbb{N})$. In $\ell^1(\mathbb{Z})$ only the values on the circle count. @fig:gelf-disc shows an element whose spectrum changes in this way.

::: figure fig:gelf-disc {fig=n7-gelf-disc width=0.95}
Left: circles of the radii $\frac14$, $\frac12$, $\frac34$ and $1$ in the closed disc. Right: their images under the transform $\hat{x}(w) = w + 0.4 w^2$ of $x = e_1 + 0.4 e_2 \in \ell^1(\mathbb{N})$. The shaded region is the spectrum of $x$ in $\ell^1(\mathbb{N})$. Its spectrum in $\ell^1(\mathbb{Z})$ is only the outer curve.
:::

In the figure, $\hat{x}(0) = 0$, so $x$ is not invertible in $\ell^1(\mathbb{N})$. On the circle $|w + 0.4 w^2| = |1 + 0.4 w| \ge 0.6$, so $x$ is invertible in $\ell^1(\mathbb{Z})$.

::: check chk:gelf-transform
1. Find $\sigma(x)$ in $\ell^1(\mathbb{Z})$ for $x = e_1 + e_{-1}$.
2. Is $e_0 + e_1 + e_2$ invertible in $\ell^1(\mathbb{Z})$?
3. Let $x \in \ell^1(\mathbb{N})$ with $x_n \ge 0$ for each $n$. Show that $r(x) = \lVert x \rVert_1$.
:::
