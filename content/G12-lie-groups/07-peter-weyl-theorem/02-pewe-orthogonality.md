---
title: Matrix coefficients
---

In this chapter a compact group is a compact [[metric-space|metric space]] $G$ with a group structure such that product and inverse are continuous. So it is a compact [[topological-group|topological group]] whose topology comes from a metric.

- A compact Lie group is a compact group, because by Whitney's theorem it is a submanifold of some $\mathbb{R}^N$ and takes its distance from there (@prop:pou-compact-embedding).
- A closed subgroup of a compact group is a compact group.
- The product of countably infinitely many circles, with the metric $\sum_i 2^{-i}|z_i - w_i|$, and the $p$-adic integers $\mathbb{Z}_p$ are compact groups, and they are not Lie groups (@ex:gexp-small-subgroups).

Such a group has a left Haar measure. For a Lie group this is @thm:lhaa-haar. For the other compact groups we take existence and uniqueness from @thm:rmk-haar, which N6 states without proof. We scale the measure to the total mass $1$, call it $\mu_G$, and write $dg$ for it. So $\int_G f \, dg$ is the mean of $f$. Finitely many translates of a nonempty open set cover $G$, so such a set has a positive measure.

This measure does not change under $g \mapsto ga$ or $g \mapsto g^{-1}$. For $a \in G$ the measure $A \mapsto \mu_G(Aa)$ is left-invariant of total mass $1$, so it is $\mu_G$ by the uniqueness. Therefore $A \mapsto \mu_G(A^{-1})$ is left-invariant too, and it is $\mu_G$ for the same reason.

A representation of $G$ on $V$ is a continuous homomorphism $\rho \colon G \to GL(V)$, as in @def:sutw-representation. Here $V$ is a complex vector space of finite dimension $d_V > 0$. We write $gv$ for $\rho(g)v$. A linear map $S \colon V \to V'$ between two representations is a $G$-map if $S(gv) = gS(v)$, and $V \cong V'$ means that there is a bijective $G$-map. The mean of a scalar product over $G$ is an invariant scalar product, by the proof of @thm:lhaa-averaging, which uses only $\mu_G$. So we always choose an invariant [[inner-product|scalar product]] on $V$, linear in the second place. As in @cor:lhaa-complete-reducibility, $V$ is an orthogonal sum of irreducible representations.

