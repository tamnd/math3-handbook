---
title: The division ring of the Weyl algebra
---

The Weyl algebra $A_n(k)$ is a domain (@thm:weya-simple) and a Noetherian ring (@thm:weya-noetherian). By @prop:oreq-noetherian-domain it is a left and right Ore domain, and by @thm:oreq-ore it has a division ring of left fractions. We call it $D_n(k)$. This section computes in $D_1(k)$, finds its center, and shows that left and right fractions give the same ring.

## Common multiples by counting

The Ore condition in $A_1(k)$ also follows from a count of dimensions, with no chain condition. Let $B_m$ be the span of the monomials $x^i \partial^j$ with $i + j \leq m$ (@def:weya-two-filtrations). These monomials form a basis (@prop:weya-basis), so $\dim B_m = (m + 1)(m + 2)/2$. Also $B_i B_j \subseteq B_{i+j}$.

::: example ex:oreq-count (The Ore condition for $x$ and $\partial$)
The linear map $(p, q) \mapsto p x - q \partial$ sends $B_m \times B_m$ into $B_{m+1}$. Its kernel is the space of pairs with $p x = q \partial$. The domain has dimension $(m + 1)(m + 2)$ and the target has dimension $(m + 2)(m + 3)/2$. For $m = 2$ these are $12$ and $10$, so the kernel has dimension at least $2$. Our program (`examples/A18/ore`) solves the system exactly over $\mathbb{Q}$. For $m = 0, 1, \dots, 5$ the kernel has the dimensions $0, 0, 2, 5, 9, 14$. For $m \geq 2$ these equal $2 \dim B_m - \dim B_{m+1}$, so the map is onto $B_{m+1}$. For $m = 2$ the kernel has the basis
$$ (x \partial - 1, \ x^2) , \qquad (\partial^2, \ x \partial + 2) , $$
which are the two identities $(x \partial - 1) x = x^2 \partial$ and $\partial^2 x = (x \partial + 2) \partial$ of @sec:oreq-opening.
:::

The same count works for any nonzero $a, b \in B_d$. The map $(p, q) \mapsto p a - q b$ sends $B_m \times B_m$ into $B_{m+d}$, and
$$ (m + 1)(m + 2) > \frac{(m + d + 1)(m + d + 2)}{2} $$
for all large $m$, since the left side grows like $m^2$ and the right side like $m^2/2$. A nonzero $(p, q)$ in the kernel has $p \neq 0$ and $q \neq 0$, since $A_1(k)$ is a domain, so $p a = q b \neq 0$. For $d = 3$ the first $m$ that the count guarantees is $m = 6$, with $56$ unknowns and $55$ equations. We tested $100$ random pairs of degree at most $3$ (@exr:oreq-compute). The least $m$ with a nonzero kernel was $3$ for $4$ pairs, $4$ for $5$ pairs, $5$ for $12$ pairs and $6$ for $79$ pairs.

## Computing with fractions

