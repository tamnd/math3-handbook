---
title: Solutions
---

## Check yourself

::: answer chk:alc-opening

1. The pairs with $6 \mid a - b$. The ideal $6\mathbb{Z}$ is the class of $0$.
2. The classes are $\{0, 1\}$ and $\{2\}$. The class $\{0, 1\}$ is an ideal. The class $\{2\}$ is not, since it is not a down-set.
:::

::: answer chk:alc-algebras

1. In $(\mathbb{Z}, +)$ it is the set $\{2, 4, 6, \dots\}$ of the positive even numbers. In $(\mathbb{Z}, +, -, 0)$ it is $2\mathbb{Z}$.
2. Yes: $\{0, c, 1\}$ is the chain $0 < c < 1$, and a chain is closed under $\wedge$ and $\vee$. No: $a \wedge c = 0$ is not in $\{a, c\}$.
:::

::: answer chk:alc-homomorphisms-products

1. Not for the ring, since $1 \mapsto 2 \ne 1$ and $2(1 \cdot 1) = 2 \ne 4 = 2 \cdot 2$. Yes for the group, since $2(x + y) = 2x + 2y$, $2(-x) = -2x$ and $0 \mapsto 0$.
2. The classes of the relation $h(x) = h(y)$ are $\{(1, 1)\}$ and $\{(0, 0), (0, 1), (1, 0)\}$. The map keeps $\wedge$ but not $\vee$: $(0, 1) \vee (1, 0) = (1, 1) \mapsto 1$, but $0 \vee 0 = 0$. So it is not a lattice homomorphism.
:::

::: answer chk:alc-congruences

1. No. Here $1 \mathrel{\theta} 3$, but $1 + 1 = 2$ and $3 + 1 = 4$ are not related.
2. By @prop:alc-lattice-classes the classes are intervals of the chain $0 < 1 < 2$. So the congruences are $\Delta$, the relation with classes $\{0, 1\}, \{2\}$, the relation with classes $\{0\}, \{1, 2\}$, and $\nabla$. Each partition into intervals is a congruence, as for each chain. By convexity, $\operatorname{Cg}(0, 2) = \nabla$.
:::

::: answer chk:alc-isomorphism-theorems

1. $\ker h$ is the relation $4 \mid m - n$ and $6 \mid m - n$, that is, $12 \mid m - n$. By @thm:alc-isomorphism (1), $h(\mathbb{Z}) \cong \mathbb{Z}/12$, so it has $12$ of the $24$ pairs.
2. Only $\beta$ and $\nabla$: the classes $\{a, b\}$ of $\alpha$ and $\{0, c\}$ of $\gamma$ do not contain $\{0, a, b\}$. So $\operatorname{Con}(N_5/\beta)$ has two elements, and $N_5/\beta$ is simple. Indeed $N_5/\beta \cong \mathbf{2}$.
:::

::: answer chk:alc-congruence-lattices

1. The join has the classes $\{1, 2, 3\}$ and $\{4\}$, by @eq:alc-join.
2. Both. Here $\alpha \subseteq \beta$, $\alpha \subseteq \gamma$, $\beta \cap \gamma = \alpha$ and $\beta \vee \gamma = \nabla$. So $\Delta \mapsto \varnothing$, $\alpha \mapsto \{1\}$, $\beta \mapsto \{1, 2\}$, $\gamma \mapsto \{1, 3\}$, $\nabla \mapsto \{1, 2, 3\}$ is a lattice isomorphism onto a sublattice of $\mathcal{P}(\{1, 2, 3\})$. A sublattice of a power set is distributive, and each distributive lattice is modular.
:::

::: answer chk:alc-factor-congruences

1. If $\mathbf{3} \cong B \times C$, then $|B| \cdot |C| = 3$. Since $3$ is prime, $B$ or $C$ has one element.
2. The congruence $\theta \vee \varphi$ contains $\theta$ and $\varphi$ and is transitive, so it contains $\theta \circ \varphi = \nabla_A$.
:::

::: answer chk:alc-subdirect

