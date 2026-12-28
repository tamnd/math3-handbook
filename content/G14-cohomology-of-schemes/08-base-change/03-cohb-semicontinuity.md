---
title: Semicontinuity
---

## Ranks can only drop

Let the base be $\operatorname{Spec} A$, and let $D$ be a matrix with entries in $A$. At a point $y$ the entries have values in $\kappa(y)$, and the matrix $D(y)$ of these values has a rank. The rank is at most $r$ exactly if all minors of size $r + 1$ vanish at $y$. So for each $r$ the set of the points $y$ with $\operatorname{rk} D(y) \leq r$ is closed. On a closed set the rank can be smaller than at the points around it, but never larger. The dimension of the cohomology of a complex is a number minus two ranks. So it can only be larger (@fig:cohb-ranks).

::: figure fig:cohb-ranks {fig=g14-cohb-ranks width=0.95}
Two maps $K^0 \to K^1 \to K^2$ at a general point $y$ and at a special point $y_0$. The dark part of each bar is the rank of the map that leaves $K^i$ or arrives there, and the rest is $h^i$. At the special point one rank drops by $1$, and two neighbours $h^i$ grow by $1$.
:::

::: theorem thm:cohb-semicontinuity (Semicontinuity) {lean="none: the statement uses coherent cohomology of proper morphisms, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme, $f : X \to Y$ a proper morphism and $\mathcal{F}$ a coherent sheaf on $X$ that is flat over $Y$.

1. For all $i$ and $r$ the set $\{y \in Y : h^i(y, \mathcal{F}) \geq r\}$ is closed in $Y$. In other words, the function $y \mapsto h^i(y, \mathcal{F})$ is upper semicontinuous.
2. The function $y \mapsto \chi(X_y, \mathcal{F}_y) = \sum_i (-1)^ih^i(y, \mathcal{F})$ is locally constant on $Y$.
:::

This is the **semicontinuity theorem**.

::: proof
Both claims are local on $Y$. So let $Y = \operatorname{Spec} A$ with $A$ Noetherian, and let $K^\bullet$ be a complex as in @thm:cohb-complex. After a change to a smaller open set all $K^i$ are free, of ranks $k_i$ (@prop:flt-projective). Let $r_i(y)$ be the rank of $d^i \otimes \kappa(y)$, with $r_{-1}(y) = 0$. By @eq:cohb-universal
$$ h^i(y) = k_i - r_i(y) - r_{i-1}(y) . $$ {#eq:cohb-ranks}
So $h^i(y) \geq r$ holds exactly if there are integers $a, b \geq 0$ with $a + b = k_i - r$, $r_i(y) \leq a$ and $r_{i-1}(y) \leq b$. For each of the finitely many pairs $(a, b)$ this is a closed condition. In the alternating sum of @eq:cohb-ranks each rank $r_i(y)$ occurs twice, with opposite signs. So $\chi(X_y, \mathcal{F}_y) = \sum_i (-1)^ik_i$, and this does not depend on $y$.
:::

If $h^i(y)$ jumps at a point, then at least one of the numbers $h^{i-1}$ and $h^{i+1}$ jumps there too, since a rank $r_{i-1}$ or $r_i$ drops. In particular, let $h^i(y_0) = 0$. Then $h^i(y) = 0$ for all $y$ in a neighbourhood of $y_0$. Vanishing is an open condition.

::: example ex:cohb-hankel (Two jumps of different size)
Let $A = k[t]$, and consider extensions $0 \to \mathcal{O}(-3) \to \mathcal{E} \to \mathcal{O}(1) \to 0$ on $\mathbb{P}^1_A$. Their classes lie in $H^1(\mathcal{O}(-4))$. Let the class be
$$ t \cdot x_0^{-3}x_1^{-1} + t \cdot x_0^{-2}x_1^{-2} + t^2 \cdot x_0^{-1}x_1^{-3} . $$
The connecting map $H^0(\mathcal{O}(1)) \to H^1(\mathcal{O}(-3))$ is the product with this class. We use the bases $x_0, x_1$ and $x_0^{-2}x_1^{-1}, x_0^{-1}x_1^{-2}$. The construction of Section 8.2 works in the same way for bases with several elements. So $K^\bullet$ is $A^2 \to A^2$ with the matrix
$$ D = \begin{pmatrix} t & t \\ t & t^2 \end{pmatrix} , \qquad \det D = t^2(t - 1) . $$ {#eq:cohb-hankel}

| fibre | rank of $D$ | $h^0$ | $h^1$ | bundle |
| --- | --- | --- | --- | --- |
| $t \neq 0, 1$ | $2$ | $0$ | $0$ | $\mathcal{O}(-1) \oplus \mathcal{O}(-1)$ |
| $t = 1$ | $1$ | $1$ | $1$ | $\mathcal{O}(-2) \oplus \mathcal{O}$ |
| $t = 0$ | $0$ | $2$ | $2$ | $\mathcal{O}(-3) \oplus \mathcal{O}(1)$ |

The degree $-2$ and the number $h^0$ determine the bundle by @thm:cpsp-splitting. The sets $\{h^0 \geq 1\} = \{0, 1\}$ and $\{h^0 \geq 2\} = \{0\}$ are closed, and $\chi = 0$ on every fibre.
:::

A program can do this for all families of extensions of $\mathcal{O}(b)$ by $\mathcal{O}(a)$ over $\mathbb{F}_p[t]$. It needs the rank of one matrix at each point, and the rank over $\mathbb{F}_p(t)$ for the generic point.

```go file=examples/G14/basechange/basechange.go region=fibre
// Fibre returns h^0 and h^1 of the bundle E over the point t of F_p.
func (e Extension) Fibre(p, t int) (h0, h1 int) {
    return e.numbers(cech.Rank(p, e.At(p, t)))
}

// Generic returns h^0 and h^1 over the generic point, with the rank over F_p(t).
func (e Extension) Generic(p int) (h0, h1 int) {
    return e.numbers(rank(p, e.Matrix()))
}

// numbers returns h^0 and h^1 if the matrix has the rank r.
func (e Extension) numbers(r int) (h0, h1 int) { return e.B + 1 - r, -e.A - 1 - r }
```

## Hilbert polynomials

For a projective family we can apply the theorem to all twists at once.

::: corollary cor:cohb-hilbert (Hilbert polynomials in flat families) {lean="none: the statement uses the Euler characteristic of coherent sheaves in a family, which this library has not stated yet"}
Let $Y$ be a locally Noetherian scheme, $X$ a closed subscheme of $\mathbb{P}^N_Y$, and $\mathcal{F}$ a coherent sheaf on $X$ that is flat over $Y$. For each $m \in \mathbb{Z}$ the function $y \mapsto \chi(X_y, \mathcal{F}_y(m))$ is locally constant on $Y$. If $Y$ is connected and $X$ is flat over $Y$, then all fibres $X_y \subseteq \mathbb{P}^N_{\kappa(y)}$ have the same Hilbert polynomial.
:::

::: proof
The sheaf $\mathcal{F}(m)$ is locally isomorphic to $\mathcal{F}$, so it is flat over $Y$, and its restriction to $X_y$ is $\mathcal{F}_y(m)$. The first claim is @thm:cohb-semicontinuity. Now let $\mathcal{F} = \mathcal{O}_X$, let $I$ be a homogeneous ideal that defines $X_y$, and let $S = \kappa(y)[x_0, \dots, x_N]$. For all large $m$ the maps $S_m \to H^0(\mathcal{O}(m))$ and $I_m \to H^0(\widetilde{I}(m))$ are isomorphisms, and $H^1(\widetilde{I}(m)) = 0$ (@thm:sfin-gamma-star, @thm:sfin-serre). So $H^0(X_y, \mathcal{O}(m)) = (S/I)_m$, and $H^i(X_y, \mathcal{O}(m)) = 0$ for $i > 0$. Hence the Hilbert polynomial of $X_y$ has the value $\chi(X_y, \mathcal{O}(m))$ at all large $m$. Since $Y$ is connected, the polynomials of two fibres have equal values at all large $m$. So they are equal.
:::

This proves @thm:flm-hilbert, which G13 stated without proof. The dimension and the degree of a fibre can be read from the Hilbert polynomial. The arithmetic genus of a fibre is determined by $\chi(\mathcal{O}_{X_y})$ and the dimension. So all three are constant in a flat projective family over a connected base.

## Constant dimension

If $h^i(y)$ does not jump, much more is true. Over a reduced base the spaces $H^i(X_y, \mathcal{F}_y)$ then form a vector bundle.

::: theorem thm:cohb-grauert (Grauert) {lean="none: the statement uses higher direct images of coherent sheaves, which this library has not stated yet"}
Let $Y$ be a reduced locally Noetherian scheme, $f : X \to Y$ a proper morphism and $\mathcal{F}$ a coherent sheaf on $X$ that is flat over $Y$. Suppose that for one $i$ the function $y \mapsto h^i(y, \mathcal{F})$ is locally constant.

1. The sheaf $R^if_\ast\mathcal{F}$ is locally free, and its rank at $y$ is $h^i(y, \mathcal{F})$.
2. For every morphism $g : Y' \to Y$ the base change map $g^\ast R^if_\ast\mathcal{F} \to R^if'_\ast\mathcal{F}'$ of @eq:cech-base-change is an isomorphism. In particular $R^if_\ast\mathcal{F} \otimes \kappa(y) \to H^i(X_y, \mathcal{F}_y)$ is an isomorphism for each $y \in Y$.
:::

::: proof
The claims are local on $Y$ and $Y'$. As before let $Y = \operatorname{Spec} A$, with all $K^i$ free. Let $y \in Y$. By the remark on minors each of the functions $r_i$ and $r_{i-1}$ is, near $y$, at least as large as at $y$. Their sum $k_i - h^i$ is constant near $y$. So both functions are constant near $y$, and we make $Y$ smaller so that both are constant.

*Direct summands.* Let $Q^{j+1}$ be the cokernel of $d^j : K^j \to K^{j+1}$, for $j = i$ and $j = i - 1$. The fibre $Q^{j+1} \otimes \kappa(y)$ has the constant dimension $k_{j+1} - r_j$. Since $Y$ is reduced, $Q^{j+1}$ is locally free by @thm:qcoh-constant-rank, so it is projective. Hence the image $I^{j+1}$ of $d^j$ is a direct summand of $K^{j+1}$, and it is projective too. Then $K^j \to I^{j+1}$ splits, and the kernel $Z^i$ of $d^i$ is a direct summand of $K^i$. The module $I^i \subseteq Z^i$ is a direct summand of $K^i$, so also of $Z^i$. We get a decomposition
$$ K^i = I^i \oplus H \oplus P , \qquad Z^i = I^i \oplus H , \qquad d^i : P \cong I^{i+1} , $$ {#eq:cohb-grauert-split}
with projective modules, and $H \cong H^i(K^\bullet)$.

*Base change.* Let $A \to B$ be a homomorphism. The summands stay summands after the tensor product with $B$. So the kernel of $d^i \otimes B$ is $Z^i \otimes B$, and the image of $d^{i-1} \otimes B$ is $I^i \otimes B$. Hence $H^i(K^\bullet \otimes B) = H \otimes B = H^i(K^\bullet) \otimes B$. With @eq:cohb-universal this says that the map $H^i(X, \mathcal{F}) \otimes_A B \to H^i(X_B, \mathcal{F}_B)$ is an isomorphism. On an affine open set $\operatorname{Spec} B$ of $Y'$ it is the base change map, by @thm:cech-direct-image. For $B = \kappa(y)$ we get the rank of $H$ at $y$.
:::

The scheme $Y'$ is arbitrary here. It can have nilpotent functions, and it need not be Noetherian. But $Y$ must be reduced. Restrict the family of @ex:cohb-line-complex to $Y = \operatorname{Spec} k[t]/(t^2)$. This scheme has one point, so $h^1$ is constant. But $R^1f_\ast$ is the module $k[t]/(t)$ over $k[t]/(t^2)$, and this is not free.

::: example ex:cohb-cubics (The form on a family of cubics)
Let $k$ be a field, and let $Y \subseteq \mathbb{A}^2_k$ be the open set of all $(a, b)$ for which the cubic
$$ y^2z = x^3 + axz^2 + bz^3 $$ {#eq:cohb-weierstrass}
is smooth. For $\operatorname{char} k = 2$ it is empty, so let $\operatorname{char} k \neq 2$. Let $X \subset \mathbb{P}^2_Y$ be the family of these curves, with $f : X \to Y$. The charts $z = 1$ and $y = 1$ cover $X$. In both the equation is monic in $x$, so the functions form a free module over the polynomials in $a$, $b$ and the other coordinate, near each point of $Y$. Hence $f$ is flat, and it is smooth by @thm:flm-smooth. So $\omega = \Omega_{X/Y}$ is a line bundle on $X$, and its restriction to $X_y$ is $\omega_{X_y}$ (@prop:smo-sheaf-rules). By @cor:smo-hypersurface this is $\mathcal{O}_{X_y}$, so $h^0(\omega_{X_y}) = 1$ for all $y \in Y$ (@prop:cpsp-hypersurface). By Grauert's theorem $f_\ast\omega$ is a line bundle on $Y$, and its fibre at $y$ is $H^0(X_y, \omega_{X_y})$.
:::

::: check chk:cohb-semicontinuity

1. Let $h^0(y) = 3$ for general $y$ and $h^0(y_0) = 5$, for a flat family of curves. What is $h^1(y_0) - h^1(y)$?
2. In the proof of @thm:cohb-grauert, where is it used that $Y$ is reduced?
3. Let $Y$ be reduced and connected, and let $\mathcal{F}$ be flat over $Y$ with $h^i(y) = 0$ for all $i \neq 1$ and all $y$. Show that $R^1f_\ast\mathcal{F}$ is locally free.
:::
