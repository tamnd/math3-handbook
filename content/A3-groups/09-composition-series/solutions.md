---
title: Solutions
---

## Check yourself

::: answer chk:jh-series
1. $\mathbb{Z}/30 \supseteq \langle 2 \rangle \supseteq \langle 6 \rangle \supseteq \{0\}$, of orders $30, 15, 5, 1$, with the factors $\mathbb{Z}/2$, $\mathbb{Z}/3$, $\mathbb{Z}/5$.
2. No. The last factor $\langle r \rangle \cong \mathbb{Z}/4$ is not simple, since it has the subgroup $\langle r^2 \rangle$ of order 2. The chain $D_4 \supseteq \langle r \rangle \supseteq \langle r^2 \rangle \supseteq \{e\}$ is a composition series, with three factors $\mathbb{Z}/2$.
3. The normal subgroups of $S_3$ are $\{e\}$, $A_3$ and $S_3$, so $A_3$ is the only maximal normal subgroup. Since $A_3 \cong \mathbb{Z}/3$ is simple, $S_3 \supseteq A_3 \supseteq \{e\}$ is the only composition series.
:::

::: answer chk:jh-theorem
1. $36 = 2^2 \cdot 3^2$, so the factors are $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/3$. A series divides the order by $2, 2, 3, 3$ in some order, and there are $4!/(2! \, 2!) = 6$ orders, so 6 composition series.
2. $|G| = 2 \cdot 3 \cdot 2 = 12$. A composition series of length 2 is not possible, since by @thm:jh-jordan-holder every composition series of $G$ has length 3.
3. If $G$ is simple, then $G \supseteq \{e\}$ is a composition series of length 1. If $G$ has composition length 1, then $G \supseteq \{e\}$ is a composition series, so $G \cong G/\{e\}$ is simple.
:::

::: answer chk:jh-refinement
1. Let $H$ be the series of orders $12, 3, 1$ and $K$ the series of orders $12, 2, 1$. The terms $H_{i,j}$ have the orders $12, 6, 3, 1, 1$, with the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3, \{0\}$. The terms $K_{j,i}$ have the orders $12, 6, 2, 1, 1$, with the factors $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2, \{0\}$. The factor in place $(0, 1)$ of the first, $\mathbb{Z}/2$, matches the factor in place $(1, 0)$ of the second, and the factor $\mathbb{Z}/3$ in place $(1, 0)$ matches the factor in place $(0, 1)$.
2. As in the proof of @prop:jh-z-no-series, the last term $G_{n-1}$ of a composition series would be a simple subgroup of $\mathbb{Q}$ other than $\{0\}$. Take $x \neq 0$ in it. Then $\langle 2x \rangle$ is a subgroup of $G_{n-1}$ other than $\{0\}$, and it does not contain $x$. So $G_{n-1}$ is not simple.
3. With these choices, $A^*(A \cap B) = A$, $A^*(A \cap B^*) = A \cap N$, $B^*(A \cap B) = NA$ and $B^*(A^* \cap B) = N$. So the lemma says that $A \cap N$ is normal in $A$ and $A/(A \cap N) \cong AN/N$, which is the second isomorphism theorem.
:::

::: answer chk:jh-examples
1. $D_5$ has the factors $\mathbb{Z}/2$ and $\mathbb{Z}/5$. The group $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/3$ has the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3$, by @cor:jh-product-factors.
2. $72 = 2^3 \cdot 3^2$, so there are $5!/(3! \, 2!) = 10$ composition series.
3. $A_4 \times \mathbb{Z}/5$ has the factors $\mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/5$. $S_5 \times S_3$ has the factors $\mathbb{Z}/2, A_5, \mathbb{Z}/2, \mathbb{Z}/3$.
:::

::: answer chk:jh-simple
1. The groups with exactly one composition factor are the simple groups, by the third question of the check in @sec:jh-theorem.
2. $S_5$ has the factors $\mathbb{Z}/2$ and $A_5$, and $\mathbb{Z}/6$ has the factors $\mathbb{Z}/2$ and $\mathbb{Z}/3$. So $S_5 \times \mathbb{Z}/6$ has the factors $\mathbb{Z}/2, A_5, \mathbb{Z}/2, \mathbb{Z}/3$.
3. $\mathbb{Z}/9$ and $\mathbb{Z}/3 \times \mathbb{Z}/3$. Only the first has an element of order 9.
:::

