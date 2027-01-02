---
title: Solutions
---

## Check yourself

::: answer chk:cln-opening

1. No. We have $(0, 1) \leq (1, 1)$, but $0 \oplus 1 = 1 > 0 = 1 \oplus 1$. Each term operation of $\wedge$ and $\vee$ is monotone (@exr:jns-lattice-two-clone (1)), so $\wedge$ and $\vee$ cannot define $x \oplus y$.
2. By @ex:cln-and with $n = 3$, they are $x$, $y$, $z$, $x \wedge y$, $x \wedge z$, $y \wedge z$ and $x \wedge y \wedge z$.
:::

::: answer chk:cln-clones

1. Yes. Each projection sends $(0, \dots, 0)$ to $0$. If $f(0, \dots, 0) = 0$ and $g_j(0, \dots, 0) = 0$ for each $j$, then $f(g_1, \dots, g_m)(0, \dots, 0) = f(0, \dots, 0) = 0$. This clone is $\operatorname{Pol} \{0\}$.
2. $\operatorname{Clo}(\varnothing) = \mathcal{J}_A$, the least clone (@ex:cln-first-clones (2)).
3. Three: $x$, $y$ and $x \wedge y$. This is @ex:cln-and with $n = 2$.
:::

::: answer chk:cln-term-clones

1. No. For each $n$, let $S$ be the set of the sums $\sum_{i \in I} x_i$ with $I \subseteq [n]$, where the empty sum is $0$. It contains the projections. It is closed under $+$, under $-$ (since $-s = s$) and under the unary constant $0'$. By @lem:cln-parts, each term operation lies in $S$, so it has the value $0$ at $(0, \dots, 0)$. The map $x \mapsto x + 1$ does not.
2. The set $\{x, y, x \wedge y\}$ contains the projections and is closed under $\wedge$. By @lem:cln-parts, it is $\operatorname{Clo}(\{\wedge\})^{(2)}$. The operation $\vee$ is none of the three: $0 \vee 1 = 1$ differs from $x$ at $(0, 1)$, and $1 \vee 0 = 1$ differs from $y$ and from $x \wedge y$ at $(1, 0)$. So $\vee \notin \operatorname{Clo}(\{\wedge\})$.
:::

::: answer chk:cln-polymorphisms

1. No. The rows $(0, 1)$ and $(1, 1)$ lie in $\leq$, and $\oplus$ gives $(1, 0) \notin {\leq}$.
2. A unary $u$ preserves $\{0\}$ exactly when $u(0) = 0$. So the answer is the identity and the constant $0$.
:::

::: answer chk:cln-clone-homs

1. Yes. On the one-element set $B$, the only $n$-ary operation is $p^n_1$. So $s^B = t^B$ for all terms $s, t \in T(X_n)$, and @thm:cln-birkhoff-clone (1) puts $B$ in $\mathsf{V}(A)$. The clone homomorphism sends each $n$-ary term operation of $A$ to $p^n_1$ on $B$.
2. Yes, since $a \wedge a = a = a \vee a$.
3. No, since $c_0(1) = 0$. The operations $\wedge_S$ of @ex:cln-and and the constant operations $0$ of each arity contain the projections. They are closed under $\wedge$ and $c_0$. By @lem:cln-parts, they are all the term operations, and they are term operations. The idempotent ones are the $\wedge_S$, the projections among them. So the idempotent reduct has the clone $\operatorname{Clo}(\{\wedge\})$.
:::

::: answer chk:cln-taylor

1. Yes. It is idempotent, since $x \oplus x \oplus x = x$. The identity $m(x, y, y) \approx m(y, y, x)$ holds, since both sides equal $x$. It serves the places $1$ and $3$. The identity $m(x, x, y) \approx m(y, y, y)$ holds, since both sides equal $y$, and it serves the place $2$. @prop:cln-taylor-sources (1) gives the same answer, since $m$ is a Mal'cev operation.
2. $(p^3_2)^\pi(a_1, a_2) = a_{\pi(2)} = a_2$, so $(p^3_2)^\pi = p^2_2$, as @eq:cln-projection-minor says.
:::

::: answer chk:cln-finite-sets

1. Yes. $\operatorname{Pol} \{0\}$ is one of the five maximal clones of @ex:cln-two-maximal. Yes. The operations $p^n_i$ and the constant $0$ of arity $n$ contain the projections and are closed under $c_0$. By @lem:cln-parts, they form $\operatorname{Clo}(\{c_0\})^{(n)}$. Each member outside $\mathcal{J}_A$ is a constant $0$ of some arity $n$. Its minor $g(p^1_1, \dots, p^1_1)$ is $c_0$, so it generates $\operatorname{Clo}(\{c_0\})$. By @lem:cln-maximal-test (2), this clone is minimal.
2. The order $2 < 1 < 0$ is the relation $\rho_{(2, 1)}$ for the order $\rho$ given by $0 < 1 < 2$, and $\rho$ is $(\rho_{(2, 1)})_{(2, 1)}$. By @prop:cln-pol-clone (2), each polymorphism of either order preserves the other. So the two polymorphism clones are equal.
3. $\operatorname{Pol} \{0\}$, $\operatorname{Pol} \{1\}$, $\operatorname{Pol}(\leq)$ and $\operatorname{Pol}(\neq)$ contain $\operatorname{maj}$: it is idempotent, monotone, and $\operatorname{maj}(1 - a, 1 - b, 1 - c) = 1 - \operatorname{maj}(a, b, c)$. $\operatorname{Pol} \rho_+$ does not. The rows $(1, 0, 1, 0)$, $(1, 1, 0, 0)$ and $(0, 0, 0, 0)$ lie in $\rho_+$, and $\operatorname{maj}$ gives $(1, 0, 0, 0) \notin \rho_+$.
:::