1. No. The congruences modulo $2$ and modulo $3$ meet in $\Delta$. By @lem:alc-subdirect-congruences, $n \mapsto (n \bmod 2, n \bmod 3)$ is a subdirect embedding into $\mathbb{Z}/2 \times \mathbb{Z}/3$. Neither projection is injective, since $2 < 6$ and $3 < 6$.
2. The chain $\mathbf{2}$ is simple, so its monolith is $\nabla$. The subgroups of $\mathbb{Z}/4$ are $\{0\}$, $\{0, 2\}$ and $\mathbb{Z}/4$, a chain. So the monolith of $\mathbb{Z}/4$ has the classes $\{0, 2\}$ and $\{1, 3\}$.
:::

::: answer chk:alc-next

1. `FirstOrder.Language.quotientStructure`, on a setoid with the instance `FirstOrder.Language.Prestructure`.
2. Intervals in the subgroup lattices of finite groups.
:::

## Exercises

::: solution exr:alc-kernel
Call the relation $\rho$. It is reflexive, symmetric and transitive, since $\psi$ is. Let $F$ be an operation of arity $n$, and let $(a_i, a_i') \in \rho$ for $i \le n$. Then
$$ h(F^A(a_1, \dots, a_n)) = F^B(h(a_1), \dots, h(a_n)) \mathrel{\psi} F^B(h(a_1'), \dots, h(a_n')) = h(F^A(a_1', \dots, a_n')) . $$
So $\rho$ is a congruence. For $\psi = \Delta_B$ we get $\rho = \ker h$.

In the empty language each map is a homomorphism. The relation of images contains $(h(1), h(2)) = (x, y)$ and $(h(3), h(4)) = (y, z)$. It contains $(x, z)$ only if $(a, a') \in \theta$ for some $a$ with $h(a) = x$ and some $a'$ with $h(a') = z$. That means $(1, 4) \in \theta$, which is false.
:::

::: solution exr:alc-group-class
Put $N = 1/\theta$. Then $1 \in N$. If $a, b \in N$, then $ab \mathrel{\theta} 1 \cdot 1 = 1$ and $a^{-1} \mathrel{\theta} 1^{-1} = 1$. For each $g$, $g a g^{-1} \mathrel{\theta} g 1 g^{-1} = 1$, since $\theta$ is reflexive and compatible. So $N$ is a normal subgroup.

Let $N$ be normal, and let $a \mathrel{\theta_N} b$ mean $a^{-1} b \in N$. This is reflexive, since $a^{-1} a = 1$. It is symmetric, since $(a^{-1} b)^{-1} = b^{-1} a$, and transitive, since $(a^{-1} b)(b^{-1} c) = a^{-1} c$. Let $n = a^{-1} a' \in N$ and $m = b^{-1} b' \in N$. Then
$$ (ab)^{-1}(a'b') = b^{-1} n b \cdot m \in N, \qquad a a'^{-1} = a n^{-1} a^{-1} \in N . $$
The first gives $ab \mathrel{\theta_N} a'b'$. The second says $(a^{-1})^{-1} a'^{-1} \in N$, that is, $a^{-1} \mathrel{\theta_N} a'^{-1}$. The constant $1$ needs nothing. The class of $1$ is $\{b : b \in N\} = N$.

So $1/\theta_N = N$. By @sec:alc-congruences, $a \mathrel{\theta} b$ exactly when $a^{-1} b \mathrel{\theta} 1$, so $\theta_{1/\theta} = \theta$. The two maps are inverse bijections, and both keep inclusion. By @prop:ltc-order-iso, they are lattice isomorphisms.
:::

::: solution exr:alc-two-simple
Here $s^k(x) = x + k$, with $k$ read modulo $n$. Let $\theta$ be a congruence, and put $H = 0/\theta$. Applying $s^{-b}$ and $s^b$ shows that $a \mathrel{\theta} b$ exactly when $a - b \in H$. If $h, k \in H$, then $s^k$ gives $h + k \mathrel{\theta} k \mathrel{\theta} 0$. So $H$ is a nonempty finite subset of $\mathbb{Z}/n$ closed under $+$. It is a subgroup, since the multiples of each element return to $0$. Conversely, for a subgroup $H$ the relation $a - b \in H$ is an equivalence relation, as in @exr:alc-group-class, with class $H$ at $0$. Also $s$ respects it, since $(a + 1) - (b + 1) = a - b$. So $\theta \mapsto 0/\theta$ is a bijection onto the subgroups.

By @thm:cos-cyclic-subgroups, $\mathbb{Z}/n$ has one subgroup for each divisor of $n$. So $(\mathbb{Z}/n, s)$ has exactly two congruences exactly when $n$ is prime. The group $\mathbb{Z}/p$ has the same congruences. Indeed, $s$ is a basic translation of the group, and each relation $a - b \in H$ is a group congruence by @exr:alc-group-class. So the group is simple.
:::

::: solution exr:alc-z6
The classes of $\theta$ are $\{0, 2, 4\}, \{1, 3, 5\}$, and those of $\varphi$ are $\{0, 3\}, \{1, 4\}, \{2, 5\}$. They are congruences by @exr:alc-group-class. If $(a, b) \in \theta \cap \varphi$, then $a - b \in \{0, 2, 4\} \cap \{0, 3\} = \{0\}$. So $\theta \cap \varphi = \Delta$. Let $a, b \in \mathbb{Z}/6$. The two elements $b$ and $b + 3$ have different parities, so one of them, say $c$, has the parity of $a$. Then $a \mathrel{\theta} c \mathrel{\varphi} b$, so $\theta \circ \varphi = \nabla$.

The map $n \mapsto n \bmod 2$ is a homomorphism of $\mathbb{Z}/6$ onto $\mathbb{Z}/2$ with kernel $\theta$. The map $n \mapsto n \bmod 3$ is one onto $\mathbb{Z}/3$ with kernel $\varphi$. By @thm:alc-isomorphism (1), $(\mathbb{Z}/6)/\theta \cong \mathbb{Z}/2$ and $(\mathbb{Z}/6)/\varphi \cong \mathbb{Z}/3$. Now @prop:alc-factor gives $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$.
:::

::: solution exr:alc-m3
Let $a, b, c$ be the atoms of $M_3$. Two different atoms meet in $0$ and join to $1$. Let $\theta \ne \Delta$. By @prop:alc-lattice-classes, $\theta$ contains a pair $x < y$. Such a pair is $(0, 1)$, or $(0, u)$ or $(u, 1)$ for an atom $u$. In the first case $\theta = \nabla$, by convexity. By the symmetry of the atoms, let $u = a$.

If $0 \mathrel{\theta} a$, then the join with $b$ gives $b \mathrel{\theta} 1$. The meet with $c$ then gives $0 \mathrel{\theta} c$, and the join with $a$ gives $a \mathrel{\theta} 1$. So $0 \mathrel{\theta} a \mathrel{\theta} 1$, and $\theta = \nabla$. If $a \mathrel{\theta} 1$, then the meet with $b$ gives $0 \mathrel{\theta} b$, and the first case for $b$ gives $\theta = \nabla$. So $\operatorname{Con} M_3 = \{\Delta, \nabla\}$.

By @thm:alc-isomorphism (1), each homomorphic image of $A$ is isomorphic to $A/\theta$ for some $\theta \in \operatorname{Con} A$. So the images of $M_3$ are $M_3$ and the lattice with one element. By @ex:alc-n5-congruences, the images of $N_5$ are $N_5$, $N_5/\alpha \cong \mathbf{2} \times \mathbf{2}$, $N_5/\beta \cong N_5/\gamma \cong \mathbf{2}$ and the lattice with one element. The maps of that example are onto, so these isomorphisms come from @thm:alc-isomorphism (1).
:::

::: solution exr:alc-2x2
Write $0 = (0, 0)$, $p = (1, 0)$, $q = (0, 1)$ and $1 = (1, 1)$. Let $\theta_1 = \ker \pi_1$, with the classes $\{0, q\}, \{p, 1\}$, and $\theta_2 = \ker \pi_2$, with the classes $\{0, p\}, \{q, 1\}$. By @prop:alc-lattice-classes (2), $\operatorname{Cg}(x, y) = \operatorname{Cg}(x \wedge y, x \vee y)$. So it is enough to find $\operatorname{Cg}(x, y)$ for $x < y$:

- $(0, p) \vee q = (q, 1)$ and $(q, 1) \wedge p = (0, p)$, so $\operatorname{Cg}(0, p) = \operatorname{Cg}(q, 1) = \theta_2$;
- in the same way, $\operatorname{Cg}(0, q) = \operatorname{Cg}(p, 1) = \theta_1$;
- $\operatorname{Cg}(0, 1) = \nabla$, by convexity.

Each congruence is the join of the principal congruences of its pairs. So it is a join of some of $\theta_1$, $\theta_2$, $\nabla$. Since $0 \mathrel{\theta_1} q \mathrel{\theta_2} 1$, we get $\theta_1 \vee \theta_2 = \nabla$. So $\operatorname{Con}(\mathbf{2} \times \mathbf{2}) = \{\Delta, \theta_1, \theta_2, \nabla\}$, with $\theta_1 \cap \theta_2 = \Delta$ and $\theta_1, \theta_2$ incomparable. This is the lattice $\mathbf{2} \times \mathbf{2}$, with the atoms $\theta_1$ and $\theta_2$. Finally, $(x_1, x_2) \mathrel{\theta_1} (x_1, y_2) \mathrel{\theta_2} (y_1, y_2)$, so $\theta_1 \circ \theta_2 = \nabla$, and the atoms form a pair of factor congruences.
:::

::: solution exr:alc-second-n5
Both classes of $\beta$ meet $B$, so $B^\beta = N_5$, and $\beta \cap (B^\beta)^2 = \beta$. The relation $\beta \cap B^2$ has the classes $\{0\}$ and $\{c, 1\}$. So both sides of @eq:alc-second have two elements, and both are isomorphic to $\mathbf{2}$. The isomorphism sends $\{0\}$ to $0/\beta = \{0, a, b\}$, and $\{c, 1\}$ to $c/\beta = \{c, 1\}$.
:::

::: solution exr:alc-finite-si-abelian
Let $G$ have more than one element. By @exr:alc-group-class, $\operatorname{Con} G$ is isomorphic to the lattice of the subgroups of $G$, since each subgroup is normal. So by @prop:alc-si-monolith, $G$ is subdirectly irreducible exactly when its subgroups other than $\{0\}$ have a least member.

Let $G = \langle g \rangle$ be cyclic of order $p^n$ with $n \ge 1$. By @thm:cos-cyclic-subgroups, $G$ has exactly one subgroup $P$ of order $p$. Let $H \ne \{0\}$ be a subgroup. It is cyclic of order $p^k$ with $k \ge 1$, so by @thm:cos-cyclic-subgroups again it has a subgroup of order $p$. That subgroup is $P$, so $P \subseteq H$. So $G$ is subdirectly irreducible.

Conversely, let $G$ be subdirectly irreducible. Since $G$ is finite, @thm:fab-structure gives $G \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ with $t \ge 1$ and each $d_i \ge 2$. If $t \ge 2$, then $G \cong B \times C$ with $|B|, |C| \ge 2$. The kernels of the two projections are then congruences other than $\Delta$ that meet in $\Delta$, so there is no monolith. So $G$ is cyclic of order $d = d_1$. Suppose $d = rs$ with $r, s \ge 2$ coprime. The subgroups of orders $r$ and $s$ meet in a subgroup whose order divides $r$ and $s$, by Lagrange's theorem. So they meet in $\{0\}$, and again there is no monolith. So $d$ is a power of a prime.
:::

::: solution exr:alc-prufer
The set $C_n$ has the $p^n$ elements $e^{2\pi i k/p^n}$ with $0 \le k < p^n$. It is a cyclic group, and $C_0 \subseteq C_1 \subseteq C_2 \subseteq \cdots$, since $z^{p^n} = 1$ gives $z^{p^{n+1}} = 1$. So $\mathbb{Z}(p^\infty)$ is a group, as a union of a chain of subgroups of $\mathbb{C} \setminus \{0\}$.

Each $z \in \mathbb{Z}(p^\infty)$ lies in some $C_m$, so its order divides $p^m$ and is $p^k$ for some $k$. If $z$ has order $p^k$, then $\langle z \rangle$ is a subgroup of $C_k$ with $p^k$ elements, so $\langle z \rangle = C_k$. Let $H$ be a subgroup. If the orders of the elements of $H$ are unbounded, then $H$ contains infinitely many $C_k$, so $H = \mathbb{Z}(p^\infty)$. Otherwise let $p^n$ be the largest order in $H$. Then $C_n \subseteq H$. Each $z \in H$ has order $p^k$ with $k \le n$, so $z \in C_k \subseteq C_n$. So $H = C_n$.

So the subgroups form the chain $C_0 \subset C_1 \subset \cdots$ with $\mathbb{Z}(p^\infty)$ on top. By @exr:alc-group-class, the congruences form a chain of the same shape. The least congruence other than $\Delta$ corresponds to $C_1$. By @prop:alc-si-monolith, $\mathbb{Z}(p^\infty)$ is subdirectly irreducible, with the monolith $\{ (z, w) : z^{-1} w \in C_1 \}$. It is not simple, since $C_1 \ne C_2$ gives a third congruence.
:::

::: solution exr:alc-finite-sd
If $A$ has one element, it is the product of the empty family. Let $A$ have more than one element, and let $M$ be the set of the $\theta \in \operatorname{Con} A$ such that $A/\theta$ is subdirectly irreducible. The set $M$ is finite, since $A$ is.

Let $a \ne b$. The congruences that do not contain $(a, b)$ form a finite set that contains $\Delta_A$. Start at $\Delta_A$, and go to a larger member as long as there is one. This stops, so the set has a maximal member $\theta$. By @prop:alc-correspondence, the congruences of $A/\theta$ correspond to the $\varphi \in \operatorname{Con} A$ with $\theta \subseteq \varphi$. Each $\varphi \ne \theta$ of these contains $(a, b)$, since $\theta$ is maximal, so it contains $\theta \vee \operatorname{Cg}(a, b)$. So $(\theta \vee \operatorname{Cg}(a, b))/\theta$ is the least congruence of $A/\theta$ other than $\Delta$. Also $a/\theta \ne b/\theta$, so $A/\theta$ has more than one element. By @prop:alc-si-monolith, $\theta \in M$.

So each pair $a \ne b$ lies outside some member of $M$, and $\bigcap M = \Delta_A$. By @lem:alc-subdirect-congruences (1), $a \mapsto (a/\theta)_{\theta \in M}$ is a subdirect embedding of $A$ into $\prod_{\theta \in M} A/\theta$. The set $M$ was defined, not chosen, and the walk to a maximal member makes finitely many steps. So the proof uses neither Zorn's lemma nor the axiom of choice.
:::

::: solution exr:alc-compute
The function `Lattices(n)` lists the lattices with $n$ elements, one of each isomorphism class. The function `Lattice` turns a lattice into an algebra with two binary operations. The method `Con` lists the congruences. It joins principal congruences, which the method `Cg` computes with Mal'cev's idea from @prop:alc-principal. Here is `Cg`.

```go file=examples/A14/algebra/algebra.go region=cg
// Cg returns the congruence generated by the pairs. It merges the classes of each pair, and for each merged pair
// (x, y) and each basic translation s it merges s(x) and s(y). An equivalence relation that each basic translation
// keeps is a congruence, since an operation can change its arguments one place at a time.
func (a *Algebra) Cg(pairs [][2]int) Partition {
    parent := make([]int, a.N)
    for i := range parent {
        parent[i] = i
    }
    var find func(int) int
    find = func(x int) int {
        for parent[x] != x {
            parent[x] = parent[parent[x]]
            x = parent[x]
        }
        return x
    }
    var work [][2]int
    union := func(x, y int) {
        if rx, ry := find(x), find(y); rx != ry {
            parent[rx] = ry
            work = append(work, [2]int{x, y})
        }
    }
    for _, xy := range pairs {
        union(xy[0], xy[1])
    }
    ts := a.translations()
    for len(work) > 0 {
        xy := work[len(work)-1]
        work = work[:len(work)-1]
        for _, s := range ts {
            union(s[xy[0]], s[xy[1]])
        }
    }
    return normalize(a.N, find)
}

```

The test `TestSmallLattices` gives these numbers of congruences, one for each lattice.

| $n$ | lattices | numbers of congruences |
| --- | --- | --- |
| $1$ | $1$ | $1$ |
| $2$ | $1$ | $2$ |
| $3$ | $1$ | $4$ |
| $4$ | $2$ | $4, 8$ |
| $5$ | $5$ | $2, 5, 8, 8, 16$ |
| $6$ | $15$ | see below |

For $n = 6$ the $15$ numbers are $2, 3, 3, 3, 4, 4, 7, 7, 8, 10, 10, 16, 16, 16, 32$.

The largest number in each row is $2^{n-1}$, for the chain. The number $4$ for $n = 4$ is $\mathbf{2} \times \mathbf{2}$ (@exr:alc-2x2). The number $5$ for $n = 5$ is $N_5$. The lattice with one element is not simple, by @def:alc-si. The simple lattices are the three lattices with two congruences: the chain $\mathbf{2}$, $M_3$ (@exr:alc-m3), and the lattice $M_4$ with $0$, $1$ and four atoms.
:::

::: solution exr:alc-compact
Write $S(\theta)$ for the set of the elements whose class has more than one element. By @thm:alc-con-algebraic (3), $\theta$ is compact exactly when $\theta = \operatorname{Cg}(X)$ for a finite $X$.

Let $S(\theta)$ be finite. Then $X = \theta \setminus \Delta_A$ lies in $S(\theta)^2$, so it is finite. Also $\operatorname{Cg}(X) \subseteq \theta$ and $\theta = X \cup \Delta_A \subseteq \operatorname{Cg}(X)$. So $\theta$ is compact.

Let $\theta = \operatorname{Cg}(X)$ with $X$ finite, and let $T$ be the finite set of the entries of the pairs in $X$. The relation $\Delta_A \cup T^2$ is an equivalence relation that contains $X$. So $\theta \subseteq \Delta_A \cup T^2$, and $S(\theta) \subseteq T$ is finite.

Here $S(\nabla_{\mathbb{N}}) = \mathbb{N}$, so $\nabla_{\mathbb{N}}$ is not compact. Let $\theta_n$ have the class $\{0, \dots, n\}$, and singletons as its other classes. Each $\theta_n$ is compact, and $\theta_0 \subseteq \theta_1 \subseteq \cdots$. Each pair $(x, y)$ lies in $\theta_{\max(x, y)}$, so the union of the chain is $\nabla_{\mathbb{N}}$.
:::

::: solution exr:alc-con-distributive
For $x \in L$ put $J_x = \{ j \in J : j \le x \}$. By @prop:mdi-finite-birkhoff, $x \mapsto J_x$ is injective, and $J_{x \wedge y} = J_x \cap J_y$ and $J_{x \vee y} = J_x \cup J_y$.

*Each $\theta_Q$ is a congruence.* The map $x \mapsto J_x \cap Q$ is a lattice homomorphism of $L$ into $\mathcal{P}(Q)$, by the two rules above. Its kernel is $\theta_Q$.

*Lower covers.* Let $j \in J$, and let $j_*$ be the join of the elements below $j$ other than $j$. These elements include the least element, since $j$ is not least. If $j_* = j$, then $j$ is a finite join of smaller elements, and join-irreducibility gives a contradiction by induction on the number of terms. So $j_* < j$, and each $x < j$ has $x \le j_*$. Hence $J_j = J_{j_*} \cup \{j\}$, with $j \notin J_{j_*}$. So $(j_*, j) \in \theta_Q$ exactly when $j \notin Q$.

*The map keeps and reflects the order.* If $Q \supseteq Q'$, then $\theta_Q \subseteq \theta_{Q'}$ is clear. Let $\theta_Q \subseteq \theta_{Q'}$ and $j \in Q'$. Then $(j_*, j) \notin \theta_{Q'}$, so $(j_*, j) \notin \theta_Q$, and $j \in Q$. So $Q \supseteq Q'$.

*The map is onto.* Let $\theta \in \operatorname{Con} L$, and let $Q$ be the set of the $j \in J$ with $(j_*, j) \notin \theta$. First let $x \mathrel{\theta} y$, and let $j \in Q$ with $j \le x$. Then $j = j \wedge x \mathrel{\theta} j \wedge y$. If $j \wedge y < j$, then $j \wedge y \le j_* \le j$, and convexity (@prop:alc-lattice-classes) gives $j_* \mathrel{\theta} j$, which is false. So $j \le y$. By symmetry $J_x \cap Q = J_y \cap Q$, so $\theta \subseteq \theta_Q$.

Next let $x \mathrel{\theta_Q} y$. By @prop:alc-lattice-classes (2) for $\theta_Q$ and for $\theta$, we may take $x < y$. Take a maximal chain $x = x_0 < x_1 < \dots < x_k = y$. Each $J_{x_i} \cap Q$ lies between $J_x \cap Q$ and $J_y \cap Q$, so these sets are all equal. So it is enough to show $u \mathrel{\theta} v$ when $v$ covers $u$ and $J_u \cap Q = J_v \cap Q$. Since $J_u \subset J_v$, pick $j$ minimal in $J_v \setminus J_u$. Then $j \notin Q$, so $j_* \mathrel{\theta} j$. Each $j' \in J$ with $j' < j$ lies in $J_v$, so in $J_u$ by minimality. So $J_{j_*} \subseteq J_u$, and $j_* \le u$ by @prop:mdi-finite-birkhoff. The join with $u$ gives $u \mathrel{\theta} j \vee u$. Here $u < j \vee u \le v$, so $j \vee u = v$, since $v$ covers $u$. So $\theta_Q \subseteq \theta$.

So $Q \mapsto \theta_Q$ is an order isomorphism of $(\mathcal{P}(J), \supseteq)$ onto $\operatorname{Con} L$, and a lattice isomorphism by @prop:ltc-order-iso. Complement turns $(\mathcal{P}(J), \supseteq)$ into $(\mathcal{P}(J), \subseteq)$. So $\operatorname{Con} L$ is a Boolean lattice with $2^{|J|}$ elements.
:::

::: solution exr:alc-malcev-x
Let $\rho$ be the set of the pairs $(c, d)$ joined by such a chain. Each step lies in $\operatorname{Cg}(X)$ by @lem:alc-polynomial, since $(a_i, b_i) \in X$. So $\rho \subseteq \operatorname{Cg}(X)$, by transitivity.

For the other inclusion, $\rho$ contains $X$, by the chain $a, b$ with $p_1(x) = x$. It contains $\Delta_A$, by the chains with $m = 0$. It is symmetric, since a chain can be reversed, and transitive, since two chains can be joined end to end. Let $s$ be a basic translation and $(c, d) \in \rho$. Then $s(z_0), \dots, s(z_m)$ is a chain from $s(c)$ to $s(d)$, with the same pairs and the unary polynomials $s \circ p_i$. By @lem:alc-one-place, $\rho$ is a congruence. It contains $X$, so $\operatorname{Cg}(X) \subseteq \rho$.
:::

::: solution exr:alc-si-distributive
(1) Let $f(x) = x \wedge a$ and $g(x) = x \vee a$. The distributive laws give
$$ f(x \vee y) = f(x) \vee f(y), \qquad g(x \wedge y) = g(x) \wedge g(y) . $$
Also $f(x \wedge y) = f(x) \wedge f(y)$ and $g(x \vee y) = g(x) \vee g(y)$, since $a \wedge a = a$ and $a \vee a = a$. So $f$ and $g$ are homomorphisms, and their kernels are congruences. Let $x \wedge a = y \wedge a$ and $x \vee a = y \vee a$. Then
$$ x = x \wedge (x \vee a) = x \wedge (y \vee a) = (x \wedge y) \vee (x \wedge a) . $$
The steps use absorption, then $x \vee a = y \vee a$, then the distributive law. Next,
$$ (x \wedge y) \vee (x \wedge a) = (x \wedge y) \vee (y \wedge a) = y \wedge (x \vee a) = y \wedge (y \vee a) = y . $$
These steps use $x \wedge a = y \wedge a$, then the distributive law, then $x \vee a = y \vee a$, then absorption. So $\ker f \cap \ker g = \Delta_L$.

(2) Let $L$ be subdirectly irreducible, with monolith $\mu$, and let $a \in L$. If neither kernel were $\Delta_L$, both would contain $\mu$, and so would their intersection. So $\ker f = \Delta_L$ or $\ker g = \Delta_L$. If $f$ is injective, then $f(x \wedge a) = f(x)$ gives $x \wedge a = x$ for all $x$, so $a$ is the greatest element. If $g$ is injective, $a$ is the least element in the same way. So each element is the greatest or the least one. Then $L$ has at most two elements, and it has more than one. So $L \cong \mathbf{2}$.

(3) A lattice with one element is the sublattice $\{\varnothing\}$ of $\mathcal{P}(\varnothing)$. Let $L$ have more than one element. By @thm:alc-birkhoff-subdirect, $L$ is a subdirect product of subdirectly irreducible quotients $L/\theta_i$, $i \in I$. A quotient of a distributive lattice is distributive, since its operations are computed on representatives. By (2), each $L/\theta_i \cong \mathbf{2}$. So $L$ embeds into $\mathbf{2}^I$, and $\mathbf{2}^I \cong \mathcal{P}(I)$ by $u \mapsto \{ i : u_i = 1 \}$. This is @thm:mdi-representation again, now through Zorn's lemma.

Burris and Sankappanavar state (2) as an exercise, credited to Birkhoff [@burrissankappanavar1981, Chapter IV, Section 8, Exercise 2, p. 164].
:::

::: solution exr:alc-malcev-term
(1) Let $x \mathrel{\theta} y \mathrel{\varphi} z$, and put $w = p(x, y, z)$. The map $u \mapsto p(x, y, u)$ is a unary polynomial, so @lem:alc-polynomial gives $w \mathrel{\varphi} p(x, y, y) = x$. In the same way $w \mathrel{\theta} p(y, y, z) = z$. So $x \mathrel{\varphi} w \mathrel{\theta} z$, and $\theta \circ \varphi \subseteq \varphi \circ \theta$. Exchanging $\theta$ and $\varphi$ gives the other inclusion.

Put $\tau = \theta \circ \varphi = \varphi \circ \theta$. It is reflexive, and it contains $\theta$ and $\varphi$. Its inverse is $\varphi \circ \theta = \tau$. It is transitive, since $\tau \circ \tau = \theta \circ (\varphi \circ \theta) \circ \varphi = \theta \circ \theta \circ \varphi \circ \varphi = \tau$. Let $F$ have arity $n$, with $x_i \mathrel{\theta} y_i \mathrel{\varphi} z_i$ for $i \le n$. Then $F(x_1, \dots, x_n) \mathrel{\theta} F(y_1, \dots, y_n) \mathrel{\varphi} F(z_1, \dots, z_n)$. So $\tau$ is a congruence that contains $\theta$ and $\varphi$, and $\theta \vee \varphi \subseteq \tau$. Each congruence that contains $\theta$ and $\varphi$ contains $\theta \circ \varphi$, so $\tau = \theta \vee \varphi$.

(2) For groups, $x x^{-1} y = y$ and $x y^{-1} y = x$. For rings, $x - x + y = y$ and $x - y + y = x$.

(3) In $\mathbf{2}$, $\theta \circ \Delta = \theta = \Delta \circ \theta$ and $\nabla \circ \nabla = \nabla$, so the congruences permute. Each lattice term operation keeps the order in each argument, by induction on the term: variables do, and so do $\wedge$ and $\vee$. Suppose that $p(x, x, y) = y$ and $p(x, y, y) = x$ in $\mathbf{2}$. Then $p(0, 0, 1) = 1$ and $p(0, 1, 1) = 0$. But $(0, 0, 1) \le (0, 1, 1)$, so $p(0, 0, 1) \le p(0, 1, 1)$, which is false. A later chapter shows that for varieties such a term is equivalent to permuting congruences in all members. Burris and Sankappanavar give this theorem of Mal'cev [@burrissankappanavar1981, Chapter II, Theorem 12.2, pp. 78-79].
:::

::: solution exr:alc-lean
The first goal is the instance of Mathlib, so `inferInstance` closes it. For the second, `Con.ker f` is the kernel, and `Con.ker_rel f` says that it relates `x` and `y` exactly when `f x = f y`. By hand, the relation `f x = f y` is an equivalence relation, by `rfl`, `symm` and `trans`. It respects the multiplication, since `map_mul` rewrites `f (x * y)` as `f x * f y`. This book checked the solution with Lean 4.36.0 and Mathlib at commit fc4f59e577f.

```lean
import Mathlib.GroupTheory.Congruence.Hom

example (M : Type*) [Monoid M] : CompleteLattice (Con M) := inferInstance

example {M P : Type*} [Monoid M] [Monoid P] (f : M →* P) :
    ∃ c : Con M, ∀ x y, c x y ↔ f x = f y :=
  ⟨Con.ker f, fun _ _ => Con.ker_rel f⟩

example {M P : Type*} [Monoid M] [Monoid P] (f : M →* P) :
    ∃ c : Con M, ∀ x y, c x y ↔ f x = f y :=
  ⟨{ r := fun x y => f x = f y
     iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h k => h.trans k⟩
     mul' := fun {_ _ _ _} h k => by simp only [map_mul, h, k] },
   fun _ _ => Iff.rfl⟩
```
:::
