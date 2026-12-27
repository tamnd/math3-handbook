---
title: Closed operators and one lemma
---

The operator $\bar\partial$ is not defined on all of $L^2$, and it is not bounded. In this section we collect what we need about such operators between Hilbert spaces. Then we prove the lemma that turns an inequality into a solution.

## Domains and adjoints

All Hilbert spaces in this chapter are complex. We write $(g, f)$ for the inner product of a Hilbert space of functions or forms. It is linear in the second place $f$ and conjugate linear in $g$, as in N7. The product $\langle z, w \rangle$ of points of $\mathbb{C}^n$ is linear in the first place, as in Chapter 1.

Let $H_1$ and $H_2$ be Hilbert spaces. An operator $T \colon H_1 \to H_2$ now means a linear map $T \colon \operatorname{dom} T \to H_2$ on a subspace $\operatorname{dom} T \subseteq H_1$. It is *densely defined* if $\operatorname{dom} T$ is dense in $H_1$. We write $\ker T$ and $\operatorname{ran} T$ for its kernel and its range. By @def:omap-closed-operator, $T$ is a closed operator if its graph is closed in $H_1 \times H_2$. In words: if $u_k \in \operatorname{dom} T$, $u_k \to u$ and $T u_k \to g$, then $u \in \operatorname{dom} T$ and $T u = g$. The kernel of a closed operator is a closed subspace: take $T u_k = 0$.

