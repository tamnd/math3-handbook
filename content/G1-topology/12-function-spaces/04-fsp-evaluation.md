---
title: Evaluation and the exponential law
---

A space of maps is useful when we can compute with its points: apply a map to a point, and pass between maps of two variables and families of maps of one variable.

::: definition def:fsp-evaluation (Evaluation map)
Let $X$ and $Y$ be spaces. The **evaluation map** is $\operatorname{ev} \colon C(X, Y) \times X \to Y$, $\operatorname{ev}(f, x) = f(x)$.
:::

::: lean def:fsp-evaluation
:::

For each fixed $f$ the map $x \mapsto f(x)$ is continuous, and for each fixed $x$ the map $f \mapsto f(x)$ is continuous, since $V(\{ x \}, U)$ is open. Continuity in both variables at once needs a condition on $X$.

::: theorem thm:fsp-evaluation (Evaluation is continuous)
If $X$ is a locally compact Hausdorff space, then $\operatorname{ev} \colon C(X, Y) \times X \to Y$ is continuous for each space $Y$.
:::

::: proof
Let $(f, x) \in C(X, Y) \times X$, and let $W$ be an open set of $Y$ with $f(x) \in W$. The set $f^{-1}(W)$ is open and contains $x$. By @lem:cplt-lch-closures there is an open $V \ni x$ with $\overline{V}$ compact and $\overline{V} \subseteq f^{-1}(W)$. Then $V(\overline{V}, W) \times V$ is an open neighbourhood of $(f, x)$. For $(g, y)$ in it, $g(y) \in g(\overline{V}) \subseteq W$. So $\operatorname{ev}$ maps this neighbourhood into $W$.
:::

::: lean thm:fsp-evaluation
:::

The condition matters: for $X = \mathbb{Q}$ and $Y = \mathbb{R}$, evaluation is not continuous (@exr:fsp-eval-rationals). Let $f \colon X \times Y \to Z$ be a map of two variables. For each $x$ let $\hat{f}(x) \colon Y \to Z$ be the map $y \mapsto f(x, y)$. So $\hat{f}$ sends a point of $X$ to a map, and $\hat{f}(x)(y) = f(x, y)$.

::: theorem thm:fsp-exponential-law (The exponential law)
Let $X$, $Y$ and $Z$ be spaces and $f \colon X \times Y \to Z$ a map.

1. If $f$ is continuous, then each $\hat{f}(x)$ is continuous and $\hat{f} \colon X \to C(Y, Z)$ is continuous.
2. If $Y$ is a locally compact Hausdorff space and $\hat{f} \colon X \to C(Y, Z)$ is continuous, then $f$ is continuous.
:::

::: proof
1. The map $\hat{f}(x)$ is $f$ composed with the continuous map $y \mapsto (x, y)$. Let $x \in X$ with $\hat{f}(x) \in V(K, U)$, so that $f(\{ x \} \times K) \subseteq U$. The set $f^{-1}(U)$ is open and contains $\{ x \} \times K$. By the tube lemma (@thm:tcpt-tube) there is an open $N \ni x$ with $N \times K \subseteq f^{-1}(U)$. Then $\hat{f}(N) \subseteq V(K, U)$. So the preimage of each subbasic set is open.
2. The map $f$ is the composite of $\hat{f} \times \mathrm{id}_Y \colon X \times Y \to C(Y, Z) \times Y$ with $\operatorname{ev}$, and $\operatorname{ev}$ is continuous by @thm:fsp-evaluation.
:::

::: lean thm:fsp-exponential-law
:::

So for a locally compact Hausdorff $Y$ the map $f \mapsto \hat{f}$ is a bijection from $C(X \times Y, Z)$ onto $C(X, C(Y, Z))$. With $Z^Y$ for the set of maps, it reads $Z^{X \times Y} = (Z^Y)^X$, as for powers of numbers. This is the reason for the name (@fig:fsp-curry). Computer science calls $\hat{f}$ the *curried* form of $f$, after Haskell Curry.

::: figure fig:fsp-curry {fig=g1-fsp-curry width=0.75}
The exponential law. A continuous map $f$ of two variables gives the continuous map $\hat{f}$ into the space of maps, and $f$ comes back from $\hat{f}$ through evaluation: $f = \operatorname{ev} \circ (\hat{f} \times \mathrm{id}_Y)$. The way back needs a locally compact Hausdorff space $Y$.
:::

## Homotopies as paths

Write $I = [0, 1]$.

::: definition def:fsp-homotopy (Homotopy)
Let $f, g \colon X \to Y$ be continuous. A **homotopy** from $f$ to $g$ is a continuous map $H \colon X \times I \to Y$ with $H(x, 0) = f(x)$ and $H(x, 1) = g(x)$ for all $x$. The maps $f$ and $g$ are **homotopic** when there is a homotopy from $f$ to $g$.
:::

::: lean def:fsp-homotopy
:::

The maps $H_t = H(\cdot, t)$ deform $f$ into $g$ as $t$ runs from $0$ to $1$ (@fig:fsp-homotopy). For example, any two maps $f, g \colon X \to \mathbb{R}^n$ are homotopic by $H(x, t) = (1 - t) f(x) + t g(x)$.

::: figure fig:fsp-homotopy {fig=g1-fsp-homotopy width=0.9}
A homotopy between two loops in the plane drawn as frames: the maps $H_t \colon S^1 \to \mathbb{R}^2$ for $t = 0, 1/4, 1/2, 3/4, 1$. The loop $f = H_0$ is a circle and $g = H_1$ is a smaller ellipse. The path $t \mapsto H_t$ runs in the space $C(S^1, \mathbb{R}^2)$.
:::

::: proposition prop:fsp-homotopy-paths (Homotopies are paths)
Let $X$ be a locally compact Hausdorff space and $Y$ a space. Two maps $f, g \in C(X, Y)$ are homotopic exactly when a path in $C(X, Y)$ joins $f$ to $g$. So the classes of homotopic maps are the path components of $C(X, Y)$.
:::

::: proof
Exchange the factors: a map $H \colon X \times I \to Y$ is a map $(t, x) \mapsto H(x, t)$ on $I \times X$. By part 1 of @thm:fsp-exponential-law a homotopy $H$ gives the continuous path $t \mapsto H_t$ in $C(X, Y)$ from $f$ to $g$. Conversely, let $\gamma \colon I \to C(X, Y)$ be a path from $f$ to $g$. By part 2, with $X$ as the locally compact factor, the map $(t, x) \mapsto \gamma(t)(x)$ is continuous, and it is a homotopy from $f$ to $g$. The last sentence follows from @def:tcon-path-component.
:::

::: lean prop:fsp-homotopy-paths
:::

The first half of the proof needs no condition on $X$. For a locally compact Hausdorff $X$ the proposition shows again that being homotopic is an equivalence relation, since $\simeq$ is one. A direct proof glues homotopies, and it works for each $X$. G5 studies the homotopy classes of loops, and the group they form.

::: check chk:fsp-evaluation
1. For $f(x, y) = x y$ on $\mathbb{R} \times \mathbb{R}$, what is $\hat{f}(2)$?
2. Give a homotopy from the identity of $\mathbb{R}^2$ to the constant map $0$.
3. Let $\gamma(t)(x) = t x$ on $X = \mathbb{R}$. Is $\gamma$ a path in $C(\mathbb{R}, \mathbb{R})$? Is it a path for the uniform metric?
:::
