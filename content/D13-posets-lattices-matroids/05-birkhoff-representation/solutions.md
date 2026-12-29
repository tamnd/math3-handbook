---
title: Solutions
---

## Check yourself

::: answer chk:brk-opening

1. Since $600 = 2^3 \cdot 3 \cdot 5^2$, the prime powers are $2$, $4$, $8$, $3$, $5$ and $25$. A divisor of $360$ that is divisible by $8$ and by $9$ is divisible by $72$. So it is $72$ or $360$.
2. Here $\gcd(60, 72) = 12 = 2^2 \cdot 3$, with the prime powers $\{2, 4, 3\}$. The intersection of $\{2, 4, 3, 5\}$ and $\{2, 4, 8, 3, 9\}$ is also $\{2, 4, 3\}$.
3. A subset that contains $\hat{1}$ must contain $a$ and $b$. So the subsets $\{\hat{1}\}$, $\{a, \hat{1}\}$ and $\{b, \hat{1}\}$ are not closed downward. The other five subsets are the five in the text.
:::

::: answer chk:brk-down-sets

1. The down-sets are $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ and $\{a, b, c\}$. By @prop:brk-principal, the join-irreducible ones are the principal down-sets $\{a\}$, $\{b\}$ and $\{a, b, c\}$.
2. Take $D = \{c\}$ and $E = \{a, c, d\}$. Then $E \setminus D = \{a, d\}$, and for $x = a$ the down-set $\{a, c\}$ lies strictly between $D$ and $E$. The element $x = d$ also works, with $\{c, d\}$.
3. Here $J(P) = B_3$. By @prop:brk-maximal-chains, the number of maximal chains is the number of linear extensions of the antichain, which is $3! = 6$.
:::

::: answer chk:brk-theorem

1. The join-irreducible elements of $D_{12}$ are $2$, $4$ and $3$, with $2 < 4$. The down-sets of this poset are $\varnothing$, $\{2\}$, $\{3\}$, $\{2, 4\}$, $\{2, 3\}$ and $\{2, 4, 3\}$. They belong to the divisors $1$, $2$, $3$, $4$, $6$ and $12$, in this order.
2. Here $\operatorname{Irr}(L) = \{a, b, \hat{1}\}$, with $a < \hat{1}$ and $b < \hat{1}$. So $L$ has rank $3$. The linear extensions are $a \, b \, \hat{1}$ and $b \, a \, \hat{1}$, so $L$ has $2$ maximal chains: $\hat{0} < a < s < \hat{1}$ and $\hat{0} < b < s < \hat{1}$.
3. The join-irreducible elements are $a$, $b$ and $c$, since $c$ covers only $a$, and $\hat{1}$ covers $b$ and $c$. So $\operatorname{Irr}(N_5)$ is the poset $2 + 1$ with $a < c$. Then $\varphi(\hat{0}) = \varnothing$, $\varphi(a) = \{a\}$, $\varphi(b) = \{b\}$, $\varphi(c) = \{a, c\}$ and $\varphi(\hat{1}) = \{a, b, c\}$. The map is injective. It is not onto, since the down-set $\{a, b\}$ of $2 + 1$ is missed.
:::

::: answer chk:brk-maps

1. Let $P = \{p\}$. Then $J(P)$ is the chain $\varnothing \subset \{p\}$. By @thm:brk-maps, each bounded homomorphism is $f^*$ for one map $f : P \to Q$, that is, for one point $q = f(p)$ of $Q$. Then $f^*(D) = \{p\}$ when $q \in D$, and $f^*(D) = \varnothing$ when $q \notin D$.
2. The down-sets of the chain $1 < 2$ are $\varnothing$, $\{1\}$ and $\{1, 2\}$. Their preimages are $f^*(\varnothing) = \varnothing$, $f^*(\{1\}) = \{1, 2\}$ and $f^*(\{1, 2\}) = \{1, 2, 3\}$.
3. Take the chain $u < v$ and the map $f$ from the antichain $\{1, 2, 3, 4\}$ with $f(1) = f(2) = u$ and $f(3) = f(4) = v$. Each map from an antichain preserves the order. The preimages of $\varnothing$, $\{u\}$ and $\{u, v\}$ are the three given sets.
:::

::: answer chk:brk-dimension

1. The map $g(D) = (\lvert D \cap \{a, b\} \rvert, \lvert D \cap \{c\} \rvert)$ sends $\varnothing$, $\{a\}$, $\{c\}$, $\{a, b\}$, $\{a, c\}$, $\{a, b, c\}$ to $(0, 0)$, $(1, 0)$, $(0, 1)$, $(2, 0)$, $(1, 1)$, $(2, 1)$. These are all six points of the product of the chains $0 < 1 < 2$ and $0 < 1$, as in @fig:brk-down-sets. Since $w(2 + 1) = 2$, we get $\dim J(2 + 1) = 2$.
2. The poset $\operatorname{Irr}(D_n)$ is four chains, one for each of the primes $2$, $3$, $5$, $7$, with no relations between them. Its width is $4$, so $\dim D_n = 4$ by @eq:brk-dimension.
3. For $w = 1$ the set $E_1$ is the union of no sets, so $E_1 = \varnothing \subseteq D_1$. Then $D_1$ and $E_1$ are comparable, and the argument with the realizer does not start. The proof of $E_i \not\subseteq D_i$ needs an element $a_k$ with $k \ne i$.
:::

