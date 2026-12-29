---
title: Solutions
---

## Check yourself

::: answer chk:ltc-opening

1. The least subspace that contains both lines is the plane $\mathbb{R}^2$, since $(x, y) = (x, 0) + (0, y)$. The greatest subspace inside both lines is the zero space, since the two lines meet only at $0$.
2. The closed sets are $\varnothing$, $\{3\}$, $\{1, 3\}$, $\{2, 3\}$ and $\{1, 2, 3\}$. The least closed set that contains $1$ is $\{1, 3\}$. The least closed set that contains $1$ and $2$ is $\{1, 2, 3\}$.
3. Conjugation by $(1\,2\,3)$ fixes $\{e\}$, $S_3$ and the subgroup $\langle (1\,2\,3) \rangle$, which contains $(1\,2\,3)$. It moves each subgroup of order $2$ to another one: it sends $\langle (1\,2) \rangle$ to $\langle (2\,3) \rangle$. So the fixed points are $\{e\}$, $\langle (1\,2\,3) \rangle$ and $S_3$.
:::

::: answer chk:ltc-two-definitions

1. $10 \vee 12 = 60$ and $10 \wedge 12 = 2$. Then $4 \vee 6 = 12$, and $12 \wedge 10 = 2$.
2. For $a = b = 1$, $a + ab = 2 \ne 1$. The commutative laws and the associative laws hold for $+$ and for $\cdot$. Both absorption laws fail, since also $1 \cdot (1 + 1) = 2 \ne 1$.
3. The join joins blocks that meet a common block: it is $\{1, 2\}\{3, 4\}$. The meet has the nonempty intersections of the blocks as its blocks: it is $\{1\}\{2, 3\}\{4\}$.
:::

::: answer chk:ltc-maps-ideals

1. There are three: the identity, the constant map $0$ and the constant map $1$. The map that exchanges $0$ and $1$ does not preserve order. All three maps are lattice homomorphisms: a constant map $c$ has $c = c \vee c = c \wedge c$.
2. $\mathord{\downarrow} 12 = \{1, 2, 3, 4, 6, 12\}$ and $\mathord{\uparrow} 12 = \{12, 60\}$.
3. If $I \subseteq J$, then $I \cup J = J$ is an ideal. The ideals $\mathord{\downarrow} 4$ and $\mathord{\downarrow} 6$ have the union $\{1, 2, 3, 4, 6\}$, which contains $4$ and $6$ but not $4 \vee 6 = 12$.
:::

::: answer chk:ltc-complete

1. The empty set has the join $0$. A finite nonempty subset of $\mathbb{N}$ has its largest element as its join. A set that is infinite or contains $\infty$ has no upper bound other than $\infty$, so its join is $\infty$. By @prop:ltc-all-joins the chain is a complete lattice. For an infinite $S \subseteq \mathbb{N}$, $\bigvee S = \infty$.
2. The join is $\gcd(4, 6, 10)\mathbb{Z} = 2\mathbb{Z}$, and the meet is $4\mathbb{Z} \cap 6\mathbb{Z} \cap 10\mathbb{Z} = 60\mathbb{Z}$.
3. The join is the closure of the union, $\{1/n : n \ge 1\} \cup \{0\}$.
:::

::: answer chk:ltc-knaster-tarski

1. The maps are $(f(0), f(1), f(2)) = (1, 1, 1)$, $(1, 1, 2)$ and $(1, 2, 2)$. Their sets $\{x : f(x) \le x\}$ are $\{1, 2\}$, $\{1, 2\}$ and $\{2\}$, so the least fixed points are $1$, $1$ and $2$. The iteration gives $0, 1, 1$ for the first two maps and $0, 1, 2, 2$ for the third.
2. $\operatorname{Fix} f$ is the set of the subsets that contain $1$. It is a sublattice, since a union and an intersection of two sets that contain $1$ contain $1$.
3. A set $X$ with $f(X) \subseteq X$ contains $1$ and is closed under doubling, so it contains each power of $2$. The set $P = \{1, 2, 4, 8, \dots\}$ has $f(P) = P$, so it is the least fixed point. If $f(X) = X$, then an odd number other than $1$ is not in $X$, and an even number $x \ne 0$ is in $X$ exactly when $x/2$ is. So $X \setminus \{0\} = P$. The set $P \cup \{0\}$ is a fixed point, since $0 = 2 \cdot 0$, and it is the largest one.
:::

