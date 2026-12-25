---
title: An explicit family
---

Most regular graphs of a fixed degree $d \geq 3$ are expanders, but a proof of this kind names no graph. An algorithm needs a graph whose neighbours it can compute. G. A. Margulis gave the first explicit family in 1973 [@margulis1973]. O. Gabber and Z. Galil gave graphs of this kind with an explicit constant [@gabbergalil1981].

::: definition def:bppr-gabber-galil (The Gabber-Galil graph) {lean="none: Mathlib has no explicit family of expanders"}
Let $n \geq 1$. The [[gabber-galil-expander|**Gabber-Galil graph**]] $G_n$ has the $n^2$ pairs $(x, y)$ of integers modulo $n$ as vertices. The eight edges at $(x, y)$ go to
$$ (x \pm 2y, \, y), \quad (x \pm (2y + 1), \, y), \quad (x, \, y \pm 2x), \quad (x, \, y \pm (2x + 1)) , $$
all modulo $n$. Its adjacency matrix has at the place $(z, w)$ the number of the eight maps that send $z$ to $w$.
:::

The eight maps come in four pairs of inverse maps: $x \mapsto x + 2y$ and $x \mapsto x - 2y$ for fixed $y$, and so on. So the matrix is symmetric, and $G_n$ is $8$-regular in the sense of @sec:bppr-walks. Neighbours can coincide, and a map can have fixed points, which give loops. For example, all four maps with $2y$ and $2x$ fix the vertex $(0, 0)$. To find a neighbour, a machine adds and doubles numbers below $n$ (@fig:bppr-gabber-galil).

::: figure fig:bppr-gabber-galil {fig=d14-bppr-gabber-galil width=0.6}
The eight neighbours of the vertex $(4, 2)$ in the graph $G_{13}$. Opposite sides of the square are glued. Four neighbours are in the row of the vertex, and four are in its column.
:::

::: theorem thm:bppr-gabber-galil (Gabber-Galil, Jimbo-Maruoka) {lean="none: Mathlib has no explicit family of expanders"}
For each $n \geq 1$, $\lambda(G_n) \leq 5 \sqrt 2 = 7.071\ldots < 8$.
:::

So the graphs $G_n$ are a family of expander graphs with the spectral expansion at most $\frac{5 \sqrt 2}{8} < 0.884$. By @cor:bppr-expander-every-size with $d = 8$ there is a $32$-regular graph for *each* number $N$ of vertices, with $\lambda \leq 24 + 5 \sqrt 2 < 31.08$.

The proof follows S. Jimbo and A. Maruoka [@jimboamaruoka1987] in its two steps. First, a transform turns the edges into simple maps on pairs of frequencies. Then an inequality with weights shows that these maps cannot keep the mass of a function in one place.

## The transform