::: answer chk:brk-zeta-polynomial

1. Let $P$ be $x < y < z$. A multichain with $m - 1$ terms is fixed by the numbers of terms equal to $x$, $y$ and $z$. These are three numbers $\ge 0$ with the sum $m - 1$, so $Z(P, m) = \binom{m + 1}{2}$. By Part 1, with $a_1 = 3$, $a_2 = 3$ and $a_3 = 1$, the value is $3 + 3 (m - 2) + \binom{m - 2}{2} = \frac{m (m + 1)}{2}$, the same polynomial.
2. The lattice $J(P)$ has the five elements $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$, $\{a, b, c\}$. By @prop:brk-zeta-order, $\Omega(P, 2) = Z(J(P), 2) = \lvert J(P) \rvert = 5$.
3. Part 3 needs a least and a greatest element. In $2 + 1$ the elements $a$ and $c$ are both minimal, and $b$ and $c$ are both maximal. Part 1 holds for each finite poset, and here it gives $Z(2 + 1, m) = m + 1$.
:::

::: answer chk:brk-three

1. The pair $(C, 4)$ blocks. The proposer $C$ has $3$ and prefers $4$ to $3$. The receiver $4$ has $D$ and prefers $C$ to $D$.
2. In a chain with three elements the maximum antichains are the three sets with one element. The order $\preceq$ compares them as the elements of the chain, so $\mathfrak{A}(P)$ is a chain with three elements. In an antichain with three elements the only maximum antichain is $P$ itself, so $\mathfrak{A}(P)$ has one element.
3. A partition in the box $1 \times 3$ is one part $\lambda_1 \in \{0, 1, 2, 3\}$. So $L(1, 3)$ is a chain with four elements. Here $Q = [1] \times [3]$ is a chain with three elements, and its four down-sets form this chain.
:::

::: answer chk:brk-dedekind

1. A chain has width $1$ and height $h$. The bounds are $2^1 = 2$ and $(h + 1)^1 = h + 1$. The chain has $h + 1$ down-sets, so the upper bound is exact.
2. The down-sets are the pairs of a down-set of each chain, so $\lvert J(P) \rvert = 3 \cdot 3 = 9$. The width is $2$, and the chain partition has two chains with $2$ elements. The bounds are $2^2 = 4$ and $3 \cdot 3 = 9$.
3. The function takes the value $0$ on $\varnothing$ and $\{1\}$, and the value $1$ on $\{2\}$ and $\{1, 2\}$. So $f(X) = 1$ exactly when $2 \in X$.
:::

## Exercises

::: solution exr:brk-chain-antichain
1. Let $P$ be $x_1 < x_2 < \dots < x_n$. If a down-set $D$ contains $x_j$, it contains each $x_i$ with $i \le j$. So $D = \{x_1, \dots, x_k\}$, where $k$ is the largest index in $D$, or $k = 0$ for $D = \varnothing$. Conversely, each of these $n + 1$ sets is a down-set. They form a chain under inclusion.
2. An antichain has no relations $x < y$. So each subset is a down-set, and $J(P)$ is the set of all subsets, ordered by inclusion. This is $B_n$.
3. By @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$. If $\operatorname{Irr}(L)$ is a chain, then $L$ is a chain by part 1. Conversely, if $L$ is a chain, then its subset $\operatorname{Irr}(L)$ is a chain. If $\operatorname{Irr}(L)$ is an antichain with $n$ elements, then $L \cong B_n$ by part 2. Conversely, let $L \cong B_n = J(A)$, where $A$ is an antichain with $n$ elements. By @prop:brk-principal, $\operatorname{Irr}(L)$ is isomorphic to the poset of the principal down-sets of $A$. These are the $n$ sets $\{x\}$, and they form an antichain.
:::

::: solution exr:brk-72
Here $72 = 2^3 \cdot 3^2$. The join-irreducible elements are the prime powers $2$, $4$, $8$, $3$ and $9$ (@sec:dml-decompositions). They form two chains $2 < 4 < 8$ and $3 < 9$, with no relations between them. A down-set is an initial part of each chain, so there are $4 \cdot 3 = 12$ down-sets. The number $72$ also has $(3 + 1)(2 + 1) = 12$ divisors. The down-set $\varphi(12)$ is the set of the prime powers that divide $12 = 2^2 \cdot 3$, that is, $\{2, 4, 3\}$.
:::

::: solution exr:brk-dual
A down-set $D$ of $P^*$ is an up-set of $P$: if $y \in D$ and $y \le x$ in $P$, then $x \in D$. Its complement $P \setminus D$ is then a down-set of $P$. Indeed, let $y \in P \setminus D$ and $x \le y$ in $P$. If $x \in D$, then $y \in D$, which is false. The same argument shows that the complement of a down-set of $P$ is a down-set of $P^*$. So $D \mapsto P \setminus D$ is a bijection from $J(P^*)$ onto $J(P)$, and it is its own inverse. It reverses inclusion: $D \subseteq E$ exactly when $P \setminus E \subseteq P \setminus D$. So it is an isomorphism of posets from $J(P^*)$ onto $J(P)^*$. A bijection between lattices that preserves and reflects the order also maps joins to joins and meets to meets, so it is an isomorphism of lattices.

