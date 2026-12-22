---
title: Residue fields and fibres
---

Every point of a spectrum has a field attached to it. For $\mathbb{Z}$ the point $(p)$ carries $\mathbb{F}_p$ and the point $(0)$ carries $\mathbb{Q}$. Localization builds this field at every prime, and with it the fibres of the map $\varphi^*$ of @prop:prsp-functorial.

::: definition def:lclz-residue-field (Residue field of a prime ideal)
Let $\mathfrak{p}$ be a prime of $A$. The **residue field of a prime ideal** $\mathfrak{p}$ is the field $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$, the residue field of the local ring $A_{\mathfrak{p}}$.
:::

::: lean def:lclz-residue-field
:::

By @eq:lclz-quotient, $k(\mathfrak{p}) \cong (A/\mathfrak{p})_{\mathfrak{p}}$, the localization of the domain $A/\mathfrak{p}$ at the image of $A \setminus \mathfrak{p}$. That image is the set of all nonzero elements of $A/\mathfrak{p}$, so $k(\mathfrak{p})$ is the field of fractions of $A/\mathfrak{p}$. For a maximal ideal $\mathfrak{m}$ the domain $A/\mathfrak{m}$ is already a field, and $k(\mathfrak{m}) = A/\mathfrak{m}$. For $k[x, y]$ the point $(x)$ has residue field $k(y)$, and the point $(0)$ has $k(x, y)$.

::: definition def:lclz-fibre (Fibre of a ring homomorphism)
Let $\varphi : A \to B$ be a ring map and $\mathfrak{p}$ a prime of $A$. The **fibre of a ring homomorphism** $\varphi$ over $\mathfrak{p}$ is the set $(\varphi^*)^{-1}(\mathfrak{p})$ of the primes $\mathfrak{q}$ of $B$ with $\varphi^{-1}(\mathfrak{q}) = \mathfrak{p}$.
:::

::: lean def:lclz-fibre
:::

::: theorem thm:lclz-fibre (The fibre is a spectrum)
Let $\varphi : A \to B$ be a ring map and $\mathfrak{p}$ a prime of $A$. The primes of $B \otimes_A k(\mathfrak{p})$ correspond to the primes of the fibre of $\varphi$ over $\mathfrak{p}$, by contraction along $B \to B \otimes_A k(\mathfrak{p})$. The bijection keeps inclusions.
:::

::: proof
Put $S = A \setminus \mathfrak{p}$ and $T = \varphi(S)$. By @sec:lclz-modules, $B \otimes_A A_{\mathfrak{p}} \cong T^{-1}B$ as rings. Tensoring with $k(\mathfrak{p}) = A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}}$ over $A_{\mathfrak{p}}$ then gives
$$ B \otimes_A k(\mathfrak{p}) \cong T^{-1}B / \mathfrak{p}\, T^{-1}B . $$
By @thm:lclz-prime-correspondence, the primes of $T^{-1}B$ match the primes $\mathfrak{q}$ of $B$ that miss $T$. Now $\mathfrak{q}$ misses $T$ exactly when $\varphi^{-1}(\mathfrak{q})$ misses $S$, that is, when $\varphi^{-1}(\mathfrak{q}) \subseteq \mathfrak{p}$. By @prop:prsp-functorial, the primes of the quotient are the primes $T^{-1}\mathfrak{q}$ that contain $\mathfrak{p}T^{-1}B$. Since $T^{-1}\mathfrak{q}$ contracts to $\mathfrak{q}$, by @thm:lclz-prime-correspondence, this happens exactly when $\varphi(\mathfrak{p}) \subseteq \mathfrak{q}$, that is, when $\mathfrak{p} \subseteq \varphi^{-1}(\mathfrak{q})$. Both conditions together say $\varphi^{-1}(\mathfrak{q}) = \mathfrak{p}$.
:::

::: lean thm:lclz-fibre
:::

For a quotient $B = A[x]/(g)$, the fibre ring is $k(\mathfrak{p})[x]/(\bar g)$. For $\mathbb{Z} \to \mathbb{Z}[i] = \mathbb{Z}[x]/(x^2 + 1)$ and a prime $p$, the fibre ring is $\mathbb{F}_p[x]/(x^2 + 1)$. Three cases occur (@fig:lclz-gaussian-fibres), and they are the points that @sec:prsp-opening found by hand.