::: answer chk:ltc-closure-operators

1. $A \subseteq A \cup \{1\}$; if $A \subseteq B$, then $A \cup \{1\} \subseteq B \cup \{1\}$; and $(A \cup \{1\}) \cup \{1\} = A \cup \{1\}$. The closed sets are $\{1\}$, $\{1, 2\}$, $\{1, 3\}$ and $\{1, 2, 3\}$.
2. The first family is not a closure system: $\{1\} \cap \{2\} = \varnothing$ is not in it. The second family is a closure system: it contains $\{1, 2, 3\}$, and the intersection of two different members is $\{1\}$ or the smaller of the two.
3. $\langle \{4\} \rangle \vee \langle \{6\} \rangle = 4\mathbb{Z} + 6\mathbb{Z} = 2\mathbb{Z}$. The union $4\mathbb{Z} \cup 6\mathbb{Z}$ is not a subgroup, since $4 + 6 = 10$ is not in it.
:::

::: answer chk:ltc-algebraic

1. $\{0, 1, 2\}$ is finite, so it is compact. The set of the even numbers is infinite, so it is not compact.
2. $12\mathbb{Z} \vee 18\mathbb{Z} = 6\mathbb{Z}$ and $12\mathbb{Z} \wedge 18\mathbb{Z} = 36\mathbb{Z}$.
3. Each $n \in \mathbb{N}$ is compact. Let $n \le \bigvee S$. If $n = 0$, take $T = \varnothing$. If $n > 0$, then $S$ contains an element $s \ge n$, and $T = \{s\}$ works. The element $\infty$ is not compact: it is the join of $\mathbb{N}$, and each finite subset of $\mathbb{N}$ has a finite join. The lattice is algebraic: $n = \bigvee \{n\}$, and $\infty = \bigvee \mathbb{N}$.
:::

::: answer chk:ltc-polarities

1. $A^{\to}$ is the set of the $y$ that differ from each element of $A$, that is, the complement $X \setminus A$. In the same way $B^{\gets} = X \setminus B$. So $A^{\to\gets} = A$, and each subset is closed. The map $A \mapsto X \setminus A$ is the bijection of part 5 of @thm:ltc-polarity.
2. The least common multiple of $6$ and $10$ is $30$, so the closure is the set of the divisors of $30$: $\{1, 2, 3, 5, 6, 10, 15, 30\}$.
3. $\varnothing^u = P$ and $P^l = \{0\}$, so $\varnothing^{ul} = \{0\}$, and $\varnothing$ is not a cut. The cuts are $\{0\}$, $\{0, 1\}$ and $\{0, 1, 2\}$, and $\operatorname{DM}(P)$ is a chain with three elements, isomorphic to $P$. This agrees with part 5 of @prop:ltc-macneille, since a finite chain is a complete lattice.
:::

::: answer chk:ltc-next

1. The chain is $\varnothing$, $\{a\}$, $\{a, b\}$, $\{a, b\}$. The least fixed point is $\{a, b\}$, the states that a run from $a$ can reach.
2. $G(X)$ is the set of the states with a step into $X$. Start at $S$: $G(S) = \{a, b, c\}$, since $d$ has no step. Then $G(\{a, b, c\}) = \{a, b\}$, since the only step from $c$ goes to $d$. Then $G(\{a, b\}) = \{a, b\}$. So the greatest fixed point is $\{a, b\}$, the states that start an infinite run.
3. $\{2\} \wedge \{3\} = \varnothing$, so the first element is $\{1\}$. $\{1\} \vee \{2\} = X$ and $\{1\} \vee \{3\} = X$, so the second element is $X$. The two differ, so the dual law fails too.
:::

## Exercises

::: solution exr:ltc-divisors-join
$6 \vee 10 = 30$, $6 \wedge 10 = 2$, $4 \vee 6 = 12$ and $15 \wedge 20 = 5$.