Let $L$ be a finite distributive lattice and $Q = \operatorname{Irr}(L)$. By @thm:brk-birkhoff, $L \cong J(Q)$, so $L^* \cong J(Q)^* \cong J(Q^*)$.
:::

::: solution exr:brk-sum
Each relation $x < y$ of $P + Q$ lies inside $P$ or inside $Q$. So a subset $D$ of $P + Q$ is a down-set exactly when $D \cap P$ is a down-set of $P$ and $D \cap Q$ is a down-set of $Q$. The map $D \mapsto (D \cap P, D \cap Q)$ is therefore well defined, and $(A, B) \mapsto A \cup B$ is its inverse. Also $D \subseteq E$ holds exactly when $D \cap P \subseteq E \cap P$ and $D \cap Q \subseteq E \cap Q$. So the map is an isomorphism of posets, and hence of lattices, onto the product with the order in each coordinate.

Let $n = p_1^{k_1} \cdots p_r^{k_r}$ with different primes $p_i$ and $k_i \ge 1$. The poset $\operatorname{Irr}(D_n)$ is the disjoint union of the chains $p_i < p_i^2 < \dots < p_i^{k_i}$, since a power of $p_i$ never divides a power of $p_j$ for $j \ne i$. By @thm:brk-birkhoff, part 1 of @exr:brk-chain-antichain and the result above, $D_n$ is isomorphic to the product of chains with $k_1 + 1$, ..., $k_r + 1$ elements.
:::

::: solution exr:brk-new-top
Write the product as the pairs $(i, j)$ with $i \in \{0, 1\}$ and $j \in \{0, 1, 2\}$, and let $t$ be the new top. In the product, an element covers exactly one element when it has exactly one nonzero coordinate. So the join-irreducible elements of the product are $c = (1, 0)$, $a = (0, 1)$ and $b = (0, 2)$. The new element $t$ covers only $(1, 2)$, so it is join-irreducible too. The other elements cover two elements. Hence $\operatorname{Irr}(L) = \{a, b, c, t\}$ with $a < b$, and with $t$ above $a$, $b$ and $c$.

So $P$ is the poset $2 + 1$ with a new greatest element $t$. A down-set of $P$ that contains $t$ is all of $P$. The other down-sets are the six down-sets of $2 + 1$ from @ex:brk-two-one. So $J(P)$ has $7$ elements. More exactly, $J(P)$ is $J(2 + 1)$ with a new top. By @ex:brk-two-one, $J(2 + 1)$ is the product of chains with three and two elements, so $J(P) \cong L$. Since each lattice $J(P)$ is distributive (@sec:brk-down-sets), so is $L$.
:::

::: solution exr:brk-zeta-boolean
First proof. Let $A$ be an antichain with $n$ elements. Then $B_n = J(A)$, and an order-preserving map $A \to [m]$ is any map. So $\Omega(A, m) = m^n$ for $m \ge 2$, and @prop:brk-zeta-order gives $Z(B_n, m) = m^n$.

Second proof. Let $m \ge 2$, and let $X_1 \subseteq \dots \subseteq X_{m-1}$ be a multichain of subsets of $\{1, \dots, n\}$. Send it to the map $f$ that sends $i$ to the least $j$ with $i \in X_j$, and to $m$ if $i$ lies in no $X_j$. The inverse map sends $f$ to the sets $X_j = \{i : f(i) \le j\}$ for $1 \le j \le m - 1$. These sets increase with $j$. So the multichains match the $m^n$ maps.

Two polynomials that agree at all integers $m \ge 2$ are equal, so $Z(B_n, m) = m^n$. For $n \ge 1$, @prop:brk-zeta-values gives $\mu(\varnothing, \{1, \dots, n\}) = Z(B_n, -1) = (-1)^n$. For $n = 0$, the lattice has one element, and $\mu(\varnothing, \varnothing) = 1 = (-1)^0$.
:::

::: solution exr:brk-count
1. Let $P$ have $k$ elements. The empty set and the $k$ principal down-sets ${\downarrow} x$ are $k + 1$ different down-sets, since ${\downarrow} x \ne \varnothing$ and ${\downarrow} x$ fixes $x$ by @prop:brk-principal. So $\lvert J(P) \rvert \ge k + 1$. If $\lvert J(P) \rvert = n$, then $k \le n - 1$.

2. We count the other down-sets. Call a nonempty down-set *non-principal* when it is not ${\downarrow} x$ for any $x$. Then $\lvert J(P) \rvert = k + 1 + N$, where $N$ is the number of non-principal down-sets. Each down-set $D$ is ${\downarrow} \operatorname{Max}(D)$, and $D$ is non-principal exactly when $\operatorname{Max}(D)$ has at least two elements.

