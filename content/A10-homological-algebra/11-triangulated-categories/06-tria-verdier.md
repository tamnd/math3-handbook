---
title: The quotient of Verdier
---

## Subcategories

::: definition def:tria-thick (Triangulated and thick subcategories)
A *triangulated subcategory* $\mathcal{N}$ of a triangulated category $\mathcal{T}$ is a full subcategory that contains $0$ and is closed under isomorphisms and under the shifts $[1]$ and $[-1]$. If it contains the first two objects of a distinguished triangle, it also contains the third one. It is a **thick subcategory** if it also contains $X$ and $Y$ whenever it contains $X \oplus Y$.
:::

::: lean def:tria-thick
:::

By TR2 it then contains all three objects of a distinguished triangle if it contains any two of them. For an abelian category $\mathcal{A}$ the acyclic complexes form a thick subcategory of $\mathsf{K}(\mathcal{A})$. More generally, @exr:tria-kernel does this for each homological functor.

We want to make the objects of $\mathcal{N}$ zero. Then the morphisms with a third object in $\mathcal{N}$ must become isomorphisms, by @prop:tria-five. Let $S_{\mathcal{N}}$ be the class of the morphisms $s\colon X \to Y$ that have a distinguished triangle $X \xrightarrow{s} Y \to N \to X[1]$ with $N \in \mathcal{N}$. For the acyclic complexes $S_{\mathcal{N}}$ is the class of the quasi-isomorphisms (@cor:lexh-cone-qis).

::: theorem thm:tria-verdier-quotient (Verdier quotient) {lean="none: this library has not stated the quotient category and its universal property yet"}
Let $\mathcal{N}$ be a triangulated subcategory of $\mathcal{T}$.

1. $S_{\mathcal{N}}$ admits a calculus of fractions.
2. Let $\mathcal{T}/\mathcal{N} = \mathcal{T}[S_{\mathcal{N}}^{-1}]$, and call a triangle of $\mathcal{T}/\mathcal{N}$ distinguished if it is isomorphic to the image under $Q$ of a distinguished triangle of $\mathcal{T}$. Then $\mathcal{T}/\mathcal{N}$ is a triangulated category, and $Q$ is a triangulated functor.
3. We have $Q(N) = 0$ for $N \in \mathcal{N}$. Each triangulated functor $F$ on $\mathcal{T}$ with $F(N) = 0$ for all $N \in \mathcal{N}$ is $\bar{F}Q$ for exactly one functor $\bar{F}$, and $\bar{F}$ is triangulated.
:::

The category $\mathcal{T}/\mathcal{N}$ is the **Verdier quotient** (@fig:tria-quotient).

::: figure fig:tria-quotient {fig=a10-tria-quotient width=0.9}
A triangulated category and its quotient by $\mathcal{N}$. The objects of $\mathcal{N}$ become $0$. A morphism $s$ with its third object in $\mathcal{N}$ becomes an isomorphism, so $X$ and $X'$ become isomorphic.
:::

::: proof
*Part 1.* F1: The third object of $1_X$ is $0$. If $u$ and $v$ are in $S_{\mathcal{N}}$, then in TR4 the third objects of $u$ and $v$ are in $\mathcal{N}$. So the third object of $vu$ is too, and $vu \in S_{\mathcal{N}}$.

F2: Let $f\colon X \to Y$, and let $Y' \xrightarrow{s} Y \xrightarrow{e} N \to Y'[1]$ be distinguished with $N \in \mathcal{N}$. By TR1 and TR2 there is a distinguished triangle $X' \xrightarrow{t} X \xrightarrow{ef} N \to X'[1]$. So $t \in S_{\mathcal{N}}$. By TR2 and TR3 the morphisms $f$ and $1_N$ extend to a morphism of these triangles. Its first part $f'\colon X' \to Y'$ satisfies $sf' = ft$.

F3: Let $s\colon Y \to Y'$ be in $S_{\mathcal{N}}$ and $h = f - g$ with $sh = 0$. In a distinguished triangle $N \xrightarrow{n} Y \xrightarrow{s} Y' \to N[1]$ with $N \in \mathcal{N}$ we have $h = ne$ for some $e\colon X \to N$, by @prop:tria-long-exact. Take a distinguished triangle $X' \xrightarrow{t} X \xrightarrow{e} N \to X'[1]$. Then $t \in S_{\mathcal{N}}$ and $ht = net = 0$.