Let $g$ be a real function on the vertices with $\sum_z g(z) = 0$. Put $\omega = e^{2 \pi i / n}$ and
$$ \hat g(a, b) = \sum_{x, y} g(x, y) \, \omega^{ax + by} \qquad (a, b \text{ modulo } n) . $$
The sum of $\omega^{a(x - x') + b(y - y')}$ over all $(a, b)$ is $n^2$ if $(x, y) = (x', y')$, and $0$ otherwise. So for two functions $g$ and $h$
$$ \sum_{x, y} g(x, y) \, h(x, y) = \frac{1}{n^2} \sum_{a, b} \hat g(a, b) \, \overline{\hat h(a, b)} , \qquad \sum_{x, y} g(x, y)^2 = \frac{1}{n^2} \sum_{a, b} |\hat g(a, b)|^2 . $$ {#eq:bppr-parseval}

::: lemma lem:bppr-transform (The edges after the transform) {lean="none: part of a proof that is not in Mathlib"}
Let $F = |\hat g|$, and let $A$ be the adjacency matrix of $G_n$. Then $F(0, 0) = 0$ and
$$ |\langle A g, g \rangle| \leq \frac{2}{n^2} \sum_{a, b} F(a, b) \Bigl( 2 \Bigl| \cos \frac{\pi a}{n} \Bigr| \, F(a, b - 2a) + 2 \Bigl| \cos \frac{\pi b}{n} \Bigr| \, F(a - 2b, b) \Bigr) . $$
:::

::: proof
$\hat g(0, 0)$ is the sum of $g$, which is $0$. A map and its inverse give the same sum $\sum_z g(z) g(\varphi(z))$. So
$$ \langle A g, g \rangle = 2 \sum_{x, y} g(x, y) \, h(x, y) , $$
where $h(x, y) = g(x + 2y, y) + g(x + 2y + 1, y) + g(x, y + 2x) + g(x, y + 2x + 1)$.

Put $x' = x + 2y$ in the transform of the first term. Then $ax + by = ax' + (b - 2a) y$, and the transform is $\hat g(a, b - 2a)$. With $x' = x + 2y + 1$ the transform of the second term is $\omega^{-a} \hat g(a, b - 2a)$. Together they give $(1 + \omega^{-a}) \, \hat g(a, b - 2a)$, and $|1 + \omega^{-a}| = 2 \bigl| \cos \frac{\pi a}{n} \bigr|$. In the same way the last two terms give $(1 + \omega^{-b}) \, \hat g(a - 2b, b)$. Now use @eq:bppr-parseval for $g$ and $h$, and take absolute values.
:::

So an edge now connects $(a, b)$ with $(a, b - 2a)$ or with $(a - 2b, b)$. The point $(0, 0)$ is fixed by these maps, but there $F$ is $0$. The maps $z \mapsto (a, b \pm 2a)$ and $z \mapsto (a \pm 2b, b)$ are bijections, so they send the other points to other points.

## Weights

For a residue $a$ modulo $n$ let $|a|$ be the distance from $a$ to the nearest multiple of $n$, so $0 \leq |a| \leq \frac n2$. For $z = (a, b)$ and $z' = (a', b')$ we say that $z'$ is *smaller* than $z$, and $z$ is *larger* than $z'$, if $|a'| \leq |a|$ and $|b'| \leq |b|$, and not both are equalities. In the maps above only one coordinate changes. So $z'$ is smaller than $z$, or larger, or both coordinates have the same distances; in the last case the two points are *level*.

A point $(a, b)$ is *inside* if $|a| + |b| < \frac n2$, and *outside* otherwise. If $z$ is inside and $z'$ is smaller, then $z'$ is inside.

We give a weight $\gamma(z, z')$ to each pair of points in which one is smaller than the other or which are level. Let $z'$ be smaller than $z$.

| | $\gamma(z, z')$ | $\gamma(z', z)$ |
|---|---|---|
| both inside | $\sqrt 2$ | $\frac{1}{\sqrt 2}$ |
| $z'$ inside, $z$ outside | $\frac54$ | $\frac45$ |
| both outside | $1$ | $1$ |

For level points the weight is $1$. In all cases $\gamma(z, z') \, \gamma(z', z) = 1$. For real numbers $F, F' \geq 0$ and $\gamma > 0$ we have $2 F F' \leq \gamma F^2 + \frac1\gamma F'^2$. So
$$ 2 F(z) F(z') \leq \gamma(z, z') F(z)^2 + \gamma(z', z) F(z')^2 . $$ {#eq:bppr-weights}

::: lemma lem:bppr-bracket (The inequality with weights) {lean="none: part of a proof that is not in Mathlib"}
For $z = (a, b) \neq (0, 0)$ let $z_1^\pm = (a, b \pm 2a)$ and $z_2^\pm = (a \pm 2b, b)$. Then
$$ K(z) = \Bigl| \cos \frac{\pi a}{n} \Bigr| \bigl( \gamma(z, z_1^+) + \gamma(z, z_1^-) \bigr) + \Bigl| \cos \frac{\pi b}{n} \Bigr| \bigl( \gamma(z, z_2^+) + \gamma(z, z_2^-) \bigr) \leq \frac{5}{\sqrt 2} . $$
:::

First we see how the theorem follows.

::: proof (of @thm:bppr-gabber-galil)
Use @eq:bppr-weights in @lem:bppr-transform for $z = (a, b)$ and $z' = z_1^-$ or $z_2^-$. In the terms with $F(z')^2$ take $z'$ as the new variable. If $z' = z_1^-$, then $z = (a, b' + 2a)$ for $z' = (a, b')$, and the factor $\cos \frac{\pi a}{n}$ is the same. So these terms give the weights $\gamma(z, z_1^+)$, and in the same way $\gamma(z, z_2^+)$. Since $F(0, 0) = 0$,
$$ |\langle A g, g \rangle| \leq \frac{2}{n^2} \sum_{z \neq 0} K(z) F(z)^2 \leq \frac{2}{n^2} \cdot \frac{5}{\sqrt 2} \sum_z F(z)^2 = 5 \sqrt 2 \sum_{x, y} g(x, y)^2 . $$
The last step is @eq:bppr-parseval. If $g$ is an eigenvector for an eigenvalue $\mu$ other than the first, orthogonal to the constants, then the left side is $|\mu| \sum g^2$. Hence $|\mu| \leq 5 \sqrt 2$. For $n = 1$ there is no other eigenvalue.
:::

It remains to prove the lemma. The idea: cosines are small far from $0$, and near $0$ at most one of the four neighbours is smaller than the point.

::: proof (of @lem:bppr-bracket)
Put $\alpha = \frac{\pi |a|}{n}$ and $\beta = \frac{\pi |b|}{n}$. Both are in $[0, \frac \pi 2]$, and the two factors in $K(z)$ are $\cos \alpha$ and $\cos \beta$.

*Points outside.* Then $\alpha + \beta \geq \frac \pi 2$. A larger or level neighbour has the weight $1$. A smaller one has the weight $\frac54$ or $1$. So
$$ K(z) \leq \tfrac52 (\cos \alpha + \cos \beta) = 5 \cos \tfrac{\alpha + \beta}{2} \cos \tfrac{\alpha - \beta}{2} \leq 5 \cos \tfrac \pi 4 = \tfrac{5}{\sqrt 2} . $$

*Points inside.* Now $|a| + |b| < \frac n2$. The definitions are symmetric in the two coordinates, so let $|a| \leq |b|$. Then $b \neq 0$. A smaller neighbour has the weight $\sqrt 2$, a level one $1$, and a larger one $\frac{1}{\sqrt 2}$ if it is inside and $\frac45$ if it is outside.

*Which neighbours are smaller?* The new second coordinates in $z_1^\pm$ are, up to the sign, $|b| + 2|a|$ and $|b| - 2|a|$. Let $a \neq 0$.

- If $|b| + 2|a| \leq \frac n2$, this is its distance, and it is more than $|b|$. If it is more than $\frac n2$, the distance is $n - |b| - 2|a| > |b|$, because $2|a| + 2|b| < n$. So this neighbour is larger.
- The distance of $|b| - 2|a|$ is $\bigl| |b| - 2|a| \bigr|$. It is less than $|b|$ if $|a| < |b|$, and equal to $|b|$ if $|a| = |b|$. So this neighbour is smaller or level.

The new first coordinates in $z_2^\pm$ are, up to the sign, $2|b| + |a|$ and $2|b| - |a|$.

- The first gives a larger neighbour, as before with the roles of $a$ and $b$ exchanged; here only $b \neq 0$ is needed.
- If $2|b| - |a| \leq \frac n2$, this is the distance of the second. It is more than $|a|$ if $|a| < |b|$, and equal to $|a|$ if $|a| = |b|$. If $2|b| - |a| > \frac n2$, the distance is $n - 2|b| + |a| > |a|$. So the neighbour is larger if $|a| < |b|$. For $|a| = |b|$ it is level, since then $2|b| - |a| = |b| < \frac n2$.

*When are the larger neighbours outside?* If $(a, |b| + 2|a|)$ is outside, then $3|a| + |b| \geq \frac n2$. This holds without a reduction modulo $n$, and also if $|b| + 2|a| > \frac n2$. In the same way we get for the others: if $2|b| + |a|$ gives a point outside, then $|a| + 3|b| \geq \frac n2$; if $2|b| - |a|$ gives one, then $3|b| - |a| \geq \frac n2$. In angles, with $90^\circ$ for $\frac \pi 2$:
$$ 3\alpha + \beta \geq 90^\circ , \qquad \alpha + 3\beta \geq 90^\circ , \qquad 3\beta - \alpha \geq 90^\circ . $$ {#eq:bppr-outside}

*Case $a = 0$.* The neighbours $z_1^\pm$ are $z$ itself, with the weights $1$. The points $z_2^\pm = (\pm 2b, b)$ have the same distances. If they are inside, $K(z) \leq 2 + \sqrt 2 \cos \beta < 3.42$. If they are outside, $\beta \geq 30^\circ$ and $K(z) \leq 2 + \frac85 \cos 30^\circ < 3.39$.

*Case $0 < |a| = |b|$.* Two neighbours are level, and two are larger with the same distances up to the order. If these are inside, $K(z) \leq (2 + \sqrt 2) \cos \alpha < 3.42$. If they are outside, then $4 \alpha \geq 90^\circ$ and $K(z) \leq \frac{18}{5} \cos 22.5^\circ < 3.33$.

*Case $0 < |a| < |b|$.* One neighbour is smaller. Let $w_1$ be the weight of the other one in $z_1^\pm$, and let $w_2, w_3$ be the weights for $2|b| - |a|$ and $2|b| + |a|$. Then
$$ K(z) = \cos \alpha \, (\sqrt 2 + w_1) + \cos \beta \, (w_2 + w_3) , \qquad w_1, w_2, w_3 \in \bigl\{ \tfrac{1}{\sqrt 2}, \tfrac45 \bigr\} . $$

1. If all three are $\frac{1}{\sqrt 2}$, then $K(z) \leq \frac{3}{\sqrt 2} + \frac{2}{\sqrt 2} = \frac{5}{\sqrt 2}$.
2. Let $w_1 = \frac{1}{\sqrt 2}$ and $w_2 = \frac45$. By @eq:bppr-outside $3 \beta \geq 90^\circ + \alpha$, so $\beta \geq 30^\circ$, and $K(z) \leq \frac{3}{\sqrt 2} + \frac85 \cos 30^\circ < 3.508$.
3. Let $w_1 = w_2 = \frac{1}{\sqrt 2}$ and $w_3 = \frac45$. Then $\alpha + 3 \beta \geq 90^\circ$ with $\alpha < \beta$, so $\beta > 22.5^\circ$, and $K(z) \leq \frac{3}{\sqrt 2} + \bigl( \frac45 + \frac{1}{\sqrt 2} \bigr) \cos 22.5^\circ < 3.515$.
4. Let $w_1 = \frac45$. Then $3 \alpha + \beta \geq 90^\circ$, and $K(z) \leq \bigl( \sqrt 2 + \frac45 \bigr) \cos \alpha + \frac85 \cos \beta$. If $\alpha \geq 22.5^\circ$, then also $\beta \geq 22.5^\circ$, and $K(z) \leq \bigl( \sqrt 2 + \frac{12}{5} \bigr) \cos 22.5^\circ < 3.525$. If $\alpha < 22.5^\circ$, then $\beta \geq 90^\circ - 3\alpha$, and
$$ K(z) \leq \bigl( \sqrt 2 + \tfrac45 \bigr) \cos \alpha + \tfrac85 \sin 3\alpha . $$
The derivative of the right side is $- \bigl( \sqrt 2 + \frac45 \bigr) \sin \alpha + \frac{24}{5} \cos 3 \alpha$. It falls on $[0^\circ, 22.5^\circ]$, and at $22.5^\circ$ it is still more than $0.9$. So the right side is largest at $22.5^\circ$, with the same value below $3.525$.

All these numbers are less than $\frac{5}{\sqrt 2} = 3.5355\ldots$.
:::

The proof has no condition on $n$. It covers even $n$, where $|a| = \frac n2$ can occur, and small $n$, where neighbours coincide.

## The true values

The bound is not sharp for small $n$. The program multiplies a random vector with the sum $0$ again and again by the matrix. The part of the eigenvector with the largest $|\mu|$ wins. The table and @fig:bppr-eigenvalues show the results.

```go file=examples/D14/random/random.go region=eigenvalue
// OtherEigenvalue is the largest absolute value of an eigenvalue of the Gabber-Galil
// graph other than the first. It multiplies a vector with the sum 0 by the matrix.
func OtherEigenvalue(n, steps int, rng *rand.Rand) float64 {
    f, length := make([]float64, n*n), 0.0
    for i := range f {
        f[i] = rng.Float64()
    }
    for range steps {
        mean := 0.0
        for _, x := range f {
            mean += x / float64(n*n)
        }
        norm := 0.0
        for i := range f {
            f[i] -= mean
            norm += f[i] * f[i]
        }
        g := make([]float64, n*n)
        for i := range g {
            for _, w := range Neighbours(i/n, i%n, n) {
                g[i] += f[w[0]*n+w[1]] / math.Sqrt(norm)
            }
        }
        length = 0
        for _, x := range g {
            length += x * x
        }
        f = g
    }
    return math.Sqrt(length)
}
```

| $n$ | $2$ | $3$ | $5$ | $10$ | $20$ | $40$ |
|---|---|---|---|---|---|---|
| $\lambda(G_n)$ | $4$ | $4.606$ | $5.325$ | $5.894$ | $6.145$ | $6.356$ |

::: figure fig:bppr-eigenvalues {fig=d14-bppr-eigenvalues width=0.9}
The number $\lambda(G_n)$ for $n = 2, \dots, 40$. The upper line is the degree $8$, the dashed line is the bound $5 \sqrt 2$ of the theorem, and the dotted line is $2 \sqrt 7$, a lower limit for large $8$-regular graphs.
:::

The values grow slowly with $n$. For a fixed degree they cannot come near $0$: $\lambda(G) \geq 2 \sqrt{d - 1} \, (1 - o(1))$ as the number of vertices grows (@exr:bppr-lower-bound). For $d = 8$ this is $5.29$. Graphs with $\lambda(G) \leq 2 \sqrt{d - 1}$ for all eigenvalues other than $\pm d$ are called Ramanujan graphs. A. Lubotzky, R. Phillips and P. Sarnak built such families for some degrees [@lubotzky1988].

A smaller ratio $\lambda / d$ is easy to get at the price of a larger degree. Let $G^k$ have the matrix $A^k$, so that its edges are the walks of length $k$ in $G$. Then $G^k$ is $d^k$-regular, and its spectral expansion is $(\lambda / d)^k$.

::: check chk:bppr-gabber-galil
1. Which are the eight neighbours of $(1, 1)$ in $G_3$?
2. Where does the proof use that the sum of $g$ is $0$?
3. Let $0 < |a| < |b|$ and $|a| + |b| < \frac n2$. For which of these points does $K(z)$ come near $\frac{5}{\sqrt 2}$?
:::
