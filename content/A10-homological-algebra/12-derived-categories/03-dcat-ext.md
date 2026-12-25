---
title: The abelian category inside
---

## Objects in degree 0

Each object $A$ of $\mathcal{A}$ is a complex with the one term $A$ in degree $0$. The new category does not change the morphisms between such objects.

::: theorem thm:dcat-embedding (The abelian category in degree 0)
The functor $\mathcal{A} \to \mathsf{D}(\mathcal{A})$ that puts an object in degree $0$ is fully faithful. A complex $X$ is isomorphic to an object of its image exactly when $H^i(X) = 0$ for all $i \neq 0$, and then $X \cong H^0(X)$.
:::

::: proof
The functor $H^0$ sends $Q(f)$ to $f$ for $f\colon A \to B$ in $\mathcal{A}$. So the functor is faithful. For the rest let $A \xleftarrow{s} W \xrightarrow{g} B$ be a roof. Since $H^i(W) \cong H^i(A) = 0$ for $i > 0$, the inclusion $\tau^{\le 0}W \to W$ is a quasi-isomorphism, and we may replace $W$ by $\tau^{\le 0}W$. So let $W^i = 0$ for $i > 0$. A morphism from $W$ to an object in degree $0$ is a morphism $W^0 \to B$ that is $0$ on the image of $d^{-1}$. So it factors through the canonical morphism $c\colon W \to W^0/\operatorname{im} d^{-1} = H^0(W)$. Let $s = \bar{s}c$ and $g = \bar{g}c$. Then $\bar{s} = H^0(s)$ is an isomorphism of $\mathcal{A}$, and $c$ is a quasi-isomorphism. So $Q(g)Q(s)^{-1} = Q(\bar{g}\bar{s}^{-1})$, and the functor is full.

If $H^i(X) = 0$ for $i \neq 0$, then $X \leftarrow \tau^{\le 0}X \to H^0(X)$ are quasi-isomorphisms by @prop:chcx-truncation.
:::

::: lean thm:dcat-embedding
:::

So we write $A$ for an object and for its complex. Between $A$ and a shifted object $B[n]$ there can be new morphisms, and they are known to us.

## Ext as morphisms

::: theorem thm:dcat-ext (Ext is a group of morphisms)
Let $\mathcal{A}$ have enough injectives or enough projectives, and let $A$ and $B$ be objects.

1. For all $n$ there is an isomorphism, natural in $A$ and $B$,
$$ \operatorname{Ext}^n(A, B) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, B[n]) , $$ {#eq:dcat-ext}
where the left side is $0$ for $n < 0$. If $\varepsilon\colon P \to A$ is a projective resolution, the class of $h\colon P \to B[n]$ goes to $Q(h)Q(\varepsilon)^{-1}$. If $\eta\colon B \to I$ is an injective resolution, the class of $g\colon A \to I[n]$ goes to $Q(\eta[n])^{-1}Q(g)$.
2. The Yoneda product of $\alpha \in \operatorname{Ext}^p(A, B)$ and $\beta \in \operatorname{Ext}^q(B, C)$ goes to the composite $A \xrightarrow{\alpha} B[p] \xrightarrow{\beta[p]} C[p + q]$.
3. Let $\xi\colon 0 \to B \to E \to A \to 0$ be exact, with the class $c(\xi)$ of Chapter 5. The morphism $h\colon A \to B[1]$ of its triangle @eq:dcat-triangle is $-c(\xi)$.
:::

::: proof
*Part 1.* Let $P \to A$ be a projective resolution. By @cor:resl-complex-projective every morphism from $P$ to an acyclic complex is homotopic to $0$. So @prop:dcat-hom applies, and with @thm:exto-ext-balance
$$ \operatorname{Ext}^n(A, B) \cong \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(P, B[n]) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(P, B[n]) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, B[n]) . $$
The last isomorphism is the composite with $Q(\varepsilon)^{-1}$. With an injective resolution we use @lem:resl-acyclic-maps and $\operatorname{Ext}^n(A, B) = \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, I[n])$ in the same way. If both resolutions exist, the balance identifies $h$ and $g$ when $g\varepsilon$ is homotopic to $\eta[n]h$. Then $Q(\eta[n])^{-1}Q(g) = Q(h)Q(\varepsilon)^{-1}$, so both rules give the same isomorphism. It is natural because $\varepsilon$ and $\eta$ are natural up to homotopy.

