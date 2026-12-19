---
title: The quadratic family
---

The plane $\mathbb{R}^2$ is the set $\mathbb{C}$ of complex numbers $z = x + iy$, with the modulus $|z| = \sqrt{x^2 + y^2}$ as length. The rules $|zw| = |z|\,|w|$ and $|z + w| \le |z| + |w|$ do all the work in this section. The distance between $z$ and $w$ is $|z - w|$, so the open and closed sets, the compact sets and the continuous maps of $\mathbb{C}$ are those of $\mathbb{R}^2$. We write $D_R = \{ z : |z| \le R \}$ for the closed disc of radius $R$ about $0$.

::: definition def:jul-quadratic-family (The quadratic family)
For $c \in \mathbb{C}$ let $f_c(z) = z^2 + c$, a map of $\mathbb{C}$ to itself. The maps $f_c$ with $c \in \mathbb{C}$ form the **quadratic family**. When $c$ is fixed we write $f$ for $f_c$.
:::

The derivative $f'(z) = 2z$ is a polynomial, computed by the same rules as for real polynomials. It vanishes only at $0$, the critical point of $f$, and the critical value is $f(0) = c$. Each point $w$ has the preimages $\pm\sqrt{w - c}$. They are two points, except for $w = c$, whose only preimage is $0$. So $f$ is two to one except at the critical point, and this makes $0$ special in all that follows.

Why only $z^2 + c$? Any quadratic polynomial behaves like one of them, once the coordinate is moved and scaled.

::: proposition prop:jul-normal-form (Normal form)
Let $p(z) = \alpha z^2 + \beta z + \gamma$ with $\alpha \ne 0$. There is exactly one $c$ for which some affine map $h(z) = az + b$ with $a \ne 0$ satisfies $h \circ p = f_c \circ h$. It is $c = \alpha\gamma + \beta/2 - \beta^2/4$, with $a = \alpha$ and $b = \beta/2$.
:::

::: proof
We have $h(p(z)) = a\alpha z^2 + a\beta z + a\gamma + b$ and $f_c(h(z)) = a^2 z^2 + 2ab z + b^2 + c$. The two agree for all $z$ if and only if $a\alpha = a^2$, $a\beta = 2ab$ and $a\gamma + b = b^2 + c$. As $a \ne 0$, this means $a = \alpha$, $b = \beta/2$ and $c = \alpha\gamma + \beta/2 - \beta^2/4$. So $c$ and $h$ are unique.
:::

