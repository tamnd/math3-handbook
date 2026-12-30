---
title: Groups that have an order
---

A group is orderable when it has a total order that makes it an ordered group. Volume F8 studies orderable groups. Here we find the orderable abelian groups. We write them additively, so the condition of @prop:ogh-torsion-free reads: $ng = 0$ with $n \ge 1$ gives $g = 0$. We call a group with this property torsion-free.

::: theorem thm:ogh-levi (Orders of abelian groups) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
An [[abelian-group|abelian group]] $G$ is orderable exactly when it is torsion-free.
:::

::: proof
If $G$ has a total order kept by addition, then it is an l-group. So it is torsion-free by @prop:ogh-torsion-free.

Conversely, let $G$ be torsion-free. We first build a vector space over $\mathbb{Q}$ that contains $G$. On the pairs $(g, n)$ with $g \in G$ and $n \in \mathbb{Z} \setminus \{0\}$, think of $g/n$, and put $(g, n) \sim (h, q)$ when $qg = nh$. This relation is reflexive and symmetric. Let $(g, n) \sim (h, q) \sim (k, l)$. Then
$$ q(lg) = l(qg) = l(nh) = n(lh) = n(qk) = q(nk) . $$ {#eq:ogh-transitive}
So $q(lg - nk) = 0$ with $q \ne 0$. Replace $q$ by $-q$ if $q < 0$. Then torsion-freeness gives $lg = nk$. So $\sim$ is transitive.

Let $V$ be the set of the classes, and write $g/n$ for the class of $(g, n)$. Put
$$ \frac{g}{n} + \frac{h}{q} = \frac{qg + nh}{nq} , \qquad \frac{a}{b} \cdot \frac{g}{n} = \frac{ag}{bn} \quad (a/b \in \mathbb{Q}) . $$ {#eq:ogh-hull}
If $g/n = g'/n'$, then $n'q(qg + nh) - nq(qg' + n'h) = q^2 (n'g - ng') = 0$, so the sum does not depend on the choice of $(g, n)$. For the product, $g/n = g'/n'$ and $a/b = a'/b'$ give $(bn')(ag) = (bn)(ag')$ and $(b'n)(ag) = (bn)(a'g)$. So the product does not depend on the choices either. The laws of a vector space over $\mathbb{Q}$ follow from those of $G$ after clearing denominators, as for the [[field-of-fractions|field of fractions]] in A4. The map $\iota(g) = g/1$ is a homomorphism, and $g/1 = 0/1$ gives $g = 0$, so $\iota$ is injective.

By @thm:fld-basis-exists, $V$ has a basis $B$; the proof uses Zorn's lemma, a form of the axiom of choice. By @thm:cho-well-ordering, $B$ has a total order, for example a well order; this is a second use of choice. For a countable $G$ the space $V$ is countable, and an enumeration of $V$ gives a basis and its order without choice. Each $v \ne 0$ in $V$ has a unique expression $v = \sum_{b \in B} q_b b$ with finitely many nonzero $q_b \in \mathbb{Q}$. Let $b_0$ be the least $b$ with $q_b \ne 0$, and let $P$ be the set of the $v \ne 0$ with $q_{b_0} > 0$, together with $0$.

We check the conditions of @prop:ogh-cone. Let $v, w \in P$ be nonzero, with least basis elements $b_0$ and $b_1$. If $b_0 < b_1$, then the first coefficient of $v + w$ is the coefficient $q_{b_0} > 0$ of $v$. If $b_0 = b_1$, it is the sum of two positive numbers. The case $b_1 < b_0$ is the same as the first one. So $v + w \in P$. The first coefficient of $-v$ is $-q_{b_0}$. So exactly one of $v$ and $-v$ lies in $P$ when $v \ne 0$, which gives $P \cap (-P) = \{0\}$ and $P \cup (-P) = V$. So $P$ is the positive cone of a total order of $V$ kept by addition.

Finally put $g \le h$ in $G$ when $\iota(g) \le \iota(h)$ in $V$. Since $\iota$ is an injective homomorphism, this is a total order of $G$ kept by addition.
:::

The order of $V$ is the lexicographic order of the coefficients, and any total order of $B$ works because each support is finite. Levi stated a form of the theorem in 1913, in the language of divisibility. His integral elements, the $g$ with $\{g, 1\} = 1$, play the part of the positive cone. His greatest common divisor $\{a, b\}$ plays the part of the meet [@levi1913, p. 226]. His Satz 8 treats an abelian group whose elements other than the unit have infinite order. In such a group one can define the integral elements so that any two elements have a greatest common divisor [@levi1913, p. 231]. He treats countable groups and makes his choices one at a time, so he needs no axiom of choice [@levi1913, pp. 227-228]. Clay and Rolfsen prove the theorem with a compactness argument [@clayrolfsen2015, Theorems 1.44 and 1.47], and so does Volume F8.

::: example ex:ogh-z3 (An order on ℤ³)
In $G = \mathbb{Z}^3$ we have $V = \mathbb{Q}^3$. Take the basis $v_1 = (1, 0, 0)$, $v_2 = (1, 1, 0)$, $v_3 = (1, 1, 1)$, ordered by $v_1 < v_2 < v_3$. A direct check gives
$$ (x, y, z) = (x - y) v_1 + (y - z) v_2 + z v_3 . $$ {#eq:ogh-z3}
For $u = (1, 0, -1)$ the coefficients are $(1, 1, -1)$. The least basis vector decides, so $u > 0$, although the last coefficient is negative. For $w = (0, 1, -5)$ they are $(-1, 6, -5)$, so $w < 0$. The standard basis $(1, 0, 0) < (0, 1, 0) < (0, 0, 1)$ gives the lexicographic order of $\mathbb{Z}^3$, since its coefficients are the coordinates. In that order $w > 0$. So the two bases give different orders.
:::

::: check chk:ogh-orderable

1. In $\mathbb{Z}^2$ take the basis $v_1 = (1, 1)$, $v_2 = (0, 1)$ with $v_1 < v_2$. Is $(1, 0)$ positive?
2. Why is $\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ not orderable?
:::
