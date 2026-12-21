---
title: The radical and semisimple algebras
---

Every Lie algebra $L$ of finite dimension has a largest solvable ideal $\operatorname{Rad} L$ (@def:nsol-radical). This section looks at the algebras with no solvable part, which the rest of the volume studies. The field $k$ is any field until the examples, which are over $\mathbb{C}$.

::: definition def:nsol-semisimple (Semisimple Lie algebra)
A Lie algebra $L$ of finite dimension is a **semisimple Lie algebra** when $L \ne 0$ and $\operatorname{Rad} L = 0$.
:::

So $L$ is semisimple when it is not $0$ and its only solvable ideal is $0$. The zero algebra is excluded by convention, as the zero ring is excluded from the fields.

::: example ex:nsol-semisimple-examples (Semisimple or not)
1. Let $L$ be simple, as in Chapter 1: $L$ is not abelian, and its only ideals are $0$ and $L$. Then $[L, L]$ is a nonzero ideal, so $[L, L] = L$ and $L^{(i)} = L$ for all $i$. So $L$ is not solvable, and $\operatorname{Rad} L$ is $0$. Thus each simple Lie algebra is semisimple. In particular $\mathfrak{sl}_2$ is semisimple when $k$ has characteristic other than $2$.
2. A solvable algebra $L \ne 0$, such as $\mathfrak{b}_n$ or $\mathfrak{n}_n$, has $\operatorname{Rad} L = L$, so it is not semisimple.
3. The scalar matrices $kI$ form an abelian ideal of $\mathfrak{gl}_n$, so $\mathfrak{gl}_n$ is not semisimple.
:::

::: pitfall
The hypothesis on the characteristic in item 1 matters. If $k$ has characteristic $2$, then $[h, e] = 2e = 0$ and $[h, f] = -2f = 0$ in $\mathfrak{sl}_2$, and $[e, f] = h$. So $h$ is central, and $\mathfrak{sl}_2$ is the Heisenberg algebra. It is nilpotent, and $\operatorname{Rad} \mathfrak{sl}_2 = \mathfrak{sl}_2$.
:::

The quotient by the radical removes all of the solvable part at once.

::: proposition prop:nsol-quotient-semisimple (The quotient by the radical)
Let $L$ be a Lie algebra of finite dimension that is not solvable. Then $L/\operatorname{Rad} L$ is semisimple.
:::

::: proof
Write $R = \operatorname{Rad} L$. Since $L$ is not solvable, $R \ne L$, so $L/R \ne 0$. Let $\bar{J}$ be a solvable ideal of $L/R$. By the correspondence of ideals in Chapter 1, $\bar{J} = J/R$ for an ideal $J$ of $L$ that contains $R$. Both $R$ and $J/R$ are solvable, so $J$ is solvable by part 3 of @prop:nsol-solvable-closed. So $J \subseteq R$, and $\bar{J} = 0$.
:::

The next test for semisimplicity looks only at abelian ideals. Chapter 4 uses it with the Killing form.

::: proposition prop:nsol-no-abelian (No abelian ideals)
Let $L \ne 0$ be a Lie algebra of finite dimension. Then $L$ is semisimple if and only if $L$ has no nonzero abelian ideal.
:::

::: proof
An abelian ideal is solvable, so it lies in $\operatorname{Rad} L$. Thus if $L$ is semisimple, every abelian ideal is $0$. Conversely, suppose that $R = \operatorname{Rad} L \ne 0$. Since $R$ is solvable, some derived term $R^{(m)}$ is not $0$ while $R^{(m+1)} = 0$. Each $R^{(i)}$ is an ideal of $L$, by induction on $i$, since $[I, J]$ is an ideal of $L$ when $I$ and $J$ are ideals (@sec:nsol-solvable). So $R^{(m)}$ is a nonzero ideal of $L$, and $[R^{(m)}, R^{(m)}] = R^{(m+1)} = 0$ shows that it is abelian.
:::

The proof gives more: when $R \ne 0$, the last nonzero term of its derived series is an abelian ideal of $L$. @exr:nsol-no-abelian replaces abelian ideals by nilpotent ideals.

::: example ex:nsol-radical-gl2 (The radical of the general linear algebra)
Let $k = \mathbb{C}$. Define $\pi \colon \mathfrak{gl}_2 \to \mathfrak{sl}_2$ by

