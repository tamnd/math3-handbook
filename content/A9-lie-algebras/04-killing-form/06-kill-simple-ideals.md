---
title: Simple ideals
---

A Lie algebra is simple when it is not abelian and has no ideals other than $0$ and itself (Chapter 1). Each simple algebra is semisimple (@ex:nsol-semisimple-examples). This section shows that the simple algebras are the building blocks of all semisimple ones. We keep $k \subseteq \mathbb{C}$.

## Splitting off an ideal

::: lemma lem:kill-split (An ideal and its orthogonal space)
Let $L$ be a semisimple Lie algebra and $I$ an ideal of $L$. For the Killing form, $L = I \oplus I^{\perp}$, and $[I, I^{\perp}] = 0$. Every ideal of $I$ is an ideal of $L$, and each of $I$ and $I^{\perp}$ is $0$ or semisimple.
:::

::: proof
By @prop:kill-perp-ideal, $I^{\perp}$ is an ideal, and so is $J = I \cap I^{\perp}$. For $x, y \in J$ we have $\kappa(x, y) = 0$, since $x \in I^{\perp}$ and $y \in I$. By @prop:kill-ideal-restriction, $\kappa_J = 0$, so $J$ is solvable by @cor:kill-solvable-killing. Since $\operatorname{Rad} L = 0$, $J = 0$. The form $\kappa$ is nondegenerate by @thm:kill-cartan-semisimple, so $\dim I + \dim I^{\perp} = \dim L$ (@exr:form-perp-dim). Hence $L = I \oplus I^{\perp}$. Also $[I, I^{\perp}] \subseteq I \cap I^{\perp} = 0$.

Let $U$ be an ideal of $I$. Then $[L, U] \subseteq [I, U] + [I^{\perp}, U] \subseteq U$, since $[I^{\perp}, U] \subseteq [I^{\perp}, I] = 0$. So $U$ is an ideal of $L$. In particular an abelian ideal of $I$ is an abelian ideal of $L$, and so it is $0$. By @prop:nsol-no-abelian, $I$ is $0$ or semisimple. The same holds for $I^{\perp}$, since $(I^{\perp})^{\perp} = I$ (@exr:form-perp-dim).
:::

::: theorem thm:kill-simple-ideals (The simple ideals of a semisimple algebra)
Let $L$ be a semisimple Lie algebra over $k \subseteq \mathbb{C}$. Then there are ideals $L_1, \dots, L_m$ of $L$, each of them a simple Lie algebra, with
$$ L = L_1 \oplus \dots \oplus L_m . $$
Every simple ideal of $L$ is one of the $L_i$. For $i \neq j$, $[L_i, L_j] = 0$ and $\kappa(L_i, L_j) = 0$.
:::

::: proof
*Existence.* We use induction on $\dim L$. Let $L_1$ be a nonzero ideal of $L$ of the least dimension. By @lem:kill-split every ideal of $L_1$ is an ideal of $L$, so $L_1$ has no ideals other than $0$ and $L_1$. It is not abelian, since $L$ has no nonzero abelian ideal. So $L_1$ is simple. If $L_1 = L$, we are done. Otherwise $L = L_1 \oplus L_1^{\perp}$ with $L_1^{\perp}$ semisimple and of smaller dimension. By induction $L_1^{\perp} = L_2 \oplus \dots \oplus L_m$ with simple ideals $L_i$ of $L_1^{\perp}$. They are ideals of $L$, by @lem:kill-split for the ideal $L_1^{\perp}$.

*Uniqueness.* Let $S$ be a simple ideal of $L$. Then $[S, L]$ is an ideal of $L$ inside $S$, and it contains $[S, S] \neq 0$. So $[S, L] = S$. Now $[S, L] = [S, L_1] + \dots + [S, L_m]$, so $[S, L_i] \neq 0$ for some $i$. The ideal $S \cap L_i$ contains $[S, L_i]$, so it is not $0$. It is an ideal in $S$ and in $L_i$, and both are simple. So $S = S \cap L_i = L_i$.

*The last claim.* For $i \neq j$, $[L_i, L_j] \subseteq L_i \cap L_j = 0$. So for $x \in L_i$ and $y \in L_j$ the map $\operatorname{ad} y$ sends $L$ into $L_j$, and $\operatorname{ad} x$ sends $L_j$ to $0$. Thus $\operatorname{ad} x \operatorname{ad} y = 0$, and $\kappa(x, y) = 0$.
:::

The decomposition is unique as a set of subspaces of $L$, not only up to isomorphism. This is different from vector spaces, where a plane is a direct sum of two lines in many ways.

The converse of the theorem also holds. Let $L = L_1 \oplus \dots \oplus L_m$ with $m \ge 1$ and simple ideals $L_i$. As in the last part of the proof, $\kappa(L_i, L_j) = 0$ for $i \neq j$. On $L_i$, $\kappa$ is the Killing form of $L_i$, which is nondegenerate, since a simple algebra is semisimple. So the matrix of $\kappa$ has invertible blocks on the diagonal and zeros elsewhere. Hence $\kappa$ is nondegenerate, and $L$ is semisimple.

## All ideals and all quotients

::: corollary cor:kill-ideals (Ideals, the derived algebra and quotients)
Let $L = L_1 \oplus \dots \oplus L_m$ be semisimple, with the simple ideals $L_i$.

