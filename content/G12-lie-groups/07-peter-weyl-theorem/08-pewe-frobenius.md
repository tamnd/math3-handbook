---
title: Functions on $G/H$
---

Let $H$ be a closed subgroup of the compact group $G$. A function on $G/H$ is the same as a function $f$ on $G$ with $f(gh) = f(g)$ for all $h \in H$. So let $L^2(G/H)$ be the closed subspace of all $f \in L^2(G)$ with $R_hf = f$ for all $h \in H$. For a Lie group this is the space $L^2$ for the invariant measure on $G/H$ of total mass $1$ (@eq:lhaa-weil). The maps $L_a$ keep this subspace.

The sphere is an example: $S^2 = SO(3)/SO(2)$, where $SO(2)$ is the group of the turns about the $z$-axis (@prop:lgp-sphere-quotient). Which irreducible representations of $SO(3)$ occur in $L^2(S^2)$? The answer needs only the restriction of the $V_{2l}$ to the small group $SO(2)$.

## Induced representations

::: definition def:pewe-induced (Induced representation) {lean="none: Mathlib has the L2 space of vector-valued functions, but not the induced representation"}
Let $E$ be a representation of $H$ on a space of finite dimension with an invariant scalar product. The **induced representation of a compact group** $G$ from $E$ is the space
$$ \operatorname{Ind}_H^G E = \{ F \in L^2(G; E) : F(gh) = h^{-1}F(g) \text{ for each } h \in H \text{ and almost all } g \} $$ {#eq:pewe-induced}
with the action $(L_aF)(g) = F(a^{-1}g)$. For the trivial representation $E = \mathbb{C}$ it is $L^2(G/H)$.
:::

This is a unitary representation on a separable Hilbert space, so @thm:pewe-unitary applies to it.

For a Lie group $G$ the functions in $\operatorname{Ind}_H^G E$ are sections of a [[vector-bundle|vector bundle]]. In $G \times E$ identify $(gh, w)$ with $(g, hw)$ for all $h \in H$, and let $[g, w]$ be the class. The classes over the coset $gH$ are a copy of $E$, because each has exactly one representative with the first entry $g$. By @thm:gsub-bundle $G \to G/H$ is a principal bundle, so these copies form a vector bundle over $G/H$. The function $F$ gives the section $gH \mapsto [g, F(g)]$. It is well defined: $[gh, F(gh)] = [gh, h^{-1}F(g)] = [g, F(g)]$.

::: theorem thm:pewe-frobenius (Frobenius reciprocity) {lean="none: the statement uses induced representations of compact groups, which this library has not defined yet"}
Let $H$ be a closed subgroup of a compact group $G$, $V$ an irreducible representation of $G$, and $E$ a representation of $H$ of finite dimension. For an $H$-map $\ell \colon V \to E$ let
$$ (S_\ell v)(g) = \ell(g^{-1}v) . $$ {#eq:pewe-frobenius}
Then $\ell \mapsto S_\ell$ is a linear bijection from $\operatorname{Hom}_H(V, E)$ to $\operatorname{Hom}_G(V, \operatorname{Ind}_H^G E)$. So $V$ has the multiplicity $\dim\operatorname{Hom}_H(V, E)$ in $\operatorname{Ind}_H^G E$. In particular $V$ occurs in $L^2(G/H)$ exactly $\dim V^H$ times, where $V^H$ is the space of the vectors that $H$ fixes.
:::

::: proof
*The map $S_\ell$.* The function $F = S_\ell v$ is continuous, and $F(gh) = \ell(h^{-1}g^{-1}v) = h^{-1}F(g)$. Moreover $(S_\ell(av))(g) = \ell(g^{-1}av) = (S_\ell v)(a^{-1}g)$. So $S_\ell$ is a $G$-map into $\operatorname{Ind}_H^G E$. As $\ell(v) = (S_\ell v)(e)$, the map $\ell \mapsto S_\ell$ is injective.

*Each $G$-map has continuous values.* Let $S \colon V \to \operatorname{Ind}_H^G E$ be a $G$-map. The mean $\int \overline{\chi_V(a)}\,av \, da$ is $v/d_V$, because by Schur's lemma it is $cv$ with $c \, d_V = \int |\chi_V|^2 dg = 1$. Apply $S$: it follows that $Sv = d_V\int \overline{\chi_V(a)}\,L_a(Sv) \, da = d_V \, \overline{\chi_V} * Sv$, for each coordinate of $Sv$ in $E$. By Fubini's theorem the integral equals the convolution almost everywhere. By @prop:pewe-convolution the convolution is a continuous function. So from now on $Sv$ is this continuous function. The relation $(Sv)(gh) = h^{-1}(Sv)(g)$ holds for almost all $g$, and by continuity for all $g$.

*Each $G$-map is some $S_\ell$.* Let $\ell(v) = (Sv)(e)$. Then $\ell(hv) = (L_hSv)(e) = (Sv)(h^{-1}) = h\,\ell(v)$, so $\ell$ is an $H$-map. And $(Sv)(g) = (L_{g^{-1}}Sv)(e) = (S(g^{-1}v))(e) = \ell(g^{-1}v)$.

*The multiplicity.* It is $\dim\operatorname{Hom}_G(V, \operatorname{Ind}_H^G E)$ by @thm:pewe-unitary. For $E = \mathbb{C}$ the space $\operatorname{Hom}_H(V, \mathbb{C})$ consists of the forms $v \mapsto \langle w, v \rangle$ with $w \in V^H$.
:::

## Spheres and projective spaces

::: example ex:pewe-sphere (The sphere $S^2$)
By @eq:pewe-chi the turns by $\theta$ about the $z$-axis act on $V_{2l}$ with the eigenvalues $e^{ij\theta}$ for $j = -l, \dots, l$, each once. So $V_{2l}^{SO(2)}$ has the dimension $1$ (@fig:pewe-frobenius), and
$$ L^2(S^2) = \bigoplus_{l=0}^\infty \mathcal{H}_l , \qquad \mathcal{H}_l \cong V_{2l} , \quad \dim\mathcal{H}_l = 2l + 1 . $$ {#eq:pewe-sphere}
Each odd dimension occurs exactly once. By @thm:sutw-harmonics these are the harmonic polynomials of degree $l$.

Let $E_s = \mathbb{C}$ with the action of $SO(2)$ by $e^{is\theta}$, $s \in \mathbb{Z}$. Then $V_{2l}$ occurs once if $l \ge |s|$ and not at all if $l < |s|$. For $E = E_1 \oplus E_{-1}$ the sections are the tangent vector fields of $S^2$ with complex coefficients, because a turn acts on $T_{\mathbf{e}_3}S^2$ by this turn. So in the fields each $V_{2l}$ with $l \ge 1$ occurs twice, and $V_0$ does not occur: no field other than $0$ is invariant under all rotations.
:::

::: figure fig:pewe-frobenius {fig=g12-pewe-frobenius width=1.0}
Frobenius reciprocity for $S^2$. Left: the weights of $V_4$ for the turns about the $z$-axis, where only the weight $0$ belongs to a fixed vector $v_0$. Right: the function that $v_0$ gives on the sphere. It is $P_2(z)$, positive on the shaded part.
:::

::: example ex:pewe-projective (Projective spaces)
The projective plane $\mathbb{RP}^2$ is $SO(3)/O(2)$, where $O(2)$ is the group of the rotations that keep the $z$-axis as a line. Functions on $\mathbb{RP}^2$ are even functions on $S^2$. The polynomials in $\mathcal{H}_l$ are even or odd with $l$. So $L^2(\mathbb{RP}^2)$ has the parts of dimension $1, 5, 9, 13, \dots$.

For $\mathbb{CP}^2 = SU(3)/U(2)$ the parts have the dimensions $1, 8, 27, 64, 125, \dots$, which are the numbers $(k + 1)^3$ (@fig:pewe-projective). @exr:pewe-cp2 proves this.
:::

::: figure fig:pewe-projective {fig=g12-pewe-projective width=0.85}
The dimensions of the irreducible parts of $L^2(\mathbb{CP}^2)$ under $SU(3)$. The part number $k$ is drawn as a cube of $(k + 1)^3$ small cubes, for $k = 0, 1, 2, 3$.
:::

## Computing the parts

For $f \in L^2(S^2)$ the projection of @thm:pewe-plancherel becomes an integral over the sphere. Let $v_0 \in V_{2l}$ be a unit vector that $SO(2)$ fixes. Since $f(gh) = f(g)$, we may replace $\chi_{2l}(x^{-1}g)$ in $f * \chi_{2l}$ by its mean over $x \to xh$. The mean of $h^{-1}$ on $V_{2l}$ is the projection onto $\mathbb{C}v_0$, so this mean is $\langle v_0, x^{-1}gv_0 \rangle$. Write $x^{-1}g$ as a turn about the $z$-axis, a turn by $\beta$ about the $y$-axis and a turn about the $z$-axis (@sec:sutw-wigner). The outer turns fix $v_0$. So by @prop:sutw-middle the mean is $P_l(\cos\beta)$, where $\beta$ is the angle between $x\mathbf{e}_3$ and $g\mathbf{e}_3$ and $P_l$ is the Legendre polynomial. So the part $f_l \in \mathcal{H}_l$ of $f$ is
$$ f_l(p) = (2l + 1)\int_{S^2} f(q)\,P_l(\langle p, q \rangle) \, d\sigma(q) , $$ {#eq:pewe-sphere-part}
where $\sigma$ is the area divided by $4\pi$.

::: algorithm alg:pewe-fourier (Fourier coefficients for $SO(3)$ and $S^2$)
**Input:** a class function on $SO(3)$ as a function $f$ of the angle, or a function $f$ on $S^2$; a degree. **Output:** the coefficients $c_l = \langle \chi_{2l}, f \rangle$, or the value $f_l(p)$ at a point $p$.

1. For a class function use $c_l = \frac1\pi\int_0^\pi f(\theta)\,(\cos l\theta - \cos(l + 1)\theta) \, d\theta$, as in @ex:pewe-angle, with Simpson's rule. This is the function `ClassCoefficients` of the package.
2. For a function on $S^2$ compute the mean of $f(q)\,P_l(\langle p, q \rangle)$ over $64$ points on each circle of height $z$.
3. Integrate this mean over $z \in [-1, 1]$ with Simpson's rule, and multiply by $\frac12(2l + 1)$. By Archimedes $z$ is uniform for $\sigma$.
:::

```go file=examples/G12/peterweyl/fourier.go region=sphere
func SpherePart(f func([3]float64) float64, l int, x [3]float64) float64 {
    const m = 64
    circle := func(z float64) float64 { // the mean at the height z
        r, s := math.Sqrt(math.Max(0, 1-z*z)), 0.0
        for j := range m {
            phi := 2 * math.Pi * float64(j) / m
            y := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
            s += f(y) * Legendre(l, x[0]*y[0]+x[1]*y[1]+x[2]*y[2])
        }
        return s / m
    }
    return float64(2*l+1) / 2 * simpson(circle, -1, 1, 400)
}
```

::: example ex:pewe-lamp (A white ball under a lamp)
A distant lamp above a white ball gives the brightness $f = \max(0, z)$. The program finds the parts $f_0 = \frac14$, $f_1 = \frac12z$, $f_2 = \frac5{16}P_2(z)$, $f_3 = 0$ and $f_4 = -\frac3{32}P_4(z)$. The square of $P_l(z)$ has the mean $1/(2l + 1)$. So $f_0 + f_1 + f_2$ has the squared norm $\frac1{16} + \frac1{12} + \frac5{256} = \frac{127}{768}$. For $f$ it is $\frac16$. So nine coordinates hold $\frac{127}{128}$ of the squared norm, or $99.2\%$.
:::

::: check chk:pewe-frobenius
1. Which $V_m$ occur in $L^2(SU(2)/T)$ for the diagonal subgroup $T$, and how often?
2. Let $H = \{e\}$. What does the theorem say about $L^2(G)$?
3. How often does $V_{2l}$ occur in $L^2(SO(3)/D)$, where $D$ has four elements: the identity and the half turns about the three axes?
:::
