---
title: The Hénon map
---

The horseshoe of Section 9.1 was built by hand. This section finds one in a map given by a single quadratic formula, the map of Hénon from @ex:hgr-henon, and proves that it survives small changes of the map. The proof is a contraction on sequences, and it gives an algorithm for every periodic point.

## The map

::: definition def:hors-henon-map (The Hénon map)
For real $a$ and $b \ne 0$, the **Hénon map** is
$$ H(x, y) = (1 - a x^2 + y, \ b x) , \qquad H^{-1}(x, y) = \Big( \frac{y}{b}, \ x - 1 + \frac{a y^2}{b^2} \Big) . $$ {#eq:hors-henon}
:::

The formula for $H^{-1}$ is checked by composing (@exr:hors-henon-inverse), so $H$ is a diffeomorphism of the plane. Its derivative has the determinant $-b$ at every point, so $H$ multiplies areas by $\lvert b \rvert$ and reverses orientation when $b > 0$.

For $a > 0$ the change of variables $L(x, y) = (ax, ay/b)$ gives $L \circ H = F \circ L$, with
$$ F(u, w) = (a - u^2 + b w, \ u) , \qquad F^{-1}(u, w) = \Big( w, \ \frac{u - a + w^2}{b} \Big) . $$ {#eq:hors-henon-f}
Indeed both sides send $(x, y)$ to $(a - a^2 x^2 + ay, \ ax)$. So $H$ and $F$ are conjugate, and we work with $F$. An orbit $F^k(z) = (u_k, u_{k-1})$ is the same thing as a two-sided sequence with
$$ u_{k+1} = a - u_k^2 + b u_{k-1} \qquad (k \in \mathbb{Z}) . $$ {#eq:hors-henon-recurrence}

## The horseshoe

Let $\beta = 1 + \lvert b \rvert$, let $R > 0$ solve $R^2 = a + \beta R$, so $R = (\beta + \sqrt{\beta^2 + 4a})/2$, and let $Q = [-R, R]^2$. If a whole orbit lies in $Q$, then by @eq:hors-henon-recurrence
$$ u_k^2 = a - u_{k+1} + b u_{k-1} \ge a - \beta R = m^2 , \qquad m = \sqrt{a - \beta R} , $$ {#eq:hors-floor}
whenever $a > \beta R$. So no orbit in $Q$ comes near the line $u = 0$, and the sign of $u_k$ is a code. @fig:hors-henon-square shows the picture behind this for $a = 5$ and $b = 0.3$, where $R = 2.97863$ and $m = 1.06197$. There $F(Q)$ is a bent band that crosses $Q$ in two horizontal strips, and $F^{-1}(Q)$ crosses it in two vertical strips, as in @fig:hors-opening.

::: figure fig:hors-henon-square {fig=n10-hors-henon-square panels=2 width=1.0}
The map $F$ of @eq:hors-henon-f for $a = 5$ and $b = 0.3$, on the square $Q = [-R, R]^2$ with $R = 2.97863$. (a) $Q$, dashed, and its image $F(Q)$, a band bent like a parabola. (b) The horizontal strips $F(Q) \cap Q$ and the vertical strips $F^{-1}(Q) \cap Q$, and the $256$ points $z$ with $F^8(z) = z$, which lie in the four crossings.
:::

::: theorem thm:hors-henon (A horseshoe in the Hénon map)
Let $b \ne 0$ and
$$ a > \tfrac14 (5 + 2\sqrt5)\, \beta^2 . $$ {#eq:hors-threshold}
Let $\Lambda_F$ be the set of the points $z$ with $F^k(z) \in Q$ for all $k \in \mathbb{Z}$. For $z \in \Lambda_F$ let $h(z)_k = 0$ if the first coordinate $u_k$ of $F^k(z)$ is negative and $h(z)_k = 1$ if it is positive. Then $h$ is a homeomorphism from $\Lambda_F$ onto $\Sigma_2^{\mathbb{Z}}$ with $h \circ F = \sigma \circ h$, and $\Lambda_F$ is a hyperbolic set of $F$.
:::

::: proof
First, @eq:hors-threshold is the condition $m > \beta/2$. The number $a - \beta R$ grows with $a$, since $dR/da = 1/(2R - \beta)$ and $R > \beta$. At $a = \frac14 (5 + 2\sqrt5) \beta^2$ we get $\beta^2 + 4a = (1 + \sqrt5)^2 \beta^2$, so $R = \frac12 (2 + \sqrt5) \beta$ and $a - \beta R = \frac14 \beta^2$. So $m^2 > \frac14 \beta^2$ exactly when @eq:hors-threshold holds. Let $\theta = \beta / (2m) < 1$.

Fix $s \in \Sigma_2^{\mathbb{Z}}$, let $\epsilon_k = -1$ if $s_k = 0$ and $\epsilon_k = 1$ if $s_k = 1$, and let $X_s$ be the set of the real sequences $u$ with $\epsilon_k u_k \in [m, R]$ for all $k$, with the distance $\lVert u - u' \rVert = \sup_k \lvert u_k - u'_k \rvert$. It is complete. Define
$$ T_s(u)_k = \epsilon_k \sqrt{a - u_{k+1} + b u_{k-1}} . $$ {#eq:hors-contraction}
For $u \in X_s$ the number under the root lies between $a - \beta R = m^2$ and $a + \beta R = R^2$, so $T_s$ maps $X_s$ into itself. From $\lvert \sqrt{A} - \sqrt{B} \rvert = \lvert A - B \rvert / (\sqrt{A} + \sqrt{B}) \le \lvert A - B \rvert / (2m)$ we get $\lVert T_s(u) - T_s(u') \rVert \le \theta \lVert u - u' \rVert$. By @thm:cmap-banach, $T_s$ has exactly one fixed point in $X_s$.

A fixed point of $T_s$ in $X_s$ satisfies @eq:hors-henon-recurrence, so it is an orbit in $Q$ with the signs $s$. Conversely, an orbit in $Q$ with the signs $s$ lies in $X_s$ by @eq:hors-floor, and it is a fixed point of $T_s$. So $h$ is a bijection. The code of $F(z)$ is the code of $z$ shifted, so $h \circ F = \sigma \circ h$. Each $u_k$ is a continuous function of $z$ that does not vanish on $\Lambda_F$, so each $h(z)_k$ is locally constant, and $h$ is continuous. The set $\Lambda_F = \bigcap_k F^{-k}(Q)$ is closed and bounded, so compact, and $h$ is a homeomorphism.

For the hyperbolicity use @prop:hors-cones. The derivatives are
$$ DF(u, w) = \begin{pmatrix} -2u & b \\ 1 & 0 \end{pmatrix} , \qquad DF^{-1}(u, w) = \begin{pmatrix} 0 & 1 \\ 1/b & 2w/b \end{pmatrix} . $$
At a point of $\Lambda_F$ both $\lvert u \rvert$ and $\lvert w \rvert$ are at least $m$. If $\lvert v_2 \rvert \le \lvert v_1 \rvert$, then $DF\,v$ has the first coordinate of modulus at least $(2m - \lvert b \rvert) \lvert v_1 \rvert$ and the second coordinate $v_1$. If $\lvert v_1 \rvert \le \lvert v_2 \rvert$, then $DF^{-1} v$ has the first coordinate $v_2$ and the second of modulus at least $(2m - 1) \lvert v_2 \rvert / \lvert b \rvert$. Both factors exceed $1$ because $2m > \beta$. So (U) and (S) hold with $\mu = \min(2m - \lvert b \rvert, (2m - 1)/\lvert b \rvert) > 1$.
:::

The theorem and its threshold are due to Devaney and Nitecki [@devaney1979]. For $a = 5$ and $b = 0.3$ the threshold @eq:hors-threshold is $4.00198$, and $\theta = 0.61207$, $2m - \lvert b \rvert = 1.82395$ and $(2m - 1)/\lvert b \rvert = 3.74648$. @fig:hors-cones shows the cone $C^u$ and its image at the fixed point $p_1 = (1.91329, 1.91329)$.

::: figure fig:hors-cones {fig=n10-hors-cones panels=2 width=1.0}
The cone test for $F$ at $a = 5$, $b = 0.3$. (a) The square $Q$, the bands $m \le \lvert u \rvert \le R$ that contain $\Lambda_F$, the $256$ points with $F^8(z) = z$, and the fixed points $p_0$ and $p_1$. (b) The cone $C^u = \{ \lvert v_2 \rvert \le \lvert v_1 \rvert \}$ and its image under $DF(p_1)$, a thin cone about the unstable line $E^u$.
:::

## Computing the horseshoe

The proof is an algorithm. A periodic code gives a periodic sequence, and $T_s$ acts on the $n$ numbers $u_0, \ldots, u_{n-1}$ with the indices read modulo $n$. The contraction converges at the rate $\theta$, and a few steps of Newton's method then reach full precision.

::: algorithm alg:hors-periodic (The periodic point with a given code)
1. Check @eq:hors-threshold, and set $u_k = \epsilon_k R$ for $k = 0, \ldots, n - 1$.
2. Replace $u$ by $T_s(u)$ of @eq:hors-contraction, with indices modulo $n$, sixty times.
3. Take three steps of Newton's method on $G(u)_k = u_{k+1} - a + u_k^2 - b u_{k-1}$, whose Jacobian has $2 u_k$ on the diagonal, $1$ at the place $(k, k + 1)$ and $-b$ at $(k, k - 1)$.
4. Return the orbit, whose points are $(u_k, u_{k-1})$, and the largest $\lvert G(u)_k \rvert$.

```go file=examples/N10/horseshoe/horseshoe.go region=periodic
u := make([]float64, n)
sign := func(k int) float64 {
    if w[k] == 0 {
        return -1
    }
    return 1
}
for k := range u {
    u[k] = sign(k) * Radius(a, b)
}
// the contraction T(u)_k = s_k sqrt(a - u_{k+1} + b u_{k-1})
for it := 0; it < 60; it++ {
    v := make([]float64, n)
    for k := range v {
        v[k] = sign(k) * math.Sqrt(a-u[(k+1)%n]+b*u[(k+n-1)%n])
    }
    u = v
}
// Newton's method on G(u)_k = u_{k+1} - a + u_k^2 - b u_{k-1}
for it := 0; it < 3; it++ {
    du := newton(a, b, u)
    for k := range u {
        u[k] -= du[k]
    }
}
```
:::

For $a = 5$ and $b = 0.3$, the codes $0$ and $1$ give the fixed points with $u = -2.61329$ and $u = 1.91329$, the roots of $u^2 + (1 - b) u - a = 0$. The code $01$ gives the orbit of period $2$ with $u_0 = -1.80232$ and $u_1 = 2.50232$, and $001$ gives $(-2.65265, -1.22687, 2.69900)$. All residuals are below $10^{-15}$. Running over all $2^n$ codes, the program finds $2^n$ distinct points with $F^n(z) = z$ for each $n \le 12$, as @prop:symb-two-sided predicts.

The second algorithm finds $\Lambda_F$ itself, up to a tolerance, by cutting $Q$ into boxes and following each box forward and back.

::: algorithm alg:hors-henon (The boxes that survive)
1. Start with the box $Q$.
2. Map a box forward and back $n$ times with interval arithmetic, using @eq:hors-henon-f with each operation replaced by its value on intervals. If some image misses $Q$, drop the box.
3. Record the signs of the first coordinates of the images as the code $s_{-n} \ldots s_{n-1}$, with a mark where an interval contains $0$.
4. If the box is larger than the tolerance, cut it in half along its longer side and go to step 2 for each half. Do the same if its code has a mark and the box is larger than a sixty-fourth of the tolerance. Otherwise output it.

```go file=examples/N10/horseshoe/horseshoe.go region=boxes
var visit func(B Box)
visit = func(B Box) {
    c := make([]int, 2*n)
    for _, back := range []bool{false, true} {
        C := B
        for k := 0; k <= n; k++ {
            if k > 0 {
                C = image(a, b, C, back)
            }
            if !meets(C, r) {
                return
            }
            i := n + k
            if back {
                i = n - k
            }
            if i >= 0 && i < 2*n {
                c[i] = signOf(C.U)
            }
        }
    }
    side := math.Max(B.U.Hi-B.U.Lo, B.W.Hi-B.W.Lo)
    if side <= tol && (decided(c) || side <= tol/64) {
        out, codes = append(out, B), append(codes, c)
        return
    }
    if B.U.Hi-B.U.Lo >= B.W.Hi-B.W.Lo {
        mid := (B.U.Lo + B.U.Hi) / 2
        visit(Box{Interval{B.U.Lo, mid}, B.W})
        visit(Box{Interval{mid, B.U.Hi}, B.W})
    } else {
        mid := (B.W.Lo + B.W.Hi) / 2
        visit(Box{B.U, Interval{B.W.Lo, mid}})
        visit(Box{B.U, Interval{mid, B.W.Hi}})
    }
}
visit(Box{Interval{-r, r}, Interval{-r, r}})
```
:::

For $a = 5$, $b = 0.3$ and the tolerance $0.01$, the program keeps $74847$ boxes for $n = 1$, carrying the $4$ codes of length $2$. It keeps $6433$ boxes for $n = 2$ with all $16$ codes, and $1755$ boxes for $n = 3$ with all $64$ codes. No box is left undecided. The program rounds to nearest, so this is a numerical check, not a proof; outward rounding would make it one.

## Persistence

::: theorem thm:hors-persistence (The horseshoe persists)
Let $a$ satisfy @eq:hors-threshold and let $\varphi \colon \mathbb{R}^2 \to \mathbb{R}$ be $C^1$ with $\lvert \varphi \rvert \le \varepsilon$ and $\lvert \partial_u \varphi \rvert + \lvert \partial_w \varphi \rvert \le \varepsilon$ everywhere. Let $G(u, w) = (a - u^2 + b w + \varphi(u, w), \ u)$. If $\varepsilon$ is small enough, there is a compact set $\Lambda_G$ on which $G$ is conjugate to the two-sided shift, by the signs of the first coordinates. So $G$ on $\Lambda_G$ is conjugate to $F$ on $\Lambda_F$.
:::

::: proof
Let $R'^2 = a + \beta R' + \varepsilon$ and $m'^2 = a - \beta R' - \varepsilon$. For small $\varepsilon$ we still have $\varepsilon < \lvert b \rvert$ and $\theta' = (\beta + \varepsilon)/(2m') < 1$, since both hold at $\varepsilon = 0$. The map $G$ is one to one: $G(u, w)$ gives $u$, and then $b w + \varphi(u, w)$, which is strictly monotone in $w$ because $\lvert \partial_w \varphi \rvert < \lvert b \rvert$. Let $Q' = [-R', R']^2$ and $\Lambda_G$ the set of the points whose orbits stay in $Q'$. Repeat the proof of @thm:hors-henon with
$$ T_s(u)_k = \epsilon_k \sqrt{a - u_{k+1} + b u_{k-1} + \varphi(u_k, u_{k-1})} . $$
The number under the root lies in $[m'^2, R'^2]$, and the bound on the derivatives of $\varphi$ adds at most $\varepsilon \lVert u - u' \rVert$ to its change, so $T_s$ is a contraction with the constant $\theta'$.
:::

The proof also says where the new points are. If $u$ and $u'$ are the fixed points of the two maps $T_s$, then $\lVert u - u' \rVert \le \lVert T'_s(u) - T_s(u) \rVert / (1 - \theta')$, which is small with $\varepsilon$, so the conjugacy moves each point by a small amount.

## The attractor at $a = 1.4$

Hénon chose $a = 1.4$ and $b = 0.3$, far below the threshold @eq:hors-threshold, which is $4.0020$ for $b = 0.3$ [@henon1976]. He wanted a simple model of the Poincaré map of the Lorenz system (@eq:dep-lorenz). @fig:hors-henon-attractor shows what he found. He gave a quadrilateral $Q$ that $H$ maps into itself, so $H^n(Q)$ is a nested sequence of compact sets. Since $H$ multiplies areas by $0.3$, the set $A = \bigcap_n H^n(Q)$ has area $0$, and every orbit that starts in $Q$ approaches $A$. Magnified, $A$ looks like a Cantor set of curves, the mark of the folding seen in the horseshoe.

::: figure fig:hors-henon-attractor {fig=n10-hors-henon-attractor panels=2 width=1.0}
The Hénon map at $a = 1.4$ and $b = 0.3$. (a) Hénon's quadrilateral $Q$, dashed, its image $H(Q)$, shaded, and the attractor, drawn from $300000$ points of an orbit, darker where the orbit comes more often. (b) The box $[0.60, 0.66] \times [0.17, 0.195]$ magnified, from four million points: the curves come in groups of one, two and three, and the saddle fixed point $p = (0.6314, 0.1894)$ of @ex:hgr-henon lies on one of them.
:::

The pictures do not prove that $A$ is chaotic. No proof is known that the orbits at these values do not settle on a periodic orbit of a long period, too long for a computer to see. Chapter 10 returns to this attractor with Lyapunov exponents.

::: check chk:hors-henon
1. Check $L \circ H = F \circ L$ at the point $(x, y) = (1, 1)$ for $a = 2$ and $b = \frac12$.
2. For $b = 0.3$, compute $\beta$, the threshold @eq:hors-threshold, and $R$ and $m$ at $a = 6$.
3. Why does the proof of @thm:hors-henon fail for $a = 4$ and $b = 0.3$?
:::