1. At $p = 2$, $x^2 + 1 = (x + 1)^2$. The fibre is one point $(1 + i)$, and the fibre ring $\mathbb{F}_2[x]/((x + 1)^2)$ has the nilpotent $x + 1$.
2. At $p = 3$ and $p = 7$, $x^2 + 1$ is irreducible. The fibre is the one point $(p)$, with residue field $\mathbb{F}_{p^2}$.
3. At $p = 5$, $x^2 + 1 = (x - 2)(x - 3)$, and by the Chinese remainder theorem the fibre ring is $\mathbb{F}_5 \times \mathbb{F}_5$. The fibre has two points, $(2 + i) = (5, i - 3)$ and $(2 - i) = (5, i - 2)$. The case $p = 13$ is alike, with the roots $5$ and $8$.

Over $(0)$ the fibre ring is $\mathbb{Q}[x]/(x^2 + 1) = \mathbb{Q}(i)$, one point, the zero ideal of $\mathbb{Z}[i]$.

The plane $\operatorname{Spec}\mathbb{Z}[x]$ of Chapter 1 is a family of the same kind. For $\mathbb{Z} \to \mathbb{Z}[x]$ the fibre ring over $p$ is $\mathbb{F}_p[x]$, so the fibre is the line $\operatorname{Spec}\mathbb{F}_p[x]$, and the fibre over $(0)$ is $\operatorname{Spec}\mathbb{Q}[x]$. The fibres of $\mathbb{Z}[i]$ are the points of these lines that contain $x^2 + 1$.

::: figure fig:lclz-gaussian-fibres {fig=a7-lclz-gaussian-fibres width=0.9}
The fibres of $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ over five primes. Over $2$ one point carries a nilpotent, drawn ringed. Over $3$ and $7$ one point has residue field $\mathbb{F}_{p^2}$, drawn large and hollow. Over $5$ and $13$ the fibre has two points.
:::

The same test works for $\mathbb{Z}[\sqrt{d}] = \mathbb{Z}[x]/(x^2 - d)$ with $d$ not a square. The program below factors $x^2 - d$ modulo $p$ with `rings.Fibre`, the root finder of the A7 package `rings`, and names the case. The tests run it for $\mathbb{Z}[i]$ over $2, 3, 5, 7, 13$ and for $\mathbb{Z}[\sqrt{-5}]$ over $2, 3, 5, 7$.

::: algorithm alg:lclz-fibre-quadratic (The fibre of $\mathbb{Z} \to \mathbb{Z}[\sqrt{d}]$ over $p$)
Input: an integer $d$ that is not a square, and a prime $p$. Output: split, inert or ramified, with the roots of $x^2 - d$ modulo $p$.

```go file=examples/A7/localize/localize.go region=fibre-quadratic
pts := rings.Fibre(0, -d, p) // the roots of x^2 - d in F_p, or one point -1 when there is none
switch {
case pts[0].Root < 0:
    return Fibre{Kind: "inert"} // x^2 - d is irreducible, the fibre ring is the field F_{p^2}
case pts[0].Double:
    return Fibre{Kind: "ramified", Roots: []int{pts[0].Root}, Nilpotent: true} // (x - r)^2 gives x - r nilpotent
default:
    return Fibre{Kind: "split", Roots: []int{pts[0].Root, pts[1].Root}} // F_p x F_p by the Chinese remainder theorem
}
```
:::

A fibre can be empty. The map $k[x] \to k[x, y]/(xy - 1)$ projects the hyperbola to the line (@fig:lclz-hyperbola). Over the point $(x - a)$ the fibre ring is $k[y]/(ay - 1)$. For $a \neq 0$ this is $k$, one point $y = 1/a$. For $a = 0$ it is $k[y]/(-1) = 0$, with no primes at all. Over every other prime $\mathfrak{p}$ the class of $x$ is a unit of $k(\mathfrak{p})$, and the fibre ring $k(\mathfrak{p})[y]/(\bar{x}y - 1) \cong k(\mathfrak{p})$ gives one point. So the image of $\varphi^*$ is $D(x)$.

::: figure fig:lclz-hyperbola {fig=a7-lclz-hyperbola width=0.7}
The hyperbola $xy = 1$ over the line. Over each $a \neq 0$ the vertical line meets the curve once. Over $a = 0$ it meets nothing, and the fibre is empty.
:::

::: check chk:lclz-fibres
1. Find $k(\mathfrak{p})$ for $\mathfrak{p} = (y - x^2)$ in $k[x, y]$.
2. Describe the fibre of $\mathbb{Z} \to \mathbb{Z}[\sqrt{-5}]$ over $3$.
3. Describe the fibre of $k[x] \to k[x, y]/(y^2 - x)$ over $(x - 1)$ and over $(x)$, for $k$ of characteristic not $2$.
:::
