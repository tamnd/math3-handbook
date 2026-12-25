---
title: Flat morphisms
---

## The definition on stalks

Let $f : X \to S$ be a morphism of schemes and $x \in X$ with $s = f(x)$. The homomorphism $f^\flat_x : \mathcal{O}_{S,s} \to \mathcal{O}_{X,x}$ makes the stalk of each $\mathcal{O}_X$-module at $x$ a module over $\mathcal{O}_{S,s}$.

::: definition def:flm-flat (Flat morphism)
A sheaf $\mathcal{F}$ of $\mathcal{O}_X$-modules is *flat over $S$ at $x$* if $\mathcal{F}_x$ is a flat module over $\mathcal{O}_{S,f(x)}$. It is *flat over $S$* if this holds at each $x \in X$. The morphism $f$ is a **flat morphism** if $\mathcal{O}_X$ is flat over $S$. In this case we also call the fibres $X_s$, with $s \in S$, a **flat family** over $S$.
:::

::: lean def:flm-flat
:::

For computations we need the rings of affine open sets.

::: proposition prop:flm-affine (The affine test) {lean="none: Mathlib has the statement only for the structure sheaf, not for a quasi-coherent sheaf"}
Let $f : X \to S$ be a morphism and $\mathcal{F}$ a quasi-coherent sheaf on $X$. The following are equivalent.

1. $\mathcal{F}$ is flat over $S$.
2. For all affine open sets $U \subseteq X$ and $V \subseteq S$ with $f(U) \subseteq V$, the module $\mathcal{F}(U)$ is flat over $\mathcal{O}_S(V)$.
3. There are affine open sets $U_i$ that cover $X$, and affine open sets $V_i \supseteq f(U_i)$ of $S$, such that each $\mathcal{F}(U_i)$ is flat over $\mathcal{O}_S(V_i)$.
:::

::: proof
Let $U = \operatorname{Spec} B$ and $V = \operatorname{Spec} A$ with $f(U) \subseteq V$, and $M = \mathcal{F}(U)$. A point $x \in U$ is a prime $\mathfrak{q}$ of $B$. It lies over a prime $\mathfrak{p}$ of $A$, and $\mathcal{F}_x = M_{\mathfrak{q}}$. We show that $M$ is flat over $A$ exactly when $M_{\mathfrak{q}}$ is flat over $A_{\mathfrak{p}}$ for all $\mathfrak{q}$. This proves the proposition, since condition 1 concerns only the points.

Let $N' \to N$ be an injective homomorphism of $A$-modules, and let $K$ be the kernel of $N' \otimes_A M \to N \otimes_A M$. This is a homomorphism of $B$-modules, so $K$ is a $B$-module. Localization is exact, so $K_{\mathfrak{q}}$ is the kernel of
$$ N' \otimes_A M_{\mathfrak{q}} \to N \otimes_A M_{\mathfrak{q}} . $$ {#eq:flm-stalk-kernel}
The elements of $A \setminus \mathfrak{p}$ act on $M_{\mathfrak{q}}$ as units. So @eq:flm-stalk-kernel is also the map $N'_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{q}} \to N_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{q}}$.

If all $M_{\mathfrak{q}}$ are flat over $A_{\mathfrak{p}}$, then all $K_{\mathfrak{q}}$ are $0$, since $N'_{\mathfrak{p}} \to N_{\mathfrak{p}}$ is injective. So $K = 0$ (@prop:lclz-exact-local), and $M$ is flat. Conversely let $M$ be flat over $A$, and let $N' \to N$ be an injective homomorphism of $A_{\mathfrak{p}}$-modules. Then $N'_{\mathfrak{p}} = N'$ and $N_{\mathfrak{p}} = N$. For $N' \to N$ as a homomorphism of $A$-modules we have $K = 0$, so $K_{\mathfrak{q}} = 0$. Hence $M_{\mathfrak{q}}$ is flat over $A_{\mathfrak{p}}$.
:::

