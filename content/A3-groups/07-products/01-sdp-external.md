---
title: Direct products
---

The simplest way to build a new group from two old ones is to let them work side by side. A position of two clocks, one with 3 hours and one with 4 hours, is a pair $(a, b)$ with $a \in \mathbb{Z}/3$ and $b \in \mathbb{Z}/4$. To move the pair we move each clock by its own rule. This section makes the pairs into a group, finds the orders of its elements, and decides when the product of two cyclic groups is cyclic.

## Pairs

::: definition def:sdp-direct-product (Direct product)
Let $G$ and $H$ be groups. The **direct product** $G \times H$ is the set of the pairs $(g, h)$ with $g \in G$ and $h \in H$, with the product
$$ (g_1, h_1)(g_2, h_2) = (g_1 g_2, h_1 h_2) . $$ {#eq:sdp-direct-product}
More generally, the direct product $G_1 \times \dots \times G_k$ is the set of the $k$-tuples with the product taken in each place.
:::

::: lean def:sdp-direct-product
:::

The axioms hold place by place. The product is associative because it is associative in each place. The identity is $(e, e)$, and the inverse of $(g, h)$ is $(g^{-1}, h^{-1})$. If $G$ and $H$ are finite, then $|G \times H| = |G| \cdot |H|$. The group $G \times H$ is abelian exactly when $G$ and $H$ are abelian. When the groups are written additively, as $\mathbb{Z}/3$ and $\mathbb{Z}/4$, the product of pairs is a sum: $(a_1, b_1) + (a_2, b_2) = (a_1 + a_2, b_1 + b_2)$.

The left panel of @fig:sdp-torus-grid draws $\mathbb{Z}/3 \times \mathbb{Z}/4$ as a grid with 3 columns and 4 rows. Adding $(1, 0)$ moves one step to the right, and adding $(0, 1)$ moves one step up. A step off the right edge comes back on the left, and a step off the top comes back at the bottom. So the grid is wrapped into a torus, the surface of a ring.

::: figure fig:sdp-torus-grid {fig=a3-sdp-torus-grid width=0.95}
Left: the group $\mathbb{Z}/3 \times \mathbb{Z}/4$ as a grid. A solid arrow adds $(1, 0)$, a dashed arrow adds $(0, 1)$, and the stubs at the edges wrap around. Right: the cell $(a, b)$ holds the $k$ with $k \cdot (1, 1) = (a, b)$. Every $k$ from 0 to 11 appears once, so $(1, 1)$ generates the group.
:::

The two factors sit inside the product as the subgroups
$$ G \times \{e\} = \{(g, e) : g \in G\} \quad\text{and}\quad \{e\} \times H = \{(e, h) : h \in H\} . $$
The maps $g \mapsto (g, e)$ and $h \mapsto (e, h)$ are injective homomorphisms, so these subgroups are copies of $G$ and $H$. The projections $(g, h) \mapsto g$ and $(g, h) \mapsto h$ are surjective homomorphisms. The kernel of the second projection is $G \times \{e\}$, so $G \times \{e\}$ is normal, and the first isomorphism theorem (@thm:hom-first-isomorphism) gives $(G \times H)/(G \times \{e\}) \cong H$. In the same way $\{e\} \times H$ is normal with quotient $G$. Each element of $G \times \{e\}$ commutes with each element of $\{e\} \times H$, since $(g, e)(e, h) = (g, h) = (e, h)(g, e)$.

## Orders

A power of a pair is the pair of the powers: $(g, h)^m = (g^m, h^m)$. So $(g, h)^m = (e, e)$ exactly when $g^m = e$ and $h^m = e$.

::: proposition prop:sdp-order-lcm (The order of a pair)
Let $g \in G$ have order $m$ and $h \in H$ have order $n$. Then $(g, h)$ has order $\operatorname{lcm}(m, n)$ in $G \times H$.
:::

::: proof
By @prop:grp-order-divides, $g^k = e$ exactly when $m \mid k$, and $h^k = e$ exactly when $n \mid k$. So $(g, h)^k = (e, e)$ exactly when $k$ is a common multiple of $m$ and $n$. The least such $k \geq 1$ is $\operatorname{lcm}(m, n)$.
:::

::: lean prop:sdp-order-lcm
:::

In $\mathbb{Z}/3 \times \mathbb{Z}/4$ the element $(1, 1)$ has order $\operatorname{lcm}(3, 4) = 12$, the order of the group. So $(1, 1)$ generates the group, and $\mathbb{Z}/3 \times \mathbb{Z}/4$ is cyclic. The right panel of @fig:sdp-torus-grid writes the multiple $k \cdot (1, 1) = (k \bmod 3, k \bmod 4)$ in its cell. In $\mathbb{Z}/2 \times \mathbb{Z}/4$ every element has order 1, 2 or 4, since the lcm of two divisors of 4 divides 4. So this group of order 8 is not cyclic. @fig:sdp-crt-diagonal shows the two cases side by side.

::: figure fig:sdp-crt-diagonal {fig=a3-sdp-crt-diagonal width=0.9}
The multiples of $(1, 1)$, one step to the right and one step up at a time. In $\mathbb{Z}/2 \times \mathbb{Z}/3$ they fill all six cells, so the group is cyclic of order 6. In $\mathbb{Z}/2 \times \mathbb{Z}/4$ they come back after $\operatorname{lcm}(2, 4) = 4$ steps, and half of the cells stay empty.
:::

## The Chinese remainder theorem

The pattern of the figure is the Chinese remainder theorem of F1 (@thm:chinese-remainder) in the language of groups.

::: theorem thm:sdp-crt (Products of cyclic groups)
Let $m, n \geq 1$. The group $\mathbb{Z}/m \times \mathbb{Z}/n$ is cyclic exactly when $\gcd(m, n) = 1$. In that case the map
$$ \mathbb{Z}/mn \to \mathbb{Z}/m \times \mathbb{Z}/n, \qquad k \mapsto (k \bmod m, \ k \bmod n) $$
is an isomorphism.
:::

::: proof
Let $d = \gcd(m, n)$ and $l = \operatorname{lcm}(m, n) = mn/d$. Every element $(a, b)$ has an order that divides $l$, by @prop:sdp-order-lcm, since the order of $a$ divides $m$ and the order of $b$ divides $n$. If $d > 1$, then $l < mn$, so no element has order $mn$ and the group is not cyclic.

Let $d = 1$. The map $f(k) = (k \bmod m, k \bmod n)$ is well defined on $\mathbb{Z}/mn$, since $m$ and $n$ divide $mn$. It is a homomorphism, since reduction respects sums. Its kernel is the set of the $k$ that are divisible by $m$ and by $n$, hence by $mn$, since $\gcd(m, n) = 1$. So the kernel is $\{0\}$, and $f$ is injective. Both groups have $mn$ elements, so $f$ is bijective. Then $\mathbb{Z}/m \times \mathbb{Z}/n$ is cyclic, generated by $f(1) = (1, 1)$.
:::

::: lean thm:sdp-crt
:::

The surjectivity of $f$ is the existence part of the Chinese remainder theorem: for each $a$ and $b$ there is a $k$ with $k \equiv a \pmod m$ and $k \equiv b \pmod n$. The proof above gets it by counting, from the injectivity. By induction, if $n_1, \dots, n_k$ are pairwise coprime, then
$$ \mathbb{Z}/n_1 n_2 \cdots n_k \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2 \times \dots \times \mathbb{Z}/n_k . $$
For example, $\mathbb{Z}/60 \cong \mathbb{Z}/4 \times \mathbb{Z}/3 \times \mathbb{Z}/5$, from $60 = 2^2 \cdot 3 \cdot 5$. Chapter 8 proves that every finite abelian group is a direct product of cyclic groups. This theorem shows that the factors can be taken of prime power order.

## Units

The same map also respects products, and this splits the group of units $U(mn)$ of @def:grp-units-mod-n.

::: corollary cor:sdp-units-crt (Units of a product)
Let $m, n \geq 2$ with $\gcd(m, n) = 1$. Then $U(mn) \cong U(m) \times U(n)$, by $k \mapsto (k \bmod m, k \bmod n)$. In particular $\varphi(mn) = \varphi(m) \varphi(n)$.
:::

::: proof
The map $f$ of @thm:sdp-crt is a bijection from $\mathbb{Z}/mn$ to $\mathbb{Z}/m \times \mathbb{Z}/n$, and $f(kl) = f(k) f(l)$, with the product taken in each place. An integer $k$ is prime to $mn$ exactly when it is prime to $m$ and to $n$. So $f$ maps $U(mn)$ onto $U(m) \times U(n)$, and it is an isomorphism of groups. Counting elements gives the formula for Euler's function (@def:euler-phi).
:::

::: lean cor:sdp-units-crt
:::

::: example ex:sdp-units (Groups of units)
1. $U(15) \cong U(3) \times U(5)$. Here $U(3) = \{1, 2\} \cong \mathbb{Z}/2$, and $U(5)$ is cyclic of order 4, generated by 2. So $U(15) \cong \mathbb{Z}/2 \times \mathbb{Z}/4$. It has order 8 and is not cyclic. Indeed every element of $U(15)$ satisfies $x^4 = 1$: for example $2^4 = 16 = 1$ and $7^4 = 2401 = 1$ modulo 15.
2. $U(21) \cong U(3) \times U(7) \cong \mathbb{Z}/2 \times \mathbb{Z}/6$. Since $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$, this is also $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3$.
3. $U(8) = \{1, 3, 5, 7\}$ is $V_4 \cong \mathbb{Z}/2 \times \mathbb{Z}/2$, as Chapter 1 found. The corollary does not apply, since $8$ is a prime power.
:::

::: check chk:sdp-external
1. Find the order of $(2, 3)$ in $\mathbb{Z}/4 \times \mathbb{Z}/6$, and of $((1\ 2\ 3), (1\ 2))$ in $S_3 \times S_3$.
2. Is $\mathbb{Z}/6 \times \mathbb{Z}/35$ cyclic? Is $\mathbb{Z}/6 \times \mathbb{Z}/15$?
3. Find $k$ in $\mathbb{Z}/12$ with $k \mapsto (2, 3)$ under the map of @thm:sdp-crt for $m = 3$ and $n = 4$.
:::