::: definition def:dbar-adjoint (Adjoint of a densely defined operator) {lean="none: Mathlib has it as LinearPMap.adjoint"}
Let $T \colon H_1 \to H_2$ be a densely defined operator. The *domain of the adjoint*, $\operatorname{dom} T^*$, is the set of all $f \in H_2$ for which there is a number $C$ with
$$ \lvert (f, T u) \rvert \le C \, \lVert u \rVert \qquad \text{for all } u \in \operatorname{dom} T . $$ {#eq:dbar-adjoint-domain}
For $f \in \operatorname{dom} T^*$ the *adjoint* $T^* f$ is the vector of $H_1$ with
$$ (T^* f, u) = (f, T u) \qquad \text{for all } u \in \operatorname{dom} T . $$ {#eq:dbar-adjoint}
:::

There is exactly one such vector. By @eq:dbar-adjoint-domain the functional $u \mapsto (f, T u)$ extends from the dense set $\operatorname{dom} T$ to a bounded linear functional on $H_1$, and @thm:hilb-riesz-frechet gives its vector. The map $T^* \colon \operatorname{dom} T^* \to H_1$ is linear. For a bounded operator on all of $H_1$ it is the adjoint of N7.

The domain is part of the operator. If we make $\operatorname{dom} T$ larger, there are more conditions in @eq:dbar-adjoint-domain, and $\operatorname{dom} T^*$ gets smaller. @exr:dbar-derivative-domains computes this for the derivative on an interval.

The adjoint is easier to see in terms of graphs. On $H_1 \times H_2$ and $H_2 \times H_1$ we use the inner products $(u, u') + (g, g')$, so both are Hilbert spaces. Let
$$ W_T = \{ (- T u, u) : u \in \operatorname{dom} T \} \subseteq H_2 \times H_1 . $$
This is the graph of $T$ with the two entries exchanged and one sign changed. So $W_T$ is closed exactly if $T$ is a closed operator. Equation @eq:dbar-adjoint says that $(f, T^* f)$ is orthogonal to $W_T$. Hence
$$ \{ (f, T^* f) : f \in \operatorname{dom} T^* \} = W_T^\perp . $$ {#eq:dbar-graphs}

::: lemma lem:dbar-double-adjoint (Back from the adjoint) {lean="none: Mathlib has LinearPMap.adjoint_isClosed for part 1"}
Let $T \colon H_1 \to H_2$ be a densely defined operator.

1. $T^*$ is a closed operator.
2. Let $T$ be closed, and let $u \in H_1$ and $g \in H_2$ satisfy $(T^* f, u) = (f, g)$ for all $f \in \operatorname{dom} T^*$. Then $u \in \operatorname{dom} T$ and $T u = g$.
3. If $T$ is closed, then $\ker T$ is the orthogonal complement of $\operatorname{ran} T^*$.
:::

::: proof
Part 1. An orthogonal complement is closed, so this follows from @eq:dbar-graphs.

Part 2. The hypothesis says that $(-g, u)$ is orthogonal to all pairs $(f, T^* f)$. So it lies in $(W_T^\perp)^\perp$, which is $W_T$ by @prop:hilb-perp-perp, because $W_T$ is closed. Hence $(-g, u) = (- T u', u')$ for some $u' \in \operatorname{dom} T$, that is $u = u'$ and $g = T u$.

Part 3. If $T u = 0$, then $(T^* f, u) = (f, T u) = 0$ for all $f$. The converse is part 2 with $g = 0$.
:::

So a closed operator is determined by its adjoint. @exr:dbar-double-adjoint completes this: $\operatorname{dom} T^*$ is dense, and the adjoint of $T^*$ is $T$.

## From an inequality to a solution

Now let $S \colon H_2 \to H_3$ be a second operator with $S T = 0$. The equation $T u = g$ then has the necessary condition $S g = 0$. @fig:dbar-spaces shows the three spaces. In our case $T$ and $S$ are $\bar\partial$ on functions and on $(0, 1)$-forms.

::: figure fig:dbar-spaces {fig=n15-dbar-spaces width=0.9}
The spaces $H_1$, $H_2$ and $H_3$ with the operators $T$ and $S$. The kernel of $S$ contains the range of $T$. On the orthogonal complement of $\ker S$ the adjoint $T^*$ is 0.
:::

::: lemma lem:dbar-functional (An inequality gives a solution) {lean="none: only the case of bounded operators is formal, in the exercises"}
Let $H_1, H_2, H_3$ be Hilbert spaces, and let $T \colon H_1 \to H_2$ and $S \colon H_2 \to H_3$ be closed, densely defined operators with $\operatorname{ran} T \subseteq \ker S$. Let $g \in \ker S$, and let $C \ge 0$ be a number with
$$ \lvert (g, f) \rvert \le C \, \lVert T^* f \rVert \qquad \text{for all } f \in \operatorname{dom} T^* \cap \ker S . $$ {#eq:dbar-dual-bound}
Then there is $u \in \operatorname{dom} T$ with $T u = g$ and $\lVert u \rVert \le C$, and we can choose $u$ orthogonal to $\ker T$.
:::

::: proof
*The bound holds on all of $\operatorname{dom} T^*$.* Let $f \in \operatorname{dom} T^*$. The kernel of $S$ is closed, so $f = f_1 + f_2$ with $f_1 \in \ker S$ and $f_2$ orthogonal to $\ker S$, by @thm:hilb-decomposition. For $u \in \operatorname{dom} T$ we have $T u \in \ker S$ and $(f_2, T u) = 0$. So $f_2 \in \operatorname{dom} T^*$ and $T^* f_2 = 0$. Then $f_1 = f - f_2$ is in $\operatorname{dom} T^* \cap \ker S$, with $T^* f_1 = T^* f$. Since $g \in \ker S$, also $(g, f_2) = 0$. Hence
$$ \lvert (g, f) \rvert = \lvert (g, f_1) \rvert \le C \, \lVert T^* f_1 \rVert = C \, \lVert T^* f \rVert . $$

*A functional.* We define $\ell(T^* f) = (g, f)$ on $\operatorname{ran} T^*$. If $T^* f = T^* f'$, the bound for $f - f'$ gives $(g, f) = (g, f')$. So $\ell$ is well defined and linear, and $\lvert \ell(h) \rvert \le C \, \lVert h \rVert$. It extends to the closure $M$ of $\operatorname{ran} T^*$ with the same bound. By @thm:hilb-riesz-frechet on $M$ there is $u \in M$ with $\lVert u \rVert \le C$ and
$$ (u, T^* f) = (g, f) \qquad \text{for all } f \in \operatorname{dom} T^* . $$

*The equation.* We conjugate both sides: $(T^* f, u) = (f, g)$. By part 2 of @lem:dbar-double-adjoint $u \in \operatorname{dom} T$ and $T u = g$. By part 3 each vector of $\operatorname{ran} T^*$ is orthogonal to $\ker T$, so $u \in M$ is too.
:::

The inequality is also necessary. If $T u = g$, then $\lvert (g, f) \rvert = \lvert (T u, f) \rvert = \lvert (u, T^* f) \rvert \le \lVert u \rVert \, \lVert T^* f \rVert$ for all $f \in \operatorname{dom} T^*$. So the least $C$ in @eq:dbar-dual-bound is the least norm of a solution.

::: example ex:dbar-small-matrix (Three small spaces)
Let $T \colon \mathbb{C} \to \mathbb{C}^2$ and $S \colon \mathbb{C}^2 \to \mathbb{C}$ be $T u = (u, u)$ and $S(a, b) = a - b$. Then $S T = 0$ and $T^*(a, b) = a + b$. Let $g = (3, 3)$. On $\ker S$ the vectors are $f = (a, a)$, with $(g, f) = 6 a$ and $T^* f = 2 a$. So @eq:dbar-dual-bound holds with $C = 3$, and the solution is $u = 3$. Without the condition $S f = 0$ we have $(g, f) = 3 (a + b) = 3 \, T^* f$, the same bound, as the proof says. For $g = (1, 0)$, which is not in $\ker S$, the vector $f = (1, -1)$ has $T^* f = 0$ and $(g, f) = 1$, and no $C$ is enough.
:::

The lemma does not say that $\operatorname{ran} T$ is closed or that it is all of $\ker S$. It speaks about one $g$ at a time. @exr:dbar-range-not-closed has a closed operator for which some $g$ in the closure of the range has no $C$.

::: check chk:dbar-operators
1. Where does the proof of @lem:dbar-functional use that $T$ is a closed operator, and where that $S$ is?
2. Let $T$ be a bounded operator on all of $H_1$. What is $\operatorname{dom} T^*$?
3. Let $u$ be a solution of $T u = g$, and let $P$ be the orthogonal projection of $H_1$ onto $\ker T$. Show that $u - P u$ is the solution of least norm.
:::