## Exercises

::: solution exr:jh-cyclic-count
$\mathbb{Z}/105 \supseteq \langle 3 \rangle \supseteq \langle 15 \rangle \supseteq \{0\}$, of orders $105, 35, 7, 1$, with the factors $\mathbb{Z}/3, \mathbb{Z}/5, \mathbb{Z}/7$. Since $105 = 3 \cdot 5 \cdot 7$, there are $3! = 6$ composition series. The group $\mathbb{Z}/16$ has one subgroup of each order $16, 8, 4, 2, 1$, so it has exactly one composition series, $\mathbb{Z}/16 \supseteq \langle 2 \rangle \supseteq \langle 4 \rangle \supseteq \langle 8 \rangle \supseteq \{0\}$, with four factors $\mathbb{Z}/2$.
:::

::: solution exr:jh-which-series
1. No. The last factor $V \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ is not simple.
2. Yes. The factors are $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$.
3. No. The first factor $(\mathbb{Z}/8)/\langle 4 \rangle$ has order 4, so it is not simple.
4. No. The repeated term gives a trivial factor, and the trivial group is not simple.
:::

::: solution exr:jh-d6-series
Let $r$ be the rotation of order 6. Then $D_6 \supseteq \langle r \rangle \supseteq \langle r^2 \rangle \supseteq \{e\}$, of orders $12, 6, 3, 1$, has the factors $\mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/3$. The series $D_6 \supseteq \langle r \rangle \supseteq \langle r^3 \rangle \supseteq \{e\}$, of orders $12, 6, 2, 1$, has the factors $\mathbb{Z}/2, \mathbb{Z}/3, \mathbb{Z}/2$.
:::

::: solution exr:jh-q8-series
The only element of order 2 in $Q_8$ is $-1$. So every composition series ends with $\langle -1 \rangle \supseteq \{1\}$, and the term of order 4 is $\langle i \rangle$, $\langle j \rangle$ or $\langle k \rangle$. Each of these has index 2, so it is normal, and it contains $\langle -1 \rangle$ with index 2. So there are exactly three series, each with three factors $\mathbb{Z}/2$.
:::

::: solution exr:jh-pq-squared
$\mathbb{Z}/p^2 q$ has one subgroup of each order dividing $p^2 q$. A composition series divides the order by $p, p, q$ in some order, and there are three orders. The series have the orders
$$ p^2 q, \ pq, \ q, \ 1; \qquad p^2 q, \ pq, \ p, \ 1; \qquad p^2 q, \ p^2, \ p, \ 1 . $$
Each has two factors $\mathbb{Z}/p$ and one factor $\mathbb{Z}/q$, so they are equivalent.
:::

::: solution exr:jh-dihedral
The rotations form a normal subgroup $\langle r \rangle \cong \mathbb{Z}/n$ of index 2. By @prop:jh-normal-factors the factors of $D_n$ are those of $\mathbb{Z}/n$ together with $D_n / \langle r \rangle \cong \mathbb{Z}/2$. Since $30 = 2 \cdot 3 \cdot 5$, the composition length of $D_{30}$ is $3 + 1 = 4$.
:::

::: solution exr:jh-length-bound
By Lagrange's theorem $|G|$ is the product of the orders of the composition factors, and each order is at least 2. A factor of order $m$ contributes $\Omega(m) \geq 1$ prime factors to $|G|$, so the length is at most $\Omega(|G|)$. Equality holds exactly when every factor has prime order, and a group of prime order is cyclic.
:::

::: solution exr:jh-order-eight
Each group has order $2^3$, so each has three factors $\mathbb{Z}/2$ by @prop:jh-p-group-series. The three abelian groups are not isomorphic by Chapter 8. The groups $D_4$ and $Q_8$ are not abelian, and $D_4$ has five elements of order 2 while $Q_8$ has one. So the composition factors do not determine the group.
:::

