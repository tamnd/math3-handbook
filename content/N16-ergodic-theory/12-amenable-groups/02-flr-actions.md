---
title: Actions
---

In this chapter $\Gamma$ is a countable group, finite or infinite, with the unit $1$. For $\mathbb{Z}^d$ we write $+$ and $0$. $(X, \mathcal{B}, \mu)$ is a probability space.

::: definition def:flr-action (Action of a group)
A **measure-preserving action** of $\Gamma$ on $(X, \mathcal{B}, \mu)$ is a family of measurable maps $T_g : X \to X$ for $g \in \Gamma$ with $T_1 = \mathrm{id}$, $T_g T_h = T_{gh}$ and $\mu(T_g^{-1}A) = \mu(A)$ for all $A \in \mathcal{B}$.

The σ-algebra of the invariant sets is $\mathcal{I}_\Gamma = \{ A \in \mathcal{B} : T_g^{-1}A = A \text{ for all } g \in \Gamma \}$. The action is ergodic if each $A \in \mathcal{I}_\Gamma$ has the measure $0$ or $1$. An action of an infinite group is mixing if for all $A, B \in \mathcal{B}$ and $\varepsilon > 0$ only finitely many $g$ satisfy
$$ \lvert \mu(A \cap T_g^{-1}B) - \mu(A)\mu(B) \rvert > \varepsilon . $$ {#eq:flr-mixing}
:::

Each $T_g$ is invertible with the inverse $T_{g^{-1}}$. An action of $\mathbb{Z}$ consists of the powers $T_n = T^n$ of one invertible map $T$.

::: lemma lem:flr-invariant (Invariance and null sets)
Let $f$ be integrable.

1. If $f \circ T_g = f$ almost everywhere for each $g \in \Gamma$, then $f = f^*$ almost everywhere for some $\mathcal{I}_\Gamma$-measurable $f^*$.
2. For each $g$ we have $\mathbb{E}[f \circ T_g \mid \mathcal{I}_\Gamma] = \mathbb{E}[f \mid \mathcal{I}_\Gamma]$ almost everywhere.
:::

::: proof
*Part 1.* The set $N$ of the $x$ with $f(T_gx) \ne f(x)$ for some $g$ is a countable union of null sets. So $X' = \bigcap_h T_h^{-1}(X \setminus N)$ has the measure $1$, and it is invariant. The function $f^* = f \cdot 1_{X'}$ is invariant at each point, so it is $\mathcal{I}_\Gamma$-measurable.

*Part 2.* For $A \in \mathcal{I}_\Gamma$ we have $1_A = 1_A \circ T_g$. So $\int_A f \circ T_g \, d\mu = \int (1_A f) \circ T_g \, d\mu = \int_A f \, d\mu$.
:::

## Examples

*Commuting maps.* Let $T_1, \dots, T_d$ be invertible maps that keep $\mu$ and commute. Then $T_u = T_1^{u_1} \cdots T_d^{u_d}$ for $u \in \mathbb{Z}^d$ is an action of $\mathbb{Z}^d$. It can be ergodic even if no single $T_u$ is. Take $X = \{0, 1\}^2$ with four points of the weight $\frac14$, let $T_1$ change the first coordinate and $T_2$ the second one. The action joins all four points, but an orbit of one map $T_u$ has at most two.

*Colorings.* Let $X = \{0, \dots, k-1\}^{\Gamma}$ be the set of the colorings $x = (x_h)_{h \in \Gamma}$ of $\Gamma$. The measure $\mu$ makes the colors independent, each with the law $p$. The shift is
$$ (T_gx)_h = x_{hg} . $$ {#eq:flr-shift}
It is an action, since $(T_g(T_hx))_k = (T_hx)_{kg} = x_{kgh}$. It keeps $\mu$, because it only renames independent coordinates. For $\Gamma = \mathbb{Z}$ it is the two-sided Bernoulli shift (@def:mps-bernoulli). For $\Gamma = \mathbb{Z}^d$ we have $(T_ux)_v = x_{u+v}$.

::: proposition prop:flr-bernoulli (Colorings)
Let $\Gamma$ be infinite. Then the shift on the independent colorings of $\Gamma$ is mixing and ergodic.
:::

::: proof
Let $A$ and $B$ depend only on the colors of finite sets $K$ and $L$. Then $T_g^{-1}B$ depends on the colors of $Lg$. For all $g$ outside the finite set $L^{-1}K$ the sets $K$ and $Lg$ are disjoint, so $A$ and $T_g^{-1}B$ are independent. Hence $\int u \cdot v \circ T_g \, d\mu = \int u \, d\mu \int v \, d\mu$ for all but finitely many $g$, if $u$ and $v$ are linear combinations of indicator functions of such sets. These $u$ are dense in $L^2$ (@lem:wmx-pi-dense). By the Cauchy-Schwarz inequality both sides change by little if $u$ and $v$ change by little in $L^2$. So the action is mixing.

A mixing action is ergodic: for $B = A \in \mathcal{I}_\Gamma$ @eq:flr-mixing gives $\mu(A) - \mu(A)^2 \le \varepsilon$ for each $\varepsilon > 0$.
:::

*Automorphisms of the torus.* A group of integer matrices $M$ with $\lvert \det M \rvert = 1$ acts on $\mathbb{T}^d$ by $x \mapsto Mx$ and keeps Lebesgue measure (@thm:mps-toral). It acts ergodically if one of the matrices does (@thm:wmx-toral). An example is $\mathrm{SL}_2(\mathbb{Z})$, the group of the $2 \times 2$ integer matrices of determinant $1$.

## Two sides

The order of the factors matters. For a function $f$ on $X$ let $V_gf = f \circ T_g$. Then $V_gV_hf = f \circ T_h \circ T_g = V_{hg}f$. For a finite nonempty set $F \subseteq \Gamma$ let
$$ A_F f(x) = \frac{1}{\lvert F \rvert} \sum_{g \in F} f(T_gx) , \qquad \text{so} \qquad A_F(V_hf)(x) = \frac{1}{\lvert F \rvert} \sum_{g \in hF} f(T_gx) . $$ {#eq:flr-average}
A step $h$ in the function moves $F$ to $hF$, on the left. So these averages need finite sets with small $hF \triangle F$. The averages of $f \circ T_g^{-1}$ over $g \in F$ need small $Fh \triangle F$. We keep the left side in the whole chapter.

::: check chk:flr-actions
1. Let $T$ be an invertible map that keeps $\mu$. When is the action $T_{(i, j)} = T^{i-j}$ of $\mathbb{Z}^2$ ergodic? Can it be mixing if $\mathcal{B}$ has a set with $0 < \mu(A) < 1$?
2. Why is $(S_gx)_h = x_{gh}$ in general not an action in the sense of @def:flr-action? Correct the formula.
:::
