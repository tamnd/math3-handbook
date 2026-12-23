---
title: "Link: semisimple Lie algebras"
---

This section is for readers of A9, and all Lie algebras here have finite dimension over $\mathbb{C}$. A9 proves the theorem of Poincaré, Birkhoff and Witt (@thm:pbw-theorem), so the resolution of @thm:lieh-resolution is complete with it. A Lie algebra $\mathfrak{g} \neq 0$ is semisimple when $0$ is its only solvable ideal (@def:nsol-semisimple). For these algebras we prove the lemmas of Whitehead, and then the theorem of Levi that A9 states.

::: theorem thm:lieh-whitehead-semisimple (Whitehead's lemmas) {lean="none: the statement uses Lie algebra cohomology as Ext over the enveloping algebra, which Mathlib does not have"}
Let $\mathfrak{g}$ be a semisimple Lie algebra over $\mathbb{C}$ and $M$ a $\mathfrak{g}$-module of finite dimension. Then $H^1(\mathfrak{g}, M) = 0$ and $H^2(\mathfrak{g}, M) = 0$. If $M$ is simple and not trivial, then $H^q(\mathfrak{g}, M) = 0$ for all $q$.
:::

::: proof
Let $M$ be simple and not trivial. The elements that act as $0$ on $M$ form an ideal $I \neq \mathfrak{g}$. By @cor:kill-ideals and @thm:kill-simple-ideals, $\mathfrak{g} = I \oplus I'$ with a semisimple ideal $I' \cong \mathfrak{g}/I$, and $M$ is a faithful $I'$-module. Let $\beta$ be the trace form of $M$ on $I'$, with the dual bases $x_i$ and $y_i$ of $I'$, and put $c = \sum_i x_iy_i \in U(I') \subseteq U(\mathfrak{g})$. The computation in the proof of @prop:ssla-casimir-commutes uses only brackets, so it holds in $U(I')$. Since $[I, I'] = 0$, $c$ is in the center of $U(\mathfrak{g})$. Also $\varepsilon(c) = 0$. By @prop:ssla-casimir-scalar $c$ acts on $M$ as the number $\dim I'/\dim M \neq 0$. So $H^q(\mathfrak{g}, M) = 0$ by @lem:lieh-central.

For the trivial module, $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$ by @cor:kill-ideals, and so $H^1(\mathfrak{g}, \mathbb{C}) = 0$. By induction on the dimension, as in @thm:lieh-whitehead, $H^1(\mathfrak{g}, M) = 0$ for all $M$. This is also @prop:ssla-whitehead.

Let $f \in C^2(\mathfrak{g}, \mathbb{C})$ be a cocycle. Define $\varphi\colon \mathfrak{g} \to \mathfrak{g}^\ast = \operatorname{Hom}(\mathfrak{g}, \mathbb{C})$ by $\varphi(x)(z) = f(x, z)$. By @eq:lieh-hom-module $(x\varphi(y))(z) = -f(y, [x, z])$. With $df = 0$ from @eq:lieh-low we get
$$ \big(x\varphi(y) - y\varphi(x) - \varphi([x, y])\big)(z) = f([x, z], y) - f([y, z], x) - f([x, y], z) = 0 . $$
So $\varphi$ is a derivation into $\mathfrak{g}^\ast$, hence $\varphi(x) = x\lambda$ for some $\lambda \in \mathfrak{g}^\ast$. This means that $f(x, z) = -\lambda([x, z]) = (d\lambda)(x, z)$. So $H^2(\mathfrak{g}, \mathbb{C}) = 0$, and induction gives $H^2(\mathfrak{g}, M) = 0$.
:::

The proof of @cor:lieh-reducible needs only $H^1 = 0$. So it is a second proof of Weyl's theorem (@thm:ssla-weyl). From $H^2 = 0$ we get a new theorem. The radical $\operatorname{Rad}\mathfrak{g}$ is the largest solvable ideal of $\mathfrak{g}$ (@def:nsol-radical).

::: theorem thm:lieh-levi (Levi) {lean="none: the proof needs the Levi decomposition, which Mathlib does not have"}
Let $\mathfrak{g}$ be a Lie algebra of finite dimension over $\mathbb{C}$ with the radical $\mathfrak{r}$. Then $\mathfrak{g}$ has a subalgebra $\mathfrak{s}$ with $\mathfrak{g} = \mathfrak{s} \oplus \mathfrak{r}$ as vector spaces.
:::

::: proof
We use induction on $\dim \mathfrak{r}$. If $\mathfrak{r} = 0$ or $\mathfrak{r} = \mathfrak{g}$, there is nothing to prove. Otherwise $\mathfrak{g}/\mathfrak{r}$ is semisimple (@prop:nsol-quotient-semisimple).

*First case: $\mathfrak{r}$ is abelian.* Then $\mathfrak{g}$ is an extension of $\mathfrak{g}/\mathfrak{r}$ by the abelian algebra $\mathfrak{r}$. Its class is in $H^2(\mathfrak{g}/\mathfrak{r}, \mathfrak{r}) = 0$, so it splits by @thm:lieh-extensions. Take for $\mathfrak{s}$ the image of the splitting.

*Second case: $\mathfrak{r}' = [\mathfrak{r}, \mathfrak{r}] \neq 0$.* By the Jacobi identity $\mathfrak{r}'$ is an ideal of $\mathfrak{g}$, and $\mathfrak{r}' \neq \mathfrak{r}$ since $\mathfrak{r}$ is solvable. The radical of $\mathfrak{g}/\mathfrak{r}'$ is $\mathfrak{r}/\mathfrak{r}'$, of smaller dimension. By induction $\mathfrak{g}/\mathfrak{r}' = \mathfrak{l}/\mathfrak{r}' \oplus \mathfrak{r}/\mathfrak{r}'$ for a subalgebra $\mathfrak{l}$ of $\mathfrak{g}$ that contains $\mathfrak{r}'$. Here $\mathfrak{l}/\mathfrak{r}' \cong \mathfrak{g}/\mathfrak{r}$ is semisimple, so $\mathfrak{r}'$ is the radical of $\mathfrak{l}$. By induction again $\mathfrak{l} = \mathfrak{s} \oplus \mathfrak{r}'$. Then $\mathfrak{g} = \mathfrak{l} + \mathfrak{r} = \mathfrak{s} + \mathfrak{r}$, and $\mathfrak{s} \cap \mathfrak{r} \subseteq \mathfrak{l} \cap \mathfrak{r} = \mathfrak{r}'$ gives $\mathfrak{s} \cap \mathfrak{r} = 0$.
:::

This is Wedderburn's principal theorem once more, with the radical in place of $J$ and $H^2(\mathfrak{g}/\mathfrak{r}, -)$ in place of $HH^2(A/J, -)$. In @ex:nsol-levi-affine one sees $\mathfrak{s} \cong \mathfrak{sl}_2$ and $\mathfrak{r} = \mathbb{C}^2$.

::: check chk:lieh-semisimple
1. Find $\mathfrak{s}$ and $\mathfrak{r}$ for $\mathfrak{g} = \mathfrak{gl}_n(\mathbb{C})$.
2. Is $\mathfrak{s}$ unique in @ex:nsol-levi-affine?
:::
