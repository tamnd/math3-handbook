---
title: The Yoneda lemma
---

Four friends live on a long street, at the numbers $0$, $1$, $4$ and $6$. You want to know how far it is from $1$ to $6$, but each friend $z$ tells you only the distances $d(z, 6)$ and $d(z, 1)$. The difference $d(z, 6) - d(z, 1)$ is $5$ for the friends at $0$ and at $1$, $-1$ at $4$ and $-5$ at $6$. The largest difference is the answer. Why does this always work?

## The weak form

In the covariant Yoneda lemma (@cor:yon-covariant) an element $u \in F(a)$ gives the transformation $\operatorname{Hom}(a, b) \to F(b)$, $f \mapsto F(f)(u)$. In @eq:enrc-action we have written $f \cdot u$ for this in the enriched setting.

::: theorem thm:enrc-weak-yoneda (Weak Yoneda lemma)
Let $\mathcal{V}$ be a closed monoidal category, $\mathcal{A}$ a $\mathcal{V}$-category, $a$ an object of $\mathcal{A}$ and $F \colon \mathcal{A} \to \mathcal{V}$ a $\mathcal{V}$-functor. The map $\theta \mapsto \theta_a^\flat \circ j_a$ is a bijection from the $\mathcal{V}$-natural transformations $\mathcal{A}(a, -) \Rightarrow F$ to the morphisms $I \to F(a)$. Its inverse sends $u$ to the transformation with $\theta_b^\flat = 1_{\mathcal{A}(a, b)} \cdot u \colon \mathcal{A}(a, b) \to F(b)$.
:::