*Part 2.* The shift maps $S_{\mathcal{N}}$ to itself, so it extends to $\mathcal{T}/\mathcal{N}$, which is additive by @thm:tria-fractions.

TR1 and TR2: A morphism $Q(f)Q(s)^{-1}$ is isomorphic to $Q(f)$, and $f$ has a distinguished triangle in $\mathcal{T}$. The other parts of TR1, and TR2, hold because they hold in $\mathcal{T}$.

*A long exact sequence.* We show that $\operatorname{Hom}_{\mathcal{T}/\mathcal{N}}(W, -)$ is exact at $Y$ for the image of a distinguished triangle $(u, v, w)$ of $\mathcal{T}$. Let $Q(b)Q(s)^{-1}\colon W \to Y$ have the composite $0$ with $Q(v)$. Then $Q(vb) = 0$, so $vbt = 0$ for some $t \in S_{\mathcal{N}}$, and $bt = ua$ for some $a$. So $Q(b)Q(s)^{-1} = Q(u)\,Q(a)Q(st)^{-1}$. Since TR2 holds, @eq:tria-hom-out is exact in $\mathcal{T}/\mathcal{N}$. So part 1 of @prop:tria-five holds there, with the same proof.

TR3: Let $(u, v, w)$ and $(u', v', w')$ be distinguished in $\mathcal{T}$, and let $\alpha\colon X \to X'$ and $\beta\colon Y \to Y'$ be morphisms of $\mathcal{T}/\mathcal{N}$ with $\beta Q(u) = Q(u')\alpha$. Write $\beta = Q(b)Q(t)^{-1}$ with $t\colon Y_1 \to Y$. By F2 for $u$ and $t$, and by F2 again for a common denominator with $\alpha$, there are $s\colon X_1 \to X$ in $S_{\mathcal{N}}$, $a\colon X_1 \to X'$ and $u_1\colon X_1 \to Y_1$ with
$$ \alpha = Q(a)Q(s)^{-1}, \qquad tu_1 = us . $$
Then $Q(bu_1) = \beta Q(us) = Q(u')\alpha Q(s) = Q(u'a)$. By part 2 of @thm:tria-fractions we can replace $X_1$ by a source of a morphism in $S_{\mathcal{N}}$ such that $bu_1 = u'a$ holds in $\mathcal{T}$. Take a distinguished triangle $X_1 \xrightarrow{u_1} Y_1 \to Z_1 \to X_1[1]$ of $\mathcal{T}$. By TR3 in $\mathcal{T}$ the pairs $(s, t)$ and $(a, b)$ extend to morphisms of triangles, with third parts $c\colon Z_1 \to Z$ and $c'\colon Z_1 \to Z'$. As $Q(s)$ and $Q(t)$ are isomorphisms, so is $Q(c)$. The morphism $Q(c')Q(c)^{-1}$ is the third part that we need.

TR4: Let $\alpha\colon X \to Y$ and $\beta\colon Y \to Z$ be morphisms of $\mathcal{T}/\mathcal{N}$. Write $\beta = Q(v)Q(t)^{-1}$ with $t\colon Y_1 \to Y$, and $Q(t)^{-1}\alpha = Q(u)Q(s)^{-1}$ with $s\colon X_1 \to X$ and $u\colon X_1 \to Y_1$. So the pair $\alpha$, $\beta$ is isomorphic to the pair $Q(u)$, $Q(v)$. By TR3 and part 1 of @prop:tria-five the three given triangles are isomorphic to the images of triangles of $u$, $v$ and $vu$. The image of an octahedron of $\mathcal{T}$ gives $f$ and $g$.

*Part 3.* The morphism $N \to 0$ is in $S_{\mathcal{N}}$, so $Q(N) = 0$. If $s \in S_{\mathcal{N}}$, then $F(s)$ is an isomorphism by @prop:tria-five. So $\bar{F}$ exists and is unique by @thm:tria-fractions. It is triangulated, because each distinguished triangle of $\mathcal{T}/\mathcal{N}$ comes from $\mathcal{T}$.
:::