For each pair $\{x, y\}$ of incomparable elements, ${\downarrow} x \cup {\downarrow} y$ is a down-set with the maximal elements $x$ and $y$. Different pairs give different down-sets, since the pair is the set of the maximal elements. So $N$ is at least the number of incomparable pairs. If there is exactly one incomparable pair $\{x, y\}$, then $N = 1$: a non-principal down-set has two incomparable maximal elements, so they are $x$ and $y$, and the down-set is ${\downarrow} x \cup {\downarrow} y$. If there is no incomparable pair, $P$ is a chain, and $N = 0$.

Let $P$ have exactly one incomparable pair $\{x, y\}$. Each other element $z$ is comparable to $x$ and to $y$. If $z > x$, then $z > y$, since $z < y$ would give $x < y$. In the same way $z < x$ gives $z < y$. So $P$ is a chain $C$ below both $x$ and $y$, then $x$ and $y$, then a chain $C'$ above both. Write $C_{i,j}$ for this poset when $C$ has $i$ elements and $C'$ has $j$ elements. It has $i + j + 2$ elements and $i + j + 4$ down-sets.

Now let $\lvert J(P) \rvert = n \le 6$. The chain with $n - 1$ elements is one solution. The posets with exactly one incomparable pair give the $C_{i,j}$ with $i + j = n - 4$, that is, $n - 3$ posets for $n \ge 4$. A poset with at least two incomparable pairs has $\lvert J(P) \rvert \ge k + 3$, so $k \le 3$. A poset with at most $3$ elements and two incomparable pairs is $2 + 1$, with $6$ down-sets. The antichain with $3$ elements has $8$ down-sets. The list is:

- $n = 1$: the empty poset;
- $n = 2$: one point;
- $n = 3$: the chain with $2$ elements;
- $n = 4$: the chain with $3$ elements and the antichain with $2$ elements, which is $C_{0,0}$;
- $n = 5$: the chain with $4$ elements, $C_{1,0}$ and $C_{0,1}$;
- $n = 6$: the chain with $5$ elements, $C_{2,0}$, $C_{1,1}$, $C_{0,2}$ and $2 + 1$.

The counts are $1, 1, 1, 2, 3, 5$. The tests of `examples/D13/downsets` also find $8$ for $n = 7$.

3. The lattice of the chain with $5$ elements is a chain with $6$ elements. The lattice $J(2 + 1)$ is the product of chains with three and two elements. The lattice $J(C_{i,j})$ starts with a chain with $i + 1$ elements. The top of this chain is the least element of a square, and a chain of $j$ more elements stands above the square. For $(i, j) = (2, 0)$, $(1, 1)$ and $(0, 2)$, this gives the other three lattices.
:::

::: solution exr:brk-meet-irreducible
1. First we find the covers in $J(P)$. Let $D$ be a down-set and $x \notin D$. The set $D \cup \{x\}$ is a down-set exactly when each $y < x$ lies in $D$, that is, when $x$ is a minimal element of $P \setminus D$. By @eq:brk-cover, each down-set that covers $D$ has the form $D \cup \{x\}$. So the elements that cover $D$ match the minimal elements of $P \setminus D$.

So $D$ is meet-irreducible exactly when $P \setminus D$ has exactly one minimal element $x$. Then $P \setminus D = {\uparrow} x$. Indeed, $P \setminus D$ is an up-set that contains $x$, so ${\uparrow} x \subseteq P \setminus D$. Each element of the finite set $P \setminus D$ lies above a minimal element of $P \setminus D$, which is $x$, so $P \setminus D \subseteq {\uparrow} x$. Conversely, for each $x$ the set ${\uparrow} x$ is an up-set, so $D = P \setminus {\uparrow} x$ is a down-set, and $P \setminus D = {\uparrow} x$ has the single minimal element $x$.

2. The element $x$ is the least element of $P \setminus D$, so the map is injective, and part 1 shows that it is onto. Also $x \le y$ holds exactly when ${\uparrow} y \subseteq {\uparrow} x$, that is, when $P \setminus {\uparrow} x \subseteq P \setminus {\uparrow} y$.
3. Let $L$ be a finite distributive lattice and $P = \operatorname{Irr}(L)$. By @thm:brk-birkhoff, $L \cong J(P)$. By @prop:brk-principal, the join-irreducible elements of $J(P)$ form a poset isomorphic to $P$. By part 2, so do the meet-irreducible elements. Both posets have $\lvert P \rvert$ elements.
:::

::: solution exr:brk-zeta-chains
1. By part (a) of @exr:lnx-strict-chains, the maps from $P$ onto $[k]$ correspond one to one to the chains $\varnothing = D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_k = P$ of down-sets. These are the chains of length $k$ from $\hat{0}$ to $\hat{1}$ in $J(P)$. So $b_k = c_k$.
2. By @prop:brk-zeta-order and Part 2 of @prop:brk-zeta-values, for each integer $m \ge 2$,
$$ \Omega(P, m) = Z(J(P), m) = \sum_{k \ge 0} b_k \binom{m}{k} = \sum_{k = 1}^{n} c_k \binom{m}{k} , $$
since $b_0 = 0$ for $P \ne \varnothing$, and no chain of $J(P)$ is longer than $n$. For $m = 0$ both sides are $0$, since $P \ne \varnothing$. For $m = 1$ both sides are $1$, since $c_1 = 1$. Also $c_n = b_n = e(P)$ by @prop:brk-maximal-chains. This gives @thm:lnx-order-polynomial.

