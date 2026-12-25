---
title: Ample line bundles
---

## Enough sections after a power

The sections of $\mathcal{O}(1)$ separate the points of $\mathbb{P}^n$, and each coherent sheaf has enough sections after a twist (@thm:qcoh-serre). Each of these two properties can be a definition for an arbitrary $\mathcal{L}$. The main theorem of this section says that they agree up to a power of $\mathcal{L}$.

::: definition def:lbd-ample (Very ample and ample) {lean="none: Mathlib has no ample sheaves"}
1. Let $X$ be a scheme over a ring $A$. An invertible sheaf $\mathcal{L}$ on $X$ is a **very ample invertible sheaf** relative to $A$ if there are an $N \geq 0$ and an immersion $i : X \to \mathbb{P}^N_A$ over $A$ with $\mathcal{L} \cong i^\ast\mathcal{O}(1)$.
2. Let $X$ be a Noetherian scheme. An invertible sheaf $\mathcal{L}$ on $X$ is an **ample invertible sheaf** if for each coherent sheaf $\mathcal{F}$ on $X$ there is an $n_0$ such that $\mathcal{F} \otimes \mathcal{L}^n$ is globally generated for all $n \geq n_0$.
:::

These are the definitions of Hartshorne. Grothendieck lets the immersion go into the bundle $\mathbb{P}(\mathcal{E})$ of a quasi-coherent sheaf $\mathcal{E}$. For a quasi-compact and separated $X$ he calls $\mathcal{L}$ ample if the affine sets among the $X_s$ with $s \in \Gamma(X, \mathcal{L}^n)$, $n \geq 1$, cover $X$ [@grothendieck1961a]. The Stacks project does the latter too, for quasi-compact $X$. On a Noetherian scheme this form of "ample" is equivalent to ours, and Step 1 of the proof below is one half of that.

"Very ample" depends on $A$, and "ample" does not. For the sheaf $\mathcal{O}$ on an affine Noetherian scheme each coherent sheaf is globally generated, so $\mathcal{O}$ is ample there. The same holds on an open subscheme $W$ of such a scheme, for example on the plane without the origin. A coherent sheaf on $W$ extends to a coherent sheaf by @prop:qcoh-extend-coherent, and its sections restrict.

::: lemma lem:lbd-ample-rules (Powers and closed subschemes) {lean="none: the statement uses ample sheaves, which Mathlib does not have"}
Let $X$ be Noetherian and $\mathcal{L}$ invertible on $X$.

1. For $m \geq 1$ the sheaf $\mathcal{L}$ is ample if and only if $\mathcal{L}^m$ is ample.
2. If $\mathcal{L}$ is ample and $j : Z \to X$ is a closed subscheme, then $j^\ast\mathcal{L}$ is ample.
:::

::: proof
1. If $\mathcal{L}$ is ample, then so is $\mathcal{L}^m$ by the definition. Let $\mathcal{L}^m$ be ample and $\mathcal{F}$ coherent. Apply the definition for $\mathcal{L}^m$ to the $m$ sheaves $\mathcal{F} \otimes \mathcal{L}^r$ with $0 \leq r < m$, and take the maximum of the $m$ bounds. Each $n$ is $qm + r$.
2. Let $\mathcal{G}$ be coherent on $Z$. Then $j_\ast\mathcal{G}$ is coherent. If $j_\ast\mathcal{G} \otimes \mathcal{L}^n$ is globally generated, then so is its pullback $\mathcal{G} \otimes (j^\ast\mathcal{L})^n$, because $j^\ast j_\ast\mathcal{G} = \mathcal{G}$.
:::

::: theorem thm:lbd-ample (Ample means that a power is very ample) {lean="none: the statement uses ample sheaves, which Mathlib does not have"}
Let $A$ be a Noetherian ring, $X$ a scheme of finite type over $A$, and $\mathcal{L}$ invertible on $X$. Then $\mathcal{L}$ is ample if and only if $\mathcal{L}^m$ is very ample relative to $A$ for some $m \geq 1$.
:::