::: answer chk:cln-next

1. Yes. For $k = 2$ the cyclic identity is $f(x_1, x_2) \approx f(x_2, x_1)$, which says that $f$ is commutative. Idempotency plays no role here.
2. No. Let $f(x_1, x_2, x_3) = x_1 - x_2 + x_3$. Then $f(0, 1, 0) = 2$, while the shifted arguments give $f(1, 0, 0) = 1$.
:::

## Solutions

::: solution exr:cln-projections
Let $|A| = 1$. Then $A^n$ has one point, so each $n$-ary operation equals $p^n_1$, and $\mathcal{O}_A = \mathcal{J}_A$.

Let $|A| \geq 2$, with $a \neq b$ in $A$. For $i \neq j$ in $[n]$, let $c \in A^n$ have $a$ at the place $i$ and $b$ elsewhere. Then $p^n_i(c) = a \neq b = p^n_j(c)$. Operations of different arities are different members of $\mathcal{O}_A$. The $n$-ary constant with value $a$ sends $(b, \dots, b)$ to $a$, while each $p^n_i$ sends it to $b$. So no constant is a projection.

Let $F \subseteq \mathcal{J}_A$. Then $\mathcal{J}_A$ is a clone that contains $F$, so $\operatorname{Clo}(F) \subseteq \mathcal{J}_A$. Each clone contains $\mathcal{J}_A$, so $\operatorname{Clo}(F) = \mathcal{J}_A$.
:::

::: solution exr:cln-monotone
If $a \leq b$ in $A^n$, then $a_i \leq b_i$, so each $p^n_i$ is monotone. Let $f$ be monotone and $m$-ary, and let $g_1, \dots, g_m$ be monotone and $n$-ary. Let $a \leq b$ in $A^n$. Then $g_j(a) \leq g_j(b)$ for each $j$, so $(g_1(a), \dots, g_m(a)) \leq (g_1(b), \dots, g_m(b))$ in $A^m$. Since $f$ is monotone, $f(g_1, \dots, g_m)(a) \leq f(g_1, \dots, g_m)(b)$.
:::

::: solution exr:cln-preserve-two
The operation $x \vee y$ preserves $\{0\}$ and $\{1\}$, since $0 \vee 0 = 0$ and $1 \vee 1 = 1$. It preserves $\leq$, since it is monotone. It does not preserve $\neq$: the rows $(0, 1)$ and $(1, 0)$ give $(1, 1)$.

The operation $x \oplus y$ preserves $\{0\}$. It does not preserve $\{1\}$, since $1 \oplus 1 = 0$. It does not preserve $\leq$: the rows $(0, 1)$ and $(1, 1)$ give $(1, 0)$. It does not preserve $\neq$: the rows $(a_1, 1 - a_1)$ and $(a_2, 1 - a_2)$ give $(a_1 \oplus a_2, a_1 \oplus a_2)$.

So $x \vee y$ lies in $\operatorname{Pol} \{0\}$, $\operatorname{Pol} \{1\}$ and $\operatorname{Pol}(\leq)$. It does not lie in $\operatorname{Pol} \rho_+$: the rows $(1, 0, 1, 0)$ and $(1, 1, 0, 0)$ give $(1, 1, 1, 0)$, and $1 \oplus 1 \oplus 1 = 1$. The operation $x \oplus y$ lies in $\operatorname{Pol} \{0\}$ and in $\operatorname{Pol} \rho_+$. Indeed, if $d_j = a_j \oplus b_j \oplus c_j$ for $j = 1, 2$, then $d_1 \oplus d_2 = (a_1 \oplus a_2) \oplus (b_1 \oplus b_2) \oplus (c_1 \oplus c_2)$.
:::

::: solution exr:cln-group-unary
Let $S$ be the set of the maps $x \mapsto x^n$ with $n \in \mathbb{Z}$. It contains $p^1_1$, the map $x \mapsto x^1$. It is closed under the operations: $x^a x^b = x^{a + b}$, $(x^a)^{-1} = x^{-a}$ and $e'(x^a) = e = x^0$. By @prop:cln-term-clone and @lem:cln-parts, each unary term operation lies in $S$. Conversely, $x^0 = e'(x)$, $x^{n + 1} = x^n \cdot x$ and $x^{-n} = (x^n)^{-1}$. By induction on $n \geq 0$, each member of $S$ is a term operation.
:::