3. The lattice $J(Z)$ is listed in @ex:brk-zigzag. There is one chain of length $1$. A chain of length $2$ goes through one of the six elements other than $\varnothing$ and $Z$, so $b_2 = 6$. A chain of length $4$ is a maximal chain, so $b_4 = e(Z) = 5$. For $b_3$, count the pairs $D \subsetneq E$ of these six down-sets. The set $\{c\}$ lies in four larger ones, $\{a\}$ in three, $\{a, c\}$ in two and $\{c, d\}$ in one. So $b_3 = 10$. As a check, part 2 gives $\Omega(Z, 3) = 3 + 18 + 10 = 31$. Then
$$ \Omega(Z, m) = m + 6 \binom{m}{2} + 10 \binom{m}{3} + 5 \binom{m}{4} . $$
The values for $m = 0, \dots, 6$ are $0, 1, 8, 31, 85, 190, 371$. The value $\Omega(Z, 2) = 8$ is the number of down-sets, and a direct count of the maps $Z \to [3]$ gives $31$. At $m = -1$, $\binom{-1}{k} = (-1)^k$, so $\Omega(Z, -1) = -1 + 6 - 10 + 5 = 0$. By Part 3 of @prop:brk-zeta-values, this is $\mu(\varnothing, Z)$. At $m = -2$, $\binom{-2}{k} = (-1)^k (k + 1)$, so $\Omega(Z, -2) = -2 + 18 - 40 + 25 = 1$. A map $f \colon Z \to [2]$ with $f(a) < f(b)$, $f(c) < f(b)$ and $f(c) < f(d)$ must have $f(a) = f(c) = 1$ and $f(b) = f(d) = 2$, so there is exactly one such map. Chapter 6 explains this agreement.
:::

::: solution exr:brk-dedekind-compute
1. The program gives $2, 3, 6, 20, 168, 7581$ for $n = 0, \dots, 5$.
2. An antichain of $B_3$ with one element is any of the $8$ subsets. The set $\varnothing$ and the set $\{1, 2, 3\}$ are comparable with all others, so a larger antichain uses only the six sets with one or two elements. Antichains with two elements: two sets with one element ($3$ ways), two sets with two elements ($3$ ways), or $\{i\}$ with the set with two elements that does not contain $i$ ($3$ ways). Antichains with three elements: the three sets with one element, or the three sets with two elements. A mixed antichain with three elements cannot occur, since $\{i\}$ is incomparable with only one set with two elements, and $\{i, j\}$ with only one set with one element. By @cor:dlw-sperner, no antichain has four elements. With the empty antichain, the count is $1 + 8 + 9 + 2 = 20$.
3. The function walks through the elements in the order of a linear extension. It decides for each element whether it joins the down-set, and it adds an element only when all smaller elements are already in. Each leaf of the walk is a down-set, and each step of the walk is part of a path of length $2^n$ to a leaf. So the time grows at most like $2^n \, D(n)$. For $n = 5$ this is about $2.4 \cdot 10^5$ steps, and the whole test takes less than $0.01$ seconds on our test machine. For $n = 9$, the walk would visit at least $D(9) \approx 2.9 \cdot 10^{41}$ leaves. At $10^9$ leaves per second this takes about $10^{25}$ years. The program also stores a down-set in $64$ bits, so it handles only $n \le 6$.
:::

::: solution exr:brk-plane
1. In a chain the distributive law holds: check the cases of the order of $x$, $y$ and $z$. In $\mathbb{Z}^2$ the join and the meet act in each coordinate, so $\mathbb{Z}^2$ is distributive, and so is each sublattice. The order of $L$ is the order of $\mathbb{Z}^2$, since $x \le y$ exactly when $x \vee y = y$. So $L$ is a subposet of the product of two finite chains, the sets of the first and the second coordinates of the points of $L$. By @prop:odm-embedding, $\dim L \le 2$. If $\lvert L \rvert \ge 2$, then @eq:brk-dimension gives $w(\operatorname{Irr}(L)) = \dim L \le 2$. If $\lvert L \rvert = 1$, then $\operatorname{Irr}(L) = \varnothing$ and its width is $0$.
2. The poset $\operatorname{Irr}(B_3)$ is an antichain with $3$ elements, so its width is $3$. By part 1, $B_3$ is not isomorphic to a sublattice of $\mathbb{Z}^2$. Also $\dim B_3 = 3$ by @cor:odm-cube.
3. Let $P = \operatorname{Irr}(L)$. If $P = \varnothing$, $L$ has one element and is isomorphic to $\{(0, 0)\}$. Otherwise, by @thm:dlw-dilworth, $P$ is the union of two disjoint chains $C_1$ and $C_2$, where $C_2$ may be empty. Let $g(D) = (\lvert D \cap C_1 \rvert, \lvert D \cap C_2 \rvert)$, as in the proof of @thm:brk-dimension. That proof shows that $g$ is an order embedding of $J(P)$ into $\mathbb{Z}^2$. It also keeps joins and meets. The set $D \cap C_i$ is the set of the $\lvert D \cap C_i \rvert$ smallest elements of $C_i$. So $(D \cup E) \cap C_i$ is the larger and $(D \cap E) \cap C_i$ is the smaller of $D \cap C_i$ and $E \cap C_i$. Hence the image of $g$ is a sublattice of $\mathbb{Z}^2$, and $L \cong J(P)$ is isomorphic to it.
:::

