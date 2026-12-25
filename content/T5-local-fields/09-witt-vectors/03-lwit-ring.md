---
title: The ring W(A)
---

Now $A$ is any ring. There is no condition on $p$ in $A$.

::: definition def:lwit-witt-vector (Witt vectors)
A **Witt vector** over $A$ is a sequence $x = (x_0, x_1, x_2, \ldots)$ of elements of $A$, its *components*. The set of all Witt vectors over $A$ is $W(A)$. For $x, y \in W(A)$ we define
$$ x + y = (S_n(x, y))_{n \geq 0} , \qquad xy = (P_n(x, y))_{n \geq 0} , \qquad -x = (I_n(x))_{n \geq 0} , $$ {#eq:lwit-operations}
where $S_n(x, y)$ is the value of $S_n$ for $X_i = x_i$ and $Y_i = y_i$, and in the same way for $P_n$ and $I_n$. We put $0 = (0, 0, 0, \ldots)$ and $1 = (1, 0, 0, \ldots)$.

The element $w_n(x) = w_n(x_0, \dots, x_n) \in A$ is the $n$-th **ghost component** of $x$. The map $w: W(A) \to A^{\mathbb{N}}$ with $w(x) = (w_0(x), w_1(x), \ldots)$ is the *ghost map*.
:::

::: lean def:lwit-witt-vector
:::

The polynomials were made so that
$$ w_n(x + y) = w_n(x) + w_n(y) , \qquad w_n(xy) = w_n(x)w_n(y) , \qquad w_n(-x) = -w_n(x) $$ {#eq:lwit-ghost-rules}
for all $x, y \in W(A)$ and all $n$. Also $w_n(0) = 0$ and $w_n(1) = 1$. In $A^{\mathbb{N}}$ we add and multiply in each place separately. So the sum can be formed in two ways, and @fig:lwit-ghost shows both for $A = \mathbb{Z}$.

::: figure fig:lwit-ghost {fig=t5-lwit-ghost width=0.95}
Two ways to add in $W(\mathbb{Z})$ for $p = 2$. Left: the first three components of $x = (1, 1, 0)$, of $y = (1, 0, 1)$ and of $x + y = (2, 0, -2)$. Right: the ghost components $(1, 3, 3)$, $(1, 1, 5)$ and $(2, 4, 8)$. The arrows are the ghost map. On the right the sum is formed in each place separately, on the left by $S_0, S_1, S_2$.
:::

A ring homomorphism $h: A \to B$ gives a map $W(h): W(A) \to W(B)$, $(x_0, x_1, \ldots) \mapsto (h(x_0), h(x_1), \ldots)$. It respects sum, product and negative, because the polynomials $S_n$, $P_n$, $I_n$ have whole coefficients. This is the place where @thm:lwit-integral is needed.

::: theorem thm:lwit-ring (Witt vectors form a ring)
1. For each ring $A$ the set $W(A)$ with the operations @eq:lwit-operations is a commutative ring with zero $0$ and unit $1$. The maps $w_n: W(A) \to A$ are ring homomorphisms.
2. For each ring homomorphism $h: A \to B$ the map $W(h)$ is a ring homomorphism. We have $W(\operatorname{id}) = \operatorname{id}$ and $W(h \circ g) = W(h) \circ W(g)$.
3. If $p$ is not a zero divisor in $A$, then the ghost map $w: W(A) \to A^{\mathbb{N}}$ is injective.
:::

::: proof
The plan is to prove the ring laws first where the ghost map is injective, and then to carry them to every ring with $W(h)$.

*Part 3.* Let $w(x) = w(y)$, and suppose that $x_i = y_i$ for $i < n$. Then $w_n(x) = w_n(y)$ gives $p^nx_n = p^ny_n$, so $x_n = y_n$. By induction $x = y$.

*Part 1 if $p$ is not a zero divisor in $A$.* By @eq:lwit-ghost-rules the injective map $w$ respects the three operations, $0$ and $1$. The ring laws hold in $A^{\mathbb{N}}$. For example $w((x + y)z) = w(xz + yz)$, and hence $(x + y)z = xz + yz$. The other laws follow in the same way.

*Part 1 in general.* Each ring law contains at most three elements $x, y, z \in W(A)$. Let $R = \mathbb{Z}[X_i, Y_i, Z_i : i \geq 0]$, and let $h: R \to A$ be the homomorphism with $h(X_i) = x_i$, $h(Y_i) = y_i$, $h(Z_i) = z_i$. Then $W(h)$ maps the vectors $(X_i)$, $(Y_i)$, $(Z_i)$ of $W(R)$ to $x, y, z$. The law holds in $W(R)$, since $p$ is not a zero divisor in $R$. The map $W(h)$ respects the operations, so the law holds for $x, y, z$. By @eq:lwit-ghost-rules the maps $w_n$ are homomorphisms.

*Part 2.* We saw before the theorem that $W(h)$ respects the operations. The two rules for composites follow from the definition of $W(h)$.
:::

::: lean thm:lwit-ring
:::

Part 2 says that $W$ is a *functor*: a rule for rings that also has a value for each homomorphism and respects composites. This is more than a formal remark. It is the tool of the proof, and we use it again in each of the next three sections. An identity between Witt vectors whose components are given by universal polynomials holds for all rings if it holds for polynomial rings over $\mathbb{Z}$. There we may compute with ghost components.

::: remark rem:lwit-one-structure (There is no choice)
Suppose that every set $W(A)$ has a second ring structure such that all $w_n$ and all $W(h)$ are homomorphisms. For $R$ as in the proof $w$ is injective, so both structures agree on $W(R)$. With $W(h)$ they agree on each $W(A)$. So the operations @eq:lwit-operations are forced by the ghost components.
:::

::: pitfall pit:lwit-ghost (Ghosts see little in characteristic p)
If $pA = 0$, then $w_n(x) = x_0^{p^n}$. All ghost components depend only on $x_0$, and the ghost map is far from injective. So an equation in $W(\mathbb{F}_p)$ cannot be checked by its ghost components. We must first lift it to a ring in which $p$ is not a zero divisor, as in the proof above.
:::

## Vectors of finite length

The components with index less than $n$ of $x + y$ and of $xy$ depend only on the components with index less than $n$ of $x$ and $y$. So we can cut off all vectors at the same place.

::: definition def:lwit-truncated (Truncated Witt vectors)
A **truncated Witt vector** of length $n \geq 1$ over $A$ is an element $(x_0, \dots, x_{n - 1})$ of $A^n$. With the operations given by $S_i, P_i, I_i$ for $i < n$ they form the ring $W_n(A)$.
:::

::: lean def:lwit-truncated
:::

The map $W(A) \to W_n(A)$ that forgets the components $x_n, x_{n + 1}, \ldots$ is a surjective ring homomorphism, and this also proves the ring laws in $W_n(A)$. We have $W_1(A) = A$. A Witt vector is the same thing as a sequence of truncated vectors that fit together, so $W(A)$ is the [[inverse-limit|inverse limit]] of the rings $W_n(A)$.

::: example ex:lwit-w2-f4 (A ring with 16 elements)
Let $p = 2$ and $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ with $\omega^2 = \omega + 1$. The ring $W_2(\mathbb{F}_4)$ has the elements $(a, b)$ and the operations
$$ (a, b) + (a', b') = (a + a', \, b + b' + aa') , \qquad (a, b)(a', b') = (aa', \, a^2b' + a'^2b) . $$ {#eq:lwit-w2}
The first rule is $S_1$ from @ex:lwit-s-one. For the second, $w_1(x)w_1(y) = (X_0^2 + 2X_1)(Y_0^2 + 2Y_1)$ is $X_0^2Y_0^2 + 2P_1$, so $P_1 \equiv X_0^2Y_1 + X_1Y_0^2$ modulo $2$.

We have $2(a, b) = (a, b) + (a, b) = (0, a^2)$ and $4(a, b) = (0, 0)$. So $W_2(\mathbb{F}_4)$ is not $\mathbb{Z}/16$. Which ring is it? Let $\theta = (\omega, 0)$. Then
$$ \theta^2 + \theta = (\omega^2, 0) + (\omega, 0) = (1, \omega^3) = (1, 1) , \qquad \theta^2 + \theta + 1 = (1, 1) + (1, 0) = (0, 0) . $$
So there is a homomorphism $(\mathbb{Z}/4)[x]/(x^2 + x + 1) \to W_2(\mathbb{F}_4)$ with $x \mapsto \theta$. Let $r + s\theta = 0$ with $r, s \in \mathbb{Z}/4$. The first component gives $r + s\omega = 0$ in $\mathbb{F}_4$, so $r = 2r'$ and $s = 2s'$. Then $2(r' + s'\theta) = (0, (r' + s'\omega)^2)$ is $0$, so $r'$ and $s'$ are even and $r = s = 0$. The map is injective, and both rings have $16$ elements. Hence $W_2(\mathbb{F}_4) \cong (\mathbb{Z}/4)[x]/(x^2 + x + 1)$.
:::

::: check chk:lwit-ring
1. Compute $(1, 1) + (1, 1)$ and $(1, 1) \cdot (1, 1)$ in $W_2(\mathbb{F}_4)$ and in $W_2(\mathbb{Z})$ for $p = 2$.
2. Why is $w_n(1) = 1$ for $1 = (1, 0, 0, \ldots)$? Which vector over $\mathbb{Z}$ has the ghost components $(0, p, p, p, \ldots)$?
3. Let $A = 0$ be the zero ring. What is $W(A)$?
:::