::: proof
A family $\theta_b \colon I \to [\mathcal{A}(a, b), F(b)]$ is a family $\theta_b^\flat \colon \mathcal{A}(a, b) \to F(b)$. We apply $\flat$ to @eq:enrc-natural and use @eq:enrc-flat-dot. So $\theta$ is $\mathcal{V}$-natural exactly if for all $f \colon X \to \mathcal{A}(b, c)$ and $g \colon Y \to \mathcal{A}(a, b)$
$$ \theta_c^\flat \circ (f \cdot g) = f \cdot (\theta_b^\flat \circ g) . $$ {#eq:enrc-equivariant}
Let $\theta$ be $\mathcal{V}$-natural and $u = \theta_a^\flat \circ j_a$. For the identity $f$ of $\mathcal{A}(a, c)$ and $g = j_a$ we have $f \cdot j_a = f$, so @eq:enrc-equivariant is $\theta_c^\flat = 1_{\mathcal{A}(a, c)} \cdot u$. So $u$ determines $\theta$.

Conversely, let $u \colon I \to F(a)$ be any morphism and $\theta_b^\flat = 1_{\mathcal{A}(a, b)} \cdot u$. Then $\theta_b^\flat \circ g = g \cdot u$ for each $g$, and @eq:enrc-equivariant is the law $(f \cdot g) \cdot u = f \cdot (g \cdot u)$ of @eq:enrc-action. The morphism that belongs to this $\theta$ is $\theta_a^\flat \circ j_a = j_a \cdot u = u$.
:::

The weak form speaks of the points $I \to F(a)$. For $\mathcal{V} = [0, \infty]$ such a point is the inequality $0 \ge F(a)$, so it only tells us if $F(a) = 0$. The friends know more.

## The strong form

To get the object $F(a)$ and not only its points, we replace $I$ by any $X$. The proof stays the same, but $X$ must pass $\mathcal{A}(b, c)$, so we need the symmetry.

::: theorem thm:enrc-strong-yoneda (Strong Yoneda lemma)
Let $\mathcal{V}$ be a closed symmetric monoidal category, $\mathcal{A}$ a $\mathcal{V}$-category, $a$ an object of $\mathcal{A}$ and $F \colon \mathcal{A} \to \mathcal{V}$ a $\mathcal{V}$-functor.

1. For each $X$ in $\mathcal{V}$ the map $\theta \mapsto \theta_a^\flat \circ (1_X \otimes j_a)$ is a bijection from the transformations of shape $X$ from $\mathcal{A}(a, -)$ to $F$ to the morphisms $X \to F(a)$. It is natural in $X$.
2. If $\mathcal{A}$ is small and $\mathcal{V}$ has all small limits, then $\omega_a^\flat \circ (1 \otimes j_a)$ is an isomorphism of $\mathcal{V}$,
$$ [\mathcal{A}, \mathcal{V}](\mathcal{A}(a, -), F) \cong F(a) . $$ {#eq:enrc-yoneda}
:::

::: proof
Let $\theta_b \colon X \to [\mathcal{A}(a, b), F(b)]$ be a family, so $\theta_b^\flat \colon X \otimes \mathcal{A}(a, b) \to F(b)$. As before we apply $\flat$ to @eq:enrc-family. Write $B = \mathcal{A}(b, c)$ and $A = \mathcal{A}(a, b)$. The family is a transformation of shape $X$ exactly if
$$ \theta_c^\flat \circ (1_X \otimes M) = (1_B \cdot \theta_b^\flat) \circ (\sigma_{X, B} \otimes 1_A) \colon X \otimes B \otimes A \to F(c) . $$ {#eq:enrc-equivariant-shape}
Let this hold, and put $u = \theta_a^\flat \circ (1_X \otimes j_a)$. For $b = a$ we compose with $1_X \otimes 1_B \otimes j_a$. On the left $M \circ (1_B \otimes j_a) = 1_B$, and we get
$$ \theta_c^\flat = (1_B \cdot u) \circ \sigma_{X, B} , \qquad B = \mathcal{A}(a, c) . $$ {#eq:enrc-yoneda-inverse}
So $u$ determines $\theta$. Conversely, let $u \colon X \to F(a)$ be given and define $\theta$ by @eq:enrc-yoneda-inverse. By the naturality of $\sigma$, the first hexagon and @eq:enrc-action,
$$ \begin{aligned} \theta_c^\flat \circ (1_X \otimes M) &= (M \cdot u) \circ \sigma_{X, B \otimes A} = (1_B \cdot (1_A \cdot u)) \circ (1_B \otimes \sigma_{X, A}) \circ (\sigma_{X, B} \otimes 1_A) \\ &= (1_B \cdot \theta_b^\flat) \circ (\sigma_{X, B} \otimes 1_A) , \end{aligned} $$
which is @eq:enrc-equivariant-shape. The morphism of this $\theta$ is $(1 \cdot u) \circ \sigma_{X, \mathcal{A}(a, a)} \circ (1_X \otimes j_a) = (j_a \cdot u) \circ \sigma_{X, I} = u$. For $v \colon X' \to X$ the family $\theta_b \circ v$ goes to $u \circ v$, so the bijection is natural in $X$.

For part 2, @prop:enrc-functor-category says that $v \mapsto (\omega_b \circ v)_b$ is a natural bijection from $\mathcal{V}(X, [\mathcal{A}, \mathcal{V}](\mathcal{A}(a, -), F))$ to the transformations of shape $X$. Together with part 1 the map $v \mapsto \omega_a^\flat \circ (1 \otimes j_a) \circ v$ is a bijection onto $\mathcal{V}(X, F(a))$ for each $X$. By @cor:yon-iso the morphism is an isomorphism.
:::

For $F = \mathcal{A}(b, -)$ and with $\mathcal{A}^{\mathrm{op}}$ in place of $\mathcal{A}$ (@prop:enrc-opposite) the isomorphism of part 2 becomes
$$ [\mathcal{A}^{\mathrm{op}}, \mathcal{V}](\mathcal{A}(-, a), \mathcal{A}(-, b)) \cong \mathcal{A}(a, b) . $$ {#eq:enrc-embedding}

## Distances to all points

::: corollary cor:enrc-kuratowski (Yoneda for distances)
Let $X$ be a Lawvere metric space.

1. Let $g \colon X \to [0, \infty]$ satisfy $g(y) \le g(x) + d(x, y)$ for all $x$, $y$. Then $g(a) = \sup_{x} (g(x) - d(a, x))^+$ for each point $a$.
2. For all points $x$ and $y$,
$$ d(x, y) = \sup_{z \in X} \bigl( d(z, y) - d(z, x) \bigr)^+ , $$ {#eq:enrc-kuratowski}
and the supremum is attained at $z = x$.
3. The map $x \mapsto d(-, x)$ keeps all distances, if the functions $f, f' \colon X \to [0, \infty]$ have the distance $\sup_z (f'(z) - f(z))^+$. For a metric space $X$ also $d(x, y) = \sup_z |d(z, y) - d(z, x)|$.
:::

::: proof
Part 1 is @eq:enrc-yoneda for $\mathcal{V} = [0, \infty]$ and $F = g$. By @eq:enrc-sup the left side of @eq:enrc-yoneda is $\sup_x [d(a, x), g(x)]$, and @eq:enrc-hom gives the formula. Isomorphic objects of $[0, \infty]$ are equal. Part 2 is @eq:enrc-embedding in the same way. For $z = x$ the term is $(d(x, y) - 0)^+$. Part 3 reads part 2 as a distance of functions. In a metric space $|d(z, y) - d(z, x)|$ is the larger one of $(d(z, y) - d(z, x))^+$ and $(d(z, x) - d(z, y))^+$, and both suprema are $d(x, y)$.
:::

You can also check part 2 by hand. The triangle inequality $d(z, y) \le d(z, x) + d(x, y)$ says that no term is larger than $d(x, y)$, also if some distances are $\infty$. @fig:enrc-yoneda shows the points as functions.

::: figure fig:enrc-yoneda {fig=f14-enrc-yoneda width=0.95}
The points $p = 0, 1, 4, 6$ of the line, each shown by its function $z \mapsto d(z, p) = |z - p|$. The vertical bars at $z = 0$ and at $z = 1$ show the differences $d(z, 6) - d(z, 1)$. Both are $5$, the distance from $1$ to $6$.
:::

::: example ex:enrc-four-points (The four friends)
Let $X = \{0, 1, 4, 6\}$ with $|x - y|$ and take $x = 1$, $y = 6$. The terms of @eq:enrc-kuratowski for $z = 0, 1, 4, 6$ are $(6 - 1)^+ = 5$, $(5 - 0)^+ = 5$, $(2 - 3)^+ = 0$ and $(0 - 5)^+ = 0$. The supremum $5$ is attained at $z = 0$ and $z = 1$.
:::

Kuratowski used the functions $d(-, x)$ in 1935 to put each bounded metric space into a normed space of functions with the uniform distance [@kuratowski1935].

::: check chk:enrc-yoneda
1. State @thm:enrc-weak-yoneda for truth values. Which statement about preorders is it?
2. In the town compute the terms of @eq:enrc-kuratowski for $x = c$ and $y = b$.
3. Which step in the proof of @thm:enrc-strong-yoneda fails without a braiding?
:::