The map $h$ is a conjugacy (@def:orb-conjugacy) from $p$ to $f_c$. It takes orbits to orbits, fixed points to fixed points and bounded orbits to bounded orbits. Two maps $f_c$ and $f_{c'}$ with $c \ne c'$ are never conjugate by an affine map, since both are of the form $p$, and $c$ is unique.

## The escape radius

Most orbits of $f$ run off to infinity, and they do so fast. The next theorem says how far out a point must be for that to be certain.

::: theorem thm:jul-escape (Escape)
Let $R = \max(2, |c|)$.

1. If $|z| > R$, then $|f^n(z)| \ge (|z| - 1)^n |z|$ for all $n$, so $|f^n(z)| \to \infty$.
2. The orbit of $z$ is bounded if and only if $|f^n(z)| \le R$ for all $n \ge 0$.
3. The set of $z$ with a bounded orbit is $\bigcap_{n \ge 0} f^{-n}(D_R)$. It is compact and not empty, and the sets $f^{-n}(D_R)$ decrease with $n$.
:::

::: proof
1. Let $|z| > R$ and $k = |z| - 1$, so $k > 1$. Since $|c| \le R < |z|$,
$$ |f(z)| \ge |z|^2 - |c| \ge |z|^2 - |z| = k\,|z| > |z| . $$
So $|f(z)| > R$ and $|f(z)| - 1 \ge k$. By induction $|f^n(z)| \ge k^n |z|$.
2. If $|f^n(z)| > R$ for some $n$, then part 1 applies to $f^n(z)$ and the orbit is unbounded. If $|f^n(z)| \le R$ for all $n$, the orbit is bounded.
3. The first claim restates part 2. By part 1, $|z| > R$ implies $|f(z)| > R$, so $f^{-1}(D_R) \subseteq D_R$. Applying $f^{-n}$ gives $f^{-n-1}(D_R) \subseteq f^{-n}(D_R)$. Each $f^{-n}(D_R)$ is closed, since $f^n$ is continuous, so the intersection is a closed subset of $D_R$, which is compact by @thm:heine-borel. It is not empty: the roots of $z^2 - z + c = 0$ are fixed points of $f$, and their orbits are bounded.
:::

The number $R = \max(2, |c|)$ is the **escape radius** of $f_c$. Part 1 says more than that orbits beyond it escape. The modulus is multiplied by at least $|z| - 1$ at each step, so it soon grows like a tower of squares, as for $z \mapsto z^2$ in @ex:orb-squaring.

::: example ex:jul-escape-i
Let $c = i$, so $R = 2$. The point $z = 1$ has the orbit $1$, $1 + i$, $(1 + i)^2 + i = 3i$, and $|3i| > 2$. So it escapes at step $2$, and part 1 applied to $3i$ gives $|f^{n+2}(1)| \ge 3 \cdot 2^n$. The point $z = 0$ has the orbit $0$, $i$, $-1 + i$, $-i$, $-1 + i$, $\ldots$, which never leaves $D_2$.
:::

## The escape rate

The growth in part 1 is close to squaring, and a limit measures it. For $|z| \ge R$ we have $|c/z^2| \le 1/|z| \le \frac12$, so
$$ \bigl| \log |f(z)| - 2\log |z| \bigr| = \bigl| \log |1 + c/z^2| \bigr| \le \log 2 . $$
If $|f^n(z)| \ge R$, divide by $2^{n+1}$ and apply this to $f^n(z)$:
$$ \bigl| 2^{-n-1} \log |f^{n+1}(z)| - 2^{-n} \log |f^n(z)| \bigr| \le 2^{-n-1} \log 2 . $$
The right sides have a finite sum, so the limit
$$ G_c(z) = \lim_{n \to \infty} 2^{-n} \log |f^n(z)| $$ {#eq:jul-escape-rate}
exists for every $z$ whose orbit leaves $D_R$, and the convergence is uniform on $|z| \ge R$. Set $G_c = 0$ on the points with bounded orbits. Then $G_c(f(z)) = 2G_c(z)$, and $G_c > 0$ exactly off the set of bounded orbits. For $|z| \ge R$ the sum gives $|G_c(z) - \log |z|| \le \log 2$, so far out $G_c$ is $\log |z|$ up to a bounded error. The sets $\{ G_c \le t \}$ shrink to the set of bounded orbits as $t \to 0$, and for large $t$ they are close to discs of radius $e^t$. The figures of this chapter draw curves $|f^n(z)| = 2$. When $|c| \le 2$, the same bound applied to $f^n(z)$ gives $0 \le G_c \le 2^{1-n} \log 2$ on them, so they hug the set of bounded orbits as $n$ grows.

## Julia sets

::: definition def:jul-filled (Filled Julia set)
The **filled Julia set** of $f_c$ is the set $K_c$ of points $z$ whose orbit $z, f_c(z), f_c^2(z), \ldots$ is bounded.
:::

::: definition def:jul-julia (Julia set)
The **Julia set** of $f_c$ is the boundary $J_c = \partial K_c$ (@def:tsp-boundary).
:::

By @thm:jul-escape, $K_c$ is compact and not empty. Since $K_c$ is closed, $J_c = K_c \setminus \operatorname{int} K_c$ lies in $K_c$. It is not empty either. Otherwise $K_c$ would equal its interior, and it would be open and closed. But it is neither empty nor all of $\mathbb{C}$, since it is bounded, and $\mathbb{C}$ is connected (@def:tcon-connected). A point $z$ lies in $J_c$ exactly when every disc about $z$ holds points with bounded orbits and points whose orbits escape. So $J_c$ is where the fate of an orbit changes under the smallest change of its start.

The theorem gives the algorithm behind most pictures of Julia sets. A grid point is counted in $K_c$ if its orbit stays in $D_R$ for $n_{\max}$ steps. That is, the picture shows $f^{-n_{\max}}(D_R)$, which contains $K_c$ and shrinks to it as $n_{\max}$ grows.

::: algorithm alg:jul-escape (Escape time)
1. input: a parameter $c$, a point $z$ and a bound $n_{\max}$
2. $R \leftarrow \max(2, |c|)$
3. for $n = 1, 2, \ldots, n_{\max}$: $z \leftarrow z^2 + c$; if $|z| > R$, return $n$ and "escapes"
4. return $n_{\max}$ and "stays"
:::

By @thm:jul-escape, an answer "escapes" is always right, while an answer "stays" is only a guess. The function `Escape` of the Go package `julia` follows the algorithm, comparing $|z|^2$ with $R^2$ to save a square root. The function `Grid` runs it over a grid, and its tests check the circle and the segment of the next section.

```go file=examples/N10/julia/julia.go region=escape
R2 := Radius(c) * Radius(c)
for n := 1; n <= nmax; n++ {
    z = z*z + c
    if real(z)*real(z)+imag(z)*imag(z) > R2 {
        return n, true
    }
}
return nmax, false
```

@fig:jul-escape shows the regions $f^{-n}(D_2)$ for $c = -0.75 + 0.1i$. Each new step of the escape time cuts away a layer, and the regions shrink towards $K_c$.

::: figure fig:jul-escape {fig=n10-jul-escape panels=1 width=1.0}
The regions $f^{-n}(D_2) = \{ z : |f^n(z)| \le 2 \}$ for $c = -0.75 + 0.1i$ and $n = 0, 1, 2, 3, 5, 10, 30$, darker for larger $n$; the first is the disc $D_2$. They are nested, and $K_c$ is their intersection.
:::

::: pitfall pit:jul-grid
The darkest region in @fig:jul-escape looks like a chain of connected blobs. Yet the orbit of $0$ for this $c$ leaves $D_2$ at step $33$, so $c$ lies outside the Mandelbrot set of @sec:jul-mandelbrot. By @thm:jul-dichotomy the set $K_c$ is then a Cantor set with no interior at all. The regions $f^{-n}(D_2)$ stay connected up to about $n = 33$ and then break at necks far thinner than a grid cell. A picture of $f^{-n}(D_R)$ cannot tell a connected set from dust that lies close to one.
:::

::: check chk:jul-quadratic
1. Put $p(z) = 2z^2 + 4z + 1$ into the form $z^2 + c$.
2. Find the escape radius for $c = -3$. Show that $z = 2.5$ escapes and $z = 2$ does not, although both are inside $D_R$.
3. Show that $K_c$ is symmetric about $0$, that is $-K_c = K_c$.
:::
