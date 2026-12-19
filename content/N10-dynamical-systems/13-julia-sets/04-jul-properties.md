---
title: Properties of Julia sets
---

The examples suggest that $J_c$ carries all the interesting dynamics, and that it is a large set. This section proves a first part of that picture, with a lemma on how $f$ moves discs and a bound for derivatives of polynomials.

::: definition def:jul-completely-invariant (Completely invariant set)
A set $E \subseteq \mathbb{C}$ is **completely invariant** under $f$ if $f^{-1}(E) = E$.
:::

Since $f$ maps $\mathbb{C}$ onto $\mathbb{C}$, the condition gives $f(E) = f(f^{-1}(E)) = E$ as well. So $z \in E$ if and only if $f(z) \in E$: orbits never enter or leave $E$, forwards or backwards.

::: lemma lem:jul-open (Roots move little)
Let $f(z_0) = w_0$ and $|w - w_0| < \varepsilon^2$. Then some $z$ with $f(z) = w$ has $|z - z_0| < \varepsilon$. Hence $f$ maps open sets onto open sets.
:::

::: proof
Let $z_1, z_2$ be the roots of $z^2 = w - c$, so that $z^2 - (w - c) = (z - z_1)(z - z_2)$. At $z = z_0$ this reads
$$ (z_0 - z_1)(z_0 - z_2) = z_0^2 + c - w = w_0 - w . $$
The product of the two distances is less than $\varepsilon^2$, so one of them is less than $\varepsilon$. If $U$ is open and $z_0 \in U$, choose $\varepsilon$ with the disc of radius $\varepsilon$ about $z_0$ in $U$. Then the disc of radius $\varepsilon^2$ about $w_0$ lies in $f(U)$.
:::

::: theorem thm:jul-invariant (Invariance)
The sets $K_c$, $\operatorname{int} K_c$, $J_c$ and $A(\infty)$ are completely invariant under $f_c$.
:::

::: proof
The orbit of $z$ is bounded if and only if the orbit of $f(z)$ is, so $f^{-1}(K_c) = K_c$, and the complement $A(\infty)$ is completely invariant too. The set $f^{-1}(\operatorname{int} K_c)$ is open, since $f$ is continuous, and lies in $f^{-1}(K_c) = K_c$. So it lies in $\operatorname{int} K_c$. Conversely, $f(\operatorname{int} K_c)$ is open by @lem:jul-open and lies in $f(K_c) = K_c$, so it lies in $\operatorname{int} K_c$, which means $\operatorname{int} K_c \subseteq f^{-1}(\operatorname{int} K_c)$. Finally $J_c = K_c \setminus \operatorname{int} K_c$, and preimages respect differences of sets.
:::

So $f$ maps $J_c$ onto itself, and each point of $J_c$ has its preimages in $J_c$. The next lemma is the only analytic tool of the chapter before the last section. It bounds a derivative by the values on a circle.

::: lemma lem:jul-coefficient (Coefficient bound)
Let $P$ be a polynomial, and let $|P(z)| \le M$ on the circle $|z - z_0| = r$. Then $|P'(z_0)| \le M/r$.
:::

::: proof
Write $P(z_0 + u) = \sum_{k=0}^{d} a_k u^k$, so that $a_1 = P'(z_0)$. Since $\int_0^{2\pi} e^{imt}\,dt$ is $2\pi$ for $m = 0$ and $0$ for every other integer $m$,
$$ \frac{1}{2\pi} \int_0^{2\pi} P(z_0 + re^{it})\, e^{-it}\, dt = \sum_{k=0}^{d} a_k r^k \frac{1}{2\pi}\int_0^{2\pi} e^{i(k - 1)t}\, dt = a_1 r . $$
The integral of a complex function has modulus at most the integral of its modulus, which here is at most $2\pi M$. So $|a_1| r \le M$.
:::

::: proposition prop:jul-repelling (Repelling cycles lie in the Julia set)
Every repelling periodic point of $f_c$ lies in $J_c$, and every attracting one lies in $\operatorname{int} K_c$.
:::

::: proof
The second claim is in @sec:jul-basins. Let $z_0$ have period $n$ and multiplier $\lambda$ with $|\lambda| > 1$. Its orbit is bounded, so $z_0 \in K_c$. Suppose $z_0 \in \operatorname{int} K_c$, with the closed disc of radius $r$ about $z_0$ in $K_c$. For every $m$ the polynomial $P = f^{nm}$ maps that disc into $K_c \subseteq D_R$, so $|P| \le R$ on the circle. By the chain rule $P'(z_0) = \lambda^m$, and @lem:jul-coefficient gives $|\lambda|^m \le R/r$ for all $m$. This is false for large $m$, so $z_0 \notin \operatorname{int} K_c$, that is $z_0 \in J_c$.
:::

The proposition places the fixed points $(1 \mp \sqrt5)/2$ of the basilica and $\alpha$, $\beta$ of the rabbit in $J_c$, as the figures show. For every $c$ one fixed point is in $J_c$ from the start. Let $\beta = \frac12 + \sqrt{\frac14 - c}$, with the square root of non-negative real part. Then $\operatorname{Re}(2\beta) \ge 1$, so the multiplier $2\beta$ has $|2\beta| \ge 1$, with equality only when $\sqrt{1/4 - c} = 0$. For $c \ne 1/4$ the point $\beta$ repels, and lies in $J_c$.

## How large is the Julia set?