::: solution exr:cln-boolean-ring
The operations of the ring are term operations of $B$: $a \oplus b = (a \wedge b') \vee (a' \wedge b)$ and $ab = a \wedge b$, and the two algebras have the same constants $0$ and $1$. For the converse, $a \wedge b = ab$ and $a' = 1 \oplus a$, since $1 \oplus a = (1 \wedge a') \vee (0 \wedge a) = a'$.

Put $s = a \oplus b$ and $t = a \wedge b$. Then $s \wedge t = (a \wedge b' \wedge a \wedge b) \vee (a' \wedge b \wedge a \wedge b) = 0$. For elements with $s \wedge t = 0$, we have $s = (s \wedge t) \vee (s \wedge t') = s \wedge t'$, and likewise $t = s' \wedge t$. So $s \oplus t = (s \wedge t') \vee (s' \wedge t) = s \vee t$. Finally,
$$ s \vee t = (a \wedge b') \vee (a' \wedge b) \vee (a \wedge b) = a \vee (a' \wedge b) = (a \vee a') \wedge (a \vee b) = a \vee b . $$
So $a \vee b = (a \oplus b) \oplus ab$, a term operation of the ring. By the remark after @def:cln-term-equivalent, the two algebras are term equivalent.
:::

::: solution exr:cln-chain-175
Write $f$ as a table with the rows $f(a, \cdot)$ for $a = 0, 1, 2$. It is monotone exactly when each row is nondecreasing and the rows $f(0, \cdot)$, $f(1, \cdot)$, $f(2, \cdot)$ do not decrease entrywise. There are $10$ nondecreasing rows, $000$, $001$, $002$, $011$, $012$, $022$, $111$, $112$, $122$ and $222$. For each middle row $r$, count the nondecreasing rows below $r$ entrywise, and those above $r$:

| Middle row | Rows below | Rows above | Product |
| --- | --- | --- | --- |
| $000$ | $1$ | $10$ | $10$ |
| $001$ | $2$ | $9$ | $18$ |
| $002$ | $3$ | $6$ | $18$ |
| $011$ | $3$ | $7$ | $21$ |
| $012$ | $5$ | $5$ | $25$ |
| $022$ | $6$ | $3$ | $18$ |
| $111$ | $4$ | $4$ | $16$ |
| $112$ | $7$ | $3$ | $21$ |
| $122$ | $9$ | $2$ | $18$ |
| $222$ | $10$ | $1$ | $10$ |

The products add up to $175$. The Go test `TestThreeElements` in `examples/A14/clones` finds the same number by a search through all $3^9$ binary operations.
:::

::: solution exr:cln-inv-composition
The equality relation is $(A^1)_\pi$ for the map $\pi \colon [2] \to [1]$, since $r \circ \pi = (r(1), r(1))$. The converse of $\rho$ is $\rho_{(2, 1)}$, with $\pi(1) = 2$ and $\pi(2) = 1$. For the composition, the product $\rho \times \sigma \subseteq A^4$ consists of the tuples $(a, b, b', c)$ with $(a, b) \in \rho$ and $(b', c) \in \sigma$. The relation $(A^3)_{(1, 2, 2, 3)}$ consists of the tuples $(u_1, u_2, u_2, u_3)$. Their intersection keeps the tuples with $b = b'$. Its image under $\pi = (1, 4) \colon [2] \to [4]$ is
$$ \rho \circ \sigma = \big( (\rho \times \sigma) \cap (A^3)_{(1, 2, 2, 3)} \big)_{(1, 4)} . $$
Each step is one of the constructions of @prop:cln-pol-clone (2).
:::

::: solution exr:cln-malcev-monotone
Let $f$ be a Mal'cev operation on $\{0, 1\}$, so $f(a, b, b) = a$ and $f(a, a, b) = b$. Then $f(1, 0, 0) = 1$ and $f(1, 1, 0) = 0$. But $(1, 0, 0) \leq (1, 1, 0)$, so $f$ is not monotone.

Let $G$ be a group, and suppose that $\xi \colon \operatorname{Clo}(G) \to \operatorname{Clo}(\mathbf{2})$ is a clone homomorphism. The term operation $x y^{-1} z$ of $G$ is a Mal'cev operation. By @ex:cln-malcev-carried, $\xi$ sends it to a Mal'cev operation in $\operatorname{Clo}(\mathbf{2})$. This operation is monotone, by @exr:jns-lattice-two-clone (1). That contradicts the first part.
:::

::: solution exr:cln-projection-algebra
1. By @exr:cln-projections, the projections on $A$ are distinct, so the rule defines a map $\xi \colon \mathcal{J}_A \to D$ that keeps arities. It sends projections to projections. By @eq:cln-assoc, $\xi(p^m_j(p^n_{i_1}, \dots, p^n_{i_m})) = p^n_{i_j} = p^m_j(\xi(p^n_{i_1}), \dots, \xi(p^n_{i_m}))$. So $\xi$ is a clone homomorphism. A clone homomorphism sends each projection to the projection with the same indices (@def:cln-clone-hom), and $\mathcal{J}_A$ has no other members. So $\xi$ is the only one.
2. On $A$, $p^2_1 = p^2_2$. A clone homomorphism would send this operation to $p^2_1$ and to $p^2_2$ on $B$, and these differ, since $|B| \geq 2$.
3. The clone of $P$ is $\mathcal{J}_P$. Let $B \in \mathsf{V}(P)$. By @thm:cln-birkhoff-clone (3), some clone homomorphism $\xi \colon \mathcal{J}_P \to \mathcal{O}_B$ has $\xi(F^P) = F^B$. It keeps projections, so $F^B = \xi(p^{n_F}_{i_F}) = p^{n_F}_{i_F}$. Conversely, let $F^B = p^{n_F}_{i_F}$ for each $F$. By (1), the rule $p^n_i \mapsto p^n_i$ is a clone homomorphism $\mathcal{J}_P \to \mathcal{O}_B$, and it sends $F^P$ to $F^B$. By @thm:cln-birkhoff-clone (3), $B \in \mathsf{V}(P)$.
4. A Taylor term $t$ of $P$ would make $t^P$ a Taylor operation in $\mathcal{J}_P$. By @ex:cln-taylor-first (2), no projection on a set with two or more elements is a Taylor operation. On a one-element algebra, each identity holds. So the term $x_1$ is a Taylor term there, with $u^1 = (x)$ and $v^1 = (y)$.
:::

::: solution exr:cln-binary-taylor
Let $\alpha, \beta \colon [2] \to [2]$ with $\alpha(1) = 1$ and $\beta(1) = 2$. Then $f^\alpha$ is $f(x, x) = x$ or $f(x, y)$, and $f^\beta$ is $f(y, x)$ or $f(y, y) = y$. So the place $1$ needs one of $x \approx f(y, x)$, $x \approx y$, $f(x, y) \approx f(y, x)$ and $f(x, y) \approx y$. The second fails, since $|A| \geq 2$. The first and the fourth say $f = p^2_2$. So some identity serves the place $1$ exactly when $f$ is commutative or $f = p^2_2$. In the same way, some identity serves the place $2$ exactly when $f$ is commutative or $f = p^2_1$. Since $p^2_1 \neq p^2_2$, identities serve both places exactly when $f$ is commutative. A Taylor operation is idempotent, so no non-idempotent binary operation is one. On $\{0, 1\}$, an idempotent commutative $f$ has $f(0, 0) = 0$, $f(1, 1) = 1$ and $f(0, 1) = f(1, 0)$. So the binary Taylor operations on $\{0, 1\}$ are $\wedge$ and $\vee$.
:::

::: solution exr:cln-three-generator
Let $C = \operatorname{Clo}(\{w\})$, and write $s(x) = w(x, x) = x + 1 \bmod 3$. Then $s(s(w(x, y))) = \max(x, y) + 3 \bmod 3 = \max(x, y)$, so $\max \in C$. Write a unary operation $u$ as the triple $(u(0), u(1), u(2))$. Then
$$ \max(x, s(x)) = (1, 2, 2), \qquad \max(x, s(s(x))) = (2, 1, 2), \qquad \max(s(x), s(s(x))) = (2, 2, 1) , $$
and the maximum of the three is the constant $2$. Applying $s$ to the three triples gives $(2, 0, 0)$, $(0, 2, 0)$ and $(0, 0, 2)$. Call them $\delta_{a, 2}$ for $a = 0, 1, 2$: the value is $2$ at $a$ and $0$ elsewhere. Let $v = s \circ s \circ (1, 2, 2) = (0, 1, 1)$. Then $\delta_{a, 1} = v \circ \delta_{a, 2}$ has the value $1$ at $a$ and $0$ elsewhere. The constant $0$ is $s$ applied to the constant $2$; call it $\delta_{a, 0}$ for each $a$. Each unary $u$ is
$$ u = \max\big(\delta_{0, u(0)}, \max(\delta_{1, u(1)}, \delta_{2, u(2)})\big) . $$
So $\mathcal{O}_A^{(1)} \subseteq C$. With $r(x) = 2 - x$, we get $\min(x, y) = r(\max(r(x), r(y)))$. By @prop:cln-finitely-generated, $C = \mathcal{O}_A$. The Go test `TestThreeElements` confirms that the binary part of $C$ has all $3^9 = 19683$ members.
:::

::: solution exr:cln-not-finitely-generated
By @prop:cln-term-clone, $\operatorname{Clo}(F)$ is the set of the term operations of the algebra $(\mathbb{N}, F)$. A term over the variables $x_1, x_2, \dots$ and one symbol for each member of $F$ is a finite string over a countable alphabet. Number the symbols by $1, 2, 3, \dots$, and code each string $s_1 s_2 \cdots s_l$ by the primes, as $2^{s_1} 3^{s_2} \cdots$. Code the pair $(n, t)$ with $t \in T(X_n)$ by $2^n 3^c$, where $c$ is the code of the string $t$. By unique factorization, this is an explicit injection of these pairs into $\mathbb{N}$. Each $f \in \operatorname{Clo}(F)$ of arity $n$ is $t^{(\mathbb{N}, F)}$ for some $t \in T(X_n)$. So some code belongs to a pair $(n, t)$ with $t^{(\mathbb{N}, F)} = f$. Send $f$ to the least such code. This map $\operatorname{Clo}(F) \to \mathbb{N}$ is injective, since a code determines its pair $(n, t)$ and thus the operation $t^{(\mathbb{N}, F)}$. So $\operatorname{Clo}(F)$ is countable. No step uses choice: each nonempty set of natural numbers has a least element, and the map is defined outright.

Let $u_0, u_1, \dots$ be a list of unary operations on $\mathbb{N}$. Then $u(k) = u_k(k) + 1$ differs from each $u_k$ at $k$. So $\mathcal{O}_{\mathbb{N}}^{(1)}$ is not countable, and $\mathcal{O}_{\mathbb{N}} \neq \operatorname{Clo}(F)$ for each finite $F$. By @prop:cln-clone-lattice (3), the compact elements of the lattice of clones are the clones $\operatorname{Clo}(F_0)$ with $F_0$ finite. So $\mathcal{O}_{\mathbb{N}}$ is not compact.
:::

::: solution exr:cln-compute
The package `examples/A14/clones` does this in Go. It stores an $n$-ary operation on $\{0, 1\}$ as its table of $2^n$ values. It computes the ternary part of $\operatorname{Clo}(\{f\})$ by @lem:cln-parts. The program starts from $p^3_1, p^3_2, p^3_3$ and applies $f$ to all tuples of members until no new operation appears.

Let $g$ and $h$ have arities $k, l \leq 3$. Pad $g$ to $g' = g(p^3_1, \dots, p^3_k)$, a member of $\operatorname{Clo}(\{g\})^{(3)}$. Then $g = g'(p^k_1, \dots, p^k_k, p^k_1, \dots, p^k_1)$, with $3 - k$ copies of $p^k_1$ at the end. If $\operatorname{Clo}(\{g\})^{(3)} \subseteq \operatorname{Clo}(\{h\})^{(3)}$, then $g' \in \operatorname{Clo}(\{h\})$, so $g \in \operatorname{Clo}(\{h\})$ and $\operatorname{Clo}(\{g\}) \subseteq \operatorname{Clo}(\{h\})$. The converse is clear. So the ternary parts decide inclusion.

The test `TestOneGenerated` runs over the $4 + 16 + 256$ operations of arity $1$, $2$ and $3$. It finds $25$ distinct clones $\operatorname{Clo}(\{f\})$, with $\mathcal{J}_{\{0, 1\}}$ among them. Seven of them contain no clone of the list other than $\mathcal{J}_{\{0, 1\}}$ and themselves: those of $c_0$, $c_1$, negation, $\wedge$, $\vee$, $\operatorname{maj}$ and $x \oplus y \oplus z$. Their ternary parts have $4$, $4$, $6$, $7$, $7$, $4$ and $4$ members.

These are all the minimal clones on $\{0, 1\}$. Here $N = 3$ in @exr:cln-atomic. Let $C$ be a minimal clone. By @exr:cln-atomic (2), $C$ contains a non-projection $g$ of arity at most $3$, and $C = \operatorname{Clo}(\{g\})$ by @lem:cln-maximal-test (2). So $C$ is on the list. Conversely, let $\operatorname{Clo}(\{f\})$ be one of the seven, and let $D$ be a clone with $\mathcal{J} \subsetneq D \subseteq \operatorname{Clo}(\{f\})$. Again $D$ contains a non-projection $h$ of arity at most $3$. Then $\operatorname{Clo}(\{h\})$ is on the list and lies in $\operatorname{Clo}(\{f\})$, so it equals $\operatorname{Clo}(\{f\})$. Hence $D = \operatorname{Clo}(\{f\})$, and the clone is minimal.
:::

::: solution exr:cln-lean
Let `r` be a matrix whose rows `r i` lie in `ρ`. For each `i`, the hypothesis `hg i r hr` says that `g i`, applied column by column to these rows, gives a member of `ρ`. These `m` members are the rows `fun j => g i (fun l => r l j)`. Then `hf` applied to them gives the claim, since both sides agree column by column by definition. The file below fills in the proof. Besides `pol`, it proves that each clone contains the minors of its members, as after @def:cln-minor. It also proves that two clones meet in a clone, as in @prop:cln-clone-lattice (1). The proofs use no lemma of Mathlib. The file checks with Lean and with Mathlib at commit fc4f59e577f (16 November 2026).

```lean
import Mathlib

namespace Math3A14

structure Clone (α : Type*) where
  ops : ∀ n : ℕ, Set ((Fin n → α) → α)
  proj_mem : ∀ n (i : Fin n), (fun x => x i) ∈ ops n
  comp_mem : ∀ {m n : ℕ} (f : (Fin m → α) → α) (g : Fin m → (Fin n → α) → α),
    f ∈ ops m → (∀ i, g i ∈ ops n) → (fun x => f (fun i => g i x)) ∈ ops n

variable {α : Type*}

theorem Clone.minor_mem (C : Clone α) {m n : ℕ} (f : (Fin m → α) → α) (σ : Fin m → Fin n)
    (hf : f ∈ C.ops m) : (fun x : Fin n → α => f (fun i => x (σ i))) ∈ C.ops n :=
  C.comp_mem f (fun i x => x (σ i)) hf (fun i => C.proj_mem n (σ i))

def Preserves {k n : ℕ} (ρ : Set (Fin k → α)) (f : (Fin n → α) → α) : Prop :=
  ∀ r : Fin n → Fin k → α, (∀ i, r i ∈ ρ) → (fun j => f (fun i => r i j)) ∈ ρ

def pol {k : ℕ} (ρ : Set (Fin k → α)) : Clone α where
  ops n := {f | Preserves ρ f}
  proj_mem n i := by
    intro r hr
    exact hr i
  comp_mem f g hf hg := by
    intro r hr
    exact hf (fun i j => g i (fun l => r l j)) (fun i => hg i r hr)

def Clone.inf (C D : Clone α) : Clone α where
  ops n := C.ops n ∩ D.ops n
  proj_mem n i := ⟨C.proj_mem n i, D.proj_mem n i⟩
  comp_mem f g hf hg :=
    ⟨C.comp_mem f g hf.1 (fun i => (hg i).1), D.comp_mem f g hf.2 (fun i => (hg i).2)⟩

end Math3A14
```
:::

::: solution exr:cln-non-idempotent
1. Let $c \in C$ be a unary constant with value $e$. Let $\pi_1, \pi_2 \colon [1] \to [2]$ be the maps with $\pi_j(1) = j$. Then $c^{\pi_1}(a_1, a_2) = c(a_1) = e = c(a_2) = c^{\pi_2}(a_1, a_2)$, so $c^{\pi_1} = c^{\pi_2}$. Suppose that $\xi \colon C \to \mathcal{J}_{\{0, 1\}}$ is a minion homomorphism. Then $\xi(c) = p^1_1$, the only unary projection. By @eq:cln-projection-minor, $p^2_1 = \xi(c)^{\pi_1} = \xi(c^{\pi_1}) = \xi(c^{\pi_2}) = \xi(c)^{\pi_2} = p^2_2$. This is false on $\{0, 1\}$.
2. By (1), there is no minion homomorphism $\operatorname{Clo}(A) \to \mathcal{J}_{\{0, 1\}}$, so (c) holds. The height-one identity $\varphi(x_1) \approx \varphi(x_2)$ holds in $\operatorname{Clo}(A)$, with $\varphi$ read as $c_0$. It fails in $\mathcal{J}_{\{0, 1\}}$: the only unary operation there is $p^1_1$, and $p^2_1 \neq p^2_2$. So (b) holds. The projections and the constant $0$ of arity $n$ form a set that is closed under $c_0$. By @lem:cln-parts, they are the $n$-ary term operations of $A$. The constant is not idempotent, so each idempotent term operation is a projection. A Taylor term would give a Taylor operation among them, against @ex:cln-taylor-first (2). So $A$ has no Taylor term. Only the step from (b) to (a) of @thm:cln-taylor fails, and that is the step that uses idempotency.
3. The operations $\wedge_S$ of @ex:cln-and and the constants $0$ contain the projections and are closed under $\wedge$ and $c_0$. By @lem:cln-parts, they are the term operations of $B$. The idempotent ones are the $\wedge_S$, so the clone of $B_0$ is $\operatorname{Clo}(\{\wedge\})$. The operation $x \wedge y$ is idempotent and commutative, so it is a Taylor operation by @exr:cln-binary-taylor. It lies in $\operatorname{Clo}(B)$ and in $\operatorname{Clo}(B_0)$, so both algebras have a Taylor term. By @thm:cln-taylor for $B_0$, there is no minion homomorphism $\operatorname{Clo}(B_0) \to \mathcal{J}_{\{0, 1\}}$. This agrees with @cor:cln-taylor-reduct.
:::

::: solution exr:cln-star-good
1. Let $i \in G(f)$, with $\alpha, \beta \colon [n] \to [2]$ as in the definition. Define $\alpha'(i', l') = \alpha(i')$ and $\beta'(i', l') = \beta(i')$ on $[n] \times [m]$. For $a \in A^2$, the tuple $w = a \circ \alpha'$ has $w_{(i', l')} = z_{i'}$ with $z = a \circ \alpha$. By @lem:cln-collapse with $j = 1$, $(f \star g)^{\alpha'}(a) = f(z) = f^\alpha(a)$. In the same way, $(f \star g)^{\beta'} = f^\beta$. So $(f \star g)^{\alpha'} = (f \star g)^{\beta'}$, with $\alpha'(i, l) = 1$ and $\beta'(i, l) = 2$ for each $l$. Thus $G(f) \times [m] \subseteq G(f \star g)$. For $l \in G(g)$, with maps $\gamma, \delta \colon [m] \to [2]$, put $\alpha'(i', l') = \gamma(l')$ and $\beta'(i', l') = \delta(l')$. Then @lem:cln-collapse with $j = 2$ gives $[n] \times G(g) \subseteq G(f \star g)$.
2. The table of $f$ has the rows $f(0, \cdot) = 000$, $f(1, \cdot) = 010$ and $f(2, \cdot) = 012$. So $f$ is idempotent. For the place $1$, the four candidate identities are $x \approx f(y, x)$, $x \approx y$, $f(x, y) \approx f(y, x)$ and $f(x, y) \approx y$, as in @exr:cln-binary-taylor. They fail at $(x, y) = (2, 1)$, at any $x \neq y$, at $(2, 1)$ and at $(0, 1)$: there $f(1, 2) = 0$, $f(2, 1) = 1$ and $f(0, 1) = 0$. For the place $2$, the candidates are $x \approx f(x, y)$, $x \approx y$, $f(y, x) \approx f(x, y)$ and $f(y, x) \approx y$. They fail at $(x, y) = (1, 0)$, at any $x \neq y$, at $(2, 1)$ and at $(0, 1)$. So $G(f) = \varnothing$. The operation $g$ is $f$ with its arguments swapped, so $G(g) = \varnothing$ too.

