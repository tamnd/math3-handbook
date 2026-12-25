---
title: Extensions
---

## The class of an extension

An extension of $A$ by $B$ is a short exact sequence
$$ \xi\colon \quad 0 \to B \xrightarrow{\ i\ } E \xrightarrow{\ p\ } A \to 0 . $$ {#eq:exto-extension}
Two of them are *equivalent* when a homomorphism $\varphi\colon E \to E'$ satisfies $\varphi i = i'$ and $p'\varphi = p$ (@def:exsq-module-extension). By the short five lemma such a $\varphi$ is an isomorphism. This is an **equivalence of module extensions**. A6 found $p$ classes for $\mathbb{Z}/p$ by $\mathbb{Z}/p$, with a computation by hand, and it promised a group.

The sequence $\xi$ gives a connecting morphism $\delta\colon \operatorname{Hom}(A, A) \to \operatorname{Ext}^1(A, B)$ in @eq:exto-ext-long for $M = A$.

::: definition def:exto-class (Class of an extension)
The *class* of the extension $\xi$ is $c(\xi) = \delta(1_A) \in \operatorname{Ext}^1(A, B)$.
:::

::: lean def:exto-class
:::

The class is $0$ exactly when $1_A$ comes from $\operatorname{Hom}(A, E)$, that is, when $\xi$ splits. So $c(\xi)$ is the obstacle to a splitting. The next lemma computes it.

::: lemma lem:exto-class (The class by a resolution) {lean="none: the proof is long and is left to a later pass"}
Let $\varepsilon\colon P \to A$ be a projective resolution. Let $\lambda\colon P_0 \to E$ satisfy $p\lambda = \varepsilon$, and let $h\colon P_1 \to B$ be the homomorphism with $ih = \lambda d_1$. Then $hd_2 = 0$ and $c(\xi) = -[h]$.
:::

::: proof
We have $p\lambda d_1 = \varepsilon d_1 = 0$, so $h$ exists, and $ihd_2 = \lambda d_1d_2 = 0$. In $\operatorname{Hom}^\bullet(P, A)$ the cocycle of $1_A$ is $\varepsilon$. It lifts to $\lambda \in \operatorname{Hom}(P_0, E)$. By @eq:exto-ext-sign, $d(\lambda) = -\lambda d_1 = -ih$. So $\delta[\varepsilon] = -[h]$ by @prop:lexh-delta-formula.
:::

Without the signs of @eq:exto-ext-sign the class is $+[h]$. This is the factor $\varepsilon_1 = -1$ of @eq:exto-epsilon.

::: theorem thm:exto-extensions (Ext and extensions) {lean="none: Mathlib has Ext with the class of a short exact sequence, but not the bijection of the first Ext group with the classes of extensions"}
The map $\xi \mapsto c(\xi)$ is a bijection from the equivalence classes of extensions of $A$ by $B$ to $\operatorname{Ext}^1(A, B)$. The split extensions go to $0$.
:::

::: proof
Equivalent extensions have the same class, since $\delta$ is natural. Fix a projective resolution $P \to A$, and let $K = \operatorname{im} d_1 = \ker \varepsilon$. A homomorphism $h\colon P_1 \to B$ with $hd_2 = 0$ has the form $h = \bar hd_1$ with $\bar h\colon K \to B$, since $K \cong P_1/\operatorname{im} d_2$.

*Onto.* Let $h$ be such a homomorphism. Put
$$ E_h = (B \oplus P_0)/\{(\bar hk, -k) : k \in K\}, \qquad i(b) = [b, 0], \qquad p[b, x] = \varepsilon x . $$ {#eq:exto-pushout}
If $[b, 0] = 0$, then $k = 0$ and $b = 0$, so $i$ is injective. The map $p$ is onto. If $\varepsilon x = 0$, then $x \in K$ and $[b, x] = [b + \bar hx, 0]$. So this is an extension $\xi_h$. The lift $\lambda x = [0, x]$ satisfies $\lambda d_1y = [0, d_1y] = [hy, 0]$, so $c(\xi_h) = -[h]$ by @lem:exto-class. Each element of $\operatorname{Ext}^1(A, B)$ is $-[h]$ for some $h$.

*One to one.* Let $\xi$ and $\xi'$ have the same class, with $\lambda, h$ and $\lambda', h'$ as in the lemma. Then $h' - h = gd_1$ for some $g\colon P_0 \to B$. Replace $\lambda$ by $\lambda + ig$. This is also a lift of $\varepsilon$, and it replaces $h$ by $h + gd_1 = h'$. So we may assume $h = h'$. Each element of $E$ is $ib + \lambda x$ with $b \in B$ and $x \in P_0$. Put
$$ \varphi(ib + \lambda x) = i'b + \lambda'x . $$
This is well defined: if $ib + \lambda x = 0$, then $\varepsilon x = 0$, so $x \in K$ and $\lambda x = i\bar hx$. Hence $b = -\bar hx$ and $i'b + \lambda'x = 0$. We have $\varphi i = i'$ and $p'\varphi = p$, so $\xi$ and $\xi'$ are equivalent.
:::

::: example ex:exto-cyclic (Extensions of cyclic groups)
Let $m, n \geq 1$, $A = \mathbb{Z}/m$ and $B = \mathbb{Z}/n$. With $P_1 = P_0 = \mathbb{Z}$ and $d_1 = m$ a homomorphism $h\colon \mathbb{Z} \to \mathbb{Z}/n$ is given by $k = h(1)$. By @eq:exto-pushout
$$ E_k = \langle u, e \mid nu = 0,\ me = ku \rangle, \qquad i(1) = u, \qquad p(u) = 0,\ p(e) = 1 . $$ {#eq:exto-ek}
The classes are the elements of $\operatorname{Ext}^1(\mathbb{Z}/m, \mathbb{Z}/n) = (\mathbb{Z}/n)/m(\mathbb{Z}/n) \cong \mathbb{Z}/\gcd(m, n)$. The relation matrix of $E_k$ has the determinant $mn$, up to the sign, and its entries have the greatest common divisor $g = \gcd(m, n, k)$. So $E_k \cong \mathbb{Z}/g \oplus \mathbb{Z}/(mn/g)$.

For $m = n = p$ prime there are $p$ classes, as in @fig:exto-classes for $p = 3$. The class $k = 0$ is $\mathbb{Z}/p \oplus \mathbb{Z}/p$. The other $p - 1$ classes all have the group $\mathbb{Z}/p^2$, and they differ by the maps $i$ and $p$. This is @prop:exsq-zp-extensions.
:::

::: figure fig:exto-classes {fig=a10-exto-classes width=0.95}
The three classes of extensions of $\mathbb{Z}/3$ by $\mathbb{Z}/3$. Each column is a coset of $B$, and the arrows add the lift $e$ of $1$. After three steps we are back in $B$, at $3e = ku$. The classes $k = 1$ and $k = 2$ have the same group $\mathbb{Z}/9$.
:::

## Pushout and pullback

A homomorphism $b\colon B \to B'$ turns $\xi$ into the *pushout* $b_\ast\xi$ with $E'' = (B' \oplus E)/\{(bx, -ix) : x \in B\}$. A homomorphism $a\colon A' \to A$ turns it into the *pullback* $a^\ast\xi$ with $E' = \{(e, y) \in E \oplus A' : pe = ay\}$. Both are extensions, of $A$ by $B'$ and of $A'$ by $B$. They come with maps $\xi \to b_\ast\xi$ and $a^\ast\xi \to \xi$, as in @fig:exto-extension.

::: figure fig:exto-extension {fig=a10-exto-extension width=0.95}
Middle row: the extension $\xi$. Upper row: its pullback along $a$. Lower row: its pushout along $b$. The colored squares are the pullback square and the pushout square.
:::

::: proposition prop:exto-morphism (Morphisms of extensions)
Let $(b, e, a)$ be a morphism from an extension $\xi$ of $A$ by $B$ to an extension $\xi'$ of $A'$ by $B'$. Then $b_\ast c(\xi) = a^\ast c(\xi')$ in $\operatorname{Ext}^1(A, B')$. In particular $c(b_\ast\xi) = b_\ast c(\xi)$, and $c(a^\ast\xi) = a^\ast c(\xi)$ for $a\colon A' \to A$.
:::

::: proof
The morphism of extensions gives a morphism of the long exact sequences of $\operatorname{Hom}(A, -)$. So $b_\ast\delta(1_A) = \delta'(a)$ for $\delta'\colon \operatorname{Hom}(A, A') \to \operatorname{Ext}^1(A, B')$. Composition with $a$ is a natural transformation $\operatorname{Hom}(A', -) \to \operatorname{Hom}(A, -)$, and the connecting morphisms commute with it. So $\delta'(a) = \delta'(a^\ast 1_{A'}) = a^\ast c(\xi')$. The last claims are the cases $a = 1$ and $b = 1$.
:::

::: lean prop:exto-morphism
:::

In @sec:exto-opening the extension $E$ is the pullback of $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/6 \to 0$ along $g$.

## The sum of two extensions

$\operatorname{Ext}^1(A, B)$ is a group, so we can add extensions. Baer did so before the functor Ext existed.

::: definition def:exto-baer-sum (Baer sum) {lean="none: Mathlib has no the Baer sum of extensions"}
Let $\xi$ and $\xi'$ be extensions of $A$ by $B$ with the middle terms $E$ and $E'$. The **Baer sum** $\xi + \xi'$ is the extension with the middle term
$$ E'' = \{(e, e') \in E \oplus E' : pe = p'e'\} \,/\, \{(ix, -i'x) : x \in B\} , $$ {#eq:exto-baer}
with $B \to E''$, $x \mapsto [ix, 0]$, and $E'' \to A$, $[e, e'] \mapsto pe$.
:::

::: theorem thm:exto-baer-sum (Baer sum) {lean="none: the statement uses the Baer sum of extensions, which Mathlib does not have"}
$\xi + \xi'$ is an extension of $A$ by $B$, and $c(\xi + \xi') = c(\xi) + c(\xi')$. So the classes of extensions form an abelian group that is isomorphic to $\operatorname{Ext}^1(A, B)$. The split extension is its zero, and the inverse of $(E, i, p)$ is $(E, -i, p)$.
:::

::: proof
Let $i''$ and $p''$ be the two maps of @eq:exto-baer. If $[ix, 0] = 0$, then $(ix, 0) = (iy, -i'y)$, so $y = 0$ and $x = 0$. The map $p''$ is onto, since $p$ and $p'$ are. If $pe = 0 = p'e'$, then $e = ix$ and $e' = i'x'$, and $[ix, i'x'] = [i(x + x'), 0]$. So $\xi + \xi'$ is an extension.

Take lifts $\lambda$, $\lambda'$ of $\varepsilon$ with $h$ and $h'$ as in @lem:exto-class. Then $\lambda''x = [\lambda x, \lambda'x]$ is a lift of $\varepsilon$ to $E''$, and
$$ \lambda''d_1y = [ihy,\ i'h'y] = i''(hy + h'y) . $$
So $h'' = h + h'$, and the classes add. The class of $(E, -i, p)$ is $-c(\xi)$, since $-h$ takes the place of $h$. The rest follows from @thm:exto-extensions.
:::

@fig:exto-baer shows a sum. In general the Baer sum of $E_k$ and $E_{k'}$ in @eq:exto-ek is $E_{k + k'}$: we have $m(e, e') = (ku, k'u') \sim ((k + k')u, 0)$.

::: figure fig:exto-baer {fig=a10-exto-baer width=0.95}
The Baer sum of two extensions of $\mathbb{Z}/3$ by $\mathbb{Z}/3$, both of the class $k = 1$. The pairs $(e, e')$ over the same element of $A$ form three blocks. The quotient identifies the pairs on a colored line. Three steps of $(e, e')$ lead to $(u, u) \sim (2u, 0)$, so the sum has $k = 2$.
:::

::: algorithm alg:exto-baer (Baer sum of extensions of finite cyclic groups)
Input: $m, n \geq 1$ and two extensions of $\mathbb{Z}/m$ by $\mathbb{Z}/n$, each given by its $k$ in @eq:exto-ek. Output: the $k$ of the Baer sum, found from the group $E''$.

1. Write the elements of $E_k$ as $ye + xu$ with $0 \leq y < m$ and $0 \leq x < n$. In a sum subtract $m$ from $y$ and add $k$ to $x$ when $y \geq m$.
2. List the pairs $(e_1, e_2)$ with the same $y$, and choose the pair with $x_2 = 0$ in each class of @eq:exto-baer.
3. Add the pair $(e, e)$ to itself $m$ times, and read the result in the image of $B$.
:::

```go file=examples/A10/exto/baer.go region=baer
// Add returns the sum of two elements of E, with the carry M e = K u.
func (e Extension) Add(a, b [2]int) [2]int {
    y, x := a[0]+b[0], a[1]+b[1]
    if y >= e.M {
        y, x = y-e.M, x+e.K
    }
    return [2]int{y, x % e.N}
}

// BaerSum returns the K of the Baer sum of e and f, which have the same M
// and the same N. A pair (a, b) with a[0] = b[0] is an element of the sum.
func BaerSum(e, f Extension) int {
    var a, b [2]int
    for range e.M {
        a, b = e.Add(a, [2]int{1, 0}), f.Add(b, [2]int{1, 0})
        a, b[1] = e.Add(a, [2]int{0, b[1]}), 0 // (a, b + x u) ~ (a + x u, b)
    }
    return a[1]
}
```

::: check chk:exto-extensions
1. How many classes of extensions of $\mathbb{Z}/6$ by $\mathbb{Z}/4$ are there, and which groups occur?
2. Which class in $\operatorname{Ext}^1(\mathbb{Z}/4, \mathbb{Z}) = \mathbb{Z}/4$ belongs to the extension $E$ of @sec:exto-opening, up to the sign?
3. Let $B$ be a divisible group. What does @thm:exto-extensions say about $E$?
:::