The condition $a \wedge b = 1$ says that $a$ and $b$ have no common prime factor. Then the least common multiple is $ab$, so $a \vee b = 60$ says $ab = 60$. The prime powers of $60 = 4 \cdot 3 \cdot 5$ must be divided between $a$ and $b$. This gives the four pairs $\{1, 60\}$, $\{3, 20\}$, $\{4, 15\}$ and $\{5, 12\}$.
:::

::: solution exr:ltc-union-subgroups
If $H \subseteq K$, then $H \cup K = K$ is a subgroup, and in the same way if $K \subseteq H$. Now suppose that neither contains the other. Take $h \in H \setminus K$ and $k \in K \setminus H$. If $hk \in H$, then $k = h^{-1}(hk) \in H$, which is false. If $hk \in K$, then $h = (hk)k^{-1} \in K$, which is false. So $hk \notin H \cup K$, and $H \cup K$ is not a subgroup.

The join $H \vee K$ is the least subgroup that contains $H \cup K$. It is equal to $H \cup K$ exactly when $H \cup K$ is a subgroup, that is, when $H$ and $K$ are comparable.
:::

::: solution exr:ltc-finite-complete
Let $L$ be a finite lattice. A lattice is not empty, so let $L = \{l_1, \dots, l_k\}$. The element $l_1 \wedge \dots \wedge l_k$ lies below each element, so it is the least element, and it is the join of $\varnothing$. A nonempty subset $\{s_1, \dots, s_n\}$ has the join $s_1 \vee \dots \vee s_n$: by induction on $n$, this element is an upper bound, and it lies below each upper bound. So each subset of $L$ has a join, and $L$ is complete by @prop:ltc-all-joins.
:::

::: solution exr:ltc-order-bijection
The element $(0, 0)$ lies below all four elements, so its image lies below all four images, which are $0, 1, 2, 3$. So $(0, 0) \mapsto 0$. In the same way $(1, 1) \mapsto 3$. The elements $(0, 1)$ and $(1, 0)$ go to $1$ and $2$, in either order. Both choices preserve order, since $(0, 1)$ and $(1, 0)$ are not comparable. So there are two order-preserving bijections. In each of them, $(0, 1) \vee (1, 0) = (1, 1)$ goes to $3$, but the join of the images $1$ and $2$ is $2$. So neither is a lattice isomorphism. By @prop:ltc-order-iso the inverse map does not preserve order.
:::

::: solution exr:ltc-closed-sets
An intersection of closed sets is closed, and the intersection of the empty family is $T$, which is closed. So the closed sets form a closure system on $T$. By G1 its closure operator is $A \mapsto \overline{A}$ (@def:tsp-closure). Part 4 of @thm:ltc-closure-correspondence gives the complete lattice, with the meets $\bigcap \mathcal{S}$ and the joins $\overline{\bigcup \mathcal{S}}$. A union of finitely many closed sets is closed, so it is its own closure, and the join is the union.

In $\mathbb{R}$, the union of the sets $[1/n, 1]$ is $(0, 1]$. Its closure is $[0, 1]$: the set $[0, 1]$ is closed and contains $(0, 1]$, and each neighbourhood of $0$ meets $(0, 1]$. So the join is $[0, 1]$, while the union is $(0, 1]$.
:::

::: solution exr:ltc-equivalence-relations
Let $\mathcal{E}$ be a family of equivalence relations on $X$, and let $\rho = \bigcap \mathcal{E}$, with $\rho = X \times X$ when $\mathcal{E}$ is empty. Each member contains each pair $(x, x)$, so $\rho$ does. If $(x, y) \in \rho$, then $(y, x)$ lies in each member, so in $\rho$. If $(x, y), (y, z) \in \rho$, then $(x, z)$ lies in each member, so in $\rho$. So $\rho$ is an equivalence relation, and the equivalence relations form a closure system on $X \times X$. By part 4 of @thm:ltc-closure-correspondence they form a complete lattice, and the join of $\theta$ and $\varphi$ is the least equivalence relation that contains $\theta \cup \varphi$.

