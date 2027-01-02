---
title: Products that are zero
---

The quadrangles of @sec:gpol-classical come from forms on vector spaces. For hexagons we need more than a form: we need a product. @sec:gpol-hexagon builds a generalized hexagon from the split octonions of Chapter 6. Its points are the lines $\langle x \rangle$ with $x^2 = 0$, and two points are collinear when the product of their vectors is $0$. This section proves the three facts about zero products that the hexagon needs. The tools are the rules of @thm:ndpl-doubling, and no other property of the octonions.

## The split octonions

In this section $F$ is a field. We use the algebra of the last paragraph of @sec:ndpl-doubling.

::: definition def:gpol-split-octonions (Split octonions) {lean="none: Mathlib has no Cayley-Dickson doubling and no octonions"}
Let $Q = M_2(F)$, with the adjugate $a \mapsto \bar a$ as conjugation. The **split octonions** over $F$ are the Cayley-Dickson doubling $C$ of $Q$ by $\gamma = 1$ (@def:ndpl-doubling). So $C = Q \oplus Q$ has the product, the conjugation and the norm
$$ (a, b)(c, d) = (a c + \bar d \, b, \ d a + b \, \bar c), \qquad \overline{(a, b)} = (\bar a, -b), \qquad N(a, b) = \det a - \det b . $$
The trace of $x = (a, b)$ is $t(x) = x + \bar x$. Let $V$ be the set of the elements $x \in C$ with $t(x) = 0$.
:::

For $x = (a, b)$ we have $x + \bar x = (a + \bar a, 0)$, and $a + \bar a$ is the trace of the matrix $a$ times the unit matrix. So $t(x) = \operatorname{tr} a$, as an element of $F \subseteq C$. The map $t$ is linear and not $0$, so $V$ is a subspace of dimension $7$ of the space $C$ of dimension $8$.