::: proof
The scheme $X$ is Noetherian (@prop:mph-finite-type-permanence).

*If $\mathcal{L}^m$ is very ample.* By the lemma we may take $m = 1$. So $\mathcal{L} = i^\ast\mathcal{O}(1)$ for a closed immersion $i : X \to W$ into an open subscheme $W$ of $P = \mathbb{P}^N_A$. Let $\mathcal{F}$ be coherent on $X$. The sheaf $i_\ast\mathcal{F}$ is coherent on $W$. By @prop:qcoh-extend-coherent there is a coherent sheaf $\mathcal{G}$ on $P$ with $\mathcal{G}|_W \cong i_\ast\mathcal{F}$. By @thm:qcoh-serre for $P$ itself the sheaf $\mathcal{G}(n)$ is globally generated for all large $n$. Then so is its pullback to $X$, which is $i^\ast i_\ast\mathcal{F} \otimes \mathcal{L}^n = \mathcal{F} \otimes \mathcal{L}^n$.

*If $\mathcal{L}$ is ample. Step 1: each $x \in X$ has an $n \geq 1$ and an $s \in \Gamma(X, \mathcal{L}^n)$ such that $X_s$ is affine and contains $x$.* Let $U$ be an affine open neighbourhood of $x$ on which $\mathcal{L}$ has a basis $e$. Let $\mathcal{I}$ be the ideal sheaf of a closed subscheme with the points $X \setminus U$. It is coherent. So $\mathcal{I} \otimes \mathcal{L}^n$ is globally generated for some $n \geq 1$. Its stalk at $x$ is $\mathcal{L}^n_x$, so it has a global section $s$ that generates $\mathcal{L}^n_x$. As a section of $\mathcal{L}^n$ it satisfies $x \in X_s$. At a point $y \notin U$ we have $\mathcal{I}_y \subseteq \mathfrak{m}_y$, so $s$ does not generate $\mathcal{L}^n_y$. Hence $X_s \subseteq U$. With $s|_U = ae^n$ we get $X_s = D(a)$, an affine set.

*Step 2: an immersion.* The space $X$ is quasi-compact. So finitely many such sets $X_{s_1}, \dots, X_{s_r}$ cover it. Replace the $s_i$ by powers, which does not change the sets $X_{s_i}$. Then all $s_i$ are sections of one $\mathcal{L}^n$. The ring $B_i = \Gamma(X_{s_i}, \mathcal{O}_X)$ is generated over $A$ by finitely many elements $b_{ij}$. By @lem:qcoh-extend there is an $e \geq 1$ such that each $b_{ij}s_i^e$ is the restriction of a section $t_{ij} \in \Gamma(X, \mathcal{L}^{ne})$, with one $e$ for all $i$ and $j$, because a larger $e$ works too. The sections $s_i^e$ generate $\mathcal{L}^{ne}$, so the $s_i^e$ and the $t_{ij}$ together give a morphism $\varphi : X \to \mathbb{P}^N_A$ (@thm:lbd-maps). Let $V_i \subseteq \mathbb{P}^N_A$ be the standard affine set of the coordinate that belongs to $s_i^e$. Then $\varphi^{-1}(V_i) = X_{s_i}$. The ring homomorphism $\mathcal{O}(V_i) \to B_i$ has the values $t_{ij}/s_i^e = b_{ij}$, so it is onto. Therefore $X_{s_i} \to V_i$ is a closed immersion for each $i$, and $\varphi$ is a closed immersion into the open set $V_1 \cup \dots \cup V_r$. So $\varphi$ is an immersion with $\varphi^\ast\mathcal{O}(1) \cong \mathcal{L}^{ne}$.
:::

In Step 2 the image can miss a part of $\mathbb{P}^N_A$ outside the $V_i$. So in general the immersion is not closed. If $X$ is proper over $A$ and has an ample sheaf, then $X$ is quasi-projective and proper. So it is projective over $A$ (@prop:prj-quasi-proper).

## Which line bundles are ample