::: solution exr:brk-interval
1. Let $F \in [D, E]$. Then $F \setminus D$ is a subset of $E \setminus D$. It is a down-set there: if $y \in F \setminus D$ and $x \in E \setminus D$ with $x < y$, then $x \in F$, so $x \in F \setminus D$. Conversely, let $G$ be a down-set of $E \setminus D$, and let $y \in D \cup G$ and $x < y$. If $y \in D$, then $x \in D$. If $y \in G \subseteq E$, then $x \in E$, and either $x \in D$, or $x \in E \setminus D$ and then $x \in G$. So $D \cup G$ is a down-set in $[D, E]$. The two maps are inverse to each other, and both preserve inclusion. So the first map is an isomorphism.
2. Let $x \le y$ in $L$, and use the isomorphism $\varphi$ of @thm:brk-birkhoff. It maps $[x, y]$ onto $[\varphi(x), \varphi(y)]$, which is isomorphic to $J(Q)$ with $Q = \varphi(y) \setminus \varphi(x)$ by part 1. So $[x, y]$ is a distributive lattice. By @eq:brk-cover, a maximal chain of $J(Q)$ adds one element at each step, so its length is $\lvert Q \rvert$. This is the number of join-irreducible elements that are $\le y$ and not $\le x$.
3. By part 1, $[D, E] \cong J(E \setminus D)$. By part 3 of @exr:brk-chain-antichain and @prop:brk-principal, $J(Q)$ is isomorphic to a Boolean lattice exactly when $Q$ is an antichain.
4. An edge of the Hasse diagram is a pair $D \lessdot E$. By the solution of part 1 of @exr:brk-meet-irreducible, the elements that cover $D$ are the sets $D \cup \{x\}$ with $x \in \operatorname{Min}(P \setminus D)$. So $D$ is the lower end of $\lvert \operatorname{Min}(P \setminus D) \rvert$ edges. For $P = 2 + 1$, the six down-sets $\varnothing$, $\{a\}$, $\{c\}$, $\{a, b\}$, $\{a, c\}$, $\{a, b, c\}$ give $2 + 2 + 1 + 1 + 1 + 0 = 7$ edges. The product of a chain with three elements and a chain with two elements in @fig:brk-down-sets has $2 \cdot 2 + 3 \cdot 1 = 7$ edges.
:::

::: solution exr:brk-lean
The down-sets of $0 < 1$ are $\varnothing$, $\{0\}$ and $\{0, 1\}$. The set $\{1\}$ is not a down-set, since it contains $1$ and not $0$. The type `Finset (Fin 2)` has $4$ elements, and the condition is decidable, so `decide` checks the four sets one by one.

```lean
import Mathlib

example : (Finset.univ.filter (fun s : Finset (Fin 2) =>
    ∀ x y : Fin 2, x ≤ y → y ∈ s → x ∈ s)).card = 3 := by
  decide
```
:::

::: solution exr:brk-preorders
1. Each member that contains $i$ contains $i$, so $i \preccurlyeq i$. Let $i \preccurlyeq j$ and $j \preccurlyeq k$. A member that contains $k$ contains $j$, and so it contains $i$. So $i \preccurlyeq k$.
2. Let $S \in \mathcal{F}$, $j \in S$ and $i \preccurlyeq j$. Then $i \in S$ by the definition of $\preccurlyeq$. Conversely, let $S$ have the property. For each $j$, let $F_j$ be the intersection of the members of $\mathcal{F}$ that contain $j$. There is at least one, $\{1, \dots, n\}$, and $\mathcal{F}$ is closed under intersection, so $F_j \in \mathcal{F}$. By the definition, $F_j = \{i : i \preccurlyeq j\}$. Then
$$ S = \bigcup_{j \in S} F_j . $$
Each $F_j$ with $j \in S$ lies in $S$, by the property, and $j \in F_j$. So $S$ is a union of members of $\mathcal{F}$, and $S \in \mathcal{F}$. For $S = \varnothing$ the union is empty, and $\varnothing \in \mathcal{F}$.

3. For a preorder $\preccurlyeq$, let $\mathcal{F}(\preccurlyeq)$ be the family of the sets with the property of part 2. It contains $\varnothing$ and $\{1, \dots, n\}$, and it is closed under union and intersection. Part 2 says that the family of the preorder of $\mathcal{F}$ is $\mathcal{F}$ again. Conversely, start with a preorder $\preccurlyeq$ and let $\preccurlyeq'$ be the preorder of $\mathcal{F}(\preccurlyeq)$. If $i \preccurlyeq j$, each set of $\mathcal{F}(\preccurlyeq)$ that contains $j$ contains $i$, so $i \preccurlyeq' j$. If $i \preccurlyeq' j$, look at the set $\{k : k \preccurlyeq j\}$. It has the property, by transitivity, and it contains $j$. So it contains $i$, and $i \preccurlyeq j$. The two maps are inverse to each other.