For $X = \operatorname{Spec} B$ and $S = \operatorname{Spec} A$ the morphism is flat exactly when $A \to B$ is a flat ring homomorphism (@def:flt-flat-hom). So all examples of A7 are examples here. Affine spaces $\mathbb{A}^n_S$ and projective spaces $\mathbb{P}^n_S$ are flat over $S$, because polynomial rings are free. Every morphism to the spectrum of a field is flat.

## Composition and base change

::: proposition prop:flm-permanence (Composition and base change)
1. Open immersions are flat. If $f : X \to Y$ is flat at $x$ and $g : Y \to S$ is flat at $f(x)$, then $g \circ f$ is flat at $x$.
2. Let $X \to S$ be a morphism and $\mathcal{F}$ a quasi-coherent sheaf on $X$ that is flat over $S$. For each morphism $T \to S$ the pullback of $\mathcal{F}$ to $X_T = X \times_S T$ is flat over $T$. In particular, if $X \to S$ is flat, then $X_T \to T$ is flat.
:::

::: proof
1. An open immersion gives isomorphisms on the stalks. The second claim is part 2 of @prop:flt-base-change for the stalks $\mathcal{O}_{S,g(f(x))} \to \mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x}$.
2. The scheme $X_T$ is covered by the affine sets $\operatorname{Spec} B \otimes_A A'$, where $\operatorname{Spec} B \subseteq X$ and $\operatorname{Spec} A' \subseteq T$ are mapped into $\operatorname{Spec} A \subseteq S$. On such a set the pullback belongs to the module $M \otimes_B (B \otimes_A A') = M \otimes_A A'$ with $M = \mathcal{F}(\operatorname{Spec} B)$. It is flat over $A'$ by part 1 of @prop:flt-base-change.
:::

::: lean prop:flm-permanence
:::

A flat morphism need not hit every point of the base.

::: definition def:flm-faithfully-flat (Faithfully flat morphism)
A morphism of schemes is a **faithfully flat morphism** if it is flat and surjective.
:::

::: lean def:flm-faithfully-flat
:::

By @thm:flt-faithful, $\operatorname{Spec} B \to \operatorname{Spec} A$ is faithfully flat exactly when $B$ is a faithfully flat $A$-module. Surjective morphisms stay surjective under base change (@exr:fpr-surjective), so faithfully flat morphisms do too.

::: example ex:flm-half (Flat and not faithfully flat)
The morphism $\operatorname{Spec}\mathbb{Z}[1/2] \to \operatorname{Spec}\mathbb{Z}$ is flat, and it misses the point $(2)$. So it is not faithfully flat. The module $N = \mathbb{Z}/2$ becomes $N \otimes \mathbb{Z}[1/2] = 0$, and we cannot see it above. Now take $B = \mathbb{Z}[1/2] \times \mathbb{Z}[1/3]$. Its spectrum is the disjoint union of the open sets $D(2)$ and $D(3)$, which cover $\operatorname{Spec}\mathbb{Z}$. So $\mathbb{Z} \to B$ is faithfully flat. In the same way each open cover of a scheme gives a faithfully flat morphism from the disjoint union of its members.
:::

## Families over a curve

Over a curve we can see flatness. Let $C$ be an integral Noetherian scheme that is regular of dimension $1$ (@def:smo-regular), with the generic point $\eta$. Examples are $\mathbb{A}^1_k$, $\mathbb{P}^1_k$, $\operatorname{Spec}\mathbb{Z}$ and the spectrum of a discrete valuation ring. Each nonempty affine open set of $C$ is $\operatorname{Spec} A$ for a Dedekind domain $A$: the local rings of $A$ are fields or discrete valuation rings (@prop:rlr-dimension-one), so $A$ is integrally closed (@prop:intx-normal-local).

::: proposition prop:flm-curve (Flat over a regular curve) {lean="none: the proof is long and is left to a later pass"}
Let $f : X \to C$ be a morphism to a scheme $C$ as above.

1. Let $X$ be integral. Then $f$ is flat if and only if $f(X)$ is dense in $C$.
2. Let $X$ be locally Noetherian. Then $f$ is flat if and only if for each affine open set $\operatorname{Spec} B$ of $X$ all associated primes of $B$ are mapped to $\eta$.
3. Let $X$ be locally Noetherian and reduced. Then $f$ is flat if and only if each irreducible component of $X$ has a dense image in $C$.
:::

::: proof
By @prop:flm-affine we may work on affine open sets $\operatorname{Spec} B \ne \varnothing$ of $X$ that are mapped into $\operatorname{Spec} A \subseteq C$. By @prop:flt-dedekind, $B$ is flat over $A$ exactly when no nonzero $a \in A$ is a zero divisor on $B$. Here a prime of $B$ is mapped to $\eta$ if it contains the image of no nonzero $a \in A$.

1. Now $B$ is a domain, so the condition says that $A \to B$ is injective. This means that the prime $(0)$ of $B$, the generic point $\xi$ of $X$, is mapped to $\eta$. Since $f(X) \subseteq \overline{\{f(\xi)\}}$, this holds exactly when $f(X)$ is dense.
2. The zero divisors on $B$ are the elements of the associated primes (@thm:pdec-zero-divisors). So the condition says that no associated prime contains the image of a nonzero $a$. Associated primes are compatible with localization (@prop:pdec-ass-exact), so it is enough to test the members of one affine cover.
3. In a reduced Noetherian ring $B$ the intersection of the minimal primes $\mathfrak{q}_1, \dots, \mathfrak{q}_r$ is $0$. So $B$ is a submodule of $\prod_i B/\mathfrak{q}_i$, and the associated primes are the minimal ones (@prop:pdec-ass-exact). These are the generic points of the components that meet $\operatorname{Spec} B$. As in part 1, a component has a dense image exactly when its generic point is mapped to $\eta$.
:::

@fig:flm-curve shows how part 3 fails: a component that lies in one fibre is not in the limit of the other fibres.

::: figure fig:flm-curve {fig=g13-flm-curve width=0.95}
Two surfaces over the $t$-line. Left: the surface $xy = t$ is irreducible, and it is flat over the line. Right: the surface $ty = 0$ has two components. The plane $t = 0$ lies in one fibre, so this surface is not flat over the line. The heavy lines are fibres.
:::

::: example ex:flm-embedded (A component that you do not see)
Let $B = k[t, y]/(ty, y^2)$. The spectrum of $B$ has the points of the $t$-line, and $B_{\mathrm{red}} = k[t]$ is flat over $k[t]$. But $y \neq 0$ and $ty = 0$, so $B$ is not flat. The associated primes of $B$ are $(y)$ and $(t, y)$, and the second one is an embedded point over $t = 0$.
:::

The proposition needs a regular curve. The normalization of a nodal curve is a morphism of integral curves, and it is finite and surjective, but it is not flat (@exr:flm-node). It also needs dimension $1$, as the blow-up shows.

::: check chk:flm-flat
1. Is a closed immersion $\operatorname{Spec} A/I \to \operatorname{Spec} A$ flat for $A = \mathbb{Z}$ and $I = (6)$? And for $A = \mathbb{Z} \times \mathbb{Z}$ and $I = 0 \times \mathbb{Z}$?
2. For which $n \ge 0$ is $\operatorname{Spec}\mathbb{Z}[x]/(nx - 1) \to \operatorname{Spec}\mathbb{Z}$ flat, and for which $n$ is it faithfully flat?
3. Which components does $\operatorname{Spec} k[t, x, y]/(txy)$ have? Is it flat over the $t$-line?
4. Let $X \to S$ be flat and $T \to S$ a closed immersion. Is $X_T \to X$ flat?
:::