::: example ex:lbd-ample-pn (Projective space and the quadric)
Let $k$ be a field and $n \geq 1$. The sheaf $\mathcal{O}(d)$ on $\mathbb{P}^n_k$ is ample if and only if $d > 0$. For $d > 0$ this is the theorem, since $\mathcal{O}(1)$ is very ample, and the lemma. For $d \leq 0$ no sheaf $\mathcal{O}(-1) \otimes \mathcal{O}(d)^m$ with $m \geq 0$ is globally generated.

On $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ with the projections $p$ and $q$ let $\mathcal{O}(a, b) = p^\ast\mathcal{O}(a) \otimes q^\ast\mathcal{O}(b)$. The sheaf $\mathcal{O}(1, 1)$ is the pullback of $\mathcal{O}(1)$ under the Segre embedding (@prop:prj-segre). So it is very ample. The sheaf $\mathcal{O}(1, 0) = p^\ast\mathcal{O}(1)$ is globally generated and gives the morphism $p$. It is not ample: its restriction to a fibre $\{x\} \times \mathbb{P}^1_k$ of $p$ over a rational point is $\mathcal{O}$, which is not ample on $\mathbb{P}^1_k$. In @exr:lbd-ample-quadric you find all ample $\mathcal{O}(a, b)$, as in @fig:lbd-ample.
:::

::: figure fig:lbd-ample {fig=g13-lbd-ample width=0.8}
The sheaves $\mathcal{O}(a, b)$ on $\mathbb{P}^1 \times \mathbb{P}^1$ as points $(a, b)$ of a lattice. The ample ones have $a, b > 0$, and they form the open quadrant. The other globally generated ones are on its boundary. The rest are not globally generated. The three marked sheaves are those of the example, where $\mathcal{O}(1, 0)$ gives the projection $p$ and $\mathcal{O}(0, 1)$ gives $q$.
:::

::: example ex:lbd-ample-elliptic (Ample, but not very ample)
Let $k$ be a field with $\operatorname{char} k \neq 2$, and let $E \subset \mathbb{P}^2_k$ be the cubic $y^2z = x^3 - xz^2$ with the point $Q = (0 : 1 : 0)$. The polynomial $x^3 - x$ has no multiple factor. So the part $z \neq 0$ of $E$ is integral and normal (@exr:mph-normal-double-cover). Near $Q$ put $y = 1$. Then $z(1 + xz) = x^3$, so $x$ generates the maximal ideal at $Q$ and $v_Q(z) = 3$. Hence $E$ is integral and normal. The line $z = 0$ meets $E$ only in $Q$. So $\mathcal{O}(1)|_E \cong \mathcal{O}_E(3Q)$, and $\mathcal{O}_E(Q)$ is ample.

It is not globally generated. A section is a function $g$ that is regular outside $Q$ with $v_Q(g) \geq -1$. So $g = a(x) + b(x)y$ with polynomials $a$ and $b$, where now $x$ and $y$ are the coordinates for $z = 1$. They have the orders $-2$ and $-3$ at $Q$. The orders of $a(x)$ and $b(x)y$ are even and odd, so they do not cancel. The order $-1$ does not occur. Hence $g$ is constant, and $Q$ is a base point of $\mathcal{O}_E(Q)$. In particular $\mathcal{O}_E(Q)$ is not very ample.
:::

::: check chk:lbd-ample
1. Let $X$ be a scheme of finite type over a field. Show that $\mathcal{O}_X$ is ample if $X$ is affine. Is $\mathcal{O}_X$ then very ample relative to $k$?
2. Let $\mathcal{L}$ be ample and $\mathcal{M}$ invertible on a Noetherian scheme. Show that $\mathcal{L}^n \otimes \mathcal{M}$ is globally generated for all large $n$, and conclude that $\mathcal{M}$ is a quotient of two globally generated invertible sheaves.
3. In the proof of the theorem, where is it used that $X$ is of finite type over $A$?
4. For which $d$ is $\mathcal{O}(d)$ on $\mathbb{P}^0_k$ ample?
:::
