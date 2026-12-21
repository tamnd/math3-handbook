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

The converse direction uses the criterion of the last section.

::: lemma lem:kill-rad-solvable (The radical of the Killing form is solvable)
Let $L$ be a Lie algebra over $k \subseteq \mathbb{C}$. Then $\operatorname{rad} \kappa$ is a solvable ideal, so $\operatorname{rad} \kappa \subseteq \operatorname{Rad} L$.
:::

::: proof
Put $S = \operatorname{rad} \kappa$. It is an ideal by @prop:kill-perp-ideal. By @prop:kill-ideal-restriction, $\kappa_S$ is the restriction of $\kappa$ to $S$, which is $0$. So $S$ is solvable by @cor:kill-solvable-killing. By the definition of $\operatorname{Rad} L$ it lies in $\operatorname{Rad} L$.
:::

The inclusion can be strict: for $\mathfrak{b}_2$ the left side has dimension $2$, and $\operatorname{Rad} \mathfrak{b}_2 = \mathfrak{b}_2$ has dimension $3$. But the two spaces are $0$ at the same time, and that is the criterion.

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

::: corollary cor:kill-complexify (Extension of scalars)
Let $L \neq 0$ be a real Lie algebra. Then $L$ is semisimple if and only if its complexification $L_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} L$ is semisimple.
:::

::: proof
The bracket of $L_{\mathbb{C}}$ is the complex bilinear extension of the bracket of $L$. A basis $x_1, \dots, x_d$ of $L$ is a complex basis $1 \otimes x_1, \dots, 1 \otimes x_d$ of $L_{\mathbb{C}}$ (@def:tp-complexification), with the same structure constants. By @eq:kill-gram the two Killing forms have the same matrix. Its determinant is nonzero in $\mathbb{R}$ exactly when it is nonzero in $\mathbb{C}$.
:::

From the definition this is less direct, because $L_{\mathbb{C}}$ can have more ideals than those that come from $L$.

## Examples

::: example ex:kill-semisimple (The running algebras)
Let $k \subseteq \mathbb{C}$.

1. For $n \ge 2$, $\mathfrak{sl}_n$ is semisimple. By @prop:kill-sl-n we need that $\operatorname{tr}(xy)$ is nondegenerate on $\mathfrak{sl}_n$. Let $x$ have trace $0$ and $\operatorname{tr}(xy) = 0$ for all $y$ of trace $0$. This also holds for $y = I$, and $\mathfrak{gl}_n = \mathfrak{sl}_n + kI$. So $0 = \operatorname{tr}(xE_{ji}) = x_{ij}$ for all $i$ and $j$, and $x = 0$. For $n = 2$ and $n = 3$ the determinants are $-128$ and $-5038848$.
2. For $n \ge 3$, $\mathfrak{so}_n$ is semisimple. Here $\operatorname{tr}(x(E_{ij} - E_{ji})) = x_{ji} - x_{ij} = -2x_{ij}$, so only $x = 0$ is orthogonal to everything, and the constant $n - 2$ is not $0$.
3. For $n \ge 1$, $\mathfrak{sp}_{2n}$ is semisimple. If $x \in \mathfrak{sp}_{2n}$, then $x^{\mathsf T}$ is in $\mathfrak{sp}_{2n}$ too: transpose $x = Jx^{\mathsf T}J$. The entries of $x$ may be complex, so we use $y = \bar{x}^{\mathsf T}$, which satisfies the same equation over $\mathbb{C}$. If $x$ is orthogonal to $\mathfrak{sp}_{2n}$, it is also orthogonal to its complex span, which contains $y$. So $0 = \operatorname{tr}(x\bar{x}^{\mathsf T}) = \sum_{i,j} |x_{ij}|^2$, and $x = 0$.
4. The algebras $\mathfrak{b}_2$, $\mathfrak{n}_3$ and $\mathfrak{gl}_n$ have a degenerate Killing form, by Section 4.1 and Section 4.3. So they are not semisimple. For $\mathfrak{gl}_n$ the abelian ideal $kI$ is in the radical.
:::

The proof gives more than a yes or no. When $\kappa$ is degenerate, its radical is a nonzero solvable ideal, and linear algebra over $k$ finds it.

::: algorithm alg:kill-radical (The radical of the Killing form)
Input: structure constants over $\mathbb{Q}$ of a Lie algebra $L$ of dimension $d \ge 1$. Output: a basis of $\operatorname{rad} \kappa$, and the answer whether $L$ is semisimple.

1. Find the matrix $K$ of $\kappa$ by @alg:kill-gram.
2. Bring $K$ to reduced row echelon form over $\mathbb{Q}$, and read off a basis of the space of the columns $v$ with $Kv = 0$.
3. Return the elements of $L$ with these coordinates. If there are none, $L$ is semisimple. Otherwise it is not.
:::

The coordinates $v$ with $Kv = 0$ are those of the radical by @def:form-nondegenerate, and the answer in step 3 is @thm:kill-cartan-semisimple. For $\mathfrak{gl}_2$ the function `Radical` of the Go package returns the one vector $(1, 0, 0, 1)$, the identity matrix. For $\mathfrak{n}_3$ it returns the whole space.

::: example ex:kill-affine (An algebra with a semisimple part)
Let $L$ be the algebra of the $3 \times 3$ matrices with a block $a \in \mathfrak{sl}_2$ in the top left corner, a column $v \in k^2$ in the places $(1, 3)$ and $(2, 3)$, and zeros elsewhere. It has dimension $5$. @exr:kill-affine shows that $\kappa(x, y) = 5\operatorname{tr}(ab)$ when $x$ and $y$ have the blocks $a$ and $b$. In the basis $e$, $h$, $f$, $E_{13}$, $E_{23}$ the rank of $\kappa$ is $3$, and $\operatorname{rad} \kappa$ is the span of $E_{13}$ and $E_{23}$. Here $\operatorname{rad} \kappa = \operatorname{Rad} L$.
:::

::: check chk:kill-semisimplicity
1. Let $L$ have dimension $3$ over $\mathbb{C}$ with $[t, u] = u$, $[t, v] = -v$ and $[u, v] = 0$. Find the rank of $\kappa$. Is $L$ semisimple?
2. Show that $Z(L) = 0$ for a semisimple $L$, from the Killing form.
3. Let $L$ be semisimple over $k \subseteq \mathbb{C}$. Is the map $\operatorname{ad} \colon L \to \mathfrak{gl}(L)$ injective?
:::
