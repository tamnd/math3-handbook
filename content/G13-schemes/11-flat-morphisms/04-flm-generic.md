---
title: Generic freeness and open maps
---

## Almost all of the base is good

A family can be bad at special points. The next theorem says that the bad points lie in a proper closed subset, if the base is integral.

::: theorem thm:flm-generic-freeness (Generic freeness) {lean="none: Mathlib has no generic freeness"}
Let $A$ be a Noetherian domain, $B$ an $A$-algebra of finite type and $M$ a finitely generated $B$-module. Then there is a nonzero $a \in A$ such that $M_a$ is a free $A_a$-module.
:::

This property is called **generic freeness**. A basis can be infinite, and it can be empty: for $M_a = 0$ the module is free of rank $0$. For $A = k[t]$ and $M = B = k[t, y]/(ty)$ take $a = t$. Then $M_t = k[t, 1/t]$ is free of rank $1$.

::: proof
If $M_a$ is free over $A_a$, then $M_{ab}$ is free over $A_{ab}$ for each nonzero $b$. We may use this to pass to a smaller open set finitely often.

*Reduction to a domain.* The ring $B$ is Noetherian. By @prop:pdec-ass-finite, $M$ has a finite chain of submodules with quotients $B/\mathfrak{q}_i$ for primes $\mathfrak{q}_i$. Let $a$ be the product of elements that work for the modules $B/\mathfrak{q}_i$. An extension of a free module by a free module splits, and the sum is free. So $M_a$ is free. Hence we may assume that $M = B$ and that $B$ is a domain.

*Induction.* If $A \to B$ is not injective, then a nonzero $a$ is $0$ in $B$, and $B_a = 0$. Let $A \subseteq B$, let $K$ be the field of fractions of $A$, and let $e$ be the transcendence degree of the field of fractions of $B$ over $K$. We use induction on $e$, and assume the theorem for all Noetherian domains $A'$ and domains $B' \supseteq A'$ of finite type over $A'$ with a smaller degree.

By @lem:mph-generic-structure we may replace $A$ by some $A_a$ and $B$ by $B_a$ such that $B$ is a finite algebra over a polynomial ring $P = A[t_1, \dots, t_n] \subseteq B$. Then $n = e$. Choose elements $b_1, \dots, b_r \in B$ that are a basis of the field of fractions of $B$ over the one of $P$. This is possible because each element of the first field is a quotient of an element of $B$ by one of $P \setminus 0$. The map
$$ P^r \to B, \qquad (p_i) \mapsto \sum p_ib_i $$
is injective. Let $Q$ be its cokernel. It is a finitely generated $P$-module, and each of its elements is killed by a nonzero element of $P$. So the quotients $P/\mathfrak{p}_j$ of a chain for $Q$ have $\mathfrak{p}_j \neq 0$.

Consider one $\mathfrak{p}_j$. If $\mathfrak{p}_j \cap A \neq 0$, then $(P/\mathfrak{p}_j)_a = 0$ for some nonzero $a \in A$. If $\mathfrak{p}_j \cap A = 0$, then the images of $t_1, \dots, t_e$ in $P/\mathfrak{p}_j$ satisfy a nonzero polynomial over $K$. So the transcendence degree of $P/\mathfrak{p}_j$ over $K$ is less than $e$, and the induction hypothesis applies. For $e = 0$ we have $P = A$, and only the first case occurs. So there is a nonzero $a$ such that all $(P/\mathfrak{p}_j)_a$ are free over $A_a$, and then $Q_a$ is free. The sequence $0 \to P_a^r \to B_a \to Q_a \to 0$ splits, and $P_a^r$ is free over $A_a$. So $B_a$ is free.
:::

::: corollary cor:flm-generic-flat (Generic flatness) {lean="none: the proof needs generic freeness, which Mathlib does not have"}
Let $S$ be an integral Noetherian scheme and $X \to S$ a morphism of finite type. Then there is a nonempty open set $V \subseteq S$ such that $X_V \to V$ is flat.
:::

::: proof
We may take $S = \operatorname{Spec} A$. Cover $X$ by finitely many affine open sets $\operatorname{Spec} B_i$, and let $a$ be the product of elements $a_i \neq 0$ such that $(B_i)_{a_i}$ is free over $A_{a_i}$. Then $V = D(a)$ works.
:::

