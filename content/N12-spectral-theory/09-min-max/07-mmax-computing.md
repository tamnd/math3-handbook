---
title: Computing bounds
---

Rayleigh-Ritz needs the matrix of the form in an orthonormal basis and its eigenvalues. Temple's inequality also needs $A u$ and a lower bound $\nu$ for the rest of the spectrum. For $A = -\frac{d^2}{dx^2} + x^4$ in the Hermite basis both are at hand, and the two bounds meet at $1.0603620905$.

::: algorithm alg:mmax-ritz (Rayleigh-Ritz with Jacobi rotations)
1. input: the symmetric $n \times n$ matrix $h = (q(\varphi_i, \varphi_j))$ for an orthonormal basis $\varphi_1, \ldots, \varphi_n$ of $L$
2. let $S = h$ and $V = I$
3. repeat: for each pair $p < q$ with $S_{pq} \ne 0$, take the rotation $J$ in the plane of $p$ and $q$ with $(J^T S J)_{pq} = 0$, and set $S \leftarrow J^T S J$ and $V \leftarrow V J$; stop when $\sum_{p < q} S_{pq}^2 \le 10^{-26} \sum_{i, j} h_{ij}^2$
4. return the diagonal entries of $S$ in increasing order, the Ritz values, and the matching columns of $V$, the coefficients of the Ritz vectors
:::

```go file=examples/N12/minmax/minmax.go region=ritz
theta := (s[q][q] - s[p][p]) / (2 * s[p][q])
t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
if theta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
sn := t * c
for k := 0; k < n; k++ {
    skp, skq := s[k][p], s[k][q]
    s[k][p] = c*skp - sn*skq
    s[k][q] = sn*skp + c*skq
    vkp, vkq := v[k][p], v[k][q]
    v[k][p] = c*vkp - sn*vkq
    v[k][q] = sn*vkp + c*vkq
}
for k := 0; k < n; k++ {
    spk, sqk := s[p][k], s[q][k]
    s[p][k] = c*spk - sn*sqk
    s[q][k] = sn*spk + c*sqk
}
```

The listing is the rotation for one pair $p < q$ in step 3. It keeps $S$ similar to $h$ and moves weight from $S_{pq}$ to the diagonal; once the off-diagonal sum is small, each sweep squares it, up to a constant. The columns of $V$ stay orthonormal. The first column returned in step 4, the one for the least diagonal entry of $S$, gives the Ritz vector $u = \sum_j V_{j1} \varphi_j$, with norm $1$ and $q(u) = \nu_1$.