*Part 2.* Let $P \to A$ and $P' \to B$ be projective resolutions. The product is defined with a morphism $\tilde{\alpha}\colon P \to P'[p]$ over $\alpha$ and $\beta\colon P' \to C[q]$, as the class of $\beta[p]\tilde{\alpha}$. In $\mathsf{D}(\mathcal{A})$ the resolutions are isomorphisms, and $\tilde{\alpha}$ becomes $\alpha$. If $\mathcal{A}$ has only enough injectives, the product is defined in the dual way. Take injective resolutions $J$ of $B$ and $I$ of $C$, a morphism $\alpha\colon A \to J[p]$, and a morphism $\tilde{\beta}\colon J \to I[q]$ over $\beta$. The product is the class of $\tilde{\beta}[p]\alpha$, and the argument is the same.

*Part 3.* Let $\varepsilon\colon P \to A$ be a projective resolution, $i\colon B \to E$ the inclusion, and let $\lambda\colon P_0 \to E$ and $k\colon P_1 \to B$ be as in @lem:exto-class, so $ik = \lambda d_1$ and $c(\xi) = -[k]$. The pair $(k, \lambda)$ is a morphism $P \to \operatorname{cone}(i)$. Its composite with $\varphi\colon \operatorname{cone}(i) \to A$ is $\varepsilon$, and its composite with $\pi\colon \operatorname{cone}(i) \to B[1]$ is $k$. So $h = Q(\pi)Q(\varphi)^{-1} = Q(k)Q(\varepsilon)^{-1}$, which is $[k] = -c(\xi)$.

Now let $\mathcal{A}$ have only enough injectives. Let $\eta\colon B \to I$ and $\eta'\colon A \to K$ be injective resolutions, and let $p$ be the morphism $E \to A$. By @thm:resl-horseshoe, $E$ has a resolution with the terms $I^j \oplus K^j$, a differential $d(x, y) = (dx + \tau y, dy)$ and the first morphism $e \mapsto (\mu e, \eta'pe)$, where $\mu i = \eta$. Then $d\mu + \tau\eta'p = 0$. The lift $(0, \eta')$ of $1_A$ has the coboundary $\tau\eta'$, so $c(\xi) = \delta(1_A) = -[g]$, where $g\colon A \to I^1$ satisfies $gp = d\mu$. The maps $m(b, e) = \mu e$ on $\operatorname{cone}(i)$ satisfy $dm + md = \eta[1]\pi - g\varphi$, since $d$ has the sign $-1$ in $I[1]$. So $Q(\eta[1])h = Q(g)$, and $h$ is $[g] = -c(\xi)$.
:::

::: lean thm:dcat-ext
:::

The sign in part 3 comes from the order of the terms in the cone. It is $-1$ for every extension, so one often drops it. In this volume it stays, and it agrees with $H^i(h) = -\delta$ for complexes.

