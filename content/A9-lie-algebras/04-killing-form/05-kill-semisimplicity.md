---
title: Cartan's criterion for semisimplicity
---

Chapter 3 calls $L$ semisimple when $L \neq 0$ and $\operatorname{Rad} L = 0$. To test this from the definition we would have to know all solvable ideals. The next theorem replaces the search by one determinant.

## Abelian ideals and the radical of the form

::: lemma lem:kill-abelian-ideal (Abelian ideals are orthogonal to everything)
Let $L$ be a Lie algebra over any field, and let $I$ be an abelian ideal of $L$. Then $I \subseteq \operatorname{rad} \kappa$.
:::

::: proof
Let $x \in I$ and $y \in L$, and put $\varphi = \operatorname{ad} x \operatorname{ad} y$. Since $I$ is an ideal, $\varphi(L) \subseteq I$ and $\operatorname{ad} y(I) \subseteq I$. Since $I$ is abelian, $\operatorname{ad} x(I) = 0$. So $\varphi^2(L) \subseteq \varphi(I) \subseteq \operatorname{ad} x(I) = 0$. A nilpotent map has trace $0$, so $\kappa(x, y) = 0$.
:::

::: lemma lem:kill-rad-solvable (The radical of the Killing form is solvable)
Let $L$ be a Lie algebra over $k \subseteq \mathbb{C}$. Then $\operatorname{rad} \kappa$ is a solvable ideal, so $\operatorname{rad} \kappa \subseteq \operatorname{Rad} L$.
:::

::: proof
Put $S = \operatorname{rad} \kappa$. It is an ideal by @prop:kill-perp-ideal. By @prop:kill-ideal-restriction, $\kappa_S$ is the restriction of $\kappa$ to $S$, which is $0$. So $S$ is solvable by @cor:kill-solvable-killing. By the definition of $\operatorname{Rad} L$ it lies in $\operatorname{Rad} L$.
:::

For $\mathfrak{b}_2$ the dimensions are $2$ and $3$. But the two spaces are $0$ at the same time, and that is the criterion.

## The criterion

::: theorem thm:kill-cartan-semisimple (Cartan's criterion for semisimplicity)
Let $L \neq 0$ be a Lie algebra over $k \subseteq \mathbb{C}$. Then $L$ is semisimple if and only if its Killing form is nondegenerate (@def:form-nondegenerate).
:::

This theorem is **Cartan's criterion for semisimplicity**.

::: proof
Suppose that $L$ is semisimple. Then $\operatorname{rad} \kappa \subseteq \operatorname{Rad} L = 0$ by @lem:kill-rad-solvable, so $\kappa$ is nondegenerate.

Suppose that $\kappa$ is nondegenerate, and let $I$ be an abelian ideal of $L$. Then $I \subseteq \operatorname{rad} \kappa = 0$ by @lem:kill-abelian-ideal. So $L$ has no nonzero abelian ideal, and it is semisimple by @prop:nsol-no-abelian.
:::

The second half of the proof uses no hypothesis on the field: over every field, a Lie algebra $L \neq 0$ with nondegenerate Killing form is semisimple. The first half fails in characteristic $2$. @exr:kill-char-two shows that $\mathfrak{sl}_3$ over a field of characteristic $2$ is semisimple, although its Killing form $6\operatorname{tr}(xy)$ is $0$ there.

## Examples

::: example ex:kill-semisimple (The running algebras)
Let $k \subseteq \mathbb{C}$.

1. For $n \ge 2$, $\mathfrak{sl}_n$ is semisimple. By @prop:kill-sl-n we need that $\operatorname{tr}(xy)$ is nondegenerate on $\mathfrak{sl}_n$. Let $x$ have trace $0$ and $\operatorname{tr}(xy) = 0$ for all $y$ of trace $0$. This also holds for $y = I$, and $\mathfrak{gl}_n = \mathfrak{sl}_n + kI$. So $0 = \operatorname{tr}(xE_{ji}) = x_{ij}$ for all $i$ and $j$, and $x = 0$.
2. For $n \ge 3$, $\mathfrak{so}_n$ is semisimple. Here $\operatorname{tr}(x(E_{ij} - E_{ji})) = x_{ji} - x_{ij} = -2x_{ij}$, so only $x = 0$ is orthogonal to everything, and the constant $n - 2$ is not $0$.
3. For $n \ge 1$, $\mathfrak{sp}_{2n}$ is semisimple. The complex span of $\mathfrak{sp}_{2n}$ is the same algebra over $\mathbb{C}$. With $x$ it contains $y = \bar{x}^{\mathsf T}$, since $x = Jx^{\mathsf T}J$ gives $x^{\mathsf T} = JxJ$. So if $x$ is orthogonal to $\mathfrak{sp}_{2n}$, then $0 = \operatorname{tr}(x\bar{x}^{\mathsf T}) = \sum_{i,j} |x_{ij}|^2$, and $x = 0$.
4. The algebras $\mathfrak{b}_2$, $\mathfrak{n}_3$ and $\mathfrak{gl}_n$ have a degenerate Killing form, by Section 4.1 and Section 4.3. So they are not semisimple.
:::

When $\kappa$ is degenerate, its radical is a nonzero solvable ideal, and linear algebra over $k$ finds it.

::: algorithm alg:kill-radical (The radical of the Killing form)
Input: structure constants over $\mathbb{Q}$ of a Lie algebra $L$ of dimension $d \ge 1$. Output: a basis of $\operatorname{rad} \kappa$, and the answer whether $L$ is semisimple.

1. Find the matrix $K$ of $\kappa$ by @alg:kill-gram.
2. Bring $K$ to reduced row echelon form over $\mathbb{Q}$, and read off a basis of the space of the columns $v$ with $Kv = 0$.
3. Return the elements of $L$ with these coordinates. If there are none, $L$ is semisimple. Otherwise it is not.
:::

The coordinates $v$ with $Kv = 0$ are those of the radical by @def:form-nondegenerate, and the answer in step 3 is @thm:kill-cartan-semisimple. For $\mathfrak{gl}_2$ the function `Radical` of the Go package returns the one vector $(1, 0, 0, 1)$, the identity matrix. For $\mathfrak{n}_3$ it returns the whole space.

::: check chk:kill-semisimplicity
1. Let $L$ have dimension $3$ over $\mathbb{C}$ with $[t, u] = u$, $[t, v] = -v$ and $[u, v] = 0$. Find the rank of $\kappa$. Is $L$ semisimple?
2. Show that $Z(L) = 0$ for a semisimple $L$, from the Killing form.
3. Let $L$ be semisimple over $k \subseteq \mathbb{C}$. Is the map $\operatorname{ad} \colon L \to \mathfrak{gl}(L)$ injective?
:::