Let $\sigma$ be the set of the pairs joined by a chain in $\theta \cup \varphi$. The chain with $n = 0$ gives $(x, x) \in \sigma$. The reversed chain gives symmetry, since $\theta \cup \varphi$ is symmetric. Two chains, one after the other, give transitivity. The chain with $n = 1$ gives $\theta \cup \varphi \subseteq \sigma$. So $\sigma$ is an equivalence relation that contains $\theta \cup \varphi$. If an equivalence relation $\tau$ contains $\theta \cup \varphi$, then by transitivity and induction on $n$ it contains each pair joined by a chain of length $n$. So $\sigma \subseteq \tau$, and $\sigma = \theta \vee \varphi$.
:::

::: solution exr:ltc-fixed-not-sublattice
Let $A \subseteq B$. If $A$ has at least two elements, so does $B$, and $f(A) = A \subseteq B = f(B)$. Otherwise $f(A) = \varnothing \subseteq f(B)$. So $f$ is order-preserving. Its fixed points are $\varnothing$, $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ and $\{1, 2, 3\}$. The meet of $\{1, 2\}$ and $\{1, 3\}$ in $\mathcal{P}(\{1, 2, 3\})$ is $\{1\}$, which is not a fixed point. So $\operatorname{Fix} f$ is not a sublattice. In $\operatorname{Fix} f$ the meet of the two sets is $\varnothing$, the only fixed point below both.

For the second part, let $g(a) = a$ and $g(b) = b$. Then $a \wedge b \le g(a \wedge b)$. Also $a \wedge b \le a$ gives $g(a \wedge b) \le g(a) = a$, and in the same way $g(a \wedge b) \le b$. So $g(a \wedge b) \le a \wedge b$, and $g(a \wedge b) = a \wedge b$.
:::

::: solution exr:ltc-compact-subgroups
The subgroup operator is algebraic, as @sec:ltc-algebraic shows. By part 1 of @thm:ltc-algebraic-lattice, the compact elements of $\operatorname{Sub}(G)$ are the subgroups $\langle F \rangle$ with $F$ finite, that is, the finitely generated subgroups.

In $\mathbb{Q}$, let $F = \{a_1/b_1, \dots, a_n/b_n\}$ with $b_i > 0$, and let $b = b_1 b_2 \cdots b_n$. Then $a_i/b_i = (a_i b/b_i) \cdot (1/b)$ with $a_i b/b_i \in \mathbb{Z}$, so $\langle F \rangle \subseteq \langle \{1/b\} \rangle$. The map $m \mapsto m/b$ is an isomorphism from $\mathbb{Z}$ onto $\langle \{1/b\} \rangle$. By @thm:cos-subgroups-of-z each subgroup of $\mathbb{Z}$ is $c\mathbb{Z} = \langle \{c\} \rangle$, so each subgroup of $\langle \{1/b\} \rangle$ is $\langle \{c/b\} \rangle$. So $\langle F \rangle = \langle \{q\} \rangle$ for some $q \in \mathbb{Q}$.
:::

::: solution exr:ltc-unit-interval
The empty set has the join $0$. A nonempty $S \subseteq [0, 1]$ is bounded above by $1$, so it has a supremum in $\mathbb{R}$ (@def:reals-complete-field), and the supremum lies in $[0, 1]$. By @prop:ltc-all-joins, $[0, 1]$ is a complete lattice.

The element $0$ is compact, as for each complete lattice. Let $0 < a \le 1$, and let $S = \{a - a/n : n \ge 1\}$. For $b < a$ there is $n$ with $a/n < a - b$ (@thm:reals-archimedean), so $b$ is not an upper bound of $S$, and $\bigvee S = a$. A finite $T \subseteq S$ has the join $\max T < a$, or $0 < a$ if $T$ is empty. So $a$ is not compact. A join of compact elements is $0$, so no $a > 0$ is a join of compact elements, and $[0, 1]$ is not algebraic.
:::