## What becomes zero

::: proposition prop:tria-verdier-kernel (The kernel of the quotient) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{N}$ be a triangulated subcategory of $\mathcal{T}$. Then $Q(X) = 0$ exactly when $X$ is a direct summand of an object of $\mathcal{N}$. If $\mathcal{N}$ is thick, then $Q(X) = 0$ exactly when $X \in \mathcal{N}$.
:::

::: proof
If $X \oplus Y \in \mathcal{N}$, then $Q(X) \oplus Q(Y) = 0$, so $Q(X) = 0$. Conversely, let $Q(1_X) = 0$. By @thm:tria-fractions some $t\colon X' \to X$ in $S_{\mathcal{N}}$ is $0$. The triangle of $0\colon X' \to X$ has the third object $X \oplus X'[1]$ (@exr:tria-sum). So $X \oplus X'[1] \in \mathcal{N}$.
:::

::: example ex:tria-rational (Finite cohomology becomes zero)
Let $\mathcal{T}$ be the category of @ex:tria-k0, and let $\mathcal{N}$ consist of the complexes with finite cohomology groups. It is thick. Each $n \neq 0$ in $\mathbb{Z} = \operatorname{Hom}(\mathbb{Z}, \mathbb{Z})$ is in $S_{\mathcal{N}}$, since the cone $P_n$ has the cohomology $\mathbb{Z}/n$. We claim that $\operatorname{Hom}_{\mathcal{T}/\mathcal{N}}(\mathbb{Z}, \mathbb{Z}) = \mathbb{Q}$.

Let $\mathbb{Z} \xleftarrow{s} A \xrightarrow{f} \mathbb{Z}$ be a roof. Then $H^0(s)$ has a finite cokernel, so some class in $H^0(A) = \operatorname{Hom}(\mathbb{Z}, A)$ goes to an integer $n \neq 0$. We restrict the roof along this $\mathbb{Z} \to A$ and get the roof $(n, m)$ of integers. Two such roofs $(n, m)$ and $(n', m')$ are equivalent exactly when $m/n = m'/n'$.
:::

::: example ex:tria-roof (A roof that is not a morphism)
Let $\mathcal{N}$ be the acyclic complexes in $\mathsf{K}(\mathsf{Ab})$. The complex $P$ of @ex:tria-opening has a quasi-isomorphism $s\colon P \to \mathbb{Z}/2$ and the morphism $\pi\colon P \to \mathbb{Z}[1]$. So there is a roof
$$ \mathbb{Z}/2 \xleftarrow{\ s\ } P \xrightarrow{\ \pi\ } \mathbb{Z}[1] . $$ {#eq:tria-roof-z2}
It is not $Q(f)$ for any $f$. The only morphism $\mathbb{Z}/2 \to \mathbb{Z}[1]$ in $\mathsf{K}(\mathsf{Ab})$ is $0$, because the two complexes have no common degree. If the roof is $0$, then $Q(\pi) = 0$, and $\pi t = 0$ for a quasi-isomorphism $t\colon A \to P$. Since $P$ is a bounded complex of projective groups, @cor:resl-complex-projective gives an $r\colon P \to A$ with $tr = 1$. Then $\pi = \pi t r = 0$, but $\pi \neq 0$ by @ex:tria-opening.
:::

The roof @eq:tria-roof-z2 is new, and it is the extension $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ in another form. Chapter 12 studies $\mathsf{K}(\mathcal{A})$ modulo the acyclic complexes, which is the derived category.

::: check chk:tria-verdier
1. What is $\mathcal{T}/\mathcal{N}$ for $\mathcal{N} = 0$ and for $\mathcal{N} = \mathcal{T}$?
2. Let $N \in \mathcal{N}$. Why is $Q(X) \cong Q(X \oplus N)$?
3. In @ex:tria-rational, what are the images of $\mathbb{Z}$ and of $P_6$ in $\mathcal{T}/\mathcal{N}$?
:::
