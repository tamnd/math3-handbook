---
title: Signs
---

In $\Pi_4$ the values $\mu(\hat{0}, x)$ are $1$ at rank $0$, $-1$ at rank $1$, $2$ or $1$ at rank $2$, and $-6$ at rank $3$. So the sign changes with each step of rank, and no value is $0$. In the divisor lattice $D_{12}$ the signs change in the same way, but two values are $0$. @fig:mfl-signs shows both lattices. This section proves that the signs always behave in this way in a semimodular lattice, and finds the elements where the value is $0$.

::: figure fig:mfl-signs {fig=d13-mfl-signs width=1.0}
The values $\mu(\hat{0}, x)$ at each element $x$. Left: the partition lattice $\Pi_4$, with the ranks $0$ to $3$ from the bottom. Right: the divisor lattice $D_{12}$, where the label $d{:}\,v$ at the divisor $d$ gives the value $v = \mu(1, d)$. The two hollow dots have the value $0$. In both lattices the sign at rank $k$ is $(-1)^k$ or the value is $0$.
:::

## The sign theorem

Semimodular means as in Chapter 4: $x \wedge y \lessdot x$ implies $y \lessdot x \vee y$ (@def:dml-semimodular). By @thm:dml-semimodular a finite semimodular lattice is graded. So it has the rank function $\rho$ of @def:mob-graded, and each maximal chain of an interval $[x, y]$ has the length $\rho(y) - \rho(x)$. An interval $[x, y]$ of a semimodular lattice is again a semimodular lattice, since it has the same joins, meets and covers, and its rank function is $z \mapsto \rho(z) - \rho(x)$.