Let $T = f \star g$, of arity $4$. Then $T(x, y, y, x) = f(g(x, y), g(y, x)) = f(f(y, x), f(x, y))$, and $T(y, x, x, y) = f(f(x, y), f(y, x))$. For $x = y$ both sides equal $x$. For $x \neq y$, one of $f(x, y)$ and $f(y, x)$ is $0$, since $q > p$ gives $f(p, q) = 0$. Also $f(t, 0) = 0 = f(0, t)$ for each $t$. So both sides are $0$. Thus $T(x, y, y, x) \approx T(y, x, x, y)$ holds, and it has different variables at all four places. $T$ is idempotent, so it is a Taylor operation. The Go test `TestStarLemma` checks these facts.
:::

::: solution exr:cln-continuum
1. Let $\mathcal{A}$ be as in the exercise. Let $S_n$ consist of the projections $p^n_i$, the operations $f_B(x_i)$ with $B \in \mathcal{A}$ and $i \in [n]$, and the constant $0$ of arity $n$. Each lies in $C_{\mathcal{A}}$, and the constant is $f_B(f_B(x_1))$ for any $B \in \mathcal{A}$, since $0, 1 \notin B$. The set $S_n$ is closed under each $f_B$: the value of $f_B(x_i)$ and of the constant lies in $\{0, 1\}$, where $f_B$ is $0$. By @lem:cln-parts, $C_{\mathcal{A}}^{(n)} = S_n$. Let $B \subseteq S$ be nonempty. Then $f_B$ is not $p^1_1$, since $f_B(2) \leq 1$, and it is not the constant $0$. So $f_B \in C_{\mathcal{A}}$ gives $f_B = f_{B'}$ for some $B' \in \mathcal{A}$, and $B = B'$. The converse is clear.
2. Let $P'$ be the set of the subsets of $S$ other than $\varnothing$ and $S$. By (1), the map $\mathcal{B} \mapsto C_{\mathcal{B} \cup \{S\}}$ from the subsets of $P'$ to the clones on $\mathbb{N}$ is injective. The map $B \mapsto \{2\} \cup \{x + 4 : x \in B\}$ injects the subsets of $\mathbb{N}$ into $P'$, and $B \mapsto \{x - 2 : x \in B\}$ injects $P'$ into the subsets of $\mathbb{N}$. By the Schröder-Bernstein theorem, which needs no choice, $|P'| = 2^{\aleph_0}$. So there are at least $2^{2^{\aleph_0}}$ clones. Conversely, a clone is a subset of $\mathcal{O}_{\mathbb{N}}$. Send $f \in \mathcal{O}_{\mathbb{N}}^{(n)}$ to the sequence $(n, f(\gamma_n(0)), f(\gamma_n(1)), \dots)$, where $\gamma_n \colon \mathbb{N} \to \mathbb{N}^n$ is an explicit bijection built from the Cantor pairing. This injects $\mathcal{O}_{\mathbb{N}}$ into $\mathbb{N}^{\mathbb{N}}$, and $|\mathbb{N}^{\mathbb{N}}| = 2^{\aleph_0}$ by explicit injections both ways and Schröder-Bernstein. So there are at most $2^{2^{\aleph_0}}$ clones, and the count is exact.
:::

::: solution exr:cln-atomic
(1) Let $e = \{p, q\}$ and $D_e = \{a \in A^n : a_p = a_q\}$. The hypothesis says that $M(e) \neq \varnothing$. If $m \in M(e)$ and $m \notin e$, then $M(e) = \{m\}$: for $m' \neq m$, some $a \in D_e$ has $a_m \neq a_{m'}$, since $|A| \geq 2$. Otherwise $M(e) \subseteq e$, and then $M(e) = e$, since $a_p = a_q$ on $D_e$.