First, $J_c$ has no interior points, since an open disc in $J_c$ would lie in $K_c$ and so in $\operatorname{int} K_c$. Second, $K_c$ has no holes: the basin $A(\infty)$ is connected. If $W$ were a bounded component of $A(\infty)$, then $\partial W \subseteq K_c$, so $|f^n| \le R$ on $\partial W$ for all $n$. A polynomial takes its largest modulus on the closure of a bounded open set at its boundary (@exr:jul-full), so $|f^n| \le R$ on $W$, and $W \subseteq K_c$, which is false. For $c = 0$ both facts can be seen at once: $J_0$ is a circle with no interior, and the outside of the closed unit disc is connected. An annulus could never be a filled Julia set, since its hole would be a bounded part of $A(\infty)$.

$J_c$ is an infinite set. Suppose that a finite set $E$ with $|E|$ points is completely invariant. Each $w \ne c$ has two preimages, while $c$ has only $0$, so $f^{-1}(E)$ has $2|E| - 1$ points if $c \in E$ and $2|E|$ otherwise. Since $f^{-1}(E) = E$, this forces $|E| = 1$ and $E = \{c\}$ with $f^{-1}(c) = \{c\}$, so $c = 0$ and $E = \{0\}$. But $J_0$ is the unit circle. Hence $J_c$, which is not empty, completely invariant, and not $\{0\}$, is infinite.

Much more is true. Julia and Fatou proved the following three facts for every $c$ [@milnor2006]. The last section of the chapter proves the first two.

1. $J_c$ has no isolated points.
2. For every $z \in J_c$, the backward orbit $\bigcup_{n} f^{-n}(z)$ is dense in $J_c$.
3. $J_c$ is the closure of the set of repelling periodic points.

Fact 2 gives a second way to draw $J_c$. Start at a point of $J_c$, such as the repelling point $\beta$, and apply one of the two inverse branches $z \mapsto \pm\sqrt{z - c}$ at random. By @thm:jul-invariant all the points stay in $J_c$, and with probability $1$ they come near every point of it. The branches undo $f$, so where $f$ repels they contract, and the errors of rounding die out.

::: algorithm alg:jul-inverse (Inverse iteration)
1. input: a parameter $c$, a point $z_0 \in J_c$, a count $n$ and a number $s$ of steps to drop
2. $z \leftarrow z_0$
3. repeat $n + s$ times: $z \leftarrow \sqrt{z - c}$; with probability $\frac12$, $z \leftarrow -z$; after the first $s$ steps, record $z$
4. return the $n$ recorded points
:::

The function `Inverse` of the Go package carries it out with the generator of `math/rand/v2`.

```go file=examples/N10/julia/julia.go region=inverse
out := make([]complex128, 0, n)
z := z0
for k := 0; k < n+skip; k++ {
    z = cmplx.Sqrt(z - c)
    if rng.IntN(2) == 1 {
        z = -z
    }
    if k >= skip {
        out = append(out, z)
    }
}
```

::: pitfall pit:jul-inverse-start
Inverse iteration started off $J_c$ still works, but its first points are wrong. Backward orbits of any point other than the exceptional point $0$ of $c = 0$ accumulate on $J_c$, yet a start in the basin of an attracting cycle gives first points in that basin, far from $J_c$. For the rabbit, a start at $0$ gives $\pm\sqrt{-c}$, which lie in $\operatorname{int} K_c$. This is why the algorithm drops its first $s$ steps, and why a start at $\beta$, which is in $J_c$, is safer.
:::

@fig:jul-inverse shows the method for the rabbit. With $10^3$ points the outline is there, but it is uneven: the points crowd at the tips of the ears and rarely reach the places where the parts of $K_c$ meet. With $10^5$ points the outline is nearly complete. The uneven spread is not a fault of the generator. In the long run the recorded points follow a fixed distribution on $J_c$, and it gives little weight to the narrow places between the parts of $K_c$. For $c = -2$ the distribution can be found exactly. Write $z = 2\cos t$ with $t \in [0, \pi]$. The two branches send $2\cos t$ to $2\cos(t/2)$ and to $-2\cos(t/2) = 2\cos(\pi - t/2)$, so on angles they are $t \mapsto t/2$ and $t \mapsto \pi - t/2$. Each halves lengths, and their images $[0, \pi/2]$ and $[\pi/2, \pi]$ tile $[0, \pi]$. So if $t$ is uniform on $[0, \pi]$, it stays uniform after a random step. The points $2\cos t$ then have the density $1/(\pi\sqrt{4 - z^2})$ on $(-2, 2)$, which is the density $\rho$ of @eq:erg-logistic-density moved by $z = 2 - 4x$. It is largest near the tips $\pm 2$, as the crowding at the tips in @fig:jul-inverse suggests.

::: figure fig:jul-inverse {fig=n10-jul-inverse panels=3 width=1.0}
Inverse iteration for the rabbit from $\beta$, with $10^3$, $10^4$ and $10^5$ points after $20$ dropped steps. Each panel marks the cells of a $150 \times 128$ grid that the points visit, over $K_c$ drawn light. The points crowd at the tips and reach the narrow places last.
:::

The two methods are complements: escape time draws $K_c$ and needs a grid, while inverse iteration draws $J_c$ itself and needs only a starting point in it.

::: check chk:jul-properties
1. Show that $\{0\}$ is completely invariant for $c = 0$, and that the set $\{-1, 0\}$ is not completely invariant for $c = -1$.
2. Apply @lem:jul-coefficient to $P(z) = z^d$ on $|z| = r$ about $z_0 = 0$. Is the bound sharp?
3. For $c = -2$, which point does inverse iteration start from, and why do all its points lie in $[-2, 2]$?
:::