::: theorem thm:mfl-sign (The sign theorem) {lean="none: Mathlib has `IsUpperModularLattice` and `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite semimodular lattice with the rank function $\rho$.

1. For all $x \le y$ in $L$, $(-1)^{\rho(y) - \rho(x)} \mu(x, y) \ge 0$.
2. If $x \in L$ is a join of atoms, then $(-1)^{\rho(x)} \mu(\hat{0}, x) > 0$.
3. If $L$ is atomistic, then $(-1)^{\rho(y) - \rho(x)} \mu(x, y) > 0$ for all $x \le y$ in $L$.
:::

Here $\hat{0}$ is the join of the empty set of atoms, so part 2 includes $\mu(\hat{0}, \hat{0}) = 1$. The lattice with one element is included in all three parts. In part 3 we use the word of @def:dml-complement: $L$ is atomistic when each element is a join of atoms.

::: proof
Plan: Weisner's theorem with an atom $a$ writes $\mu(\hat{0}, \hat{1})$ as minus a sum over elements $x$ with $x \vee a = \hat{1}$. Semimodularity puts all these $x$ one rank below $\hat{1}$, so all terms have the same sign. For part 2 we find one term that is not $0$.

Part 1. It is enough to prove $(-1)^{\rho(\hat{1})} \mu(\hat{0}, \hat{1}) \ge 0$ for each finite semimodular lattice. Then we apply this to the interval $[x, y]$, which is semimodular with the rank $\rho(y) - \rho(x)$ at its top. We use induction on $\lvert L \rvert$. If $\lvert L \rvert = 1$, then $\mu(\hat{0}, \hat{1}) = 1$ and $\rho(\hat{1}) = 0$.

Let $\lvert L \rvert \ge 2$, and choose an atom $a$. By @eq:mfl-weisner-recursion with $z = \hat{1}$,

$$ \mu(\hat{0}, \hat{1}) = - \sum_{x < \hat{1} \,:\, x \vee a = \hat{1}} \mu(\hat{0}, x) . $$ {#eq:mfl-sign-sum}

Let $x$ be a term of this sum. Then $a \not\le x$, since otherwise $x \vee a = x < \hat{1}$. So $x \wedge a$ is below $a$ and not equal to $a$, and so $x \wedge a = \hat{0} \lessdot a$. The condition on covers, used for $a$ and $x$, gives $x \lessdot x \vee a = \hat{1}$. So $\rho(x) = \rho(\hat{1}) - 1$. The interval $[\hat{0}, x]$ is semimodular with fewer elements than $L$. By induction $(-1)^{\rho(x)} \mu(\hat{0}, x) \ge 0$. Multiply @eq:mfl-sign-sum by $(-1)^{\rho(\hat{1})} = -(-1)^{\rho(x)}$:

$$ (-1)^{\rho(\hat{1})} \mu(\hat{0}, \hat{1}) = \sum_{x < \hat{1} \,:\, x \vee a = \hat{1}} (-1)^{\rho(x)} \mu(\hat{0}, x) \ge 0 . $$ {#eq:mfl-sign-positive}

Part 2. The atoms of the interval $[\hat{0}, x]$ are the atoms of $L$ below $x$. So it is enough to prove: if $\hat{1}$ is a join of atoms, then $(-1)^{\rho(\hat{1})} \mu(\hat{0}, \hat{1}) > 0$. Again we use induction on $\lvert L \rvert$, and the case $\lvert L \rvert = 1$ is as above. Let $\lvert L \rvert \ge 2$, and choose an atom $a$. All terms of @eq:mfl-sign-positive are $\ge 0$ by part 1. We find one term $y$ that is a join of atoms. By induction on $[\hat{0}, y]$ this term is $> 0$, and then the sum is $> 0$.

Look at the elements that are joins of atoms and are not above $a$. The element $\hat{0}$ is one of them. Choose one of them, $y$, that is maximal among them. Then $a \not\le y$. We show $y \vee a = \hat{1}$. Suppose that $y \vee a < \hat{1}$. Since $\hat{1}$ is a join of atoms, some atom $b$ is not below $y \vee a$. Then $b \not\le y$, so $y < y \vee b$, and $y \vee b$ is a join of atoms. By the choice of $y$, the element $y \vee b$ is above $a$. The condition on covers, used for $b$ and $y$, gives $y \lessdot y \vee b$, since $y \wedge b = \hat{0} \lessdot b$. Now $y < y \vee a \le y \vee b$, since $a \le y \vee b$. As $y \vee b$ covers $y$, this forces $y \vee a = y \vee b$. Then $b \le y \vee a$, which contradicts the choice of $b$. So $y \vee a = \hat{1}$, and $y < \hat{1}$, since $a \not\le y$. So $y$ is a term of @eq:mfl-sign-positive.

Part 3. Let $x \le y$. We show that $y$ is a join of atoms of the interval $[x, y]$. Then part 2, applied to the semimodular lattice $[x, y]$, gives the claim. Write $y$ as a join of atoms $p_1, \dots, p_k$ of $L$, which is possible since $L$ is atomistic. Then $y = x \vee p_1 \vee \dots \vee p_k$, since $x \le y$. If $p_i \le x$, the term $p_i$ can be left out. If $p_i \not\le x$, then $x \wedge p_i = \hat{0} \lessdot p_i$, and the condition on covers gives $x \lessdot x \vee p_i$. So $x \vee p_i$ is an atom of $[x, y]$. Hence $y$ is the join of the atoms $x \vee p_i$ of $[x, y]$ with $p_i \not\le x$. If there are none, then $y = x$ is the join of the empty set in $[x, y]$.
:::

The converse of part 2 also holds: if $x$ is not a join of atoms, then $\mu(\hat{0}, x) = 0$. This holds in every finite lattice, and @cor:mfl-atoms in the next section proves it. So in a finite semimodular lattice, $\mu(\hat{0}, x) \ne 0$ exactly when $x$ is a join of atoms. In $D_{12}$ the atoms are $2$ and $3$. Their joins are $1$, $2$, $3$ and $6$, and these are the four elements with a value that is not $0$ in @fig:mfl-signs.

The partition lattice is semimodular (@prop:dml-partitions) and atomistic, so part 3 applies. The proof also gives a way to compute. By @eq:mfl-sign-positive and @eq:mfl-weisner-recursion with an atom $a$, $\lvert \mu(\hat{0}, \hat{1}) \rvert$ is the sum of $\lvert \mu(\hat{0}, x) \rvert$ over the elements $x \lessdot \hat{1}$ with $a \not\le x$. In $\Pi_4$ with $a = 12$ these are the four partitions of @sec:mfl-opening, and $6 = 2 + 2 + 1 + 1$. The tests of `examples/D13/mobiuslat` check all three parts on the 34 semimodular lattices with at most 7 elements and on $\Pi_n$ for $n \le 5$. They also check that $\mu(\hat{0}, x) \ne 0$ exactly when $x$ is a join of atoms.

Semimodularity is needed for part 1, and @exr:mfl-small shows a graded lattice where the sign is wrong.

::: check chk:mfl-signs

1. Use part 3 of @thm:mfl-sign to find the sign of $\mu(12, \hat{1})$ in $\Pi_4$. Then compute the value.
2. In the divisor lattice $D_{36}$, which elements $x$ have $\mu(1, x) \ne 0$?
3. Where does the proof of part 1 use that $a$ is an atom, and not any element above $\hat{0}$?
:::
