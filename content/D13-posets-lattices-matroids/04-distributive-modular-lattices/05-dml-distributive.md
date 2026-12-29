---
title: Distributive lattices
---

The distributive law @eq:dml-distributive holds for sets and for divisors, and it fails for three lines. This section shows that the law and its dual say the same thing, and that the pentagon and the diamond are the only two lattices that stop it.

## The law and its dual

::: definition def:dml-distributive (Distributive lattice) {lean="none: Mathlib has the class `DistribLattice`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A lattice $L$ is a **distributive lattice** if for all $x, y, z \in L$,

$$ x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z) . $$
:::

As for the modular law, one half holds in every lattice. Both $x \wedge y$ and $x \wedge z$ are below $x$ and below $y \vee z$. So

$$ (x \wedge y) \vee (x \wedge z) \le x \wedge (y \vee z) $$ {#eq:dml-distributive-inequality}

in every lattice, and only the inequality $\le$ from left to right in the definition needs proof.

The Boolean lattice $B_n$ is distributive, since $X \cap (Y \cup Z) = (X \cap Y) \cup (X \cap Z)$ for sets. A chain is distributive (@exr:dml-chain), and so is the divisor lattice $D_n$ (@exr:dml-divisors). Each sublattice of a distributive lattice is distributive, since the law is about the operations, and the sublattice has the same operations (@exr:dml-sublattice). A product of two distributive lattices is distributive, since the operations act in each coordinate.

::: proposition prop:dml-two-laws (The two distributive laws) {lean="none: Mathlib has `DistribLattice` with the law for joins over meets; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
In a lattice $L$, the law $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$ for all $x, y, z$ holds if and only if the dual law

$$ x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z) \quad \text{for all } x, y, z $$

holds. A distributive lattice is modular.
:::

::: proof
Assume the first law. Apply it with $x \vee y$ in place of $x$, and then once more to $z \wedge (x \vee y)$:

$$ \begin{aligned} (x \vee y) \wedge (x \vee z) &= \bigl( (x \vee y) \wedge x \bigr) \vee \bigl( (x \vee y) \wedge z \bigr) \\ &= x \vee (x \wedge z) \vee (y \wedge z) \\ &= x \vee (y \wedge z) . \end{aligned} $$

The second line also uses the absorption $(x \vee y) \wedge x = x$, and the third uses $x \vee (x \wedge z) = x$. So the dual law holds. The converse is the same argument in the dual lattice, by the duality principle of @sec:dml-operations.

Let $L$ be distributive and $x \le z$. Then $x \vee z = z$, and the dual law gives $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z) = (x \vee y) \wedge z$. So $L$ is modular.
:::

The converse of the last statement fails. The diamond $M_3$ is modular by @ex:dml-f2-squared, and it is not distributive by @sec:dml-opening. So the distributive lattices are a smaller class.

## The diamond

