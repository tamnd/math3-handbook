---
title: Fredholm operators and the index
---

Let $F$ be a linear map from $\mathbb{K}^m$ to $\mathbb{K}^n$, with rank $r$. Its kernel has dimension $m - r$, and its range has codimension $n - r$. The difference $(m - r) - (n - r) = m - n$ does not depend on $F$. It is the same for all maps between the two spaces, and so it survives each change of $F$. In infinite dimension, the same difference is defined for a class of operators, and it survives small changes and compact changes. The right shift $S$ has kernel $\{0\}$ and a range of codimension $1$, so the difference is $-1$. @fig:fred-index shows $S$ and its adjoint $S^*$.

::: figure fig:fred-index {fig=n7-fred-index width=0.95}
Left: the right shift $S$ sends $e_n$ to $e_{n+1}$. Its kernel is $\{0\}$, and its range misses the direction $e_1$, so its cokernel has dimension $1$. Right: the left shift $S^*$ sends $e_{n+1}$ to $e_n$ and $e_1$ to $0$. Its kernel is spanned by $e_1$, and it is onto.
:::

## The index

::: definition def:fred-operator (Fredholm operator)
Let $X$ and $Y$ be Banach spaces. An operator $F \in B(X, Y)$ is a **Fredholm operator** if its kernel $\ker F$ has finite dimension and its range $\operatorname{ran} F$ has finite codimension in $Y$.
:::

::: lean def:fred-operator
:::

::: definition def:fred-index (Index)
The cokernel of $F \in B(X, Y)$ is the quotient space $\operatorname{coker} F = Y / \operatorname{ran} F$. The **index of a Fredholm operator** $F$ is
$$ \operatorname{ind} F = \dim \ker F - \dim \operatorname{coker} F . $$
:::

::: lean def:fred-index
:::

The codimension in the definition is the dimension of the cokernel as a vector space, with no topology. The next lemma shows that the range is then closed.

::: lemma lem:fred-closed-range (A range of finite codimension is closed)
Let $X$ and $Y$ be Banach spaces, and let $F \in B(X, Y)$ have a range of finite codimension. Then $\operatorname{ran} F$ is closed.
:::

::: proof
Take $y_1, \dots, y_c \in Y$ whose classes form a basis of $Y / \operatorname{ran} F$. The kernel of $F$ is closed, so $X / \ker F$ is a Banach space (@thm:bsp-quotient-banach), and $F$ induces an injective bounded operator $\tilde F$ on it, with $\tilde F(x + \ker F) = F x$. Define $\Phi \colon (X / \ker F) \times \mathbb{K}^c \to Y$ by $\Phi(\xi, a) = \tilde F \xi + \sum_i a_i y_i$, with the norm $\lVert \xi \rVert + \sum_i |a_i|$ on the product. $\Phi$ is bounded, linear and bijective. By @thm:omap-bounded-inverse its inverse is bounded. So $\operatorname{ran} F = \Phi \big( (X / \ker F) \times \{0\} \big)$ is the preimage of a closed set under the bounded map $\Phi^{-1}$, and it is closed.
:::

::: lean lem:fred-closed-range
:::

So the cokernel of a Fredholm operator is a normed space of finite dimension. Here are the first examples.

1. An invertible operator has index $0$. An operator between spaces of finite dimension is Fredholm, with the index $\dim X - \dim Y$.
2. Let $T \in B(X)$ be compact, and let $z \ne 0$. By @thm:fred-riesz and @prop:fred-solvability, $z - T$ is a Fredholm operator, and its index is $0$.
3. Let $X_1$ be a closed subspace of finite codimension $c$ in $X$. The inclusion of $X_1$ into $X$ is a Fredholm operator with the index $-c$.

::: proposition prop:fred-shift-index (The index of the shifts)
On $\ell^p$, with $1 \le p \le \infty$, the right shift $S$ is a Fredholm operator with $\operatorname{ind} S = -1$, and the left shift $S^*$ is a Fredholm operator with $\operatorname{ind} S^* = 1$.
:::

::: proof
$S$ is injective, and its range is the set of the $x$ with $x_1 = 0$. This range is the kernel of $x \mapsto x_1$, so it has codimension $1$. $S^*$ is onto, since $S^* S = I$, and its kernel is the set of the $x$ with $x_k = 0$ for $k \ge 2$, spanned by $e_1$.
:::

::: lean prop:fred-shift-index
:::

## The product and small changes

::: proposition prop:fred-index-product (Index of a product)
Let $X$, $Y$ and $Z$ be Banach spaces, and let $F \in B(X, Y)$ and $G \in B(Y, Z)$ be Fredholm operators. Then $G F$ is a Fredholm operator, and $\operatorname{ind} (G F) = \operatorname{ind} F + \operatorname{ind} G$.
:::

::: proof
Let $d = \dim(\ker G \cap \operatorname{ran} F)$. The kernel of $G F$ is the set of the $x$ with $F x \in \ker G$. The map $F$ sends it onto $\ker G \cap \operatorname{ran} F$, with the kernel $\ker F$. So $\dim \ker (G F) = \dim \ker F + d$. For the range, $Z / \operatorname{ran} (G F)$ has dimension $\dim \operatorname{coker} G + \dim \big( \operatorname{ran} G / G(\operatorname{ran} F) \big)$. The map $G$ induces a bijection of $Y / (\operatorname{ran} F + \ker G)$ onto $\operatorname{ran} G / G(\operatorname{ran} F)$. The space $(\operatorname{ran} F + \ker G) / \operatorname{ran} F$ has dimension $\dim \ker G - d$. So
$$ \dim \operatorname{coker} (G F) = \dim \operatorname{coker} G + \dim \operatorname{coker} F - \dim \ker G + d . $$
Both dimensions are finite, and the difference is $\operatorname{ind} F + \operatorname{ind} G$.
:::