::: algorithm alg:mmax-temple (Temple's lower bound)
1. input: the coefficients $c$ of a unit vector $u = \sum_{j < n} c_j \varphi_j$, the numbers $a_{ij} = \langle \varphi_i, A \varphi_j \rangle$ for $j < n$ and all $i$ of an orthonormal family whose span contains the $A \varphi_j$, and $\nu$
2. let $w = a c$, so that $A u = \sum_i w_i \varphi_i$, and let $e = \sum_{i < n} c_i w_i$ and $s = \sum_i w_i^2$
3. if $e \ge \nu$, stop: there is no bound
4. return $e - (s - e^2)/(\nu - e)$
:::

```go file=examples/N12/minmax/minmax.go region=temple
ax2 := 0.0
for i := range a {
    w := 0.0
    for j := range c {
        w += a[i][j] * c[j]
    }
    ax2 += w * w
    if i < len(c) {
        e += c[i] * w
    }
}
if e >= nu {
    return 0, e, ErrGap
}
lower = e - (ax2-e*e)/(nu-e)
```

For the quartic oscillator, $x^4 g_j$ lies in the span of $g_{j-4}, \ldots, g_{j+4}$, so $A$ maps the span of $g_0, \ldots, g_{n-1}$ into that of $g_0, \ldots, g_{n+3}$, and the $(n+4) \times n$ block of the matrix of @alg:krel-hermite-matrix gives $A u$ exactly. Each $g_j$ lies in $D(A)$: it is a polynomial times $e^{-x^2/2}$, and for $v \in Q(A)$ the product $v \bar g_j'$ has an integrable derivative and tends to $0$ at $\pm\infty$. So integration by parts gives $q(v, g_j) = \langle v, f \rangle$ with $f = -g_j'' + x^4 g_j \in L^2$, and part 4 of @thm:qfrm-representation applies.

The number $\nu$ comes from a comparison. Since $(x^2 - a)^2 \ge 0$, $x^4 \ge 2a x^2 - a^2$ for every $a > 0$, so $A \ge A_a = -\frac{d^2}{dx^2} + 2a x^2 - a^2$ as forms, and $Q(A) \subset Q(A_a)$. By scaling @ex:sadj-oscillator, $A_a$ has the eigenvalues $\sqrt{2a} (2k + 1) - a^2$, and @cor:mmax-monotone gives $\mu_{k+1}(A) \ge \sqrt{2a}(2k + 1) - a^2$. The best choice $2a = (2k+1)^{2/3}$ gives
$$ \mu_{k+1}(A) \ge \tfrac34 (2k + 1)^{4/3} . $$ {#eq:mmax-quartic-lower}
For $k = 1$ this is $\nu = \frac34 \cdot 3^{4/3} \approx 3.2451 \le \mu_2$, so @thm:mmax-temple applies. A rough $\nu$ costs little, since the error is the squared residual divided by $\nu - e$.

The table gives the upper bound $\nu_1$ and the Temple bound of the Ritz vector for $n$ Hermite functions, computed by `Quartic` in `examples/N12/minmax`. For even $n$ the last function $g_{n-1}$ is odd, so both values equal those for $n - 1$.

| $n$ | upper bound | Temple lower bound |
| --- | --- | --- |
| $2$ | $1.25$ | $-0.504$ |
| $4$ | $1.071091654200$ | $0.904398942895$ |
| $8$ | $1.065027659535$ | $0.924230457674$ |
| $12$ | $1.060452950654$ | $1.050753193820$ |
| $16$ | $1.060387843121$ | $1.059009894350$ |
| $24$ | $1.060362169240$ | $1.060346896207$ |
| $40$ | $1.060362090614$ | $1.060362064351$ |
| $60$ | $1.060362090484$ | $1.060362090458$ |

So $1.0603620904 \le \mu_1 \le 1.0603620905$ with $60$ functions, a proof of every digit given in @sec:krel-computing, up to rounding in the arithmetic. The upper bounds decrease, as @prop:mmax-ritz says, but the lower bounds need not increase, since the residual is not monotone in $n$. The upper error is about the squared form-norm error of the Ritz vector, and the lower error about its squared residual, which is larger (@fig:mmax-temple).

::: figure fig:mmax-temple {fig=n12-mmax-temple width=0.95}
(a) The Rayleigh-Ritz upper bound and the Temple lower bound for the ground state of $-\frac{d^2}{dx^2} + x^4$ against the number $n$ of Hermite functions, $n = 4, 6, \ldots, 30$, closing in on $1.0603620905$ (dashed). (b) The distances of the two bounds from $\mu_1 = 1.06036209048418$ (computed with $120$ Hermite functions) on a log scale against $n = 4, 6, \ldots, 60$.
:::

The finite element values of the L-shape in @sec:qfrm-computing are Ritz values too. The space $V_\ell$ lies in $Q_U$, and the generalized eigenproblem of @alg:qfrm-fem-eigen is the compression of $-\Delta_U$ to $V_\ell$ in a basis that is not orthonormal. So $9.91655, 9.72837, \ldots, 9.64366$ are upper bounds for $9.6397238440$ that decrease under refinement, since $V_{\ell/2} \supset V_\ell$. A Temple bound is out of reach: a piecewise linear $u$ is not in $D(-\Delta_U)$, as $\Delta u$ is a measure on the edges.

::: check chk:mmax-computing
1. Use @eq:mmax-quartic-lower to show that $-\frac{d^2}{dx^2} + x^4$ has at most three eigenvalues below $10$.
2. Why does the Temple bound in the table fail to be positive for $n = 2$?
:::