$$
\pi(x) = x - \frac{\operatorname{tr} x}{2} I.
$$

It is linear and onto, with kernel $\mathbb{C}I$. It respects brackets, since $I$ is central: $[\pi(x), \pi(y)] = [x, y]$, and $[x, y]$ has trace $0$, so $\pi([x, y]) = [x, y]$. So $\mathfrak{gl}_2/\mathbb{C}I \cong \mathfrak{sl}_2$. Now $\pi(\operatorname{Rad} \mathfrak{gl}_2)$ is a solvable ideal of $\mathfrak{sl}_2$, by @prop:nsol-solvable-closed, so it is $0$. Thus $\operatorname{Rad} \mathfrak{gl}_2 \subseteq \mathbb{C}I$. The line $\mathbb{C}I$ is an abelian ideal, so $\operatorname{Rad} \mathfrak{gl}_2 = \mathbb{C}I$ (@fig:nsol-radical). Here $\mathfrak{gl}_2 = \mathfrak{sl}_2 \oplus \mathbb{C}I$ as vector spaces, and $\mathfrak{sl}_2$ is a subalgebra that maps onto the quotient.
:::

::: figure fig:nsol-radical {fig=a9-nsol-radical width=0.9}
The algebra $\mathfrak{gl}_2$ as a box of dimension $4$, cut into the radical $\mathbb{C}I$ of dimension $1$ and the subalgebra $\mathfrak{sl}_2$ of dimension $3$. An arrow labelled $\pi$ maps $\mathfrak{gl}_2$ onto $\mathfrak{sl}_2$ and sends $\mathbb{C}I$ to $0$.
:::

The splitting of $\mathfrak{gl}_2$ is a case of a general theorem of Levi. Let $L$ be a Lie algebra of finite dimension over a field of characteristic $0$. Then Levi's theorem says that $L$ has a subalgebra $S$ with $L = S \oplus \operatorname{Rad} L$ as vector spaces. Such an $S$ maps onto $L/\operatorname{Rad} L$ with kernel $S \cap \operatorname{Rad} L = 0$, so $S$ is isomorphic to $L/\operatorname{Rad} L$. By @prop:nsol-quotient-semisimple, $S$ is $0$ or semisimple. We state the theorem without proof. A proof is in [@jacobson1962]. The preface of [@humphreys1972] lists it among the topics that the book leaves to a second course. Chapter 5 comes back to it with Weyl's theorem on complete reducibility.

The subalgebra $S$ need not commute with $\operatorname{Rad} L$, as the next example shows. So $L$ need not be the direct sum of $S$ and $\operatorname{Rad} L$ as Lie algebras.

::: example ex:nsol-levi-affine (A Levi splitting that is not a product)
In $\mathfrak{gl}_3$ over $\mathbb{C}$, let $L$ be the set of matrices with a block $a \in \mathfrak{sl}_2$ in the top left corner, any entries in column $3$ above the diagonal, and $0$ elsewhere. Let $V$ be the span of $E_{13}$ and $E_{23}$, and let $S$ be the copy of $\mathfrak{sl}_2$ in the block. For $a \in S$, the bracket $[a, E_{i3}]$ is the column $a e_i$ placed in column $3$, and $[E_{13}, E_{23}] = 0$. So $V$ is an abelian ideal, and $L/V \cong \mathfrak{sl}_2$. As in @ex:nsol-radical-gl2, $\operatorname{Rad} L = V$, and $L = S \oplus V$. But $[E_{11} - E_{22}, E_{13}] = E_{13}$, so $S$ acts on $V$ as on the natural module $\mathbb{C}^2$, and $[S, V] = V$.
:::

The chapter now has its two ends. Engel and Lie describe the solvable part: over $\mathbb{C}$, a solvable algebra acts on each module of finite dimension by triangular matrices. Levi's theorem splits off a semisimple part. Chapter 4 gives the Killing form, a test for semisimplicity with a trace. Chapter 5 shows that each semisimple algebra is a direct sum of simple ones.

::: check chk:nsol-semisimple
1. Is the algebra $L_\mu$ of @prop:nsol-dim-three semisimple? Give its radical.
2. Let $L = \mathfrak{sl}_2 \oplus \mathbb{C}z$ with $z$ central. Find $\operatorname{Rad} L$.
3. Show that a semisimple $L$ has $Z(L) = 0$.
:::