*Claim 1.* If $e$ and $e'$ are disjoint pairs, then $M(e) \cap M(e') \neq \varnothing$. Let $m \in M(e)$ and $m' \in M(e')$. On $D_e \cap D_{e'}$ we have $a_m = f(a) = a_{m'}$. The tuples of $D_e \cap D_{e'}$ are the tuples constant on $e$ and on $e'$, with the other entries free. So $m = m'$, or $m, m' \in e$, or $m, m' \in e'$. Let $m, m' \in e$. Then $m' \notin e'$, so $M(e') = \{m'\}$, and $M(e) = e \ni m'$. The case $m, m' \in e'$ is the same.

*Claim 2.* Let $e \neq e'$ be pairs with one common element, and let $U = e \cup e'$. If $M(e)$ contains some $m \notin U$, then $M(e') = \{m\}$. Indeed, on $D_e \cap D_{e'}$, the tuples constant on $U$, we have $a_m = a_{m'}$ for $m' \in M(e')$. This forces $m' = m$. Hence, if $M(e) \subseteq U$, then $M(e') \subseteq U$, by the same claim with $e$ and $e'$ exchanged.

Case A: some pair $e_0 = \{p, q\}$ has $M(e_0) = \{m\}$ with $m \notin e_0$. We show that $m \in M(e)$ for each pair $e$. For $e = e_0$ this is the hypothesis of Case A. If $e$ is disjoint from $e_0$, Claim 1 gives $m \in M(e)$. Let $e$ share one element with $e_0$. If $m \notin e$, then $m \notin e \cup e_0$, and Claim 2 gives $M(e) = \{m\}$. Let $m \in e$, say $e = \{p, m\}$; the case $e = \{q, m\}$ is the same. Suppose that $m \notin M(e)$. Then $M(e) = \{r\}$ with $r \notin e$. If $r \neq q$, then $r \notin e \cup e_0 = \{p, q, m\}$, and Claim 2 for $e$ and $e_0$ gives $M(e_0) = \{r\}$, which is false. If $r = q$, then $M(e) = \{q\}$. Pick $r' \notin \{p, q, m\}$, which exists since $n \geq 4$, and let $e'' = \{p, r'\}$. Since $m \notin e'' \cup e_0$, Claim 2 gives $M(e'') = \{m\}$. Now $e$ and $e''$ share $p$, and $q \notin e \cup e'' = \{p, m, r'\}$. Claim 2 for $e$ and $e''$ gives $M(e'') = \{q\}$, which is false. So $m \in M(e)$. Each tuple with two equal entries lies in some $D_e$, so $f(a) = a_m$ there, and $f$ is a semiprojection.

Case B: $M(e) = e$ for each pair $e$. Since $n \geq 4$, there are disjoint pairs $e$ and $e'$, and Claim 1 gives $e \cap e' \neq \varnothing$, which is false. So Case A holds.

(2) Let $f \in C \setminus \mathcal{J}_A$ have the least arity $n$. Suppose that $n > N$. Then $n \geq 4$. Each minor of (1) lies in $C$ and has arity $n - 1$, so it is a projection. By (1), $f$ is a semiprojection, with some $k$. Since $n > |A|$, each $a \in A^n$ repeats an entry, so $f(a) = a_k$ for all $a$. Then $f = p^n_k$, which is false. So $n \leq N$. On $\{0, 1\}$, the set $\{x, y\}$ is closed under $\operatorname{maj}$, since two of any three of its members agree. By @lem:cln-parts, it is $\operatorname{Clo}(\{\operatorname{maj}\})^{(2)}$, and likewise $\operatorname{Clo}(\{\operatorname{maj}\})^{(1)} = \{x\}$. So the clone has no non-projection of arity $1$ or $2$, and $N = |A| = 2$ would not suffice.

(3) Let $C \neq \mathcal{J}_A$. By (2), $C$ has non-projections of arity at most $N$. Among them, choose $g$ with $|\operatorname{Clo}(\{g\})^{(N)}|$ least. Let $D$ be a clone with $\mathcal{J}_A \subsetneq D \subseteq \operatorname{Clo}(\{g\})$. By (2), $D$ has a non-projection $h$ of arity at most $N$. Then $\operatorname{Clo}(\{h\}) \subseteq \operatorname{Clo}(\{g\})$, and $h \in C$. By the choice of $g$, the two $N$-ary parts are equal. Pad $g$ to $N$ variables, as in the solution of @exr:cln-compute. Then $g \in \operatorname{Clo}(\{h\}) \subseteq D$, so $D = \operatorname{Clo}(\{g\})$. Thus $\operatorname{Clo}(\{g\})$ is a minimal clone in $C$. By (2) of @lem:cln-maximal-test and part (2) of this exercise, each minimal clone is $\operatorname{Clo}(\{g\})$ for an operation $g$ of arity at most $N$. There are only finitely many such operations on the finite set $A$. The proof makes finitely many choices and uses no axiom of choice.
:::