We write $N(x, y) = N(x + y) - N(x) - N(y)$ for the polar form of the norm. For a matrix $a$ with the entries $a_{11}, a_{12}, a_{21}, a_{22}$, the polar form of the determinant is
$$ \det(a + c) - \det a - \det c = a_{11} c_{22} + a_{22} c_{11} - a_{12} c_{21} - a_{21} c_{12} . $$ {#eq:gpol-det-polar}
So $N((a, b), (c, d))$ is the value of @eq:gpol-det-polar for $a, c$ minus its value for $b, d$.

The matrix units $E_{11}, E_{12}, E_{21}, E_{22}$ have one entry $1$ and the other entries $0$. We use the products $E_{ij} E_{jk} = E_{ik}$ and $E_{ij} E_{lk} = 0$ for $j \ne l$, and the adjugates
$$ \bar E_{11} = E_{22}, \qquad \bar E_{22} = E_{11}, \qquad \bar E_{12} = -E_{12}, \qquad \bar E_{21} = -E_{21} . $$

::: lemma lem:gpol-octonion-rules (Rules for the split octonions) {lean="none: this library has not stated it yet"}
Let $x, y, v \in C$.

1. $N(x, y) = t(x \bar y)$, and $t(x y) = N(x, \bar y)$. If $N(x, y) = 0$ for all $y \in C$, then $x = 0$.
2. $V$ is the set of the elements $x$ with $N(x, 1) = 0$. For $x \in V$ we have $\bar x = -x$ and $x^2 = -N(x)$.
3. For $x, y \in V$ we have $y x = \overline{x y}$ and $x y + y x = -N(x, y)$.
4. $\bar x (y v) + \bar y (x v) = N(x, y) \, v$.
5. $x (x v) = x^2 v$ and $(v x) x = v x^2$, and $N(x v) = N(x) N(v)$.
:::

::: proof
Part 1. By part 1 of @thm:ndpl-doubling, the conjugation of $C$ satisfies $\overline{\bar u} = u$ and $\overline{u v} = \bar v \bar u$, and $u \bar u = N(u)$. So
$$ N(x + y) = (x + y)(\bar x + \bar y) = N(x) + N(y) + x \bar y + y \bar x . $$
Here $y \bar x = \overline{x \bar y}$, so $x \bar y + y \bar x = t(x \bar y)$, and $N(x, y) = t(x \bar y)$. This is @eq:ndpl-norm-sum for $C$. Put $\bar y$ for $y$: then $N(x, \bar y) = t(x y)$. Now let $x = (a, b)$ with $N(x, y) = 0$ for all $y$. Take $y = (c, 0)$ with $c = E_{22}, E_{11}, E_{21}, E_{12}$. By @eq:gpol-det-polar this gives $a_{11} = 0$, $a_{22} = 0$, $-a_{12} = 0$ and $-a_{21} = 0$. So $a = 0$, and $y = (0, d)$ gives $b = 0$ in the same way.

Part 2. By part 1, $N(x, 1) = t(x \bar 1) = t(x)$, since $\bar 1 = 1$. Let $x \in V$. Then $\bar x = t(x) - x = -x$. By the proof of part 4 of @thm:ndpl-doubling, $x^2 = t(x) x - N(x) = -N(x)$.

Part 3. By part 1 of @thm:ndpl-doubling and part 2, $\overline{x y} = \bar y \, \bar x = (-y)(-x) = y x$. Also $x + y \in V$, so by part 2
$$ x y + y x = (x + y)^2 - x^2 - y^2 = -N(x + y) + N(x) + N(y) = -N(x, y) . $$

Part 4. Part 3 of @thm:ndpl-doubling says $\bar u (u v) = N(u) v$ for all $u$. Put $u = x + y$. The left side is $\bar x (x v) + \bar x (y v) + \bar y (x v) + \bar y (y v)$, and the right side is $N(x) v + N(y) v + N(x, y) v$. Subtract the two identities for $u = x$ and $u = y$.

Part 5. These are parts 4 and 2 of @thm:ndpl-doubling.
:::

## The kernel of a point

Let $x \in V$ with $x \ne 0$ and $x^2 = 0$. By part 2 of @lem:gpol-octonion-rules, this means $N(x) = 0$. We write $L_x$ for the linear map $C \to C$, $v \mapsto x v$, and we put
$$ K_x = \{ y \in V : x y = 0 \} . $$

::: lemma lem:gpol-kernel (The kernel) {lean="none: this library has not stated it yet"}
Let $x \in V$ with $x \ne 0$ and $x^2 = 0$.

1. The kernel of $L_x$ is equal to its image, and it has dimension $4$.
2. $K_x$ is a subspace of dimension $3$ of $V$, and $x \in K_x$.
3. $N(y) = 0$ and $N(y, z) = 0$ for all $y$ and $z$ in the kernel of $L_x$. So $y^2 = 0$ for each $y \in K_x$.
4. For $y \in V$ we have $x y = 0$ if and only if $y x = 0$, and then $N(x, y) = 0$.
:::

::: proof
Part 1. By part 5 of @lem:gpol-octonion-rules, $x (x v) = x^2 v = 0$ for each $v$. So the image of $L_x$ lies in its kernel. By part 1 of @lem:gpol-octonion-rules there is $w \in C$ with $N(x, w) \ne 0$, since $x \ne 0$. Let $v$ be in the kernel of $L_x$. Part 4 of @lem:gpol-octonion-rules, with $w$ in place of $y$, gives $\bar x (w v) + \bar w (x v) = N(x, w) v$. Here $x v = 0$ and $\bar x = -x$, so
$$ v = -N(x, w)^{-1} \, x (w v) . $$
So $v$ is in the image of $L_x$. Thus the kernel and the image are equal. Their dimensions have the sum $8$, so each is $4$.

Part 2. The set $K_x$ is the intersection of the kernel of $L_x$ with $V$, so it is a subspace, and $x \in K_x$ since $x^2 = 0$. The element $x \bar w$ is in the image of $L_x$, so it is in the kernel. By part 1 of @lem:gpol-octonion-rules, $t(x \bar w) = N(x, w) \ne 0$, so $x \bar w \notin V$. So the kernel of $L_x$, of dimension $4$, is not a subset of the hyperplane $V$, and its intersection with $V$ has dimension $3$.

Part 3. Let $y$ be in the kernel of $L_x$. By part 1, $y = x v$ for some $v$, and $N(y) = N(x) N(v) = 0$ by part 5 of @lem:gpol-octonion-rules. For $y$ and $z$ in the kernel, $y + z$ is in the kernel too, so $N(y, z) = N(y + z) - N(y) - N(z) = 0$. For $y \in K_x$ we get $y^2 = -N(y) = 0$ by part 2 of @lem:gpol-octonion-rules.

Part 4. By part 3 of @lem:gpol-octonion-rules, $y x$ is the conjugate of $x y$. The conjugation is a bijection with $\bar 0 = 0$, so $x y = 0$ if and only if $y x = 0$. Then $N(x, y) = -(x y + y x) = 0$.
:::

::: example ex:gpol-kernel (A kernel)
Let $x = (E_{12}, 0)$. Then $t(x) = \operatorname{tr} E_{12} = 0$ and $N(x) = \det E_{12} = 0$, so $x \in V$ and $x^2 = 0$. For $y = (c, d)$ the product is
$$ x y = (E_{12} \, c, \ d \, E_{12}) , $$
since $\bar d \cdot 0 = 0$ and $0 \cdot \bar c = 0$. The matrix $E_{12} c$ has the first row $(c_{21}, c_{22})$ and the second row $0$. The matrix $d E_{12}$ has the first column $0$ and the second column $(d_{11}, d_{21})$. So $x y = 0$ if and only if $c_{21} = c_{22} = d_{11} = d_{21} = 0$. This is a subspace of dimension $4$, as part 1 of @lem:gpol-kernel says. In it, $t(y) = c_{11}$, so
$$ K_x = \langle \, x, \ y, \ z \, \rangle \qquad \text{with} \quad y = (0, E_{12}), \quad z = (0, E_{22}) . $$
The products in $K_x$ are not all $0$. For $(0, d)(0, d') = (\bar d' d, 0)$ we get
$$ y z = (\bar E_{22} E_{12}, 0) = (E_{11} E_{12}, 0) = x , \qquad z y = (\bar E_{12} E_{22}, 0) = (-E_{12} E_{22}, 0) = -x . $$
Also $y^2 = (-E_{12} E_{12}, 0) = 0$ and $z^2 = (E_{11} E_{22}, 0) = 0$, as part 3 of @lem:gpol-kernel says. The element $w = (E_{21}, 0)$ has $N(x, w) = -1$ by @eq:gpol-det-polar, and $x \bar w = (E_{12} \cdot (-E_{21}), 0) = (-E_{11}, 0)$. This element is in the kernel of $L_x$ and has the trace $-1$, as in the proof of part 2.
:::

## No plane of zero products

In @ex:gpol-kernel the product $y z$ of two elements of $K_x$ is a multiple of $x$, and it is not $0$. The next two lemmas show that this always happens.

::: lemma lem:gpol-no-plane (No plane of zero products) {lean="none: this library has not stated it yet"}
There is no subspace $U$ of $V$ of dimension $3$ with $u u' = 0$ for all $u, u' \in U$.
:::

::: proof
Suppose that $U$ is such a subspace. Let $x$ and $y$ be two linearly independent elements of $U$. Then $x^2 = 0$, and $x u = 0$ for all $u \in U$. So $U$ lies in the kernel of $L_x$, which has dimension $4$ by @lem:gpol-kernel.

The map $C \to F^2$, $w \mapsto (N(x, w), N(y, w))$, is linear and onto. Indeed, otherwise its image has dimension at most $1$. Then there is $(\alpha, \beta) \ne (0, 0)$ with $\alpha N(x, w) + \beta N(y, w) = 0$ for all $w$, that is, $N(\alpha x + \beta y, w) = 0$ for all $w$. By part 1 of @lem:gpol-octonion-rules, $\alpha x + \beta y = 0$, against the independence. So there is $w$ with $N(x, w) = 0$ and $N(y, w) = 1$.

Let $v \in U$, so $x v = 0$ and $y v = 0$. Part 4 of @lem:gpol-octonion-rules for the pair $x, w$ gives $\bar x (w v) + \bar w (x v) = 0$, so $x (w v) = 0$ since $\bar x = -x$. For the pair $y, w$ it gives $\bar y (w v) + \bar w (y v) = v$, so
$$ y (w v) = -v . $$
So the set $w U = \{ w v : v \in U \}$ lies in the kernel of $L_x$. The map $v \mapsto w v$ is linear and injective on $U$, since $y(wv) = -v$. So $w U$ has dimension $3$. Now $U$ and $w U$ are two subspaces of dimension $3$ in a space of dimension $4$, so their intersection has dimension at least $3 + 3 - 4 = 2$. Take $u \ne 0$ in $U \cap w U$, with $u = w v$ and $v \in U$. Then $v \ne 0$, since $u \ne 0$. As $u \in U$, we have $y u = 0$. But $y u = y (w v) = -v \ne 0$. This is a contradiction.
:::

::: lemma lem:gpol-kernel-products (Products in a kernel) {lean="none: this library has not stated it yet"}
Let $x \in V$ with $x \ne 0$ and $x^2 = 0$, and let $y, z \in K_x$. Then $y z \in \langle x \rangle$. If $x$, $y$ and $z$ are linearly independent, then $y z \ne 0$, and $K_x = \langle x, y, z \rangle$.
:::

::: proof
First let $x$, $y$, $z$ be linearly dependent, with $\alpha x + \beta y + \gamma z = 0$ and $(\alpha, \beta, \gamma) \ne (0, 0, 0)$. If $\gamma \ne 0$, then $z \in \langle x, y \rangle$, and $y z$ is a combination of $y x = 0$ and $y^2 = 0$, by part 4 and part 3 of @lem:gpol-kernel. If $\gamma = 0$, then $\beta \ne 0$, since $x \ne 0$. So $y \in \langle x \rangle$, and $y z$ is a multiple of $x z = 0$. In both cases $y z = 0 \in \langle x \rangle$.

Now let $x$, $y$, $z$ be linearly independent. They lie in $K_x$, which has dimension $3$ by @lem:gpol-kernel, so $K_x = \langle x, y, z \rangle$. We show that $y z \in K_x$. By part 4 of @lem:gpol-kernel, $N(x, y) = 0$. Part 4 of @lem:gpol-octonion-rules then gives $\bar x (y v) + \bar y (x v) = 0$ for all $v$, so $x (y v) = -y (x v)$. For $v = z$ we get $x (y z) = -y (x z) = 0$. Also $t(y z) = N(y, \bar z) = -N(y, z) = 0$ by part 1 of @lem:gpol-octonion-rules and part 3 of @lem:gpol-kernel. So $y z \in V$, and $y z \in K_x$.

Write $y z = \alpha x + \beta y + \gamma z$. By part 5 of @lem:gpol-octonion-rules and $y^2 = 0$, we have $y (y z) = y^2 z = 0$. On the other side, $y (\alpha x + \beta y + \gamma z) = \gamma \, y z$, since $y x = 0$ and $y^2 = 0$. So $\gamma \, y z = 0$. In the same way $(y z) z = y z^2 = 0$, and $(\alpha x + \beta y + \gamma z) z = \beta \, y z$, since $x z = 0$ and $z^2 = 0$. So $\beta \, y z = 0$.

Suppose that $y z = 0$. Then $z y = \overline{y z} = 0$ by part 3 of @lem:gpol-octonion-rules. So all products of two of the elements $x$, $y$, $z$ are $0$, and by bilinearity all products of two elements of $K_x$ are $0$. This is not possible, by @lem:gpol-no-plane. So $y z \ne 0$. Then $\beta = \gamma = 0$, and $y z = \alpha x \in \langle x \rangle$.
:::

So the plane $\mathbf{P}(K_x)$ has a special point $\langle x \rangle$. Two points $\langle y \rangle$ and $\langle z \rangle$ of this plane have the product $y z = 0$ if they lie on a common line with $\langle x \rangle$, and $y z \ne 0$ otherwise. @sec:gpol-hexagon uses this fact in each step.

The listing has the product of the split octonions. An element is stored as the eight entries of the pair $(a, b)$ of matrices.

```go file=examples/G25/polygon/polygon.go region=octonions
```

The test `TestOctonions` checks the rules of @thm:ndpl-doubling over $\mathbb{F}_2$ for all pairs of elements, and over $\mathbb{F}_3$ for a part of the pairs. The test `TestKernels` checks over $\mathbb{F}_2$ and $\mathbb{F}_3$ that $K_x$ has $q^3$ elements and contains $x$ for each point, and that all products $y z$ with $y, z \in K_x$ lie in $\langle x \rangle$. @exr:gpol-63 asks you to count the elements $x \ne 0$ of $V$ with $x^2 = 0$ over $\mathbb{F}_2$ by hand.

::: check chk:gpol-octonions
1. Let $F$ have characteristic $2$. Is $1$ in $V$? Is $1^2 = 0$?
2. Let $x = (0, E_{11})$. Is $x \in V$? Compute $N(x)$ and $x^2$.
3. In @ex:gpol-kernel, compute $y z'$ for $z' = (0, E_{12} + E_{22})$.
:::
