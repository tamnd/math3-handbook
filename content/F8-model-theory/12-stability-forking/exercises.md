---
title: Exercises
---

::: exercise exr:stbl-four-integers {level=1}
Find a staircase of length $4$ for $x < y$ in $(\mathbb{Z}, <)$ that uses eight different integers. Then show that for each staircase of length $4$
$$ b_1 \leq a_1 < b_2 \leq a_2 < b_3 \leq a_3 < b_4 \leq a_4 . $$
:::

::: exercise exr:stbl-divides {level=1}
Show that the formula "$x$ divides $y$" in the positive integers has the order property. *Hint.* Use powers of $2$.
:::

::: exercise exr:stbl-class-types {level=1}
Let $E$ be an equivalence relation on $M$ with infinitely many classes, all infinite, and let $\varphi(x, y)$ be $x \mathrel{E} y$. Describe $S_\varphi(A)$ for $A \subseteq M$. For which infinite sets $A$ is it finite?
:::

::: exercise exr:stbl-half-graph {level=1}
Write the table of the half graph with rows $a_1, a_2, a_3$ and columns $b_1, b_2, b_3$. Then find three points and three lines $x_2 = y_1 x_1 + y_2$ in $\mathbb{Q}^2$ with this table.
:::

::: exercise exr:stbl-two-equations {level=2}
In an infinite set the longest staircase of $x = y$ has length $2$. Find the longest staircases of the formula $x_1 = y_1 \vee x_2 = y_2$. *Hint.* A staircase uses finitely many elements. Take them to be rational numbers and write the formula as one equation.
:::

::: exercise exr:stbl-parameters {level=2}
1. In $(\mathbb{Q}, <)$ let $\varphi(x, y, z)$ be $x = y \wedge y < z$. Show that $\varphi$ is stable with the object $x$ and the parameter $(y, z)$, and that it has the order property with the object $(x, y)$ and the parameter $z$.
2. Find a formula $\psi(x, (y, z))$ in $(\mathbb{Q}, <)$ with the order property such that $\psi(x, y, c)$ is stable for each fixed $c \in \mathbb{Q}$.
:::

::: exercise exr:stbl-omega-stable {level=2}
Show without @thm:stbl-stable-theories that in an ω-stable theory each formula is stable. *Hint.* Use @lem:stbl-staircases with the order $(\mathbb{R}, <)$.
:::

::: exercise exr:stbl-dense-types {level=2}
Which types in $S_1(\mathbb{Q})$ are definable in $(\mathbb{Q}, <)$? Give $d_p(x < y)$ for each of them.
:::

::: exercise exr:stbl-each-order {level=2}
Let $T$ be stable, and let $(c_i)_{i \in I}$ be an infinite sequence in a model that is indiscernible over $A$. Show that it is indiscernible over $A$ in each order. *Hint.* If two neighbors in a formula cannot be exchanged, use $c_i$ with even places as objects and with odd places as parameters.
:::

::: exercise exr:stbl-interval {level=2}
Let $T$ be the theory of dense linear orders without endpoints, $A$ a small set and $c < b$ in $\mathbb{U}$.

1. Show that $x < b$ divides over no set.
2. Show that $c < x < b$ divides over $A$ if and only if no element $e$ of $A$ satisfies $c \leq e \leq b$.
:::

::: exercise exr:stbl-vectors {level=2}
Let $T$ be the theory of infinite vector spaces over a field $K$, let $M$ be a model, and let $a$ and $b$ be tuples. For a subspace $W$ let $\dim(a / W)$ be the dimension of $(W + \langle a \rangle) / W$, where $\langle a \rangle$ is the span of the entries. Show that $a \mathrel{\perp\!\!\!\perp}_M b$ if and only if $\dim(a / M + \langle b \rangle) = \dim(a / M)$.
:::

::: exercise exr:stbl-integers {level=3}
Let $\mathcal{L}'$ have the symbols $+$, $-$, $0$, $1$ and a unary relation $D_m$ for each $m \geq 1$, where $D_m(x)$ says that $m$ divides $x$. Let $T'$ be the theory of $\mathbb{Z}$ in $\mathcal{L}'$.