::: lean prop:fred-index-product
:::

::: proposition prop:fred-open (The Fredholm operators form an open set)
Let $X$ and $Y$ be Banach spaces, and let $F \in B(X, Y)$ be a Fredholm operator. There is a $\delta > 0$ such that each $G \in B(X, Y)$ with $\lVert G - F \rVert < \delta$ is a Fredholm operator with $\operatorname{ind} G = \operatorname{ind} F$.
:::

::: proof
Write $X = \ker F \oplus X_1$ with $X_1$ closed (@prop:hahn-finite-complemented), and $Y = \operatorname{ran} F \oplus Y_1$ with $\dim Y_1 = \dim \operatorname{coker} F$. For $G \in B(X, Y)$ define $\Phi_G \colon X_1 \times Y_1 \to Y$ by $\Phi_G(x, y) = G x + y$. The map $\Phi_F$ is bounded and bijective, so it has a bounded inverse by @thm:omap-bounded-inverse. Also $\lVert \Phi_G - \Phi_F \rVert \le \lVert G - F \rVert$. As in the proof of @cor:cmap-invertible-open, $\Phi_G = \Phi_F \big( I - \Phi_F^{-1} (\Phi_F - \Phi_G) \big)$ is invertible if $\lVert G - F \rVert < \delta = 1 / \lVert \Phi_F^{-1} \rVert$. Fix such a $G$, and let $\iota$ be the inclusion of $X_1$ into $X$. Then $G \iota$ is injective, and its range $G(X_1) = \Phi_G(X_1 \times \{0\})$ has the complement $Y_1$. So $G \iota$ is Fredholm with index $-\dim Y_1 = -\dim \operatorname{coker} F$. The range of $G$ contains $G(X_1)$, so it has finite codimension. The kernel of $G$ meets $X_1$ only in $0$, so $\dim \ker G \le \dim \ker F$. Thus $G$ is Fredholm. By item 3 above, $\iota$ has the index $-\dim \ker F$. By @prop:fred-index-product, $\operatorname{ind} G = \operatorname{ind} (G \iota) - \operatorname{ind} \iota = \operatorname{ind} F$.
:::

::: lean prop:fred-open
:::

::: theorem thm:fred-index-stable (Compact perturbations keep the index)
Let $X$ and $Y$ be Banach spaces, let $F \in B(X, Y)$ be a Fredholm operator, and let $T \in B(X, Y)$ be compact. Then $F + T$ is a Fredholm operator, and $\operatorname{ind} (F + T) = \operatorname{ind} F$.
:::

::: proof
Take $X_1$ and $Y_1$ as in the last proof. The map $F$ sends $X_1$ bijectively onto the Banach space $\operatorname{ran} F$ (closed by @lem:fred-closed-range), so it has a bounded inverse there. Let $Q$ be the projection of $Y$ onto $\operatorname{ran} F$ along $Y_1$, bounded by @thm:omap-complemented, and put $G = (F|_{X_1})^{-1} Q \in B(Y, X)$. Then
$$ G F = I - P_1 , \qquad F G = I - P_2 , $$
where $P_1$ is the projection of $X$ onto $\ker F$ along $X_1$, and $P_2 = I - Q$. Both have finite rank. So $G (F + T) = I - T_1$ and $(F + T) G = I - T_2$ with $T_1 = P_1 - G T$ and $T_2 = P_2 - T G$ compact (@prop:fred-ideal). Now $\ker (F + T) \subseteq \ker (I - T_1)$, which has finite dimension by @thm:fred-riesz. And $\operatorname{ran} (F + T) \supseteq \operatorname{ran} (I - T_2)$, which has finite codimension by @prop:fred-solvability. So $F + T$ is Fredholm.

The same holds for $F + t T$ with $0 \le t \le 1$. The function $t \mapsto \operatorname{ind} (F + t T)$ is locally constant on $[0, 1]$, by @prop:fred-open, since $\lVert (F + s T) - (F + t T) \rVert = |s - t| \lVert T \rVert$. The set of the $t$ where it takes the value $\operatorname{ind} F$ is then open and closed in $[0, 1]$, and it contains $0$. Since $[0, 1]$ is connected, it is all of $[0, 1]$.
:::

::: lean thm:fred-index-stable
:::

The proof contains both halves of Atkinson's theorem: an operator $F \in B(X, Y)$ is Fredholm if and only if there is a $G \in B(Y, X)$ such that $G F - I$ and $F G - I$ are compact. The first paragraph constructs $G$ for a Fredholm operator $F$, and then shows, with $T = 0$, that such a $G$ forces $F$ to be Fredholm. With $F = I$, the theorem gives again that $I - T$ has the index $0$.

::: check chk:fred-index
1. Let $P$ be the orthogonal projection of $\ell^2$ onto the span of $e_1$. Is $P$ a Fredholm operator? Is $I - P$? Find the index where it exists.
2. Let $F \in B(X)$ be an injective Fredholm operator with index $0$. Is $F$ invertible?
3. Let $F \in B(X, Y)$ be a Fredholm operator, and let $X_1 \subseteq X$ be a closed subspace of finite codimension $c$. Is the restriction of $F$ to $X_1$ a Fredholm operator? What is its index?
:::
