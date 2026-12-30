---
title: Left denominator sets
---

A commutative domain has a ring of fractions for each multiplicative set (@sec:idom-localization). In a noncommutative ring the denominators must satisfy two conditions. This section states the conditions, builds the ring of left fractions from pairs, and shows that the two conditions are also necessary.

In this section $R$ is a ring and $S \subseteq R$ is a multiplicative set: $1 \in S$, and $s t \in S$ for all $s, t \in S$. This is @def:idom-multiplicative-set without the commutativity. We allow zero divisors in $S$, and even $0 \in S$.

## The two conditions

::: definition def:oreq-denominator-set (Left denominator set) {lean="none: the tie to OreLocalization.OreSet is planned in math3-lean and not written yet"}
Let $S$ be a multiplicative set of a ring $R$.

1. $S$ satisfies the left **Ore condition** if for all $r \in R$ and $s \in S$ there are $r' \in R$ and $s' \in S$ with $s' r = r' s$.
2. $S$ is left reversible if for all $r \in R$ and $s \in S$ with $r s = 0$ there is $s' \in S$ with $s' r = 0$.
3. $S$ is a **left denominator set** if it satisfies the left Ore condition and is left reversible.
:::

If the elements of $S$ have inverses in a larger ring, then $s' r = r' s$ says
$$ r s^{-1} = s'^{-1} r' . $$ {#eq:oreq-move}
A right fraction becomes a left fraction. @fig:oreq-square draws the square. We need it to write the product of $s^{-1} r$ and $t^{-1} u$ as a left fraction.

::: figure fig:oreq-square {fig=a18-oreq-square width=0.9}
The square of the Ore condition. Read a path from the corner on the left to the corner on the right: each new edge multiplies on the left. The upper path gives $s' r$, the lower path gives $r' s$, and the Ore condition makes them equal. The thick edges carry elements of $S$.
:::

Reversibility comes from the kernel. If $r s = 0$ and $s$ becomes a unit, then $r$ becomes $0$, and condition 3 below says that the elements that become $0$ are those with $s' r = 0$ for some $s' \in S$. When $S$ has no zero divisors, reversibility holds with $s' = 1$.

The right conditions are the mirror images. $S$ is right Ore if for $r \in R$ and $s \in S$ there are $r'$ and $s'$ with $r s' = s r'$, and right reversible if $s r = 0$ gives $r s' = 0$. Products in the opposite ring $R^{\mathrm{op}}$ go in the other order (@def:lmod-opposite-ring). So $S$ is a right denominator set in $R$ exactly when it is a left denominator set in $R^{\mathrm{op}}$. When $R$ is commutative, every multiplicative set is a left and right denominator set: take $s' = s$ and $r' = r$.

::: definition def:oreq-left-fractions (Ring of left fractions) {lean="none: the tie to OreLocalization is planned in math3-lean and not written yet"}
Let $S$ be a multiplicative set of a ring $R$. A **ring of left fractions** of $R$ with respect to $S$ is a ring $Q$ with a ring homomorphism $\varphi : R \to Q$ such that:

1. $\varphi(s)$ is a unit of $Q$ for every $s \in S$;
2. every element of $Q$ is $\varphi(s)^{-1} \varphi(r)$ for some $s \in S$ and $r \in R$;
3. the kernel of $\varphi$ is $\{ r \in R : s r = 0 \text{ for some } s \in S \}$.
:::

Condition 3 asks for the smallest kernel that condition 1 allows, since $s r = 0$ and the unit $\varphi(s)$ give $\varphi(r) = 0$. For a commutative domain $R$ and $0 \notin S$, the ring of @def:idom-ring-of-fractions with its inclusion map is a ring of left fractions. Once @thm:oreq-localization shows that $Q$ is unique, we write $S^{-1} R$ for it.

## The theorem

::: theorem thm:oreq-localization (Rings of left fractions) {lean="none: the tie to OreLocalization is planned in math3-lean and not written yet"}
Let $S$ be a multiplicative set of a ring $R$.

1. $R$ has a ring of left fractions with respect to $S$ if and only if $S$ is a left denominator set.
2. Let $\varphi' : R \to Q'$ be a ring of left fractions with respect to $S$, and let $\psi : R \to T$ be a ring homomorphism such that $\psi(s)$ is a unit of $T$ for every $s \in S$. Then there is exactly one ring homomorphism $\Psi' : Q' \to T$ with $\Psi' \circ \varphi' = \psi$.
3. Two rings of left fractions $\varphi_1 : R \to Q_1$ and $\varphi_2 : R \to Q_2$ with respect to $S$ are isomorphic by exactly one isomorphism $\Theta$ with $\Theta \circ \varphi_1 = \varphi_2$.
:::

::: proof
Plan: for a left denominator set we build $Q$ from pairs $(s, r)$, which stand for $s^{-1} r$. Two pairs are equal when left multiples of them agree, with the denominator in $S$. The sum uses a common denominator, and the product of $s^{-1} r$ and $t^{-1} u$ uses a square $t' r = r' t$. The Ore condition gives the choices, and reversibility shows that the results do not depend on them. Then we prove the universal property, and at the end the converse.

In Steps 1 to 10, $S$ is a left denominator set. We use the Ore condition many times in the following form.

*Step 1: common multiples in $S$.* For $s_1, s_2 \in S$ there are $x \in S$ and $y \in R$ with $x s_1 = y s_2 \in S$. Indeed, the Ore condition for $r = s_1$ and $s = s_2$ gives $x \in S$ and $y \in R$ with $x s_1 = y s_2$, and $x s_1 \in S$ as a product of elements of $S$.

*Step 2: the relation.* On $S \times R$ we put $(s_1, r_1) \sim (s_2, r_2)$ if there are $a, b \in R$ with
$$ a s_1 = b s_2 \in S \quad \text{and} \quad a r_1 = b r_2 . $$ {#eq:oreq-relation}
We call $a$ and $b$ witnesses. In a ring that contains the inverses, @eq:oreq-relation gives $s_1^{-1} r_1 = (a s_1)^{-1} a r_1 = (b s_2)^{-1} b r_2 = s_2^{-1} r_2$, so the relation is what we want. @fig:oreq-pairs draws it.

The relation is reflexive with $a = b = 1$, and symmetric, since we can exchange $a$ and $b$. For transitivity, let $a_1, b_1$ be witnesses for $(s_1, r_1) \sim (s_2, r_2)$ and $a_2, b_2$ witnesses for $(s_2, r_2) \sim (s_3, r_3)$. By Step 1 for $a_1 s_1$ and $a_2 s_2$ in $S$, there are $c \in S$ and $d \in R$ with $c a_1 s_1 = d a_2 s_2 \in S$. Since $a_1 s_1 = b_1 s_2$, we get
$$ (c b_1 - d a_2) s_2 = c a_1 s_1 - d a_2 s_2 = 0 . $$
Here we use reversibility, for the first time: since $s_2 \in S$, there is $e \in S$ with $e c b_1 = e d a_2$. Put $a = e c a_1$ and $b = e d b_2$. Then $a s_1 = e (c a_1 s_1) \in S$, and
$$ b s_3 = e d a_2 s_2 = e c a_1 s_1 = a s_1 , \qquad a r_1 = e c b_1 r_2 = e d a_2 r_2 = e d b_2 r_3 = b r_3 . $$
So $a$ and $b$ are witnesses for $(s_1, r_1) \sim (s_3, r_3)$. Let $Q$ be the set of classes, and write $[s, r]$ for the class of $(s, r)$.

::: figure fig:oreq-pairs {fig=a18-oreq-pairs width=0.9}
Equal fractions. The witnesses $a_1, b_1$ carry two pairs to one pair, and $a_2, b_2$ do the same for the next two. Step 1 joins the two middle pairs with $c$ and $d$, and reversibility gives the factor $e$ that makes the top pair common to all three.
:::

*Step 3: expansions.* If $c \in R$ and $c s \in S$, then $(s, r) \sim (c s, c r)$, with witnesses $c$ and $1$. We call $(c s, c r)$ an expansion of $(s, r)$. If $a, b$ are witnesses for $(s_1, r_1) \sim (s_2, r_2)$, then $(a s_1, a r_1) = (b s_2, b r_2)$ is an expansion of both pairs. Hence a map $F$ on $S \times R$ with $F(s, r) = F(c s, c r)$ for all expansions is constant on classes: $F(s_1, r_1) = F(a s_1, a r_1) = F(b s_2, b r_2) = F(s_2, r_2)$.

*Step 4: common denominators.* For classes $[s_1, r_1], \dots, [s_n, r_n]$ there are $w \in S$ and $p_1, \dots, p_n \in R$ with $[s_i, r_i] = [w, p_i]$ for all $i$. For $n = 1$ take $w = s_1$. For $n \geq 2$, write the first $n - 1$ classes as $[w', p_i]$, by induction. Step 1 gives $x \in S$ and $y \in R$ with $w = x w' = y s_n \in S$. The expansions give $[w', p_i] = [w, x p_i]$ and $[s_n, r_n] = [w, y r_n]$.

*Step 5: equal numerators.* We claim that $[w, p] = [w, q]$ if and only if $e p = e q$ for some $e \in S$. If $e p = e q$, then $(w, p) \sim (e w, e p) = (e w, e q) \sim (w, q)$ by expansions. Conversely, let $a, b$ be witnesses: $a w = b w \in S$ and $a p = b q$. Then $(a - b) w = 0$, so reversibility gives $e_1 \in S$ with $e_1 a = e_1 b$. Put $g = e_1 a$. Then $g w = e_1 (a w) \in S$ and $g p = e_1 b q = e_1 a q = g q$. But $g$ itself need not lie in $S$. The Ore condition for $w$ and $g w$ gives $x \in S$ and $y \in R$ with $x w = y g w$. Then $(x - y g) w = 0$, and reversibility gives $e_2 \in S$ with $e_2 x = e_2 y g$. Now $e = e_2 x$ lies in $S$, and $e p = e_2 y g p = e_2 y g q = e q$.

*Step 6: the sum.* For two classes we choose a common denominator, $X = [w, p]$ and $Y = [w, q]$ (Step 4), and we put $X + Y = [w, p + q]$. We show that another choice, $X = [w_2, p_2]$ and $Y = [w_2, q_2]$, gives the same class. Let $c, d$ be witnesses for $(w, p) \sim (w_2, p_2)$ and $c', d'$ witnesses for $(w, q) \sim (w_2, q_2)$. We need one pair of witnesses for both. Step 1 for $c w$ and $c' w$ gives $x \in S$ and $y \in R$ with $x c w = y c' w \in S$. Then $(x c - y c') w = 0$, and reversibility gives $e \in S$ with $e x c = e y c'$. Since $d w_2 = c w$ and $d' w_2 = c' w$,
$$ (e x d - e y d') w_2 = e x c w - e y c' w = 0 , $$
and reversibility gives $f \in S$ with $f e x d = f e y d'$. Put $\alpha = f e x c = f e y c'$ and $\beta = f e x d = f e y d'$. Then $\alpha w = f e (x c w) \in S$ and $\beta w_2 = f e x c w = \alpha w$. Also $\alpha p = f e x d p_2 = \beta p_2$ and $\alpha q = f e y d' q_2 = \beta q_2$. So $\alpha$ and $\beta$ are witnesses for $(w, p + q) \sim (w_2, p_2 + q_2)$, and the sum is well defined.

For three classes we take one common denominator, so the sums are sums of numerators in $R$. Hence the addition is associative and commutative. The class $[1, 0]$ is zero, since $[1, 0] = [w, 0]$ by an expansion. The negative of $[w, p]$ is $[w, -p]$.

*Step 7: the product.* For $[s, r]$ and $[t, u]$, the Ore condition gives $t' \in S$ and $r' \in R$ with $t' r = r' t$. We call $(t', r')$ an Ore pair for $(r, t)$, and we put
$$ [s, r] \cdot [t, u] = [t' s, r' u] . $$ {#eq:oreq-product}
This is the formula $s^{-1} r t^{-1} u = s^{-1} t'^{-1} r' u = (t' s)^{-1} r' u$ from @eq:oreq-move, and $t' s \in S$. We check three things.

(a) The Ore pair does not matter. Let $(t'', r'')$ be a second Ore pair for $(r, t)$. Step 1 gives $x \in S$ and $y \in R$ with $x t' = y t'' \in S$. Then $(x r' - y r'') t = x t' r - y t'' r = 0$, and reversibility gives $e \in S$ with $e x r' = e y r''$. The elements $e x$ and $e y$ are witnesses for $(t' s, r' u) \sim (t'' s, r'' u)$: we have $e x t' s \in S$, $e y t'' s = e x t' s$ and $e x r' u = e y r'' u$.

(b) The first factor can be expanded. Let $c s \in S$, and compare $(s, r)$ with $(c s, c r)$. Take Ore pairs $t' r = r' t$ and $t'' c r = r'' t$, so the two products are $[t' s, r' u]$ and $[t'' c s, r'' u]$. Step 1 for $t' s$ and $t'' c s$ gives $x \in S$ and $y \in R$ with $x t' s = y t'' c s \in S$. Then $(x t' - y t'' c) s = 0$, and reversibility gives $e \in S$ with $e x t' = e y t'' c$. Note the order: $c$ stands to the right of $t''$. Now
$$ (e x r' - e y r'') t = e x t' r - e y t'' c r = 0 , $$
and reversibility gives $f \in S$ with $f e x r' = f e y r''$. The witnesses $f e x$ and $f e y$ give $f e x t' s = f e y t'' c s \in S$ and $f e x r' u = f e y r'' u$.

(c) The second factor can be expanded. Let $c t \in S$, and take an Ore pair $(t'', r'')$ for $(r, c t)$: $t'' r = r'' c t$. The product with $(c t, c u)$ is $[t'' s, r'' c u]$. But $(t'', r'' c)$ is also an Ore pair for $(r, t)$, and with it the product with $(t, u)$ is $[t'' s, (r'' c) u]$, the same class.

By (a), the product of two pairs is a well defined class. By (b), (c) and Step 3, applied to one factor at a time, it depends only on the classes.

*Step 8: the ring laws.* The class $[1, 1]$ is an identity. For $[1, 1] \cdot [t, u]$ use the Ore pair $(t, 1)$ for $(1, t)$; for $[s, r] \cdot [1, 1]$ use the pair $(1, r)$ for $(r, 1)$.

For associativity, let $X = [s, r]$, $Y = [t, u]$ and $Z = [v, z]$. Fix an Ore pair $v' u = u' v$, so $Y Z = [v' t, u' z]$. Fix an Ore pair $x r = y v' t$ for $(r, v' t)$, so $X (Y Z) = [x s, y u' z]$. For $X Y$ we may use any Ore pair, by Step 7 (a). We use $(x, y v')$, since $x r = (y v') t$. Then $X Y = [x s, y v' u]$. For $(X Y) Z$ we need an Ore pair for $(y v' u, v)$, and $(1, y u')$ is one, since $y v' u = y u' v$. Hence $(X Y) Z = [x s, y u' z] = X (Y Z)$.

For the distributive law on the left, write $Y = [t, u]$ and $Z = [t, u_2]$ with one denominator. One Ore pair $t' r = r' t$ serves for all three products, so $X (Y + Z) = [t' s, r' u + r' u_2] = X Y + X Z$.

The distributive law on the right needs more care, since the sum changes the numerator that the Ore pair moves past. Write $X = [s, r]$ and $Y = [s, r_2]$, and let $Z = [t, u]$. Take Ore pairs $t_1 r = a_1 t$ and $t_2 r_2 = a_2 t$. Step 1 gives $x \in S$ and $y \in R$ with $t' = x t_1 = y t_2 \in S$. Then
$$ t' (r + r_2) = x t_1 r + y t_2 r_2 = (x a_1 + y a_2) t . $$
So $(t', x a_1 + y a_2)$ is an Ore pair for $(r + r_2, t)$, and $(X + Y) Z = [t' s, x a_1 u + y a_2 u]$. Also $(t', x a_1)$ is an Ore pair for $(r, t)$, since $t' r = x a_1 t$, and $(t', y a_2)$ is one for $(r_2, t)$. So $X Z = [t' s, x a_1 u]$ and $Y Z = [t' s, y a_2 u]$ have the common denominator $t' s$, and their sum is $(X + Y) Z$. Thus $Q$ is a ring.

*Step 9: the map from $R$.* Put $\varphi(r) = [1, r]$. Then $\varphi(r) + \varphi(r_2) = [1, r + r_2]$, and the Ore pair $(1, r)$ for $(r, 1)$ gives $\varphi(r) \varphi(u) = [1, r u]$. So $\varphi$ is a ring homomorphism. For $s \in S$, the Ore pair $(1, 1)$ for $(1, 1)$ gives $[s, 1] [1, s] = [s, s] = [1, 1]$, by an expansion. The Ore pair $(1, 1)$ for $(s, s)$ gives $[1, s] [s, 1] = [1, 1]$. So $\varphi(s)$ is a unit with inverse $[s, 1]$, and
$$ \varphi(s)^{-1} \varphi(r) = [s, 1] \cdot [1, r] = [s, r] . $$ {#eq:oreq-class}
Finally $\varphi(r) = 0$ means $[1, r] = [1, 0]$, and by Step 5 this holds exactly when $e r = 0$ for some $e \in S$. So $\varphi : R \to Q$ is a ring of left fractions. This proves "if" in part 1.

*Step 10: the universal property of $Q$.* Let $\psi : R \to T$ be as in part 2. Put $F(s, r) = \psi(s)^{-1} \psi(r)$. For an expansion with $c s \in S$, the element $\psi(c) = \psi(c s) \psi(s)^{-1}$ is a unit, and $F(c s, c r) = \psi(s)^{-1} \psi(c)^{-1} \psi(c) \psi(r) = F(s, r)$. By Step 3, $\Psi([s, r]) = \psi(s)^{-1} \psi(r)$ is well defined. It respects sums, by common denominators. For products, an Ore pair $t' r = r' t$ gives $\psi(t') \psi(r) = \psi(r') \psi(t)$, so $\psi(r) \psi(t)^{-1} = \psi(t')^{-1} \psi(r')$, and
$$ \Psi([s, r]) \Psi([t, u]) = \psi(s)^{-1} \psi(t')^{-1} \psi(r') \psi(u) = \psi(t' s)^{-1} \psi(r' u) = \Psi([s, r][t, u]) . $$
Also $\Psi([1, 1]) = 1$ and $\Psi(\varphi(r)) = \psi(r)$. Any ring homomorphism $\Psi_0$ with $\Psi_0 \circ \varphi = \psi$ maps $\varphi(s)^{-1} \varphi(r)$ to $\psi(s)^{-1} \psi(r)$. By @eq:oreq-class, $\Psi_0 = \Psi$.

*Step 11: every ring of left fractions.* Let $\varphi' : R \to Q'$ be any ring of left fractions with respect to $S$, and let $\Psi : Q \to Q'$ come from Step 10 with $\psi = \varphi'$. It is onto by condition 2 for $Q'$. If $\Psi([s, r]) = 0$, then $\varphi'(r) = 0$, so $e r = 0$ for some $e \in S$ by condition 3 for $Q'$, and $[s, r] = \varphi(s)^{-1} \varphi(r) = 0$. So $\Psi$ is an isomorphism. Now part 2 for $Q'$ follows from Step 10 through $\Psi$, and uniqueness holds since condition 2 says that $\varphi'(s)^{-1} \varphi'(r)$ runs through $Q'$. For part 3, take $\Theta = \Psi_2 \circ \Psi_1^{-1}$ with the isomorphisms $\Psi_i : Q \to Q_i$ of this step. It is unique for the same reason.

*Step 12: the converse.* Let $\varphi : R \to Q$ be a ring of left fractions with respect to $S$, and let $r \in R$, $s \in S$. By condition 2, $\varphi(r) \varphi(s)^{-1} = \varphi(s')^{-1} \varphi(r')$ for some $s' \in S$ and $r' \in R$. Then $\varphi(s' r - r' s) = 0$, and condition 3 gives $s'' \in S$ with $s'' (s' r - r' s) = 0$. So $(s'' s') r = (s'' r') s$ with $s'' s' \in S$, which is the Ore condition. If $r s = 0$, then $\varphi(r) \varphi(s) = 0$, so $\varphi(r) = 0$, since $\varphi(s)$ is a unit. Condition 3 gives $s' \in S$ with $s' r = 0$, which is reversibility. This proves "only if" in part 1. In parts 2 and 3 the ring $Q$ of Steps 2 to 9 exists by this step, so Steps 10 and 11 apply.
:::

Where did we use reversibility? In transitivity (Step 2), for equal numerators (Step 5), for the sum (Step 6) and for the product (Step 7). @ex:oreq-not-reversible shows that it cannot be dropped.

::: proposition prop:oreq-common-denominator (Common denominators) {lean="none: the tie to OreLocalization is planned in math3-lean and not written yet"}
Let $\varphi : R \to Q$ be a ring of left fractions with respect to $S$.

1. For finitely many $q_1, \dots, q_n \in Q$ there are $w \in S$ and $p_1, \dots, p_n \in R$ with $q_i = \varphi(w)^{-1} \varphi(p_i)$ for all $i$.
2. $\varphi(w)^{-1} \varphi(p) = \varphi(w)^{-1} \varphi(q)$ if and only if $e p = e q$ for some $e \in S$.
3. $\varphi$ is one to one if and only if $s r = 0$ with $s \in S$ forces $r = 0$.
:::

::: proof
By @thm:oreq-localization, $S$ is a left denominator set. For part 1 with $n = 2$, write $q_i = \varphi(s_i)^{-1} \varphi(r_i)$. Step 1 of the proof of the theorem gives $x \in S$ and $y \in R$ with $w = x s_1 = y s_2 \in S$. Then $\varphi(w) = \varphi(x) \varphi(s_1)$, so $\varphi(s_1)^{-1} = \varphi(w)^{-1} \varphi(x)$ and $q_1 = \varphi(w)^{-1} \varphi(x r_1)$. In the same way $q_2 = \varphi(w)^{-1} \varphi(y r_2)$. Induction on $n$ gives the general case. For part 2, cancel the unit $\varphi(w)^{-1}$: the equation says $\varphi(p - q) = 0$, and condition 3 turns this into $e (p - q) = 0$ for some $e \in S$. Part 3 is condition 3.
:::

## Two examples

::: example ex:oreq-quaternions (Integral quaternions)
Let $H$ be the ring of quaternions $a + b i + c j + d k$ with $a, b, c, d \in \mathbb{Z}$, where $i^2 = j^2 = -1$ and $i j = -j i = k$, and let $S = \mathbb{Z} \setminus \{0\}$. Its elements are central, so $s r = r s$ is an Ore square, and they are not zero divisors. So $S$ is a left denominator set. The rational quaternions $H_{\mathbb{Q}} = (-1, -1)_{\mathbb{Q}}$ (@def:csa-quaternion-algebra) satisfy the three conditions of @def:oreq-left-fractions. Each $n \in S$ has the inverse $1/n$, each rational quaternion is $n^{-1} q$ with $q \in H$ and $n$ a common denominator of its coordinates, and the kernel is $0$. So $S^{-1} H = H_{\mathbb{Q}}$.

This ring is a division ring. With $\bar{q} = a - b i - c j - d k$ we have $\bar{q} q = q \bar{q} = a^2 + b^2 + c^2 + d^2 = N(q)$, so $q^{-1} = N(q)^{-1} \bar{q}$. For example, $(1 + i)^{-1} = 2^{-1} (1 - i)$.
:::

::: example ex:oreq-not-reversible (The Ore condition without reversibility)
Let $k$ be a field and let $M$ be the vector space over $k$ with the basis $e_1, e_2, e_3, \dots$. The rules $e_j x = e_{j-1}$ for $j \geq 2$ and $e_1 x = 0$ make $M$ a right $k[x]$-module (@def:lmod-right-module). The map $m \mapsto m x$ is onto. Let $R$ be the set of matrices with $\alpha \in k$, $m \in M$ and $f \in k[x]$, multiplied by
$$ \begin{pmatrix} \alpha & m \\ 0 & f \end{pmatrix} \begin{pmatrix} \beta & n \\ 0 & g \end{pmatrix} = \begin{pmatrix} \alpha \beta & \alpha n + m g \\ 0 & f g \end{pmatrix} . $$
The laws $(m g) h = m (g h)$ and $(\alpha m) g = \alpha (m g)$ make this product associative, as for matrices, so $R$ is a ring. Let $S$ be the set of the matrices $s_n$ with the diagonal $1, x^n$, for $n \geq 0$. Then $s_n s_p = s_{n + p}$, so $S$ is multiplicative.

$S$ satisfies the Ore condition. Let $r$ have the entries $\alpha, m, f$, and let $s_n \in S$. Choose $m'$ with $m' x^n = m$, and let $r'$ have the entries $\alpha, m', f$. Then $s_n r$ and $r' s_n$ both have the entries $\alpha, m, x^n f$.

$S$ is not left reversible. Let $r$ have the entries $0, e_1, 0$. Then $r s_1$ has the entries $0, e_1 x, 0$, so $r s_1 = 0$. But the first row of $s_n$ is $(1, 0)$, so $s_n r = r \neq 0$ for every $n$. By @thm:oreq-localization, $R$ has no ring of left fractions with respect to $S$.
:::

::: pitfall pit:oreq-order
The product $s^{-1} r \cdot t^{-1} u$ is not $(t s)^{-1} r u$. The denominator $t$ must move to the left past $r$, and this changes both $t$ and $r$, as in @eq:oreq-product. In the Weyl algebra, $\partial x^{-1} = x^{-1} \partial - x^{-2}$, not $x^{-1} \partial$ (@sec:oreq-weyl-division-ring).
:::

::: check chk:oreq-localization

1. Let $S$ be the group of units of $R$. Show that $S$ is a left denominator set and that $\varphi : R \to S^{-1} R$ is an isomorphism.
2. Let $t \in S$ be central. Give an Ore pair for $(r, t)$, and write $[s, r] \cdot [t, u]$.
3. In @ex:oreq-not-reversible, find $m' \in M$ with $m' x^2 = e_1 + e_3$.
:::