::: solution exr:ltc-count-closure
The package test does this with the program of @sec:ltc-closure-operators. It finds $1$, $2$, $7$ and $61$ closure systems for $n = 0, 1, 2, 3$, and $2480$ for $n = 4$. To count the closure operators directly, list the maps $C$ with $A \subseteq C(A)$. Each $C(A)$ is $A$ with some of the other points added, so for $n = 3$ there are $2^{12} = 4096$ such maps. Testing the other two conditions leaves $1$, $2$, $7$ and $61$ maps for $n = 0, 1, 2, 3$, as part 3 of @thm:ltc-closure-correspondence predicts. For $n = 4$ the program tests $2^{16}$ families of subsets, and it takes less than a second.
:::

::: solution exr:ltc-antichain-completion
Let $n \ge 2$. In an antichain, $\varnothing^u = P$, $\{a\}^u = \{a\}$, and $A^u = \varnothing$ when $A$ has at least two elements; the lower bounds behave in the same way. So $\varnothing^{ul} = P^l = \varnothing$, since no element lies below two different elements. Next $\{a\}^{ul} = \{a\}$. A set $A$ with at least two elements has $A^{ul} = \varnothing^l = P$, so it is a cut only when $A = P$. The cuts are $\varnothing$, the $n$ sets $\{a\}$ and $P$. These are $n + 2$ different sets, since $P$ has at least two elements.

For $n = 1$, with $P = \{p\}$, the set $\varnothing$ has $\varnothing^{ul} = P^l = P$, so it is not a cut, and $\operatorname{DM}(P) = \{P\}$ has one element. For $n = 0$, the only subset is $\varnothing = P$, which is a cut, and $\operatorname{DM}(P)$ has one element.
:::

::: hint exr:ltc-schroder-bernstein
Since $g$ is injective, $g(B \setminus f(X)) = g(B) \setminus g(f(X))$. For the least fixed point $M$, show by induction that $\Phi^n(\varnothing) = C_0 \cup \dots \cup C_{n-1}$ for $n \ge 1$. Each $\Phi^n(\varnothing)$ lies in $M$, as in @sec:ltc-knaster-tarski, so $C \subseteq M$. Then check that $\Phi(C) = C$.
:::

::: hint exr:ltc-finite-algebraic
For the first part, each subset of a finite set is finite; use @eq:ltc-algebraic. For the second part, let $k \le \bigvee S$, and look at the joins of the finite subsets of $S$. Dependent choice gives a maximal join $m$ among them. Show that $m$ is above each element of $S$. For the converse, show that the join of a strictly increasing sequence is not compact.
:::

::: hint exr:ltc-transfinite
1. Use transfinite induction on $\beta$ (@thm:tfr-induction). At a successor $\gamma + 1$, first show that $x_\gamma \le f(x_\gamma)$. The same induction shows that $x_\alpha \le a$ for a fixed point $a$. 2. If $x_{\alpha + 1} \ne x_\alpha$ for each $\alpha$, then $\alpha \mapsto x_\alpha$ is injective. Restrict it to the Hartogs number of $L$. 3. Combine steps 1 and 2.
:::

::: hint exr:ltc-davis
1. At a limit $\xi$, the joins of the earlier sets form a well-ordered chain. Its join is the join of $\{s_\eta : \eta < \xi\}$. 2. A least element of $U$ would be the join of $W$. 3. Order the dually well-ordered chains in $U$ by extension downward, and use Zorn's lemma. Step 2 shows that a maximal chain has no element of $U$ below it. 4. If $x \notin U$, then $f(x) \not\le x$. If $x \in U$, then $x \not\le f(x)$. 5. Use @thm:ltc-knaster-tarski. Davis gives the full proof [@davis1955, Theorem 2, p. 313].
:::

::: solution exr:ltc-lean-lfp
The first half is `OrderHom.isFixedPt_lfp`, since a fixed point in Mathlib is a proof of $f(x) = x$. The second half is `OrderHom.lfp_le`, which takes the proof of $f(a) \le a$. The solution was checked with Lean 4.36.0 and Mathlib at commit fc4f59e577f.

```lean
import Mathlib.Order.FixedPoints

example {α : Type*} [CompleteLattice α] (f : α →o α) :
    f (OrderHom.lfp f) = OrderHom.lfp f ∧ ∀ a, f a ≤ a → OrderHom.lfp f ≤ a :=
  ⟨OrderHom.isFixedPt_lfp f, fun _ ha => OrderHom.lfp_le f ha⟩
```
:::