1. Show that $T'$ eliminates quantifiers. *Hint.* Use @thm:qelm-test. If the formula contains $k x = a$ with $k \neq 0$, multiply the other literals by $k$. Otherwise use remainders.
2. Show that the theory of $(\mathbb{Z}, +)$ is stable.
3. Show that $S_1(\emptyset)$ has $2^{\aleph_0}$ elements for the theory of $(\mathbb{Z}, +)$. How many has $S_1(A)$ for a countable set $A$?
:::

::: exercise exr:stbl-half-lines {level=2}
In $(\mathbb{Q}, <)$ find the VC dimension of the family of the half lines $\{x : x < b\}$ and of the family of the intervals $\{x : c < x < b\}$. Does a finite VC dimension give a bound on the staircases?
:::

::: exercise exr:stbl-saturated {level=3}
Let $T$ be stable in a countable language, and let $\kappa = (2^{\aleph_0})^+$.

1. Show that $\kappa^{\aleph_0} = \kappa$. *Hint.* A function from $\mathbb{N}$ to $\kappa$ is bounded.
2. Show that $T$ has a saturated model of size $\kappa$. *Hint.* Use a chain of length $\kappa$.
:::

::: exercise exr:stbl-tree-height {level=3}
Let $\varphi(x, y)$ be a relation between two sets.

1. Let $p, q \geq 1$. The nodes of a full binary tree of height $p + q - 1$ are red or blue. Show that there is a red subtree of height $p$ or a blue one of height $q$. The two parts under a node $s$ of the subtree must lie under $s0$ and $s1$ in the large tree.
2. Show by induction on $n \geq 1$ that a φ-tree of height $2^n - 1$ gives a staircase of length $n$. *Hint.* Take a solution $a$ for a path that begins with "no", and color the nodes $b_s$ in this half by the truth of $\varphi(a, b_s)$.
:::

::: exercise exr:stbl-ordered-tuples {level=2}
Let $\mathfrak{M} \models T$. Suppose that a formula $\rho(x, x', e)$ with a tuple $e$ of parameters defines a strict linear order on some infinite set $X$ of tuples in $M$. The set $X$ need not be definable. Show that $T$ is not stable. Conversely, let $T$ be not stable. Find such a formula without parameters in some model of $T$.
:::

::: exercise exr:stbl-dividing-line {level=4}
Let $\varphi(x, y)$ have the order property and not the independence property. The four steps show that $T$ has the strict order property.

1. Take an indiscernible sequence of tuples $a_i b_i$ for $i \in \mathbb{Q}$ such that $\varphi(a_i, b_j)$ is true if and only if $i < j$. For $S \subseteq \{1, \dots, n\}$ let $\Psi_S(y)$ say that $\varphi(a_i, y)$ is true for $i \in S$ and false for the other $i \leq n$. Show that for some $n$ and $S$ the formula $\Psi_S$ has no solution, and that $\Psi_S$ has a solution if $S = \{1, \dots, m\}$ with $0 \leq m \leq n$.
2. Find $S$ and $r$ with $r \notin S$ and $r + 1 \in S$ such that $\Psi_S$ has no solution, but $\Psi_{S'}$ has one, where $S'$ contains $r$ in place of $r + 1$.
3. Let $\theta(y)$ be the part of $\Psi_S$ without $a_r$ and $a_{r+1}$. For a rational number $s$ with $r \leq s \leq r + 1$ let $D_s$ be the set that $\theta(y) \wedge \varphi(a_s, y)$ defines. Show that $D_t \subsetneq D_s$ for $s < t$.
4. Write down a formula with the strict order property.
:::

::: exercise exr:stbl-lean {level=2 lean=true}
Define in Lean what it means that a relation `r : α → β → Prop` has a staircase of length `n`, with `Fin n` for the indices. Prove parts 1 and 2 of @prop:stbl-boolean for it. *Hint.* `Fin.rev` reverses the order.
:::

## Talk about it

- Your friend says: "A theory is stable if no formula defines a linear order on the model." Which example of this chapter answers this?
- *Teach it.* Explain with points and lines why a table of incidences has no staircase with four steps.
- Compare the heir and the coheir of the type above $\mathbb{Q}$. Which of the two would you call independent of $b$, and why does no such choice arise in a stable theory?