1. Every ideal of $L$ is the sum of the $L_i$ that it contains. So $L$ has exactly $2^m$ ideals.
2. $L = [L, L]$.
3. For every ideal $I \neq L$, the quotient $L/I$ is semisimple, and it is isomorphic to $I^{\perp}$.
:::

::: proof
For part 1, an ideal $I$ is $0$ or semisimple by @lem:kill-split. If it is semisimple, it is the direct sum of its simple ideals by @thm:kill-simple-ideals. These are ideals of $L$ by @lem:kill-split, so each is one of the $L_i$. So $I$ is the sum of the $L_i$ that it contains. Different subsets of $\{1, \dots, m\}$ give different sums, since the sum of the $L_i$ is direct.

For part 2, $[L_i, L_i]$ is a nonzero ideal of the simple algebra $L_i$, so $[L_i, L_i] = L_i$. So $[L, L]$ contains every $L_i$.

For part 3, $L = I \oplus I^{\perp}$ by @lem:kill-split, so the quotient map $L \to L/I$ restricts to a bijective homomorphism $I^{\perp} \to L/I$. Since $I \neq L$, $I^{\perp} \neq 0$, and it is semisimple.
:::

Part 2 gives a test. An algebra with $[L, L] \neq L$ is not semisimple, which again excludes $\mathfrak{gl}_n$ and all solvable $L \neq 0$. The converse fails: the algebra $L$ of @ex:kill-affine has $[L, L] = L$.

::: example ex:kill-so4 (The two ideals of so_4)
Let $k = \mathbb{C}$. For $a \neq b$ put $M_{ab} = E_{ba} - E_{ab}$ in $\mathfrak{so}_4$, and
$$ P_1 = M_{23}, \quad P_2 = M_{31}, \quad P_3 = M_{12}, \qquad Q_1 = M_{14}, \quad Q_2 = M_{24}, \quad Q_3 = M_{34} . $$
For $(i, j, l)$ equal to $(1, 2, 3)$, $(2, 3, 1)$ or $(3, 1, 2)$, multiplication of the matrices gives
$$ [P_i, P_j] = P_l, \qquad [P_i, Q_j] = [Q_i, P_j] = Q_l, \qquad [Q_i, Q_j] = P_l, \qquad [P_i, Q_i] = 0 . $$
Put $X_i = \tfrac12(P_i + Q_i)$. Then $[P_i, X_j] = \tfrac12(P_l + Q_l) = X_l$ and $[Q_i, X_j] = \tfrac12(Q_l + P_l) = X_l$. In the same way $[P_j, X_i] = [Q_j, X_i] = -X_l$. So the span $I$ of $X_1, X_2, X_3$ is an ideal, with $[X_1, X_2] = X_3$, $[X_2, X_3] = X_1$ and $[X_3, X_1] = X_2$. This is the table of $\mathfrak{so}_3$, and over $\mathbb{C}$ it is $\mathfrak{sl}_2$ (Chapter 1, and again in @ex:kill-same-complexification).

The orthogonal space gives the other ideal without a guess. By @prop:kill-classical, $\kappa = 2\operatorname{tr}(xy)$, and the six matrices $P_i$, $Q_i$ are orthogonal to each other with $\kappa = -4$ on each. For $x = \sum_i (p_iP_i + q_iQ_i)$ we get $\kappa(x, X_i) = -2(p_i + q_i)$. So $x \in I^{\perp}$ exactly when $q_i = -p_i$ for all $i$, and $I^{\perp}$ is the span of the $Y_i = \tfrac12(P_i - Q_i)$ (@fig:kill-simple-ideals). The brackets above give $[Y_1, Y_2] = \tfrac14(P_3 - Q_3 - Q_3 + P_3) = Y_3$, and the cyclic rules in the same way. So $I^{\perp}$ is a second copy of $\mathfrak{sl}_2$, and
$$ \mathfrak{so}_4 = I \oplus I^{\perp} \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2 . $$
By @cor:kill-ideals the ideals of $\mathfrak{so}_4$ are $0$, $I$, $I^{\perp}$ and $\mathfrak{so}_4$.
:::

::: figure fig:kill-simple-ideals {fig=a9-kill-simple-ideals width=0.95}
The matrix of $\kappa$ on $\mathfrak{so}_4$ in the basis $X_1, X_2, X_3, Y_1, Y_2, Y_3$. It is diagonal with the six entries $-2$. The two shaded $3 \times 3$ blocks are the ideals $I$ and $I^{\perp}$, two copies of $\mathfrak{sl}_2$. At the right are the matrices of $2X_1$ and $2Y_1$.
:::

::: example ex:kill-gl-split (The general linear algebra)
The algebra $\mathfrak{gl}_n$ is not semisimple, but in characteristic $0$ it splits: $\mathfrak{gl}_n = \mathfrak{sl}_n \oplus kI$, since $x = (x - \frac{\operatorname{tr} x}{n}I) + \frac{\operatorname{tr} x}{n}I$. Both summands are ideals. The Killing form is $2n\operatorname{tr}(xy)$ on the first and $0$ on the second. Its radical is the center $kI$.
:::

::: check chk:kill-simple-ideals
1. A semisimple algebra $L$ has dimension $6$ and an ideal of dimension $3$. How many simple ideals does it have, and how many ideals? Use that no semisimple algebra has dimension $1$ or $2$.
2. Show that a semisimple algebra $L$ is simple when each of its nonzero ideals is $L$.
3. Let $\varphi \colon L \to K$ be a homomorphism from a simple Lie algebra $L$ to a solvable Lie algebra $K$. Show that $\varphi = 0$.
:::