We need [[schur-lemma|Schur's lemma]], with the proof of @prop:sutw-schur. Let $V$ and $V'$ be irreducible, and let $S \colon V \to V'$ be a $G$-map. Kernel and image of $S$ are invariant, so $S = 0$ or $S$ is bijective. If $V = V'$, then $S$ has an eigenvalue $c$. The map $S - cI$ is a $G$-map with a kernel $\ne \{0\}$, so $S = cI$.

## Entries as functions

::: definition def:pewe-matrix-coefficient (Matrix coefficient)
Let $V$ be a representation of a compact group $G$ with an invariant scalar product. For $v, w \in V$ the function
$$ \varphi_{v,w} \colon G \to \mathbb{C} , \qquad \varphi_{v,w}(g) = \langle v, gw \rangle $$ {#eq:pewe-coefficient}
is a **matrix coefficient of a representation**, namely of $V$. The span of all $\varphi_{v,w}$ with $v, w \in V$ is $\mathcal{M}(V) \subseteq C(G)$. A sum of matrix coefficients of finitely many representations is a **representative function**, and $\mathcal{R}(G)$ is the set of all of them.
:::

::: lean def:pewe-matrix-coefficient
:::

If $e_1, \dots, e_d$ is an orthonormal basis of $V$, then $\varphi_{e_i, e_j}(g) = \langle e_i, ge_j \rangle$ is the entry $(i, j)$ of the matrix of $g$. These $d^2$ entries span $\mathcal{M}(V)$. Equally $\mathcal{M}(V)$ is the span of the functions $g \mapsto \ell(gw)$ with linear forms $\ell$. So it does not depend on the scalar product, and $\mathcal{M}(V) = \mathcal{M}(V')$ if $V \cong V'$.

::: proposition prop:pewe-algebra (The representative functions) {lean="none: this library has matrix coefficients, but not the algebra that they span"}
$\mathcal{R}(G)$ is an algebra of continuous functions. It contains the constants, and with $f$ it contains $\bar f$, $f(ag)$ and $f(ga)$ for $a \in G$, and $f(g^{-1})$. Each $f \in \mathcal{R}(G)$ is one matrix coefficient $\langle v, gw \rangle$ of one representation.
:::

::: proof
The last claim comes first: $\sum_i \langle v_i, gw_i \rangle$ is the coefficient of $(v_i)$ and $(w_i)$ in the orthogonal sum of the representations. Products are coefficients of the [[tensor-product|tensor product]], $\langle v, gw \rangle\langle v', gw' \rangle = \langle v \otimes v', g(w \otimes w') \rangle$. The trivial representation $\mathbb{C}$ gives the constants. In an orthonormal basis let $g$ act on $\mathbb{C}^d$ by the conjugate matrix $\bar g$. This is the conjugate representation $\overline V$, and its entries are the conjugates of those of $V$. Next, $\langle v, agw \rangle = \langle a^{-1}v, gw \rangle$ and $\langle v, gaw \rangle = \langle v, g(aw) \rangle$. At last $\langle v, g^{-1}w \rangle = \langle gv, w \rangle = \overline{\langle w, gv \rangle}$.
:::

::: example ex:pewe-circle-coefficients (The circle)
$S^1$ is abelian, so by Schur's lemma each $g$ acts on an irreducible $V$ by a scalar, and $d_V = 1$. By @thm:gexp-continuous-smooth the continuous homomorphisms $S^1 \to GL(1, \mathbb{C})$ are smooth. They lift to $t \mapsto e^{ct}$, and $e^{2\pi c} = 1$ gives $c = im$ with $m \in \mathbb{Z}$. So the irreducible representations are $z \mapsto z^m$. The representative functions are the trigonometric polynomials $\sum_{|m| \le N} c_me^{imt}$.
:::

## Orthogonality

We use the scalar product $\langle f, h \rangle = \int_G \overline{f(g)}\,h(g) \, dg$ on $L^2(G)$, with the norm $\lVert f \rVert$. The maximum norm of a continuous function is $\lVert f \rVert_\infty$, and $\lVert f \rVert \le \lVert f \rVert_\infty$.

::: theorem thm:pewe-orthogonality (Orthogonality of matrix coefficients) {lean="none: this library has matrix coefficients, but not their orthogonality"}
Let $V$ and $V'$ be irreducible representations of a compact group $G$.

1. If $V \not\cong V'$, then $\mathcal{M}(V)$ and $\mathcal{M}(V')$ are orthogonal in $L^2(G)$.
2. For $v, w, v', w' \in V$
$$ \int_G \overline{\langle v, gw \rangle} \, \langle v', gw' \rangle \, dg = \frac{\langle v', v \rangle\langle w, w' \rangle}{d_V} . $$ {#eq:pewe-orthogonality}
:::

::: proof
Let $v, w \in V$ and $v', w' \in V'$. The linear map $A \colon V \to V'$, $Ax = \langle w, x \rangle w'$, has the mean
$$ \tilde A = \int_G gAg^{-1} \, dg , \qquad gAg^{-1}x = \langle w, g^{-1}x \rangle \, gw' = \langle gw, x \rangle \, gw' . $$ {#eq:pewe-mean-map}
The left invariance gives $a\tilde Aa^{-1} = \tilde A$ for $a \in G$, so $\tilde A$ is a $G$-map. As $\langle gw, v \rangle = \overline{\langle v, gw \rangle}$, the integral in @eq:pewe-orthogonality is $\langle v', \tilde Av \rangle$. If $V \not\cong V'$, then $\tilde A = 0$. If $V = V'$, then $\tilde A = cI$. The trace gives $c \, d_V = \operatorname{tr} A = \langle w, w' \rangle$. So the integral is $c\langle v', v \rangle$, as claimed.
:::

So for an orthonormal basis $e_i$ of $V$ the $d_V^2$ functions $\sqrt{d_V} \, \langle e_i, ge_j \rangle$ are orthonormal, and $\dim\mathcal{M}(V) = d_V^2$. A single entry has the mean square $1/d_V$, as it must be: the $d_V$ entries of a column have absolute squares with the sum $1$.

::: example ex:pewe-su2-entries (Entries of $SU(2)$)
Let $SU(2)$ act on $\mathbb{C}^2$, with $g = \begin{pmatrix} a & b \\ -\bar b & \bar a \end{pmatrix}$ and $|a|^2 + |b|^2 = 1$. The theorem says that $a$, $b$, $\bar a$ and $\bar b$ are pairwise orthogonal, and that the mean of $|a|^2$ is $\frac12$.
:::

## Characters

The character of $V$ is $\chi_V(g) = \operatorname{tr}(g|_V) = \sum_i \langle e_i, ge_i \rangle$, as in @def:sutw-character. It is a class function, which means that $\chi_V(xgx^{-1}) = \chi_V(g)$, and $\chi_V(e) = d_V$. We have $\chi_{V \oplus V'} = \chi_V + \chi_{V'}$, $\chi_{V \otimes V'} = \chi_V\chi_{V'}$ and $\chi_V(g^{-1}) = \overline{\chi_V(g)}$, the character of $\overline V$. Let $V^G$ be the space of the vectors that $G$ fixes.

Let $\widehat G$ be the set of the isomorphism classes of the irreducible representations of $G$. We choose one representation from each class. A sum over $V \in \widehat G$ is a sum over these.

::: corollary cor:pewe-characters (Characters) {lean="none: Mathlib has the orthogonality of characters only for finite groups"}
Let $G$ be a compact group.

1. $\langle \chi_V, \chi_{V'} \rangle$ is $1$ for $V = V'$ and $0$ for $V \ne V'$ in $\widehat G$.
2. A representation $U$ of $G$ is the sum of $m_V = \langle \chi_V, \chi_U \rangle$ copies of $V$, over all $V \in \widehat G$. In particular $\dim U^G = \int_G \chi_U \, dg$.
3. Two representations with the same character are isomorphic.
4. $\int_G |\chi_U|^2 \, dg = \sum_V m_V^2$. So $U$ is irreducible exactly if this mean is $1$.
:::

::: proof
1\. By @eq:pewe-orthogonality $\langle \chi_V, \chi_V \rangle = \sum_{i,j} |\langle e_j, e_i \rangle|^2/d_V = 1$, and the other case is part 1 of the theorem.

2\. Write $U$ as a sum of irreducible representations, and let $m_V$ be the number of those that are isomorphic to $V$. Then $\chi_U = \sum_V m_V\chi_V$, and part 1 gives $m_V$. For the trivial representation $V = \mathbb{C}$ the number $m_V$ is $\dim U^G$, since a nontrivial irreducible representation has no fixed vector except $0$.

3\. The numbers $m_V$ depend only on $\chi_U$.

4\. This follows from $\chi_U = \sum_V m_V\chi_V$ and part 1. A sum of squares of whole numbers is $1$ only if one of them is $1$ and the others are $0$.
:::

::: example ex:pewe-adjoint (The adjoint representation of $SU(2)$)
$SU(2)$ acts on the complexification $\mathfrak{sl}(2, \mathbb{C})$ of its Lie algebra. Through $SU(2) \to SO(3)$ this is the action of $SO(3)$ on $\mathbb{C}^3$, so $\chi(g) = \operatorname{tr} g$ is real. By @ex:lhaa-trace the mean of $\chi^2$ is $1$. So the adjoint representation is irreducible.
:::

::: pitfall pit:pewe-irreducible
Over the real numbers part 4 is false. The group $SO(2)$ acts on $\mathbb{R}^2$ without an invariant line, but the mean of $(2\cos t)^2$ is $2$. Over $\mathbb{C}$ the space is a sum of two lines, with the characters $e^{it}$ and $e^{-it}$.
:::

From Chapter 6 we use the list for the rotation groups. By @thm:sutw-irreducible $SU(2)$ has, for each $m \ge 0$, one irreducible representation $V_m$ of dimension $m + 1$, and no others. It consists of the homogeneous polynomials of degree $m$, so $-I$ acts on it by $(-1)^m$. So $\widehat{SO(3)}$ consists of the $V_{2l}$ with $l \ge 0$, of dimension $2l + 1$. A turn by $\theta$ has there the character
$$ \chi_{2l}(\theta) = 1 + 2\cos\theta + \dots + 2\cos l\theta = \frac{\sin(2l + 1)\frac\theta2}{\sin\frac\theta2} . $$ {#eq:pewe-chi}

::: check chk:pewe-orthogonality
1. Let $G$ be abelian and compact. What does @thm:pewe-orthogonality say?
2. Why is $\int_G \varphi \, dg = 0$ for each matrix coefficient of a nontrivial irreducible representation?
3. A representation $U$ has $\int_G |\chi_U|^2 \, dg = 3$. How many irreducible parts does it have, and are two of them isomorphic?
:::