For $n = 0$ there is one preorder and one family, $\{\varnothing\}$. For $n = 1$ there is one of each, with the family $\{\varnothing, \{1\}\}$. For $n = 2$ the four preorders are: no relation besides $i \preccurlyeq i$; also $1 \preccurlyeq 2$; also $2 \preccurlyeq 1$; both. Their families are $B_2$, $\{\varnothing, \{1\}, \{1, 2\}\}$, $\{\varnothing, \{2\}, \{1, 2\}\}$ and $\{\varnothing, \{1, 2\}\}$.

4. Let $\mathcal{F}$ be a lattice of sets as in the exercise. Call $i$ and $j$ equivalent when $i \preccurlyeq j$ and $j \preccurlyeq i$, that is, when each member contains both or neither. So a class is a set of elements that no member of $\mathcal{F}$ separates. The classes, with the order induced by $\preccurlyeq$, form a poset $P$. By part 2, a member of $\mathcal{F}$ is a union of classes, and the classes in it form a down-set of $P$. So $\mathcal{F} \cong J(P)$. When $\mathcal{F}$ separates each two points, the classes have one element, and $\mathcal{F}$ is exactly the family of the down-sets of a partial order on $\{1, \dots, n\}$. By Part 1 of @cor:brk-length, each finite distributive lattice is isomorphic to such a family. The proof of that corollary uses @thm:brk-birkhoff. So part 2 is a second view of the theorem, not a second proof. The sets $F_j$ are the join-irreducible members of $\mathcal{F}$, as in @prop:brk-principal.
:::

::: solution exr:brk-box
Recall that $\lambda \mapsto \{(i, j) : 1 \le j \le \lambda_i\}$ is an isomorphism from $L(a, b)$ onto $J([a] \times [b])$.

1. Let $\lambda^c = (b - \lambda_a, \dots, b - \lambda_1)$. Its parts decrease and lie between $0$ and $b$, so $\lambda^c \in L(a, b)$. Also $(\lambda^c)^c = \lambda$, and $\lambda \le \mu$ exactly when $\mu^c \le \lambda^c$. So $\lambda \mapsto \lambda^c$ is a bijection that reverses the order, which is an isomorphism onto the dual. On the diagrams, the diagram of $\lambda^c$ is the complement of the diagram of $\lambda$ in the box, turned by a half turn: the cell $(i, j)$ goes to $(a + 1 - i, b + 1 - j)$.
2. The map $(i, j) \mapsto (j, i)$ is an isomorphism from $[a] \times [b]$ onto $[b] \times [a]$. It maps down-sets to down-sets and keeps inclusion. So $J([a] \times [b]) \cong J([b] \times [a])$, and $L(a, b) \cong L(b, a)$. The map sends the diagram of $\lambda$ to the diagram of its conjugate.
3. By @exr:brk-meet-irreducible, the meet-irreducible elements are the sets $Q \setminus {\uparrow} (i, j)$ for $(i, j) \in Q = [a] \times [b]$. Here ${\uparrow} (i, j)$ is the set of the cells $(i', j')$ with $i' \ge i$ and $j' \ge j$. The complement has the full rows $1, \dots, i - 1$ and the rows $i, \dots, a$ of length $j - 1$. So the meet-irreducible elements are the $ab$ partitions $(b, \dots, b, j - 1, \dots, j - 1)$ with $i - 1$ parts equal to $b$. For $L(2, 3)$ they are $(0, 0)$, $(1, 1)$, $(2, 2)$, $(3, 0)$, $(3, 1)$ and $(3, 2)$. They are the images of the six rectangles under the map of part 1.
4. By @prop:brk-maximal-chains, $L(2, b)$ has $e([2] \times [b])$ maximal chains. Write $a_i = (1, i)$ and $b_j = (2, j)$. Then $a_1 < \dots < a_b$, $b_1 < \dots < b_b$, and $a_i < b_j$ exactly when $i \le j$. This is the poset $P_b$ of @prop:lnx-catalan, so $e([2] \times [b]) = C_b$. For $b = 3$ this gives the $5$ maximal chains of @ex:brk-box.
:::

