---
title: Schemes
---

## The definition

The line over $\mathbb{Z}$ with its points at infinity is not $\operatorname{Spec}$ of a ring, but each of its points has a neighbourhood that is. This is the condition for a scheme. It is like the condition for a manifold, with affine schemes in the place of open sets of $\mathbb{R}^n$.

::: definition def:schm-scheme (Scheme)
A **scheme** is a [[locally-ringed-space|locally ringed space]] $X$ in which every point has an open neighbourhood $U$ such that $(U, \mathcal{O}_X|_U)$ is an [[affine-scheme|affine scheme]]. A *morphism of schemes* is a morphism of locally ringed spaces.

An open set $U \subseteq X$ is *affine* if $(U, \mathcal{O}_X|_U)$ is an affine scheme. An *affine open cover* of $X$ is a cover by affine open sets.
:::

::: lean def:schm-scheme
:::

So a morphism of schemes is a continuous map with a pullback of functions that sends zeros to zeros (@prop:lrs-vanish). For a scheme $X$ and a ring $A$, @thm:aff-adjunction gives all morphisms $X \to \operatorname{Spec} A$: they are the ring homomorphisms $A \to \Gamma(X, \mathcal{O}_X)$.

If $U$ is an affine open set with the ring $A = \mathcal{O}_X(U)$, we identify $U$ with $\operatorname{Spec} A$ by the canonical isomorphism of @cor:aff-canonical-map. For $f \in A$ the open set $U_f = D(f)$ is affine with the ring $A_f$ (@prop:aff-basic-affine). We call these sets the *basic open sets* of $U$. @fig:schm-pieces shows a curve with three affine pieces.

::: figure fig:schm-pieces {fig=g13-schm-pieces width=0.95}
A curve $X$ that is covered by three affine open sets, and the three spectra. The rings $A_1$, $A_2$ and $A_3$ are the functions on the pieces. A global function on $X$ is a triple of elements that agree on the overlaps.
:::

::: example ex:schm-first (Some schemes and two spaces that are not)
1. An affine scheme is a scheme, and so is the empty space $\operatorname{Spec} 0$.
2. The disjoint union of any family of affine schemes is a scheme (@ex:lrs-disjoint-union).
3. $\mathbb{P}^1_{\mathbb{Z}}$ is a scheme, since each point lies in one of the two affine lines.
4. The space with one point and the ring $\mathbb{Z}_{(3)}$ is a locally ringed space, but it is not a scheme. The only neighbourhood of the point is the whole space, and $\operatorname{Spec}\mathbb{Z}_{(3)}$ has two points.
5. The line $\mathbb{R}$ with its continuous functions is a locally ringed space, but not a scheme. An affine scheme is quasi-compact (@prop:prsp-quasi-compact), and no nonempty open set of $\mathbb{R}$ is quasi-compact.
:::

## Open pieces of schemes

::: proposition prop:schm-basis (Affine open sets form a basis)
Let $X$ be a scheme.

1. The affine open sets are a basis of the topology of $X$.
2. For every open set $U \subseteq X$ the open subspace $(U, \mathcal{O}_X|_U)$ is a scheme.
3. Let $U$ and $V$ be affine open sets and $x \in U \cap V$. There is an open set $W$ with $x \in W \subseteq U \cap V$ that is a basic open set of $U$ and also a basic open set of $V$.
:::

::: proof
1. Let $W$ be open and $x \in W$. The point $x$ has an affine open neighbourhood $U$. The basic open sets of $U$ are a basis of the topology of $U$, so one of them contains $x$ and lies in $W \cap U$. It is affine.
2. By part 1 each point of $U$ has an affine open neighbourhood inside $U$.
3. Choose $f \in \mathcal{O}_X(U)$ with $x \in U_f \subseteq U \cap V$, and then $g \in \mathcal{O}_X(V)$ with $x \in V_g \subseteq U_f$. Put $W = V_g$. The restriction of $g$ to $U_f$ is an element of $\mathcal{O}_X(U)_f$, so it is $h/f^n$ with $h \in \mathcal{O}_X(U)$. The set $W$ consists of the points of $U_f$ at which $g$ is not $0$. On $U_f$ the function $f$ is a unit, so these are the points of $U_f$ at which $h$ is not $0$. Hence $W = U_f \cap U_h = U_{fh}$.
:::

::: lean prop:schm-basis
:::

The scheme $(U, \mathcal{O}_X|_U)$ is an **open subscheme** of $X$. A morphism $Y \to X$ whose image lies in $U$ is the same as a morphism $Y \to U$, as we saw in @sec:lrs-open.

::: example ex:schm-punctured (An open subscheme that is not affine)
Let $k$ be a field and let $U$ be the plane $\operatorname{Spec} k[x, y]$ without the origin. By @prop:schm-basis it is a scheme, with the affine open cover by $D(x)$ and $D(y)$. By @prop:aff-punctured it is not affine, and $\Gamma(U, \mathcal{O}_U) = k[x, y]$. So a scheme can be a union of two affine open sets inside an affine scheme and still not be affine.
:::

An intersection of two affine open sets is open, so it is a scheme, but it need not be affine. @ex:schm-two-origins shows this. Part 3 of the proposition helps here: small basic open sets belong to both affine pieces.

::: pitfall pit:schm-points-map (A morphism is more than its map on points)
Let $A$ be a ring in which $p = 0$ for a prime number $p$. Then $\varphi(a) = a^p$ is a ring homomorphism $A \to A$, and $\varphi^{-1}(\mathfrak{p}) = \mathfrak{p}$ for each prime ideal $\mathfrak{p}$. So the morphism $\operatorname{Spec} A \to \operatorname{Spec} A$ of $\varphi$ is the identity on points. For $A = \mathbb{F}_p[t]$ it is not the identity, since it carries the function $t$ back to $t^p$. To show that two morphisms are equal, compare the functions too.
:::

::: check chk:schm-schemes
1. Is the open subset $\operatorname{Spec}\mathbb{Z} \setminus \{(2), (3)\}$ affine? What is its ring?
2. Let $X$ be a scheme with exactly one point. Show that $X$ is affine. Which rings occur?
3. Describe the morphisms from a scheme $X$ to $\operatorname{Spec}\mathbb{Z}[t]$ and to $\operatorname{Spec}\mathbb{Z}[t, t^{-1}]$.
4. Let $U$ be an affine open set of $X$, and let $f \in \Gamma(X, \mathcal{O}_X)$. Why is $U \cap X_f$ affine?
:::
