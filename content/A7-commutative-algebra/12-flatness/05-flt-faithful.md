---
title: Faithful flatness
---

The map $\mathbb{Z} \to \mathbb{Q}$ is flat, but tensoring with $\mathbb{Q}$ forgets much: $\mathbb{Z}/n \otimes \mathbb{Q} = 0$ for every $n \ge 1$. On spectra, $\operatorname{Spec} \mathbb{Q}$ is one point, which goes to $(0)$, and every closed point of $\operatorname{Spec} \mathbb{Z}$ is missed (@fig:flt-faithful). This section shows that the two losses are the same.

::: figure fig:flt-faithful {fig=a7-flt-faithful width=0.9}
The map $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$. The one point $(0)$ goes to the generic point $(0)$, drawn as the filled dot. The closed points $(2), (3), (5), \dots$, drawn hollow, are not in the image.
:::

## Changing the ring

Let $\varphi : A \to B$ be a ring map, $X$ a $B$-module and $M$ an $A$-module. Then
$$ X \otimes_B (B \otimes_A M) \cong X \otimes_A M, \qquad x \otimes (b \otimes m) \mapsto xb \otimes m , $$ {#eq:flt-cancel}
with inverse $x \otimes m \mapsto x \otimes (1 \otimes m)$. In the same way $(N \otimes_A B) \otimes_B X \cong N \otimes_A X$ for an $A$-module $N$. Both isomorphisms are compatible with maps of $X$, $M$ and $N$. A homomorphism $\varphi : A \to B$ of local rings is local when $\varphi(\mathfrak{m}_A) \subseteq \mathfrak{m}_B$, as in @sec:kpit-fibres.

::: proposition prop:flt-base-change (Flatness and change of rings)
Let $\varphi : A \to B$ be a ring map.

1. If $M$ is a flat $A$-module, then $B \otimes_A M$ is a flat $B$-module. So if $A \to C$ is a flat ring map, then $B \to B \otimes_A C$ is flat.
2. If $\varphi$ is flat and $X$ is a flat $B$-module, then $X$ is a flat $A$-module. So a composition of flat ring maps is flat.
3. If $\varphi$ is flat, $\mathfrak{q}$ is a prime of $B$ and $\mathfrak{p} = \varphi^{-1}(\mathfrak{q})$, then the local homomorphism $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ is flat.
:::

::: proof
1. Let $X' \to X$ be an injective map of $B$-modules. By @eq:flt-cancel, tensoring it with $B \otimes_A M$ over $B$ gives $X' \otimes_A M \to X \otimes_A M$, which is injective.
2. Let $N' \to N$ be an injective map of $A$-modules. Then $N' \otimes_A B \to N \otimes_A B$ is an injective map of $B$-modules, and tensoring with $X$ over $B$ gives the injective map $N' \otimes_A X \to N \otimes_A X$.
3. The localization $B \to B_{\mathfrak{q}}$ is flat, so $B_{\mathfrak{q}}$ is a flat $A$-module by part 2. By part 1, $A_{\mathfrak{p}} \otimes_A B_{\mathfrak{q}}$ is flat over $A_{\mathfrak{p}}$. It is $B_{\mathfrak{q}}$ localized at the image of $A \setminus \mathfrak{p}$, whose elements are already units of $B_{\mathfrak{q}}$, so it is $B_{\mathfrak{q}}$.
:::

::: lean prop:flt-base-change
:::

## Faithfully flat modules

::: definition def:flt-faithfully-flat (Faithfully flat module)
An $A$-module $M$ is a **faithfully flat module** when it is flat and $N \otimes_A M \neq 0$ for every $A$-module $N \ne 0$. A ring map $A \to B$ is faithfully flat when $B$ is a faithfully flat $A$-module.
:::

::: lean def:flt-faithfully-flat
:::

A free module $A^{(J)}$ with $J \ne \emptyset$ is faithfully flat, since $N \otimes_A A^{(J)} \cong N^{(J)}$. So $A \to A[x]$ is faithfully flat. The zero module is flat over every ring, and it is faithfully flat only over the zero ring.

::: proposition prop:flt-faithful-module (Tests for faithful flatness)
For a flat $A$-module $M$ the following are equivalent.

1. $M$ is faithfully flat.
2. $\mathfrak{m}M \neq M$ for every maximal ideal $\mathfrak{m}$ of $A$.
3. A sequence $N' \xrightarrow{f} N \xrightarrow{g} N''$ of $A$-modules is exact at $N$ whenever $N' \otimes_A M \to N \otimes_A M \to N'' \otimes_A M$ is exact.
:::

::: proof
*1 implies 2.* $M/\mathfrak{m}M \cong A/\mathfrak{m} \otimes_A M \ne 0$.

*2 implies 1.* Let $n \neq 0$ be an element of $N$, and let $I \neq A$ be the ideal of all $a$ with $an = 0$. Then $A/I \cong An \subseteq N$. Choose a maximal ideal $\mathfrak{m} \supseteq I$. Then $IM \subseteq \mathfrak{m}M \ne M$, so $An \otimes_A M \cong M/IM \neq 0$. Since $M$ is flat, this module embeds in $N \otimes_A M$.

*1 implies 3.* As $M$ is flat, tensoring with $M$ keeps kernels, images and quotients. The image $H$ of $gf$ has $H \otimes_A M \cong \operatorname{im}(gf \otimes 1) = 0$, so $H = 0$ and $\operatorname{im} f \subseteq \ker g$. Then $(\ker g/\operatorname{im} f) \otimes_A M \cong \ker(g \otimes 1)/\operatorname{im}(f \otimes 1) = 0$, so $\ker g = \operatorname{im} f$.

*3 implies 1.* If $N \otimes_A M = 0$, then $0 \to N \to 0$ becomes exact after tensoring with $M$. So it is exact, and $N = 0$.
:::

::: lean prop:flt-faithful-module
:::

For ring maps, faithful flatness is a property of the map of spectra.

::: theorem thm:flt-faithful (Faithfully flat ring maps)
For a flat ring map $\varphi : A \to B$ the following are equivalent.

1. $\varphi$ is faithfully flat.
2. $\mathfrak{m}B \ne B$ for every maximal ideal $\mathfrak{m}$ of $A$.
3. $\varphi^* : \operatorname{Spec} B \to \operatorname{Spec} A$ is surjective.
:::

::: proof
Parts 1 and 2 are equivalent by @prop:flt-faithful-module.

*1 implies 3.* Let $\mathfrak{p}$ be a prime of $A$. Since $k(\mathfrak{p}) \neq 0$, the ring $B \otimes_A k(\mathfrak{p})$ is not zero, so it has a prime ideal. By @thm:lclz-fibre this gives a prime of $B$ over $\mathfrak{p}$.

*3 implies 2.* Let $\mathfrak{q}$ be a prime of $B$ over $\mathfrak{m}$. Then $\mathfrak{m}B \subseteq \mathfrak{q} \neq B$.
:::

::: lean thm:flt-faithful
:::

::: corollary cor:flt-local-faithful (Flat local homomorphisms)
A flat local homomorphism $A \to B$ of local rings is faithfully flat, so $\operatorname{Spec} B \to \operatorname{Spec} A$ is surjective.
:::

::: proof
Let $\mathfrak{m}$ and $\mathfrak{n}$ be the maximal ideals. Then $\mathfrak{m}B \subseteq \mathfrak{n} \neq B$, and $\mathfrak{m}$ is the only maximal ideal of $A$. So part 2 of @thm:flt-faithful holds.
:::

::: lean cor:flt-local-faithful
:::

The corollary will give going down. Its converse is in @exr:flt-local-faithful.

::: example ex:flt-faithful (Maps from the integers)
1. $\mathbb{Z} \to \mathbb{Q}$ is flat, and $p\mathbb{Q} = \mathbb{Q}$ for every prime $p$. So it is not faithfully flat, as @fig:flt-faithful shows.
2. $\mathbb{Z} \to \mathbb{Z}[\frac12] \times \mathbb{Z}[\frac13]$ is flat. The image of the spectrum is $D(2) \cup D(3) = \operatorname{Spec}\mathbb{Z}$, so it is faithfully flat. Neither factor $\mathbb{Z}[\frac12]$ nor $\mathbb{Z}[\frac13]$ is.
3. $\mathbb{Z} \to \mathbb{Z}[i]$ is faithfully flat, since $\mathbb{Z}[i]$ is free of rank $2$. So every prime $p$ has a prime of $\mathbb{Z}[i]$ over it, which is lying over (@thm:intx-lying-over) in this case.
4. $\mathbb{Z} \to \mathbb{Z} \times \mathbb{Z}/2$ is surjective on spectra and not faithfully flat, because it is not flat. The theorem speaks only about flat maps.
:::

A faithfully flat map loses nothing. If $\varphi : A \to B$ is faithfully flat and $N$ is an $A$-module, then $N \to N \otimes_A B$, $n \mapsto n \otimes 1$, is injective. By @prop:flt-faithful-module it is enough to see this after tensoring with $B$. The map $n \otimes b \mapsto n \otimes 1 \otimes b$ has the left inverse $n \otimes c \otimes b \mapsto n \otimes cb$, so it is injective. For $N = A/I$ this says
$$ \varphi^{-1}(IB) = I \quad \text{for every ideal } I \text{ of } A . $$ {#eq:flt-contract}
In particular $\varphi$ is injective. Moreover, a linear system $Px = c$ over $A$ that has a solution in $B$ has one in $A$. For an $m \times n$ matrix $P$ take $N = A^m/PA^n$. The class of $c$ becomes $0$ in $N \otimes_A B = B^m/PB^n$, so it is $0$ in $N$.

::: check chk:flt-faithful
1. Is $\mathbb{Z} \to \mathbb{Z}_{(2)}$ faithfully flat? Which primes does it miss?
2. Let $f \in A$. When is $A \to A_f$ faithfully flat?
3. The map $\mathbb{Z} \to \mathbb{Q}$ is flat and injective. Show that @eq:flt-contract fails for it.
:::