::: solution exr:brk-antichains
1. The relation has no chain $u < v < w$, since the elements $v^+$ are below nothing and the elements $u^-$ are above nothing. So it is transitive, and it is irreflexive, so $Q$ is a poset. The $n$ elements $x^-$ form an antichain, so $w(Q) \ge n$. The $n$ chains $\{x^-, x^+\}$ cover $Q$, and an antichain meets each chain in at most one element, so $w(Q) \le n$.
2. An antichain with $n$ elements meets each of the $n$ disjoint chains $\{x^-, x^+\}$ in at most one element, and so in exactly one. Two elements $u^-$, $v^-$ are always incomparable, and so are $u^+$, $v^+$. So $A_S$ fails to be an antichain exactly when $u^- < v^+$ for some $u \notin S$ and $v \in S$, that is, when some $u < v$ has $v \in S$ and $u \notin S$. So $A_S$ is an antichain exactly when $S$ is a down-set.
3. Let $S \subseteq T$. For $x \in S$, $x^+ \in A_T$. For $x \notin S$, either $x \notin T$ and $x^- \in A_T$, or $x \in T$ and $x^- < x^+ \in A_T$. So $A_S \preceq A_T$. Conversely, let $A_S \preceq A_T$ and $x \in S$. Some element of $A_T$ is above or equal to $x^+$. Since $x^+$ is maximal in $Q$, this element is $x^+$, so $x \in T$. With part 2, $S \mapsto A_S$ is a bijection from $J(P)$ onto $\mathfrak{A}(Q)$ that preserves and reflects the order. So $\mathfrak{A}(Q) \cong J(P)$.
4. Let $L$ be a finite distributive lattice. By @thm:brk-birkhoff, $L \cong J(\operatorname{Irr}(L))$, and part 3 with $P = \operatorname{Irr}(L)$ gives $L \cong \mathfrak{A}(Q)$. If $L$ has one element, then $P = \varnothing$ and $Q = \varnothing$. Its only antichain is $\varnothing$, so $\mathfrak{A}(\varnothing)$ has one element.
:::

::: solution exr:brk-blair
1. In $M_P$ each proposer gets the first receiver on its list. A blocking pair needs a proposer that prefers another receiver to its partner, so $M_P$ is stable. In $M_R$ each receiver gets the first proposer on its list, so $M_R$ is stable in the same way. Each proposer likes $M_P(p)$ at least as much as any receiver, so $M \le M_P$ for each matching $M$. By the remark after @prop:brk-stable, the order of the receivers is the reverse of the order of the proposers. Each receiver likes $M_R(r)$ at least as much as $M(r)$, so $M_R \le M$ for each stable $M$.
2. By part 1, $M_R \le M \le M_P$. So $b_x$ likes $M(b_x)$ at least as much as $M_R(b_x) = c_x$, and $M(b_x) \in \{d_x, c_x\}$. The receiver $d_x$ likes $M(d_x)$ at least as much as $M_P(d_x) = b_x$, so $M(d_x) \in \{a_x, b_x\}$. The proposer $a_x$ likes $M(a_x)$ at least as much as $M_R(a_x) = d_x$. So $M(a_x)$ is $c_x$, some $c_y$ with $y < x$, or $d_x$.
3. Suppose that $M(a_x) = c_y$ with $y < x$. The receiver $c_y$ is taken by $a_x$, so $b_y$ gets $d_y$ by part 2. Then $a_y$ gets neither $c_y$ nor $d_y$, and by part 2 $M(a_y) = c_{y'}$ for some $y' < y$. Repeating the argument gives an infinite decreasing sequence $x > y > y' > \dots$ in the finite poset $P$, which is impossible. So $M(a_x) \in \{c_x, d_x\}$ for each $x$. If $M(a_x) = c_x$, then $M(b_x) = d_x$, and if $M(a_x) = d_x$, then $M(b_x) = c_x$, by part 2.
4. Let $M$ have the form of part 3, with the set $S$ of the elements in state $1$. A proposer in state $0$ has the first receiver on its list, and is in no blocking pair. For $x \in S$, $b_x$ prefers only $d_x$ to $c_x$, but $d_x$ has $a_x$, its first choice. Also $a_x$ prefers $c_x$ and the $c_y$ with $y < x$ to $d_x$. The receiver $c_x$ has $b_x$, its first choice. The receiver $c_y$ with $y < x$ has $b_y$, its first choice, if $y \in S$. If $y \notin S$, it has $a_y$, and it prefers $a_x$ to $a_y$, since $x > y$. So the blocking pairs are exactly the pairs $(a_x, c_y)$ with $y < x$, $x \in S$ and $y \notin S$. Hence $M$ is stable exactly when $x \in S$ and $y < x$ imply $y \in S$, that is, when $S$ is a down-set.
5. For each $x$, both $a_x$ and $b_x$ prefer their partners in state $0$ to their partners in state $1$. So $M \le M'$ exactly when each $x$ in state $0$ in $M$ is in state $0$ in $M'$, that is, when $S' \subseteq S$. By parts 3 and 4, the map $M \mapsto S$ is a bijection from the stable matchings onto $J(P)$. It reverses the order, so the stable matchings form a lattice isomorphic to $J(P)^*$.
6. Let $\lvert L \rvert \ge 2$, so that $\operatorname{Irr}(L)$ is not empty. Take $P = \operatorname{Irr}(L)^*$. By part 5 and @exr:brk-dual, the stable matchings form a lattice isomorphic to $J(P)^* \cong J(P^*) = J(\operatorname{Irr}(L))$, and this is isomorphic to $L$ by @thm:brk-birkhoff. The problem has $2 \lvert \operatorname{Irr}(L) \rvert$ proposers. For $\lvert L \rvert = 1$, take one proposer and one receiver: the only matching is stable.
:::
