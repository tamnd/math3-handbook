---
title: Birkhoff's criterion
---

A distributive lattice is modular, so it has no sublattice isomorphic to $N_5$. It has none isomorphic to $M_3$ either, since $M_3$ is not distributive and a sublattice of a distributive lattice is distributive. Birkhoff's criterion says that these two lattices are the only obstructions.

::: theorem thm:mdi-birkhoff-criterion (Birkhoff's criterion) {lean="none: Mathlib at commit fc4f59e577f does not have this criterion; planned for Math3/A14/Ch02ModularDistributive.lean"}
A lattice is distributive exactly when it has no sublattice isomorphic to $N_5$ or to $M_3$.
:::

The proof has four steps.

1. By @thm:mdi-dedekind we may assume that $L$ is modular, and we take $x, y, z$ that break @eq:mdi-d1.
2. Form the join $d$ of the three pairwise meets and the meet $e$ of the three pairwise joins, and show $d < e$.
3. Move $x$, $y$ and $z$ into the interval $[d, e]$ by $t \mapsto (t \wedge e) \vee d$.
4. Show with the modular law that the three new elements have pairwise meet $d$ and pairwise join $e$.

::: proof
Let $L$ have no sublattice isomorphic to $N_5$ or $M_3$, and suppose that $L$ is not distributive. By @thm:mdi-dedekind, $L$ is modular. Take $x, y, z$ with $x \wedge (y \vee z) \ne (x \wedge y) \vee (x \wedge z)$, and put
$$ \begin{aligned} d &= (x \wedge y) \vee (y \wedge z) \vee (z \wedge x) , \\ e &= (x \vee y) \wedge (y \vee z) \wedge (z \vee x) . \end{aligned} $$
Each of the three meets lies below each of the three joins, so $d \le e$. Since $x \le x \vee y$ and $x \le z \vee x$, we get $x \wedge e = x \wedge (y \vee z)$. Since $u = (x \wedge y) \vee (x \wedge z)$ lies below $x$, the modular law gives $x \wedge d = x \wedge (u \vee (y \wedge z)) = u \vee (x \wedge y \wedge z) = u$. So $x \wedge d \ne x \wedge e$, and $d < e$.

Put $x' = (x \wedge e) \vee d$, and define $y'$ and $z'$ in the same way. They lie in $[d, e]$. Since $d \le e$, the modular law gives $x' = (x \vee d) \wedge e$, and $x \vee d = x \vee (y \wedge z)$. So $x' = (x \vee (y \wedge z)) \wedge e$ and $y' = (y \vee (z \wedge x)) \wedge e$. The elements $d$ and $e$ are symmetric in $x$, $y$, $z$, so it is enough to compute $x' \wedge y'$. The modular law with $z \wedge x \le x$ gives $x \wedge (y \vee (z \wedge x)) = (x \wedge y) \vee (z \wedge x)$. The modular law with $y \wedge z \le y \vee (z \wedge x)$ then gives
$$ \begin{aligned} (x \vee (y \wedge z)) \wedge (y \vee (z \wedge x)) &= (y \wedge z) \vee (x \wedge (y \vee (z \wedge x))) \\ &= (y \wedge z) \vee (x \wedge y) \vee (z \wedge x) = d . \end{aligned} $$
So $x' \wedge y' = d \wedge e = d$. In the same way each two of $x'$, $y'$, $z'$ have the meet $d$.

For the joins we use duality. The dual lattice is modular, and in it $d$ and $e$ exchange their roles. In the dual, the formula $(x \wedge e) \vee d$ gives $(x \vee d) \wedge e$, and this is $x'$. So the dual of the computation above shows that each two of $x'$, $y'$, $z'$ have the join $e$.

Now the five elements are distinct. If $x' = y'$, then $d = x' \wedge y' = x' = x' \vee y' = e$, which is false. If $x' = d$, then $y' = x' \vee y' = e$ and $z' = e$ in the same way, so $y' = z'$, which is false; dually $x' \ne e$. So $\{d, x', y', z', e\}$ is a sublattice isomorphic to $M_3$, against the hypothesis.
:::

The proof follows Burris and Sankappanavar [@burrissankappanavar1981, Theorem I.3.6]. In the subspaces of $\mathbb{F}_2^3$ of @ex:mdi-subspaces, take three lines $x$, $y$, $z$ in one plane. Then $d = 0$ and $e$ is the plane, and the proof returns the three lines. Three lines that span the whole space satisfy @eq:mdi-d1, so the proof does not apply to them.

## Cancellation and complements

::: proposition prop:mdi-cancellation (Cancellation) {lean="none: Mathlib at commit fc4f59e577f has IsCompl.right_unique, the uniqueness of complements in a distributive lattice, not this criterion; planned for Math3/A14/Ch02ModularDistributive.lean"}
A lattice $L$ is distributive exactly when, for all $x, y, z \in L$, the equations $x \wedge y = x \wedge z$ and $x \vee y = x \vee z$ give $y = z$. So in a bounded distributive lattice each element has at most one complement.
:::

::: proof
Let $L$ be distributive, with $x \wedge y = x \wedge z$ and $x \vee y = x \vee z$. Then
$$ y = y \wedge (x \vee y) = y \wedge (x \vee z) = (x \wedge y) \vee (y \wedge z) , $$
and the same computation with $y$ and $z$ exchanged gives $z = (x \wedge z) \vee (y \wedge z)$. The right sides agree, so $y = z$. Conversely, the cancellation fails in $N_5$, since $c \wedge a = c \wedge b$ and $c \vee a = c \vee b$ with $a \ne b$, and in $M_3$, since $a \wedge b = a \wedge c$ and $a \vee b = a \vee c$ with $b \ne c$. If $L$ is not distributive, it has one of them as a sublattice by @thm:mdi-birkhoff-criterion, and the cancellation fails in $L$.

In a bounded lattice, a complement of $x$ is an element $y$ with $x \wedge y = 0$ and $x \vee y = 1$. Two complements $y$ and $z$ of $x$ satisfy the hypothesis of the cancellation, so $y = z$.
:::

In $M_3$ the atom $a$ has the two complements $b$ and $c$. Chapter 3 studies Boolean algebras, and @exr:mdi-boolean connects bounded distributive lattices with complements to the Boolean algebras of F2.

::: check chk:mdi-birkhoff-criterion

1. In the divisors of $60$, find all complements of $4$, of $12$ and of $6$.
2. The lattice of the normal subgroups of $D_8$ has six elements. Find a copy of $M_3$ in it.
:::