::: solution exr:jh-abelian-finite
A simple abelian group $S$ is cyclic of prime order. Every subgroup of $S$ is normal, so $S = \langle g \rangle$ for each $g \neq e$. It is not infinite, since $\langle g^2 \rangle$ is then a proper subgroup other than $\{e\}$. A cyclic group $\mathbb{Z}/n$ is simple only for $n$ prime. If an abelian group $G$ has a composition series, every factor is abelian and simple, so finite, and $|G|$ is the product of the orders of the factors. Conversely, every finite group has a composition series by @prop:jh-existence. The groups $\mathbb{Z}$ and $\mathbb{Q}$ are infinite and abelian.
:::

::: solution exr:jh-series-compute
1. The counts are 7 for $D_4$, 3 for $A_4$ and 9 for $\mathbb{Z}/2 \times \mathbb{Z}/6$.
2. $D_4$ has three subgroups of index 2: $\langle r \rangle$ and the two Klein four-groups $\{e, r^2, s, r^2 s\}$ and $\{e, r^2, rs, r^3 s\}$. Each is normal. The cyclic group $\langle r \rangle$ has one subgroup of index 2, and each Klein four-group has three. So there are $1 + 3 + 3 = 7$ series.
3. The factor orders are $2, 2, 3$ or $2, 3, 2$ or $3, 2, 2$ in every series.
:::

::: solution exr:jh-subgroup-series
1. For $h \in H \cap G_i$ and $x \in H \cap G_{i+1}$, the element $h x h^{-1}$ lies in $H$, and in $G_{i+1}$ since $G_{i+1}$ is normal in $G_i$.
2. Apply the second isomorphism theorem in $G_i$ to the subgroup $H \cap G_i$ and the normal subgroup $G_{i+1}$. Since $(H \cap G_i) \cap G_{i+1} = H \cap G_{i+1}$, it gives $(H \cap G_i)/(H \cap G_{i+1}) \cong (H \cap G_i) G_{i+1} / G_{i+1}$, a subgroup of $G_i / G_{i+1}$.
3. $A_5$ has composition length 1, and $A_4$ has composition length 3, with the factors $\mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/2$. The subgroup $A_4$ of the simple group $A_5$ is not simple.
:::

::: solution exr:jh-quotient-series
The map $G_i \to G_i N / G_{i+1} N$, $g \mapsto g G_{i+1} N$, is onto, since $G_i N = G_i (G_{i+1} N)$. Here $G_{i+1} N$ is normal in $G_i N$, because $G_i$ and $N$ both normalize it. The kernel contains $G_{i+1}$. So $G_i N/G_{i+1} N$ is a quotient of the simple group $G_i/G_{i+1}$, which is trivial or isomorphic to it. By the third isomorphism theorem it is isomorphic to $(G_i N/N)/(G_{i+1} N/N)$. Removing the repeated terms leaves a composition series of $G/N$. So the number of nontrivial factors is the composition length of $G/N$, and by @prop:jh-normal-factors the number of trivial ones is the composition length of $N$.
:::

::: solution exr:jh-p-group-orders
1. The term $G_{n-k}$ of @prop:jh-p-group-series has order $p^k$ and is normal in $G$.
2. Below $H$, use @prop:jh-p-group-series for $H$. Above $H$, we show by induction on $|G|$ that a proper subgroup $H$ lies with index $p$ in a subgroup $H'$ in which it is normal. Let $Z$ be the center of $G$, which is not trivial (@prop:act-p-group-center). If $Z \not\subseteq H$, then $H$ is normal in $HZ$ and $H \subsetneq HZ$. Take a subgroup of $HZ/H$ of order $p$ and its preimage. If $Z \subseteq H$, apply induction to $H/Z$ in $G/Z$, and lift back by the correspondence theorem. Repeat the step until you reach $G$.
:::

::: solution exr:jh-direct-cancel
By @cor:jh-product-factors the factors of $G \times K$ are those of $G$ and of $K$, and those of $H \times K$ are those of $H$ and of $K$. By @thm:jh-jordan-holder these two lists agree, so removing the factors of $K$ leaves the same list for $G$ and $H$. For the converse take $G = \mathbb{Z}/4$ and $H = \mathbb{Z}/2 \times \mathbb{Z}/2$. Both have the factors $\mathbb{Z}/2, \mathbb{Z}/2$, and $\mathbb{Z}/4 \times \mathbb{Z}/2$ has an element of order 4 while $(\mathbb{Z}/2)^3$ has none.
:::

