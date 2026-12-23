---
title: Computing with groups
---

## The octagon group

Let $P$ be the octagon with the centre $o = (0, 0, 1)$ in the hyperboloid model, and let the midpoint of the side $s_k$ lie in the direction $\frac{k\pi}{4}$. The side pairing $a_k$ is the translation in this direction by $2r$, with $\cosh r = 1 + \sqrt{2}$. It takes $s_{k+4}$ to $s_k$, and $a_{k+4} = a_k^{-1}$.

```go file=examples/G8/spaceforms/spaceforms.go region=octagon
// Translation returns the translation by the length d along the line through (0, 0, 1) with the angle t.
func Translation(t, d float64) Mat {
    x, y := math.Cos(t), math.Sin(t)
    c, s := math.Cosh(d), math.Sinh(d)
    return Mat{
        {1 + (c-1)*x*x, (c - 1) * x * y, s * x},
        {(c - 1) * x * y, 1 + (c-1)*y*y, s * y},
        {s * x, s * y, c},
    }
}

// Pairing returns the side pairing a_k of the octagon. The inverse of a_k is a_{k+4}.
func Pairing(k int) Mat {
    return Translation(float64(k)*math.Pi/4, 2*math.Acosh(1+math.Sqrt2))
}
```

Let $F \colon \mathbb{H}^2 \to X$ be the covering of the surface $X$ of @ex:scc-octagon that is the gluing map on $P$, and let $\Gamma$ be its deck group. Near the side $s_{k+4}$ the maps $F \circ a_k$ and $F$ agree. So $F \circ a_k = F$ by @thm:rgeo-isometry-rigidity, and $a_k \in \Gamma$. The images $\gamma P$ fill $\mathbb{H}^2$, and the neighbours of $\gamma P$ are the $\gamma a_kP$. A path from $o$ to $\gamma o$ that avoids the vertices crosses finitely many sides, so $\gamma$ is a product of side pairings. Around a vertex eight images meet. This gives a relation of the form of the word in @ex:scc-octagon:
$$ a_0\,a_1^{-1}\,a_2\,a_3^{-1}\,a_0^{-1}\,a_1\,a_2^{-1}\,a_3 = 1 . $$ {#eq:scc-relation}

By @prop:chad-axis each $\gamma \ne 1$ in $\Gamma$ has an axis. The $a_k$ keep the orientation, so $\gamma$ is a translation along the axis by a length $\ell$. The axis gives a closed geodesic of the length $\ell$ in $X$, and all closed geodesics arise in this way. In a basis with the axis in a coordinate plane the matrix of $\gamma$ is a translation as above, so its trace is $1 + 2\cosh\ell$.

::: algorithm alg:scc-octagon (Short closed geodesics of the octagon surface)
1. input: a number $w$ of letters
2. compute the matrices $a_0, \dots, a_7$ and check @eq:scc-relation
3. for each word in the $a_k$ with at most $w$ letters and without neighbours $a_k$, $a_{k+4}$, compute the product $\gamma$
4. if $\gamma \ne 1$, compute $\ell$ from $\operatorname{tr}\gamma = 1 + 2\cosh\ell$
5. return the different values $\ell$ in increasing order
:::

The matrices satisfy @eq:scc-relation up to $10^{-10}$ in each entry. But a word with few letters can give a long geodesic. So a list from finitely many words is no proof that a length is missing. For this group arithmetic helps.

::: proposition prop:scc-octagon-lengths (The possible lengths)
For each $\gamma \ne 1$ in $\Gamma$ there are integers $m, n \ge 1$ with
$$ \cosh\frac{\ell}{2} = m + n\sqrt{2} , \qquad m \text{ odd} , \qquad |m - n\sqrt{2}| \le 1 . $$ {#eq:scc-lengths}
So the least length of a closed geodesic of $X$ is $2\,\mathrm{arcosh}(1 + \sqrt{2}) = 3.05714$.
:::

::: proof
In the disc model the isometries that keep the orientation are $z \mapsto \frac{\alpha z + \beta}{\bar{\beta}z + \bar{\alpha}}$ with $|\alpha|^2 - |\beta|^2 = 1$. The product of two of them has $\alpha'' = \alpha\alpha' + \beta\bar{\beta}'$ and $\beta'' = \alpha\beta' + \beta\bar{\alpha}'$. The translation by $d$ in the direction $\phi$ from the centre has $\alpha = \cosh\frac{d}{2}$ and $\beta = \sinh\frac{d}{2}\,e^{i\phi}$. Conjugation does not change $\operatorname{Re}\alpha$, so a translation by $\ell$ has $|\operatorname{Re}\alpha| = \cosh\frac{\ell}{2}$.

Let $\varepsilon = e^{i\pi/4}$ and $u = \sinh^2 r = 2 + 2\sqrt{2}$. For $a_k$ we have $\alpha = 1 + \sqrt{2}$ and $\beta = \sqrt{u}\,\varepsilon^k$. We show for each $\gamma \in \Gamma$
$$ \alpha \in 1 + \sqrt{2}\,\mathbb{Z}[\sqrt{2}, i] , \qquad \beta \in \sqrt{u}\,\mathbb{Z}[\varepsilon] . $$
This holds for the $a_k$, and products keep it: $u = \sqrt{2} \cdot \sqrt{2}(1 + \sqrt{2})$ and $u\varepsilon = \sqrt{2}(1 + \sqrt{2})(1 + i)$. So $u\,\mathbb{Z}[\varepsilon] \subseteq \sqrt{2}\,\mathbb{Z}[\sqrt{2}, i]$, and $\beta\bar{\beta}'$ lies there. Hence $\operatorname{Re}\alpha = m + n\sqrt{2}$ with $m$ odd. We choose the sign of $(\alpha, \beta)$ so that it is positive.

The field $\mathbb{Q}(\sqrt{2}, i)$ has the automorphism $\sigma$ with $\sigma(\sqrt{2}) = -\sqrt{2}$ and $\sigma(i) = i$. It commutes with the complex conjugation. Write $\beta = \sqrt{u}\,\beta_0$ and apply $\sigma$ to $|\alpha|^2 - u|\beta_0|^2 = 1$. The result is
$$ |\sigma(\alpha)|^2 + (2\sqrt{2} - 2)\,|\sigma(\beta_0)|^2 = 1 . $$
So $|m - n\sqrt{2}| = |\operatorname{Re}\sigma(\alpha)| \le 1$. Since $m + n\sqrt{2} = \cosh\frac{\ell}{2} > 1$, the sum and the difference of the two numbers are positive, so $m, n \ge 1$. The least value is $1 + \sqrt{2}$, and the $a_k$ have it.
:::

The first pairs that satisfy @eq:scc-lengths are, in the order of the length, the following. The program finds each of them with a word of the given number of letters. It computes with $\alpha$ and $\beta/\sqrt{u}$ in integers, not with the matrices. So the table is complete.

| $(m, n)$ | $(1, 1)$ | $(3, 2)$ | $(5, 3)$ | $(5, 4)$ | $(7, 5)$ | $(9, 6)$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | $3.05714$ | $4.89690$ | $5.82807$ | $6.11428$ | $6.67201$ | $7.10738$ |
| letters | $1$ | $2$ | $2$ | $2$ | $3$ | $4$ |

## The point of a flat torus

::: algorithm alg:scc-lattice-moduli (The point of a flat torus in $D$)
1. input: a basis $a, b$ of a plane lattice, with $b$ to the left of $a$
2. compute a reduced basis $c, d$ with @alg:rmet-lattice
3. let $x = \frac{\langle c, d \rangle}{|c|^2}$ and $y = \frac{|\det(c, d)|}{|c|^2}$
4. if $d$ is to the right of $c$ and $x + iy$ is an inner point of $D$, replace $x$ by $-x$
5. return $x + iy$
:::

::: example ex:scc-moduli-point (A lattice with a long basis)
Let $a = (4, 1)$ and $b = (7, 4)$. The algorithm subtracts $2a$ from $b$ and gets $(-1, 2)$, which is shorter than $a$. The reduced basis is $c = (-1, 2)$, $d = (-4, -1)$, with $|c|^2 = 5$, $\langle c, d \rangle = 2$ and $\det(c, d) = 9$. So the point is $0.4 + 1.8i$. For $300$ random lattices the test changes the basis by random matrices of $SL(2, \mathbb{Z})$, and the point stays the same up to $10^{-6}$.
:::

::: check chk:scc-computing
1. The matrix of a translation in $O^+(2, 1)$ has the trace $15$. Find $\ell$.
2. Is there a closed geodesic with $\cosh\frac{\ell}{2} = 2 + \sqrt{2}$ on the octagon surface?
3. Which point of $D$ belongs to the lattice with the basis $(1, 0)$, $(5, 1)$?
:::
