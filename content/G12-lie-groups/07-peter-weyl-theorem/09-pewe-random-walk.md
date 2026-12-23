---
title: The random walk again
---

Let $\mu$ be a probability measure on the Borel sets of the compact group $G$, and let $g_1, g_2, \dots$ be independent random elements with the law $\mu$. We ask how far the law $\mu_n$ of the product $g_n \cdots g_1$ is from Haar measure. The [total variation distance]{.idx} is the largest difference in probability that any test can find:
$$ d_{TV}(\mu_n, \mu_G) = \sup_A |\mu_n(A) - \mu_G(A)| . $$ {#eq:pewe-tv}
If $\mu_n$ has a density $p$, the supremum is attained at $A = \{p > 1\}$. As $\int (p - 1) \, dg = 0$, it is $\frac12\int_G |p - 1| \, dg$.

Let $\mu$ be invariant under conjugation, as for a random axis with a fixed angle. On an irreducible $V$ the mean $\int g|_V \, d\mu(g)$ then commutes with $G$. So it is the scalar
$$ r_V = \frac{1}{d_V}\int_G \chi_V \, d\mu , \qquad |r_V| \le 1 . $$ {#eq:pewe-factor}
The mean of a product of independent matrices is the product of the means. So the mean of $g_n \cdots g_1$ on $V$ is $r_V^n$.

::: theorem thm:pewe-random-walk (Distance from Haar measure) {lean="none: the proof needs the Plancherel formula for compact groups, which this library has not stated yet"}
Let $\mu$ be a probability measure on a compact group $G$ that is invariant under conjugation, and let $n \ge 1$.

1. If $\displaystyle B_n = \sum_{V \ne 1} d_V^2\,|r_V|^{2n} < \infty$, where the sum runs over the nontrivial $V \in \widehat G$, then $\mu_n$ has the density
$$ p_n = \sum_{V \in \widehat G} d_V \, \overline{r_V}^{\,n}\chi_V \in L^2(G) , \qquad \text{and} \quad d_{TV}(\mu_n, \mu_G) \le \tfrac12\sqrt{B_n} . $$ {#eq:pewe-walk-bound}
2. For each nontrivial $V \in \widehat G$ we have $d_{TV}(\mu_n, \mu_G) \ge \frac12|r_V|^n$.
:::

::: proof
1\. The characters are orthonormal, so the series converges in $L^2(G)$ and $\lVert p_n - 1 \rVert^2 = B_n$. Let $\varphi(g) = \langle v, gw \rangle$ be a coefficient of $V$. Then $\int \varphi \, d\mu_n = r_V^n\langle v, w \rangle$. In $\int \varphi\,p_n \, dg$ only the term with the character $\overline{\chi_V}$ counts, by orthogonality. It belongs to $\overline V$, with the factor $r_{\overline V} = \overline{r_V}$. By @eq:pewe-orthogonality $\int \overline{\chi_V}\,\varphi \, dg = \langle v, w \rangle/d_V$. So $\int \varphi\,p_n \, dg = d_V \, r_V^n\langle v, w \rangle/d_V = r_V^n\langle v, w \rangle$. The two integrals agree on $\mathcal{R}(G)$. By @thm:pewe-peter-weyl they agree on $C(G)$. The function $p_n$ is real, because the terms of $V$ and $\overline V$ are conjugate. Write $p_n = p^+ - p^-$ with $p^\pm \ge 0$. Then the measures $\mu_n + p^- dg$ and $p^+ dg$ give each continuous function the same integral, so they are equal (@thm:rmk-regular and @thm:rmk-riesz). Hence $\mu_n = p_n \, dg$. At last $\int |p_n - 1| \, dg \le \lVert p_n - 1 \rVert$.

2\. The function $\psi = \chi_V/d_V$ has $|\psi| \le 1$, $\int \psi \, d\mu_G = 0$ and $\int \psi \, d\mu_n = r_V^n$. For a suitable $c$ with $|c| = 1$ the real part $u$ of $c\psi$ has the means $0$ and $|r_V|^n$. Then $-1 \le u \le 1$. For $-1 < s < 1$ the sets $\{u > s\}$ have probabilities for $\mu_n$ and $\mu_G$ that differ by at most $d_{TV}$. As $\int u \, d\nu = -1 + \int_{-1}^1 \nu(u > s) \, ds$ for each probability measure $\nu$, we get $|r_V|^n \le 2\,d_{TV}$.
:::

Suppose that $B_k$ is finite for some $k$. Then the factors with $V \ne 1$ have a largest absolute value $r$, and $B_n \le r^{2(n - k)}B_k$ for $n > k$. So the distance lies between $\frac12r^n$ and a constant times $r^n$, and $r$ decides the speed.

::: example ex:pewe-quarter (Turns by $90^\circ$)
For a turn by $\alpha$ about a uniform random axis the factor of $V_{2l}$ is $r_l = \chi_{2l}(\alpha)/(2l + 1)$ (@eq:pewe-chi). For $\alpha = 90^\circ$ the factors are
$$ 1, \; \tfrac13, \; -\tfrac15, \; -\tfrac17, \; \tfrac19, \; \tfrac1{11}, \; \dots \qquad (l = 0, 1, 2, \dots) , $$ {#eq:pewe-quarter}
because $\sin(2l + 1)45^\circ = \pm\sin 45^\circ$. So $B_n = \sum_{l \ge 1} (2l + 1)^{2 - 2n}$. For $n = 1$ the sum is infinite, and there is no density: the angle is always $90^\circ$, and the distance is $1$. For $n \ge 2$ the sums are known: $B_2 = \frac{\pi^2}8 - 1$, $B_3 = \frac{\pi^4}{96} - 1$ and $B_4 = \frac{\pi^6}{960} - 1$.

| $n$ | $B_n$ | $\frac12\sqrt{B_n}$ | $d_{TV}(\mu_n, \mu_G)$ | $\frac12 \cdot 3^{-n}$ |
| --- | --- | --- | --- | --- |
| $2$ | $0.2337$ | $0.2417$ | $0.1154$ | $0.0556$ |
| $3$ | $0.01468$ | $0.0606$ | $0.0537$ | $0.0185$ |
| $4$ | $0.001447$ | $0.0190$ | $0.0143$ | $0.0062$ |
| $5$ | $0.000155$ | $0.0062$ | $0.0054$ | $0.0021$ |

After four turns no test of the position has an advantage of more than $0.0191$. In the long run each further turn divides the distance by about $3$ (@fig:pewe-walk).
:::

::: figure fig:pewe-walk {fig=g12-pewe-walk width=0.9}
The walk with turns by $90^\circ$. The bound of @thm:pewe-random-walk (squares), the true distance (dots) and the lower bound $\frac12 \cdot 3^{-n}$ (circles) against the number $n$ of turns, with a logarithmic scale.
:::

For the true distance we need the densities. After two turns @eq:pewe-two-turns gives $p_2 = \pi/(4\sin\frac\theta2)$, which is not bounded. For three turns we use the sum $\sum_{l \ge 0} \cos((2l + 1)x)/(2l + 1)^2 = \frac{\pi^2}8 - \frac{\pi x}4$ for $0 \le x \le \pi$. Insert $(2l + 1)r_l = \sqrt2\sin(2l + 1)\frac\pi4$ and @eq:pewe-chi into the series for $p_3$, and use the product formula for sines:
$$ p_3(\theta) = \frac{\sqrt2\,\pi}8 \cdot \frac{\min(\theta, \frac\pi2)}{\sin\frac\theta2} . $$ {#eq:pewe-three-turns}
Multiply by $(1 - \cos\theta)/\pi$ to get the density of the angle, $\frac{\sqrt2}4\min(\theta, \frac\pi2)\sin\frac\theta2$ (@fig:pewe-series).

::: figure fig:pewe-series {fig=g12-pewe-series width=1.0}
The density of the angle after 2 turns (left) and after 3 turns (right) by $90^\circ$. Thick: the exact density. Thin: the partial sums of @eq:pewe-walk-bound with $l \le 2$ and $l \le 8$. Dashed: Haar measure.
:::

::: pitfall pit:pewe-finite-steps
If $\mu$ sits on finitely many rotations, then so does each $\mu_n$, and $d_{TV}(\mu_n, \mu_G) = 1$ for all $n$. The means of continuous functions can still converge to those of Haar measure.
:::

::: algorithm alg:pewe-walk (Bound and simulation)
**Input:** the angle $\alpha \in (0, \pi]$ of one turn, the number $n$ of turns, a degree $L$. **Output:** a bound for the distance ($n \ge 2$), and one random angle after $n$ turns.

1. Add $(2l + 1)^2r_l^{2n}$ for $1 \le l \le L$.
2. Since $|(2l + 1)r_l| \le 1/\sin\frac\alpha2$, the terms with $l > L$ add at most $\dfrac{(2L + 1)^{3 - 2n}}{2(2n - 3)\sin^{2n}\frac\alpha2}$ to the sum $B_n$. Add this number too, and take half the square root.
3. For the simulation begin with the quaternion $1$. In each step choose a uniform axis $\mathbf{n}$, and multiply from the left by $\cos\frac\alpha2 + \sin\frac\alpha2\,\mathbf{n}$.
:::

```go file=examples/G12/peterweyl/walk.go region=walk
func AngleAfter(r *rand.Rand, a float64, n int) float64 {
    w, x, y, z := 1.0, 0.0, 0.0, 0.0
    c, s := math.Cos(a/2), math.Sin(a/2)
    for range n {
        h, phi := 2*r.Float64()-1, 2*math.Pi*r.Float64()
        k := s * math.Sqrt(1-h*h)
        p, q, t := k*math.Cos(phi), k*math.Sin(phi), s*h
        w, x, y, z = c*w-p*x-q*y-t*z, c*x+p*w+q*z-t*y,
            c*y+q*w+t*x-p*z, c*z+t*w+p*y-q*x
    }
    return 2 * math.Atan2(math.Sqrt(x*x+y*y+z*z), math.Abs(w))
}
```

The function `Bound` of the package does steps 1 and 2. A test makes 100,000 walks of three turns and sorts the angles into $20$ bins. In each bin the measured density differs from @eq:pewe-three-turns by less than $0.02$.

::: check chk:pewe-random-walk
1. Find the factors $r_l$ for half turns, $\alpha = 180^\circ$. What is special about the walk?
2. How many turns by $90^\circ$ does the bound need for a distance of at most $10^{-3}$?
3. Let $\mu$ be Haar measure on a closed normal subgroup $N$. Which values can $r_V$ have?
:::
