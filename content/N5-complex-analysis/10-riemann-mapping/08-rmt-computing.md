---
title: Computing the map
---

The proof in @sec:rmt-proof finds the Riemann map as the solution of an extremal problem. It does not say how to find the extremal map. Koebe turned the proof into a construction: repeat the square root step of @prop:rmt-onto, each time at the boundary point nearest to the base point. This section describes his iteration, proves that it converges, and runs it on a square.

## The iteration

Let $U \ne \mathbb{C}$ be simply connected and $a \in U$. Start with an injective map $F_0 \colon U \to \mathbb{D}$ with $F_0(a) = 0$, for example the map of @prop:rmt-nonempty. For a bounded region a translation and a scaling suffice: $F_0(z) = (z - a)/\rho$ with $\rho > \sup_{z \in U} |z - a|$. Each step replaces the region $U_n = F_n(U) \subseteq \mathbb{D}$ by a region $U_{n+1}$ that is "rounder" seen from $0$.

::: algorithm alg:rmt-koebe (Koebe's iteration)
1. given $F_0 \colon U \to \mathbb{D}$ injective with $F_0(a) = 0$, and a number $N$ of steps
2. for $n = 0, 1, \dots, N - 1$
3. | let $U_n = F_n(U)$, $r_n$ the distance from $0$ to $\mathbb{D} \setminus U_n$, and $c_n \notin U_n$ a point with $|c_n| = r_n$
4. | let $s_n$ be a square root of $\varphi_{c_n}$ on $U_n$, and $w_n = s_n(0)$
5. | set $F_{n+1} = \varphi_{w_n} \circ s_n \circ F_n$
6. return $F_N$, $r_N$ and $|F_N'(a)|$
:::

The point $c_n$ exists because $\mathbb{D} \setminus U_n$ is closed in $\mathbb{D}$ and not empty (if $U_n = \mathbb{D}$ we can stop). The square root $s_n$ exists by @prop:rmt-square-root: the map $\varphi_{c_n}$ is injective on $U_n$ and has no zero there, since its only zero $c_n$ is not in $U_n$.

::: lemma lem:rmt-koebe-step (One step) {lean="none: needs the square root branches of the iteration of Koebe, which are not in the module"}
The step map $T_n = \varphi_{w_n} \circ s_n$ is injective on $U_n$, maps $U_n$ into $\mathbb{D}$, fixes $0$, and
$$ |T_n'(0)| = \frac{1 + r_n}{2 \sqrt{r_n}} = 1 + \frac{(1 - \sqrt{r_n})^2}{2 \sqrt{r_n}}. $$ {#eq:rmt-koebe-step}
:::

::: proof
The first three claims follow as in the proof of @prop:rmt-onto, with $f$ replaced by the identity of $U_n$ and $c$ by $c_n$. That proof also writes the identity as $Q \circ T_n$ with $|Q'(0)| = \frac{2 \sqrt{|c|}}{1 + |c|}$ (@eq:rmt-koebe-derivative). So $|T_n'(0)| = 1/|Q'(0)|$, which is the first expression. The second is the identity $1 + r = 2 \sqrt{r} + (1 - \sqrt{r})^2$.
:::

So each step multiplies the derivative at $a$ by a factor larger than $1$, and the factor is close to $1$ only when $r_n$ is close to $1$. The Schwarz lemma gives two-sided bounds for the wanted derivative at every step.

::: proposition prop:rmt-koebe-bracket (A bracket for the derivative) {lean="none: rests on lem:rmt-koebe-step"}
Let $f$ be the Riemann map of $U$ with base point $a$. Then for every $n$
$$ |F_n'(a)| \le f'(a) \le \frac{|F_n'(a)|}{r_n}. $$ {#eq:rmt-koebe-bracket}
:::

::: proof
The map $F_n \circ f^{-1}$ sends $\mathbb{D}$ into $\mathbb{D}$ and $0$ to $0$. By the Schwarz lemma (@thm:conf-schwarz-lemma) its derivative $F_n'(a)/f'(a)$ at $0$ has modulus at most $1$. This is the left inequality. The disc $D(0, r_n)$ lies in $U_n$, so $z \mapsto f(F_n^{-1}(r_n z))$ sends $\mathbb{D}$ into $\mathbb{D}$ and $0$ to $0$. Its derivative at $0$ is $r_n f'(a) / F_n'(a)$, and the Schwarz lemma gives the right inequality.
:::

::: theorem thm:rmt-koebe-converges (Koebe's iteration converges) {lean="none: rests on prop:rmt-koebe-bracket"}
In @alg:rmt-koebe, $r_n \to 1$. Let $\theta_n$ be an argument of $F_n'(a)$. Then $e^{-i\theta_n} F_n \to f$ locally uniformly on $U$, where $f$ is the Riemann map with base point $a$.
:::

::: proof
By @lem:rmt-koebe-step and the chain rule,
$$ |F_n'(a)| = |F_0'(a)| \prod_{k=0}^{n-1} \left( 1 + \frac{(1 - \sqrt{r_k})^2}{2 \sqrt{r_k}} \right). $$
The partial products increase and are at most $f'(a) / |F_0'(a)|$ by @eq:rmt-koebe-bracket. So the product converges, and its factors tend to $1$. Since $2 \sqrt{r_k} \le 2$, we get $(1 - \sqrt{r_k})^2 \to 0$, so $r_k \to 1$.

Then both sides of @eq:rmt-koebe-bracket tend to the same limit, so $|F_n'(a)| \to f'(a)$. Put $G_n = e^{-i\theta_n} F_n$. These maps lie in the family $\mathcal{S}_a$ of @eq:rmt-family, and $G_n'(a) = |F_n'(a)| \to f'(a)$. By @prop:rmt-extremal some member of $\mathcal{S}_a$ attains the largest value $M$ of $|g'(a)|$. It is onto by @prop:rmt-onto, and after a rotation it equals $f$ by @thm:rmt-uniqueness. So $M = f'(a)$.

Suppose that $G_n$ does not converge to $f$ locally uniformly. Then there are a compact set $K \subseteq U$, a number $\varepsilon > 0$ and a subsequence with $\sup_K |G_n - f| \ge \varepsilon$. By Montel's theorem a further subsequence converges locally uniformly to some $g$. Then $g'(a) = M > 0$, so $g$ is not constant, and $g \in \mathcal{S}_a$ by @thm:rmt-injective-limit. So $g$ is extremal, it is onto by @prop:rmt-onto, and $g = f$ by @thm:rmt-uniqueness, since $g'(a) > 0$. This contradicts the choice of the subsequence.
:::

The proof shows convergence but gives no rate. The sum $\sum_k (1 - \sqrt{r_k})^2$ is finite, which allows $1 - r_n$ to decrease like $1/n$. The experiments below show that it does decrease about this fast, so the iteration is slow.

## A discrete version

A program cannot hold the region $U_n$, but it can hold its boundary. Let $U$ be the inside of a Jordan curve $\gamma$, so that $U_n$ is the inside of the curve $F_n \circ \gamma$ by @thm:rmt-caratheodory. The program keeps sample points $\gamma(t_j)$ and their images under $F_n$. It takes $c_n$ to be the image nearest to $0$.

The square root needs care. The map $\varphi_{c_n}$ sends the boundary to a closed curve through $0$, since $\varphi_{c_n}(c_n) = 0$. Along this curve, from $c_n$ around to $c_n$, the argument can be chosen to change continuously, and half of it gives the argument of the square root. This defines $s_n$ on the boundary up to a sign. The program keeps the sign for which the image curve winds about the point $w_n = \sqrt{-c_n}$, since $s_n(0)$ must be inside the image. Then it applies $\varphi_{w_n}$ and multiplies the derivative by $(1 + r_n)/(2 w_n)$, a number with the modulus @eq:rmt-koebe-step.

```go file=examples/N5/riemannmap/riemannmap.go region=koebe
// Step does one step of the iteration.
func (k *Koebe) Step() {
    n := len(k.ts)
    jc, r := 0, math.Inf(1)
    for j := 0; j < n; j++ {
        if a := cmplx.Abs(k.current(j)); a < r {
            jc, r = j, a
        }
    }
    c := k.current(jc)
    // Square root along the boundary arc from c back to c, with a
    // continuous argument; the point c itself goes to 0.
    s := make([]complex128, n)
    theta := 0.0
    var prev complex128
    for i := 1; i < n; i++ {
        j := (jc + i) % n
        z := moebius(c, k.current(j))
        if i == 1 {
            theta = cmplx.Phase(z)
        } else {
            theta += cmplx.Phase(z / prev)
        }
        prev = z
        s[j] = cmplx.Rect(math.Sqrt(cmplx.Abs(z)), theta/2)
    }
    // Of the two branches keep the one whose image contains sqrt(-c).
    w := cmplx.Sqrt(-c)
    if math.Abs(winding(s, w)) < 0.5 {
        for j := range s {
            s[j] = -s[j]
        }
    }
    for j := 0; j < n; j++ {
        k.hist[j] = append(k.hist[j], moebius(w, s[j]))
    }
    k.cs = append(k.cs, c)
    k.ws = append(k.ws, w)
    k.deriv *= complex(1+r, 0) / (2 * w)
    k.refine()
}
```

Each step pulls the boundary points towards the unit circle, but not at the same rate: the points near $c_n$ move apart. The method `refine` inserts new parameters $t$ where two neighbour images are too far apart, and computes their images by repeating all earlier steps. The bounds of @eq:rmt-koebe-bracket come from `Bounds`, with $r_n$ the smallest modulus of a sample image.

@fig:rmt-koebe-iteration shows the iteration on the square $Q = \{ |\operatorname{Re} z| < \frac12, |\operatorname{Im} z| < \frac12 \}$ with $F_0(z) = z$. After $40$ steps the image of the boundary is close to the unit circle, but its nearest point to $0$ is still at distance $0.88$.

::: figure fig:rmt-koebe-iteration {fig=n5-rmt-koebe-iteration width=1}
Koebe's iteration on the square $Q$ with $F_0(z) = z$. On the left the square and the images of its boundary after $1$ and $2$ steps; on the right the images after $5$, $20$ and $40$ steps. The distance $r_n$ from $0$ to the curve is $0.5$, $0.510$, $0.533$, $0.645$, $0.802$ and $0.878$ for $n = 0, 1, 2, 5, 20, 40$.
:::

## The square

For the square $Q$ the Riemann map with base point $0$ is known in closed form. By the disc form of the Schwarz-Christoffel formula (@exr:conf-lemniscate), its inverse is
$$ G(z) = A \int_0^z \frac{dt}{\sqrt{1 + t^4}}, \qquad A = \frac{1}{\sqrt{2} K}, \qquad K = \int_0^1 \frac{dt}{\sqrt{1 - t^4}} = \frac{\Gamma(\frac14)^2}{4 \sqrt{2 \pi}}. $$ {#eq:rmt-square}
On the arc $t = e^{i\theta}$, $|\theta| < \frac{\pi}{4}$, we have $1 + t^4 = 2 \cos(2\theta) \, e^{2i\theta}$, so $dG = \frac{A i \, d\theta}{\sqrt{2 \cos 2\theta}}$. So $G$ maps this arc onto a vertical segment, and with the symmetry $G(iz) = i G(z)$ onto the boundary of a square. @fig:rmt-square shows how $G$ moves a polar grid. The derivative of the Riemann map at $0$ is $f'(0) = 1/G'(0) = \sqrt{2} K = 1.854075$.

::: figure fig:rmt-square {fig=n5-rmt-square width=1}
The Riemann map of the square $Q$, computed from @eq:rmt-square. On the left the circles $|z| = 0.25, 0.5, 0.75, 0.9$ and sixteen radii in the disc; on the right their images under $G$. The radii towards $e^{i\pi/4} i^k$ go to the diagonals and end at the corners.
:::

The table compares the discrete iteration with this value. It starts with $400$ samples and refines until neighbour images are at most $0.02$ apart.

| steps | samples | $r_n$ | lower bound | upper bound |
| --- | --- | --- | --- | --- |
| $50$ | $686$ | $0.892$ | $1.6995$ | $1.9052$ |
| $100$ | $766$ | $0.943$ | $1.7695$ | $1.8775$ |
| $200$ | $786$ | $0.969$ | $1.8094$ | $1.8666$ |
| $400$ | $788$ | $0.984$ | $1.8312$ | $1.8602$ |

The value $1 - r_n$ halves when the number of steps doubles, in line with a rate $1/n$. The bounds are certified only up to the sampling error. The program measures $r_n$ at the samples, which overestimates the true distance a little. After $800$ steps this error shows: the upper bound $1.8536$ falls below the true value $1.8541$. For the disc of radius $\frac12$ and for the disc of radius $\frac12$ about $0.2$ the tests in `riemannmap_test.go` find the same behaviour.

Faster methods exist. For polygons, numerical Schwarz-Christoffel methods solve for the prevertices and then evaluate @eq:rmt-square or its analogues to high accuracy. A geometric method uses packings of circles. Thurston proposed to approximate the Riemann map by a map between two patterns of tangent circles. Rodin and Sullivan proved that these maps converge to the Riemann map as the circles get smaller [@rodinsullivan1987].

::: check chk:rmt-computing
In @alg:rmt-koebe a step has $r_n = 0.64$. By which factor does $|F_n'(a)|$ grow in this step?
:::