::: solution exr:jh-two-maximal
As in the proof of @thm:jh-jordan-holder, $MN = G$, and the second isomorphism theorem gives $G/M = NM/M \cong N/(M \cap N)$. The map $G \to G/M \times G/N$, $g \mapsto (gM, gN)$, is a homomorphism with kernel $M \cap N$. It is onto: given $(aM, bN)$, write $a^{-1} b = mn$ with $m \in M$ and $n \in N$, and put $g = am = bn^{-1}$. Then $gM = aM$ and $gN = bN$. The first isomorphism theorem finishes the proof.
:::

::: solution exr:jh-chief-series
1. If $G \neq \{e\}$, choose a normal subgroup $G_1 \neq G$ of $G$ of the largest order. Then choose a normal subgroup $G_2$ of $G$ inside $G_1$, other than $G_1$, of the largest order, and go on. The orders decrease, so the chain reaches $\{e\}$.
2. A product and an intersection of normal subgroups of $G$ are normal in $G$.
3. By part 2, the refinements of two chief series in @thm:jh-schreier consist of normal subgroups of $G$. As in the proof of @cor:jh-any-group, a refinement of a chief series by normal subgroups of $G$ only repeats terms. Removing the trivial factors on both sides matches the factors of the two chief series.
4. $S_4 \supsetneq A_4 \supsetneq V \supsetneq \{e\}$. The three subgroups of order 2 of $V$ are conjugate in $S_4$, so no normal subgroup of $S_4$ lies strictly between $V$ and $\{e\}$. A subgroup strictly between $A_4$ and $V$ would have an order that is a multiple of 4, divides 12 and lies strictly between 4 and 12, and there is no such number. The subgroup $A_4$ has index 2 in $S_4$. The factor $V \cong \mathbb{Z}/2 \times \mathbb{Z}/2$ is not simple.
:::

::: solution exr:jh-zassenhaus-cyclic
1. The subgroup $A^*(A \cap B)$ is the sum of the subgroups of orders $a^*$ and $\gcd(a, b)$, so it has order $\operatorname{lcm}(a^*, \gcd(a, b))$. The other three subgroups are found in the same way.
2. The first quotient has order $\operatorname{lcm}(4, 30) / \operatorname{lcm}(4, 5) = 60/20 = 3$, and the second has order $\operatorname{lcm}(5, 30)/\operatorname{lcm}(5, \gcd(4, 30)) = 30/10 = 3$.
3. Fix a prime, and let $\alpha^* \leq \alpha$ and $\beta^* \leq \beta$ be its exponents in $a^*, a, b^*, b$. The exponent in the first order is $\max(\alpha^*, \min(\alpha, \beta)) - \max(\alpha^*, \min(\alpha, \beta^*))$. If $\min(\alpha, \beta) \leq \max(\alpha^*, \beta^*)$, check that it is $0$. Otherwise it is $\min(\alpha, \beta) - \max(\alpha^*, \beta^*)$. The second order gives the same value by symmetry, since the formula $\max(0, \min(\alpha, \beta) - \max(\alpha^*, \beta^*))$ does not change when we exchange $\alpha$ with $\beta$ and $\alpha^*$ with $\beta^*$.
:::

::: solution exr:jh-refine-to-composition
1. Remove the repeated terms. For each step $G_i \supsetneq G_{i+1}$, the group $G_i/G_{i+1}$ has a composition series by @prop:jh-existence. Its terms are $K/G_{i+1}$ for subgroups $K$ between $G_{i+1}$ and $G_i$, and the third isomorphism theorem shows that these $K$ give simple factors, as in the proof of @prop:jh-normal-factors. Put them between $G_i$ and $G_{i+1}$.
2. A refinement of the series to a composition series is at least as long as the series. By @thm:jh-jordan-holder its length is the composition length of $G$.
3. By @prop:jh-normal-factors, the factors of $G$ are those of $N$ and of $G/N$, counted with multiplicity. Count them.
:::