::: example ex:dcat-extension (The extension of order four)
Let $P$ be the complex $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ of @eq:dcat-four, with the quasi-isomorphism $\varepsilon\colon P \to \mathbb{Z}/2$, and let $k\colon P \to \mathbb{Z}/2[1]$ be reduction modulo $2$ in degree $-1$. The roof
$$ \mathbb{Z}/2 \xleftarrow{\ \varepsilon\ } P \xrightarrow{\ k\ } \mathbb{Z}/2[1] $$ {#eq:dcat-roof-z4}
is the morphism $h$ of the extension $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$. Here $\lambda\colon \mathbb{Z} \to \mathbb{Z}/4$ is the reduction, and $\lambda(2) = 2$ is the image of $1$. A homotopy from $k$ to $0$ would be a homomorphism $s\colon \mathbb{Z} \to \mathbb{Z}/2$ with $2s = k$ up to sign, which is not possible. So $h \neq 0$, by @prop:dcat-hom. But $\mathbb{Z}/2$ and $\mathbb{Z}/2[1]$ have their cohomology in different degrees, so $h$ is $0$ on cohomology. Its cone is $\mathbb{Z}/4[1]$, and the cone of the zero morphism is $(\mathbb{Z}/2 \oplus \mathbb{Z}/2)[1]$ (@fig:dcat-extension).
:::

::: figure fig:dcat-extension {fig=a10-dcat-extension width=0.95}
An extension as a morphism of degree $1$. The three terms in the upper row are the exact sequence, and the arrow from $\mathbb{Z}/2$ to $\mathbb{Z}/2[1]$ closes the triangle. Below, the roof that is this arrow, with the reduction modulo $2$ in the degrees $0$ and $-1$.
:::

There are no other morphisms between the shifts of $\mathbb{Z}/2$ than these. $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(\mathbb{Z}/2, \mathbb{Z}/2[n])$ has order $2$ for $n = 0$ and $n = 1$, and it is $0$ for all other $n$. In particular $h[1]h = 0$, since $\operatorname{Ext}^2_{\mathbb{Z}} = 0$. Over the ring $\mathbb{Z}/4$ the group $\operatorname{Ext}^n(\mathbb{Z}/2, \mathbb{Z}/2)$ has order $2$ for every $n \geq 0$, and $h[1]h \neq 0$ (@ex:dcat-z4-complex).

A longer exact sequence $0 \to B \to X_{n-1} \to \cdots \to X_0 \to A \to 0$ also gives a roof $A \leftarrow X' \to B[n]$, where $X'$ is the complex $B \to X_{n-1} \to \cdots \to X_0$ with $X_0$ in degree $0$. By @lem:exto-yoneda-class it is $\varepsilon_n c(X)$ with $\varepsilon_n = (-1)^{n(n+1)/2}$. Only the sign $\varepsilon_1 = -1$ is needed for triangles.

## Morphisms by machine

Let $A$ be a complex of finitely generated free groups that is bounded, and let $B$ be any complex. By @prop:dcat-hom and @thm:chcx-hom-cohomology,
$$ \operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(A, B[n]) = H^n \operatorname{Hom}^\bullet(A, B) . $$ {#eq:dcat-hom-machine}

::: algorithm alg:dcat-hom (Morphisms between complexes of free groups)
Input: bounded complexes $A$ and $B$ of finitely generated free groups, by their matrices, and optionally a prime $\ell$. Output: the group of morphisms $A \to B[n]$ in $\mathsf{D}(\mathsf{Ab})$ for each $n$, or its dimension in $\mathsf{D}(\mathbb{F}_\ell)$ for the complexes modulo $\ell$.

1. Build the matrices of $\operatorname{Hom}^\bullet(A, B)$ from $df = d_Bf - (-1)^nfd_A$.
2. Over $\mathbb{Z}$, find the Smith normal forms of the two matrices next to degree $n$. The rank and the torsion of $H^n$ follow, as in @alg:chcx-cohomology.
3. Over $\mathbb{F}_\ell$, subtract the ranks of the two matrices from the number of matrix units in degree $n$.
:::

```go file=examples/A10/dcat/dcat.go region=hom
// Morphisms returns the groups Hom(A, B[n]) of the derived category of
// abelian groups, for the degrees n in which they can be nonzero.
func Morphisms(a, b chcx.Complex) (map[int]chcx.Group, error) {
    return chcx.Cohomology(chcx.Hom(a, b))
}

// Dimensions returns the dimensions of the same spaces for the complexes
// modulo the prime p, in the derived category of the field with p elements.
func Dimensions(a, b chcx.Complex, p int64) map[int]int {
    h, dim := chcx.Hom(a, b), make(map[int]int)
    rank := 0 // of the differential into degree n
    for n := h.Low; n <= h.High(); n++ {
        r := chcx.RankMod(h.D(n), p)
        dim[n] = h.Dim(n) - r - rank
        rank = r
    }
    return dim
}
```

For $A = B = P$ the program finds $\mathbb{Z}/2$ in the degrees $0$ and $1$. The test computes $\operatorname{Ext}^n(M, N)$ in this way for pairs of finitely generated groups, and compares it with the formulas of Chapter 5.

::: check chk:dcat-ext
1. Why is every morphism $A \to B[-1]$ in $\mathsf{D}(\mathcal{A})$ equal to $0$ for objects $A$ and $B$ of $\mathcal{A}$?
2. Which morphism $A \to B[1]$ belongs to a split extension?
3. Find the group of morphisms $\mathbb{Z}/6 \to \mathbb{Z}[1]$ in $\mathsf{D}(\mathsf{Ab})$, and an extension that belongs to a generator.
:::
