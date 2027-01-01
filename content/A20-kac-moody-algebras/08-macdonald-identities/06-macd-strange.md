---
title: The strange formula
---

The exponent $n(\beta)$ of the Macdonald identity contains the number $|\dot\rho|^2/(2h^\vee)$. This number is always $\dim \dot{\mathfrak{g}}/24$. So a shift of the exponents by $\dim \dot{\mathfrak{g}}/24$ turns them into squared lengths.

## The statement

::: theorem thm:macd-strange (Strange formula) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Let $\dot{\mathfrak{g}}$ be a simple Lie algebra, with the normalized form and the dual Coxeter number $h^\vee$. Then
$$ |\dot\rho|^2 = \frac{h^\vee \dim \dot{\mathfrak{g}}}{12} . $$ {#eq:macd-strange}
:::

This is the **strange formula**. Macdonald quotes it under this name from the book of Freudenthal and de Vries [@macdonald1972, p. 95]. He and Demazure write it for the Killing form, where it reads $|\dot\rho|^2 = \dim \dot{\mathfrak{g}}/24$ [@demazure1977, p. 192]. The proof of @lem:macd-trace below shows that the two forms agree.

For $\mathfrak{sl}_2$ we have $\dot\rho = \alpha/2$, so $|\dot\rho|^2 = \frac12$, and $h^\vee \dim \dot{\mathfrak{g}}/12 = 2 \cdot 3/12 = \frac12$. For $\mathfrak{sl}_3$ we have $\dot\rho = \theta$, so $|\dot\rho|^2 = 2$, and $3 \cdot 8/12 = 2$. The table gives both sides for all types. The column $h^\vee$ is the table of @sec:gcmx-marks, and $\dim \dot{\mathfrak{g}} = \ell + |\dot\Delta|$.

| Type | $h^\vee$ | $\dim \dot{\mathfrak{g}}$ | $\lvert\dot\rho\rvert^2$ |
| --- | --- | --- | --- |
| $A_\ell$ | $\ell + 1$ | $\ell(\ell + 2)$ | $\ell(\ell + 1)(\ell + 2)/12$ |
| $B_\ell$ | $2\ell - 1$ | $\ell(2\ell + 1)$ | $\ell(2\ell + 1)(2\ell - 1)/12$ |
| $C_\ell$ | $\ell + 1$ | $\ell(2\ell + 1)$ | $\ell(2\ell + 1)(\ell + 1)/12$ |
| $D_\ell$ | $2\ell - 2$ | $\ell(2\ell - 1)$ | $\ell(2\ell - 1)(\ell - 1)/6$ |
| $E_6$ | $12$ | $78$ | $78$ |
| $E_7$ | $18$ | $133$ | $399/2$ |
| $E_8$ | $30$ | $248$ | $620$ |
| $F_4$ | $9$ | $52$ | $39$ |
| $G_2$ | $4$ | $14$ | $14/3$ |

The last column is the product of the two before it, divided by $12$. The function `Strange` computes $|\dot\rho|^2$ instead from the coordinates of $\dot\rho$ and the Gram matrix of the simple roots. The test `TestStrange` compares the two numbers in exact fractions for every type of rank at most $8$, and it compares them with the table.

```go file=examples/A20/macdonald/macdonald.go region=strange
// ints returns 6(α_i|α_j), which are integers, and 2ρ̇.
func (f *Finite) ints() (g6 [][]int64, twoRho []int64) {
    l := len(f.A)
    g6 = make([][]int64, l)
    twoRho = make([]int64, l)
    for i := range l {
        g6[i] = make([]int64, l)
        for j := range l {
            x := new(big.Rat).Mul(rat(6), f.Gram[i][j])
            if !x.IsInt() {
                panic("macdonald: 6(α_i|α_j) is not an integer")
            }
            g6[i][j] = x.Num().Int64()
        }
        twoRho[i] = new(big.Rat).Mul(rat(2), f.Rho[i]).Num().Int64()
    }
    return g6, twoRho
}

// Strange returns |ρ̇|^2 and h^∨ dim / 12, the two sides of the strange formula.
func (f *Finite) Strange() (lhs, rhs *big.Rat) {
    return f.Form(f.Rho, f.Rho), big.NewRat(f.HDual*int64(f.Dim), 12)
}

// TraceForm reports whether Σ_{α>0} (α | x)(α | y) = h^∨ (x | y) for all x and y, by a check on the basis. It
// compares Σ_{α>0} 6(α|α_i) 6(α|α_j) with 6h^∨ · 6(α_i|α_j).
func (f *Finite) TraceForm() bool {
    g6, _ := f.ints()
    l := len(f.A)
    pair := make([][]int64, len(f.Pos)) // 6(α|α_i)
    for k, r := range f.Pos {
        pair[k] = make([]int64, l)
        for i := range l {
            for j := range l {
                pair[k][i] = add(pair[k][i], mul(int64(r[j]), g6[j][i]))
            }
        }
    }
    for i := range l {
        for j := range l {
            var s int64
            for _, p := range pair {
                s = add(s, mul(p[i], p[j]))
            }
            if s != mul(6*f.HDual, g6[i][j]) {
                return false
            }
        }
    }
    return true
}

```

## A trace

The proof needs one more fact about the roots. It says that the sum of the squares of the linear forms $(\alpha \mid \cdot)$ is a multiple of the form itself.

::: lemma lem:macd-trace (The squares of the roots) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Let $\dot{\mathfrak{g}}$ be simple, with the normalized form. For every $\lambda \in \dot{\mathfrak{h}}^*$,
$$ \sum_{\alpha \in \dot\Delta_+} (\alpha \mid \lambda)^2 = h^\vee\, |\lambda|^2 . $$ {#eq:macd-trace}
:::

::: proof
Let $\kappa$ be the Killing form of $\dot{\mathfrak{g}}$. By @sec:afla-loop the normalized form is $(x \mid y) = c\,\kappa(x, y)$ for a constant $c$, and $\nu^{-1}(\mu) = t_\mu/c$. Write $(\lambda, \mu)_\kappa = \kappa(t_\lambda, t_\mu)$ for the form on $\dot{\mathfrak{h}}^*$ that comes from $\kappa$. Then
$$ (\lambda \mid \mu) = c\,\kappa(t_\lambda/c, t_\mu/c) = \frac{(\lambda, \mu)_\kappa}{c} . $$
*The trace of the Casimir element.* Let $x_1, \dots, x_n$ be a basis of $\dot{\mathfrak{g}}$, and $x'_1, \dots, x'_n$ its dual basis for $\kappa$. The Casimir element $C = \sum_i x_i x'_i$ (@def:ssla-casimir) acts on the adjoint module by $\sum_i \operatorname{ad} x_i \operatorname{ad} x'_i$. Its trace is $\sum_i \kappa(x_i, x'_i) = n = \dim \dot{\mathfrak{g}}$.

*The value of the Casimir element.* The adjoint module is irreducible, since $\dot{\mathfrak{g}}$ is simple. The highest root $\theta$ (@prop:dynk-highest) has $[x, e_\theta] = 0$ for every $x$ in a positive root space, since $\theta + \alpha$ is not a root. So the adjoint module is a highest weight module of highest weight $\theta$. By @prop:wchf-casimir-value, $C$ acts on it as the number $(\theta, \theta + 2\dot\rho)_\kappa$. The trace is this number times $n$, so $(\theta, \theta + 2\dot\rho)_\kappa = 1$.

*The constant.* By @eq:afla-finite-form, $(\theta \mid \theta) = 2$ and $\theta^\vee = \nu^{-1}(\theta)$. So $(\dot\rho \mid \theta) = \langle \dot\rho, \theta^\vee \rangle = h^\vee - 1$, by @prop:afla-weights and the remark after it. Hence
$$ \frac1c = \frac{(\theta, \theta + 2\dot\rho)_\kappa}{c} = (\theta \mid \theta + 2\dot\rho) = 2 + 2(h^\vee - 1) = 2h^\vee . $$
*The sum.* Let $h = \nu^{-1}(\lambda)$, so that $(\alpha \mid \lambda) = \alpha(h)$. The map $\operatorname{ad} h$ is $0$ on $\dot{\mathfrak{h}}$ and is multiplication by $\alpha(h)$ on the line $\dot{\mathfrak{g}}_\alpha$ (@thm:rtsp-dim-one). So
$$ \sum_{\alpha \in \dot\Delta} \alpha(h)^2 = \operatorname{tr}\big((\operatorname{ad} h)^2\big) = \kappa(h, h) = \frac{(h \mid h)}{c} = 2h^\vee |\lambda|^2 . $$
The roots come in pairs $\pm\alpha$ with the same square $(\alpha \mid \lambda)^2$. Half of the sum is @eq:macd-trace.
:::

The proof also gives $(\lambda, \mu)_\kappa = (\lambda \mid \mu)/(2h^\vee)$. So for the Killing form, @eq:macd-strange becomes $|\dot\rho|^2_\kappa = \dim \dot{\mathfrak{g}}/24$. For $\mathfrak{sl}_3$ and $\lambda = \dot\rho$, the three positive roots give $1 + 1 + 4 = 6 = 3 \cdot 2$. The function `TraceForm` checks @eq:macd-trace on a basis for every type of rank at most $8$.

## The proof by the Laplace operator

Let $E$ be the real span of $\dot\Delta$ in $\dot{\mathfrak{h}}^*$. The Killing form is positive definite on $E$ (@sec:rtsp-euclidean). The normalized form is the multiple by $c = 1/(2h^\vee) > 0$, so it is positive definite as well. Fix an orthonormal basis $\varepsilon_1, \dots, \varepsilon_\ell$ of $E$. Let $y_1, \dots, y_\ell$ be variables, and think of $\lambda = \sum_i y_i\varepsilon_i$ as a point of $E$ with variable coordinates. For $\mu = \sum_i \mu_i \varepsilon_i \in E$ put
$$ L_\mu = (\mu \mid \lambda) = \sum_i \mu_i y_i , \qquad \Delta = \sum_i \frac{\partial^2}{\partial y_i^2} . $$
Then $\partial L_\mu/\partial y_i = \mu_i$, and so
$$ \Delta\, \frac{L_\mu^{k+2}}{(k + 2)!} = |\mu|^2\, \frac{L_\mu^k}{k!} \qquad (k \ge 0) . $$ {#eq:macd-laplace}
Let $N = |\dot\Delta_+|$, and let
$$ P = \prod_{\alpha \in \dot\Delta_+} L_\alpha , $$
a homogeneous polynomial of degree $N$. It is not $0$, since each $L_\alpha$ is not $0$. On a homogeneous polynomial $f$ of degree $k$ we have Euler's formula $\sum_i y_i\, \partial f/\partial y_i = kf$.

::: proof
The plan of the proof has four lines.

1. An exponential map turns the denominator identity of $\dot{\mathfrak{g}}$ into an identity of power series in $y_1, \dots, y_\ell$.
2. The parts of degree $N$ and $N + 2$ of the product side are $P$ and $\frac{h^\vee}{24}|\lambda|^2 P$, by @lem:macd-trace.
3. On the sum side, $\Delta$ lowers the degree by $2$ and multiplies by $|\dot\rho|^2$. So $P$ is harmonic.
4. We compute $\Delta(|\lambda|^2 P) = 2(\ell + 2N)P$ and compare the parts of degree $N$.

*Step 1.* Let $\mathbb{R}[\![y]\!]$ be the ring of formal power series in $y_1, \dots, y_\ell$. For a series $s$ with no constant term let $\exp s = \sum_{k \ge 0} s^k/k!$; then $\exp(s + t) = \exp s \exp t$. The weights of @eq:wchf-identity lie in $\frac12\dot\Lambda \subset E$. So there is a ring homomorphism $\Psi : \mathbb{Z}[\tfrac12\dot\Lambda] \to \mathbb{R}[\![y]\!]$ with $\Psi(e^\mu) = \exp L_\mu$. Apply it to @eq:wchf-identity:
$$ \sum_{\dot w \in \dot W} \varepsilon(\dot w) \exp L_{\dot w\dot\rho} = \prod_{\alpha \in \dot\Delta_+} 2\sinh \frac{L_\alpha}{2} , $$
where $2\sinh(s/2) = \exp(s/2) - \exp(-s/2)$.

*Step 2.* We have $2\sinh(s/2) = s + s^3/24 + \cdots$, with only odd powers of $s$. So each factor is $L_\alpha(1 + L_\alpha^2/24 + g_\alpha)$, where $g_\alpha$ has only terms of degree at least $4$. The product is
$$ P \Big( 1 + \frac{1}{24} \sum_{\alpha \in \dot\Delta_+} L_\alpha^2 + g \Big) = P \Big( 1 + \frac{h^\vee}{24}|\lambda|^2 + g \Big) , $$
with $g$ of degree at least $4$ and $|\lambda|^2 = \sum_i y_i^2$. The second form holds by @lem:macd-trace, since both sides are polynomials that agree at every real point. Let $F_k$ be the part of degree $k$ of the left side:
$$ F_k = \sum_{\dot w \in \dot W} \varepsilon(\dot w) \frac{L_{\dot w\dot\rho}^k}{k!} . $$
Then $F_k = 0$ for $k < N$, $F_N = P$, $F_{N+1} = 0$ and $F_{N+2} = \frac{h^\vee}{24}|\lambda|^2 P$.

*Step 3.* The group $\dot W$ keeps the form, so $|\dot w\dot\rho|^2 = |\dot\rho|^2$. Then @eq:macd-laplace, applied term by term, gives
$$ \Delta F_{k+2} = |\dot\rho|^2 F_k \qquad (k \ge 0) . $$
For $N \ge 2$ this gives $\Delta P = \Delta F_N = |\dot\rho|^2 F_{N-2} = 0$. For $N = 1$, $P$ is linear and $\Delta P = 0$ as well. So $P$ is harmonic.

*Step 4.* For polynomials $f$ and $u$ we have $\Delta(fu) = f\Delta u + 2\sum_i (\partial f/\partial y_i)(\partial u/\partial y_i) + u\Delta f$. Take $f = |\lambda|^2$ and $u = P$. Then $\Delta f = 2\ell$, $\partial f/\partial y_i = 2y_i$ and $\Delta P = 0$, so by Euler's formula
$$ \Delta(|\lambda|^2 P) = 4\sum_i y_i \frac{\partial P}{\partial y_i} + 2\ell P = 2(\ell + 2N) P . $$
Step 3 with $k = N$ gives $\Delta F_{N+2} = |\dot\rho|^2 P$. By Step 2 the left side is $\frac{h^\vee}{24} \cdot 2(\ell + 2N)P$. Since $P \ne 0$ and $\mathbb{R}[y]$ is a domain,
$$ |\dot\rho|^2 = \frac{h^\vee(\ell + 2N)}{12} . $$
The root spaces are lines (@thm:rtsp-dim-one), so $\dim \dot{\mathfrak{g}} = \ell + 2N$. This is @eq:macd-strange.
:::

The proof does not use @thm:macd-eta or any affine algebra. It uses only the denominator identity of $\dot{\mathfrak{g}}$ and one trace. @fig:macd-strange shows the three series of Step 2 for $\mathfrak{sl}_3$, along the line $\lambda = s\dot\rho$. There $L_{\alpha_1} = L_{\alpha_2} = s$, $L_\theta = 2s$ and $|\lambda|^2 = 2s^2$, so $P = 2s^3$ and $\frac{h^\vee}{24}|\lambda|^2 = s^2/4$.

::: figure fig:macd-strange {fig=a20-macd-strange width=0.8}
The three terms of Step 2 for $\mathfrak{sl}_3$ on the line $\lambda = s\dot\rho$, each divided by $P = 2s^3$. The solid curve is the product side divided by $P$, the dashed curve is $1 + s^2/4$, and the dotted line is $1$. At $s = 0$ the first two curves agree up to the terms of degree $2$.
:::

## The eta function

In the Macdonald identity, @eq:macd-exponent says
$$ n(\beta) = \frac{|\dot\rho + h^\vee\beta|^2 - |\dot\rho|^2}{2h^\vee} . $$
By @eq:macd-strange the subtracted number is $\dim \dot{\mathfrak{g}}/24$. Let
$$ \eta(q) = q^{1/24}\varphi(q) = q^{1/24} \prod_{n \ge 1} (1 - q^n) , $$
a series in the powers of $q^{1/24}$. With $q = e^{2\pi i\tau}$ it is Dedekind's eta function; Demazure uses the same formal series [@demazure1977, p. 191].

::: corollary cor:macd-eta-function (Powers of the eta function) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Let $\dot{\mathfrak{g}}$ be simple, with the normalized form. Then
$$ \eta(q)^{\dim \dot{\mathfrak{g}}} = \sum_{\beta \in M} d(h^\vee\beta)\, q^{|\dot\rho + h^\vee\beta|^2/(2h^\vee)} . $$ {#eq:macd-eta-function}
:::

::: proof
Multiply @eq:macd-eta by $q^{\dim \dot{\mathfrak{g}}/24}$. On the left this gives $\eta(q)^{\dim \dot{\mathfrak{g}}}$. On the right, $\dim \dot{\mathfrak{g}}/24 = |\dot\rho|^2/(2h^\vee)$ by @thm:macd-strange, so the exponent $n(\beta) + |\dot\rho|^2/(2h^\vee)$ is $|\dot\rho + h^\vee\beta|^2/(2h^\vee)$.
:::

For $\mathfrak{sl}_2$, $\beta = k\alpha$ gives $|\dot\rho + 2\beta|^2/4 = (4k + 1)^2/8$, and $d(2k\alpha) = 4k + 1$. So
$$ \eta(q)^3 = \sum_{k \in \mathbb{Z}} (4k + 1)\, q^{(4k + 1)^2/8} = q^{1/8} - 3q^{9/8} + 5q^{25/8} - 7q^{49/8} + \cdots . $$
Demazure gives this form of Jacobi's identity [@demazure1977, p. 192]. For $\mathfrak{sl}_3$ the exponent is $(x^2 + xy + y^2)/9$, in the notation of @sec:macd-eta.

Now the sum in @eq:macd-eta-function has a clean shape. Put $\mu = \dot\rho + h^\vee\beta$. The number $d(h^\vee\beta)$ is $P(\mu)/P(\dot\rho)$, where $P(\mu) = \prod_{\alpha > 0} (\alpha \mid \mu)$ is the harmonic polynomial of the proof. So
$$ \eta(q)^{\dim \dot{\mathfrak{g}}} = \frac{1}{P(\dot\rho)} \sum_{\mu \in \dot\rho + h^\vee M} P(\mu)\, q^{|\mu|^2/(2h^\vee)} . $$
The sum runs over a shifted lattice. Each point counts with the value of a harmonic polynomial, and with $q$ to a multiple of its squared length. Without the factor $q^{1/24}$ the exponents would not be squared lengths. The strange formula is exactly what makes the factor $q^{1/24}$ of $\eta$ fit, as Macdonald remarks [@macdonald1972, p. 95].

::: check chk:macd-strange
1. For $B_2$, with the long roots of square length $2$, the positive roots are $\varepsilon_1 \pm \varepsilon_2$, $\varepsilon_1$ and $\varepsilon_2$. Find $\dot\rho$, check @eq:macd-strange, and check @eq:macd-trace for $\lambda = a\varepsilon_1 + b\varepsilon_2$.
2. Show that $F_k = 0$ when $N + k$ is odd, using only the sum side. (Replace $\dot w$ by $\dot w\dot w_0$.)
:::