::: theorem thm:dml-diamond (Birkhoff's criterion) {lean="none: Mathlib has no criterion with N_5 and M_3 at commit fc4f59e577f; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A lattice is distributive if and only if it has no sublattice isomorphic to $N_5$ or to $M_3$.
:::

::: proof
Plan: $N_5$ and $M_3$ are not distributive, and sublattices keep the law. For the converse, a lattice with no $N_5$ is modular by @thm:dml-pentagon. In a modular lattice that is not distributive, we build five elements that form $M_3$.

Step 1. The pentagon is not modular by @thm:dml-pentagon, so it is not distributive by @prop:dml-two-laws. In $M_3$ with the three middle elements $p$, $q$, $r$, we have $p \wedge (q \vee r) = p \wedge \hat{1} = p$, and $(p \wedge q) \vee (p \wedge r) = \hat{0}$. A sublattice uses the operations of $L$. So if $L$ has a sublattice $N_5$ or $M_3$, the law fails in $L$.

Step 2. Let $L$ have no sublattice $N_5$ or $M_3$. By @thm:dml-pentagon, $L$ is modular. Assume that $L$ is not distributive, so that some $x$, $y$, $z$ have $x \wedge (y \vee z) \ne (x \wedge y) \vee (x \wedge z)$. Let

$$ d = (x \wedge y) \vee (y \wedge z) \vee (z \wedge x) , \qquad u = (x \vee y) \wedge (y \vee z) \wedge (z \vee x) . $$

Each of $x \wedge y$, $y \wedge z$, $z \wedge x$ is below each of $x \vee y$, $y \vee z$, $z \vee x$. So $d \le u$. Both expressions are symmetric in $x$, $y$, $z$. Two identities follow from the absorption laws:

$$ x \wedge u = x \wedge (y \vee z) , \qquad x \vee d = x \vee (y \wedge z) , $$ {#eq:dml-diamond-identities}

since $x \le x \vee y$ and $x \le z \vee x$ in the first, and $x \wedge y \le x$ and $z \wedge x \le x$ in the second. The same identities hold for $y$ and $z$ in the roles of $x$.

Step 3. We show $d < u$. Let $s = (x \wedge y) \vee (x \wedge z)$. Then $s \le x$ and $d = s \vee (y \wedge z)$, so the modular law gives

$$ x \wedge d = x \wedge \bigl( s \vee (y \wedge z) \bigr) = s \vee (x \wedge y \wedge z) = s . $$

If $d = u$, then $x \wedge (y \vee z) = x \wedge u = x \wedge d = s$ by @eq:dml-diamond-identities. This is the distributive law for $x$, $y$, $z$, which fails. So $d \ne u$, and $d < u$.

Step 4. Let

$$ x' = (x \wedge u) \vee d , \qquad y' = (y \wedge u) \vee d , \qquad z' = (z \wedge u) \vee d . $$

All three lie in $[d, u]$. Since $d \le u$, the modular law gives the second form $x' = (x \vee d) \wedge u$, and in the same way for $y'$ and $z'$. We show $x' \wedge y' = d$. Since $x' \le u$,

$$ x' \wedge y' = x' \wedge (y \vee d) \wedge u = \bigl( (x \wedge u) \vee d \bigr) \wedge (y \vee d) . $$

Now $d \le y \vee d$, so the modular law moves $d$ out:

$$ x' \wedge y' = d \vee \bigl( (x \wedge u) \wedge (y \vee d) \bigr) . $$

By @eq:dml-diamond-identities for $x$ and for $y$, and since $y \vee (z \wedge x) \le y \vee z$,

$$ \begin{aligned} (x \wedge u) \wedge (y \vee d) &= x \wedge (y \vee z) \wedge \bigl( y \vee (z \wedge x) \bigr) \\ &= x \wedge \bigl( y \vee (x \wedge z) \bigr) . \end{aligned} $$

Since $x \wedge z \le x$, the modular law gives $x \wedge (y \vee (x \wedge z)) = (x \wedge z) \vee (x \wedge y)$. This element is below $d$. So $x' \wedge y' = d$. By symmetry the meet of each two of $x'$, $y'$, $z'$ is $d$.

The dual of a modular lattice is modular. The definitions of $d$, $u$ and $x'$ go over to each other under duality: $d$ and $u$ change places, and $x' = (x \wedge u) \vee d$ becomes $(x \vee d) \wedge u$, the second form of $x'$. So the dual argument gives that the join of each two of $x'$, $y'$, $z'$ is $u$.

Step 5. The five elements $d$, $x'$, $y'$, $z'$, $u$ are distinct. If $x' = y'$, then $x' = x' \wedge y' = d$ and $x' = x' \vee y' = u$, against Step 3. If $x' = d$, then $y' = x' \vee y' = u$, and in the same way $z' = u$. Then $y' \wedge z' = u$, and this is $d$, against Step 3. In the same way none of $x'$, $y'$, $z'$ is $d$ or $u$. The meet of two of the three middle elements is $d$ and the join is $u$, and the other pairs are comparable. So the five elements form a sublattice isomorphic to $M_3$. This contradicts the assumption on $L$, so $L$ is distributive.
:::

The package `examples/D13/lattice` tests both criteria on all 78 lattices with at most 7 elements. Of the 53 lattices with 7 elements, 8 are distributive.

::: example ex:dml-diamond-in-subspaces (The diamond inside the subspaces)
For $n \ge 2$ the lattice $L_n(p)$ of the subspaces of $\mathbb{F}_p^n$ is not distributive. Take two vectors $\mathbf{e}_1$ and $\mathbf{e}_2$ of a basis, and the three lines spanned by $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_1 + \mathbf{e}_2$. Each two of them meet in $\{\mathbf{0}\}$ and span the same plane. With $\{\mathbf{0}\}$ and this plane they form a sublattice $M_3$. Steps 2 to 5 of the proof build such a diamond from any three elements that break the law.
:::

## Cancellation

In a distributive lattice an element is fixed by its meet and its join with one other element.

::: corollary cor:dml-cancellation (Cancellation) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
A lattice $L$ is distributive if and only if, for all $a, x, y \in L$, the equations $x \wedge a = y \wedge a$ and $x \vee a = y \vee a$ imply $x = y$.
:::

::: proof
Let $L$ be distributive, with $x \wedge a = y \wedge a$ and $x \vee a = y \vee a$. Then

$$ \begin{aligned} x &= x \wedge (x \vee a) = x \wedge (y \vee a) = (x \wedge y) \vee (x \wedge a) \\ &= (x \wedge y) \vee (y \wedge a) = y \wedge (x \vee a) = y \wedge (y \vee a) = y . \end{aligned} $$

Conversely, let $L$ be not distributive. By @thm:dml-diamond it has a sublattice $N_5$ or $M_3$. In $N_5$ with the names of @ex:dml-five-lattices, $a \wedge b = c \wedge b$ and $a \vee b = c \vee b$, but $a \ne c$. In $M_3$ with the middle elements $p$, $q$, $r$, the elements $p$ and $q$ have the same meet $\hat{0}$ and the same join $\hat{1}$ with $r$. These equations hold in $L$ too, so cancellation fails in $L$.
:::

::: check chk:dml-distributive

1. In $M_3$ with the middle elements $p$, $q$, $r$, compute both sides of the dual law $p \vee (q \wedge r) = (p \vee q) \wedge (p \vee r)$.
2. In $D_{12}$, find an element $a$ with $4 \wedge a = 2 \wedge a$ and $4 \vee a = 2 \vee a$, or show that none exists.
3. Which of the five lattices with five elements have a sublattice $M_3$ or $N_5$?
:::