A reduced base is needed. For $S = \operatorname{Spec} k[\varepsilon]$ with $\varepsilon^2 = 0$ and $X = \operatorname{Spec} k$ the only nonempty open set is $S$, and $k$ is not flat over $k[\varepsilon]$: tensoring the inclusion $(\varepsilon) \to k[\varepsilon]$ with $k$ gives the zero map $k \to k$.

## Flat morphisms are open

::: theorem thm:flm-open (Flat morphisms are open)
Let $S$ be a locally Noetherian scheme and $f : X \to S$ a flat morphism that is locally of finite type. Then $f(U)$ is open in $S$ for each open set $U \subseteq X$.
:::

::: proof
The set $U$ is a union of affine open sets that are mapped into affine open sets of $S$, and $f(U)$ is the union of the images. The restriction of $f$ to an open set is flat. So we may assume that $X = U = \operatorname{Spec} B$ and $S = \operatorname{Spec} A$, where $A$ is Noetherian and $B$ is of finite type over $A$.

By Chevalley's theorem (@thm:mph-chevalley) $f(X)$ is constructible. So its complement $Z = S \setminus f(X)$ is constructible. We claim that $Z$ is stable under specialization. Let $\mathfrak{p}_0 \in Z$ and $\mathfrak{p}_1 \supseteq \mathfrak{p}_0$. If $\mathfrak{p}_1$ were the image of a prime $\mathfrak{q}_1$ of $B$, then by going down (@thm:flt-going-down) some $\mathfrak{q}_0 \subseteq \mathfrak{q}_1$ would lie over $\mathfrak{p}_0$. This contradicts $\mathfrak{p}_0 \in Z$. So $\mathfrak{p}_1 \in Z$. A constructible set of a Noetherian scheme that is stable under specialization is closed (@exr:mph-specialization). So $f(X)$ is open.
:::

::: lean thm:flm-open
:::

The Noetherian hypothesis enters twice: in Chevalley's theorem and in the last step. For any base it is enough that $f$ is flat and locally of finite presentation [@grothendieck1965, Théorème 2.4.6]. We do not prove this.

::: example ex:flm-open (Open and not open)
1. Let $k = \mathbb{R}$ and let $f$ be $(x, y) \mapsto xy$. Here you can see the theorem in the real points too. The open disc of radius $r$ around the origin has the open image $\{ t : \lvert t \rvert < r^2/2 \}$ (@fig:flm-open).
2. The chart $(x, u) \mapsto (x, xu)$ of the blow-up is not flat. The image of $\mathbb{A}^2_k$ consists of the origin and the points outside the line $x = 0$. It contains the origin, but no open neighbourhood of it.
3. The morphism $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ is flat, and its image $\{(0)\}$ is not open. It is not of finite type.
:::

Real pictures can mislead. The morphism $x \mapsto x^2$ of the line over $\mathbb{R}$ is flat and open, but the image of the real points is the half line $t \ge 0$. The points with $t < 0$ are images of points with the residue field $\mathbb{C}$.

::: figure fig:flm-open {fig=g13-flm-open width=0.95}
Left: the map $(x, y) \mapsto xy$ sends an open disc onto an open interval. Right: the map $(x, u) \mapsto (x, xu)$ sends the open square $\lvert x \rvert, \lvert u \rvert < 1$ onto two open triangles and their common corner. This image is not open.
:::

::: check chk:flm-generic
1. Find an $a \neq 0$ for the $\mathbb{Z}$-module $\mathbb{Z}[x]/(6x^2 - 6x)$ as in @thm:flm-generic-freeness. What is the rank?
2. Let $M = \mathbb{Q}$ over $A = \mathbb{Z}$. Is $M_a$ free for some $a \neq 0$? Which hypothesis of the theorem is missing?
3. Show that a flat morphism that is locally of finite type and also closed, with $S$ connected and locally Noetherian and $X \neq \varnothing$, is surjective.
4. Is $\operatorname{Spec}\mathbb{Z}[x]/(x^2 + 1) \to \operatorname{Spec}\mathbb{Z}$ open?
:::