In $D_1(k)$ the sum of @eq:oreq-first-sum is now justified:
$$ x^{-1} \partial + \partial^{-1} x = (x^2 \partial)^{-1} (x \partial^2 - \partial + x^3) . $$
For a product, move $x^{-1}$ to the left of $\partial$. The Ore pair $(x^2, \ x \partial - 1)$ for $(\partial, x)$, from $x^2 \partial = (x \partial - 1) x$, gives by @eq:oreq-move
$$ \partial x^{-1} = (x^2)^{-1} (x \partial - 1) = x^{-1} \partial - x^{-2} . $$ {#eq:oreq-dx-inverse}
This is the rule for the derivative of $1/x$: in $D_1(k)$, $[\partial, x^{-1}] = - x^{-2}$.

## The center and the two sides

::: proposition prop:oreq-weyl-centre (The center of the division ring) {lean="none: Mathlib has no Weyl algebra"}
If $k$ has characteristic $0$, then the center of $D_n(k)$ is $k$.
:::

::: proof
Write $A = A_n(k)$ and $D = D_n(k)$. An element $c \in k$ commutes with each $s \in A$, so also with $s^{-1}$, since $c s^{-1} = s^{-1} (s c) s^{-1} = s^{-1} c$. So $c$ commutes with every $s^{-1} r$, and $k$ lies in the center of $D$.

Conversely, let $z$ be in the center of $D$, and let $J = \{ a \in A : a z \in A \}$. $J$ is closed under sums and under left multiplication by $A$. It is also closed under right multiplication, since $(a r) z = (a z) r$. So $J$ is a two-sided ideal of $A$. Write $z = s^{-1} r$ with $s \neq 0$. Then $s z = r \in A$, so $s \in J$ and $J \neq 0$. Since $k$ has characteristic $0$, the ring $A$ is simple (@thm:weya-simple), so $J = A$ and $1 \in J$. Hence $z \in A$. Since $z$ commutes with all of $A$, it lies in $Z(A_n(k)) = k$ (@prop:weya-centre).
:::

::: pitfall pit:oreq-characteristic-p
In characteristic $p > 0$ the center of $D_1(k)$ is larger. From $\partial x^p = x^p \partial + p x^{p-1} = x^p \partial$, the element $x^p$ commutes with $x$ and $\partial$, so it lies in $Z(A_1(k))$ (@prop:weya-centre). The first paragraph of the proof above, with $x^p$ in place of $c$, shows that $x^p$ is central in $D_1(k)$, and $x^p \notin k$.
:::

A division ring of right fractions of a domain $R$ is defined in the same way, with every element of the form $\varphi(r) \varphi(s)^{-1}$. It exists exactly when $R$ is right Ore, by @thm:oreq-ore for $R^{\mathrm{op}}$.

::: proposition prop:oreq-left-right (Left and right fractions agree) {lean="none: Mathlib has OreLocalization on one side only and no comparison of the two sides"}
Let $R$ be a left and right Ore domain with division ring of left fractions $D$. Then every element of $D$ is a right fraction $r_1 s_1^{-1}$ with $r_1, s_1 \in R$ and $s_1 \neq 0$. So $D$ is also a division ring of right fractions, and any division ring of right fractions of $R$ is isomorphic to $D$ by exactly one isomorphism that is the identity on $R$.
:::

::: proof
Let $s^{-1} r \in D$ with $s \neq 0$. If $r = 0$, then $s^{-1} r = 0 \cdot 1^{-1}$. If $r \neq 0$, the right Ore condition gives $s r_1 = r s_1 \neq 0$ with $r_1, s_1 \in R$. Then $s_1 \neq 0$ and $s^{-1} r s_1 = s^{-1} s r_1 = r_1$, so $s^{-1} r = r_1 s_1^{-1}$. Now let $D'$ be a division ring of right fractions of $R$. The opposite rings $D^{\mathrm{op}}$ and $D'^{\mathrm{op}}$ are division rings of left fractions of $R^{\mathrm{op}}$, since $r_1 s_1^{-1}$ in $D$ is $s_1^{-1} * r_1$ in $D^{\mathrm{op}}$. The uniqueness in @thm:oreq-ore for $R^{\mathrm{op}}$ gives exactly one isomorphism $D^{\mathrm{op}} \to D'^{\mathrm{op}}$ over $R^{\mathrm{op}}$, and the same map is an isomorphism $D \to D'$ over $R$.
:::

So $D_n(k)$ is at the same time the division ring of left fractions and of right fractions of $A_n(k)$. For example, @eq:oreq-dx-inverse writes the right fraction $\partial x^{-1}$ as a left fraction.

::: check chk:oreq-weyl-division-ring

1. Write $x \partial^{-1}$ as a left fraction in $D_1(k)$.
2. Check that $x^{-1} \partial - x^{-2}$ times $x$ is $\partial$ in $D_1(k)$.
3. Is $\partial^p$ central in $D_1(k)$ when $k$ has characteristic $p$?
:::
