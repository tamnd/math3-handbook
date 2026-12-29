---
title: Solutions
---

## Check yourself

::: answer chk:mfl-opening

1. The recursion gives $\mu(\hat{0}, \hat{1}) = -(1 - 1 - 1 - 1) = 2$. With $a = 12$, the partitions $x < \hat{1}$ with $x \vee a = \hat{1}$ are $13$ and $23$, so $\mu(\hat{0}, \hat{1}) = -(-1 - 1) = 2$.
2. The partitions are the four pairs $13$, $14$, $23$, $24$, the four triples $123$, $124$, $134$, $234$, the two partitions $13|24$ and $14|23$, and $\hat{1}$. Their values add up to $-4 + 8 + 2 - 6 = 0$.
:::

::: answer chk:mfl-mobius-algebra

1. $e_a \cdot e_c = 0$, since $a \ne c$, and $e_c \cdot c = e_c$, since $c = e_{\hat{0}} + e_a + e_c$ by Part 2 of @prop:mfl-idempotents.
2. By Part 2 of @prop:mfl-idempotents, $\hat{1}$ is the sum of all five $e_x$, and $b = e_{\hat{0}} + e_b$. So $\hat{1} - b = e_a + e_c + e_{\hat{1}}$.
3. $f_{\varnothing} = \varnothing - \{1\} - \{2\} + \{1, 2\}$, $f_{\{1\}} = \{1\} - \{1, 2\}$, $f_{\{2\}} = \{2\} - \{1, 2\}$ and $f_{\{1, 2\}} = \{1, 2\}$.
:::

::: answer chk:mfl-weisner

1. The elements $x < \hat{1}$ with $x \vee b = \hat{1}$ are $a$ and $c$. So $\mu(\hat{0}, \hat{1}) = -(\mu(\hat{0}, a) + \mu(\hat{0}, c)) = -(-1 + 0) = 1$.
2. With the atom $2$, no $x < 12$ has $\operatorname{lcm}(x, 2) = 12$, so the sum is empty and $\mu(1, 12) = 0$. With the atom $3$, only $x = 4$ has $\operatorname{lcm}(x, 3) = 12$, and $\mu(1, 12) = -\mu(1, 4) = 0$. The values agree.
3. The elements $x$ with $x \wedge c = \hat{0}$ are $\hat{0}$ and $b$. The sum is $\mu(\hat{0}, \hat{1}) + \mu(b, \hat{1}) = 1 - 1 = 0$.
:::

::: answer chk:mfl-signs

1. The lattice $\Pi_4$ is semimodular and atomistic, and $\rho(\hat{1}) - \rho(12) = 2$. So $\mu(12, \hat{1}) > 0$. The interval $[12, \hat{1}]$ has $12$, the three elements $123$, $124$, $12|34$, and $\hat{1}$. So $\mu(12, \hat{1}) = -(1 - 3) = 2$.
2. The atoms of $D_{36}$ are $2$ and $3$, and the joins of atoms are $1$, $2$, $3$ and $6$. These four are the elements with $\mu(1, x) \ne 0$.
3. In the step $x \wedge a = \hat{0} \lessdot a$. For an element $a$ that is not an atom, $x \wedge a$ need not be $\hat{0}$, and it need not be covered by $a$. Then the condition on covers does not apply, and $x$ need not be a coatom.
:::

::: answer chk:mfl-crosscuts

1. A graph on four points with at most two edges is not connected. So $N_0 = N_1 = N_2 = 0$, and $\mu(\hat{0}, \hat{1}) = -16 + 15 - 6 + 1 = -6$.
2. The atoms $\{a, b\}$ and the coatoms $\{b, c\}$ are crosscuts. The set $\{a, c\}$ is not an antichain. For $\{a, b\}$ the only set with join $\hat{1}$ and meet $\hat{0}$ is $\{a, b\}$, and for $\{b, c\}$ it is $\{b, c\}$. Both give $(-1)^2 = 1 = \mu(\hat{0}, \hat{1})$.
3. For $z \ne \hat{0}$ the sum over the subsets of $A_z$ must be $0$, so $A_z$ must not be empty. If it were empty, the sum would be $1$.
:::

::: answer chk:mfl-crapo

1. The only complement of $\{1\}$ is $\{2, 3\}$. The sum is $\mu(\varnothing, 23) \, \mu(23, 123) = 1 \cdot (-1) = -1 = \mu(\varnothing, 123)$.
2. The complements of $12$ are $13$ and $23$. They are not comparable, so the sum is $(-1)(-1) + (-1)(-1) = 2$.
3. In the use of @eq:mfl-weisner in $[\hat{0}, y]$, which needs $b > \hat{0}$. For $b = \hat{0}$ each inner sum has the single term $\mu(\hat{0}, z)$.
:::

::: answer chk:mfl-closures

1. The closed sets $w \ge 3$ are $3$, $13$, $23$ and $123$. For each of them the only $z \ge 3$ with $\overline{z} = w$ is $z = w$, since $12 \not\ge 3$. So the sums are $1$, $-1$, $-1$, $1$. In $Q$ the interval $[3, 123]$ has four elements and is a copy of $B_2$, with the same values.
2. $\mu(\varnothing, P) = 0$, since $P$ is not an antichain. $\mu(\{a\}, P) = 0$, since $\{b, c\}$ is not an antichain. $\mu(\varnothing, \{a, b\}) = (-1)^2 = 1$.
3. Only $f(a) = f(b) = 1$, $f(c) = 2$ works, so $\Omega^{\circ}(P, 2) = 1$. Also $\Omega(P, m) = \sum_{k=1}^{m} k^2 = \frac{m (m + 1)(2m + 1)}{6}$, by the value $k$ of $f(c)$. So $\Omega(P, -2) = \frac{(-2)(-1)(-3)}{6} = -1 = (-1)^3 \cdot 1$.
:::

::: answer chk:mfl-determinant

1. The matrix has the rows $(1, 1, 1)$, $(1, 2, 1)$ and $(1, 1, 3)$. Its determinant is $5 - 2 - 1 = 2 = \varphi(1) \varphi(2) \varphi(3)$.
2. The rows are $(f(0), f(0), f(0))$, $(f(0), f(1), f(1))$ and $(f(0), f(1), f(2))$. The values are $g(0) = f(0)$, $g(1) = f(1) - f(0)$ and $g(2) = f(2) - f(1)$.
:::

::: solution exr:mfl-small
In $M_3$ the recursion gives $\mu(\hat{0}, \hat{1}) = -(1 - 3) = 2$. In $H$ we get $\mu(\hat{0}, a) = \mu(\hat{0}, b) = -1$, $\mu(\hat{0}, c) = -(1 - 1) = 0$, $\mu(\hat{0}, d) = 0$, and $\mu(\hat{0}, \hat{1}) = -(1 - 1 - 1 + 0 + 0) = 1$. The two maximal chains $\hat{0}, a, c, \hat{1}$ and $\hat{0}, b, d, \hat{1}$ have length $3$, so $H$ is graded of rank $3$. The atoms $a$ and $b$ cover $a \wedge b = \hat{0}$, but $a \vee b = \hat{1}$ does not cover $a$, since $a < c < \hat{1}$. So $H$ is not semimodular. The sign rule would give $(-1)^3 \mu(\hat{0}, \hat{1}) \ge 0$, but $(-1)^3 \cdot 1 = -1$.
:::

::: solution exr:mfl-weisner-three
For $a = \{1\}$: if $1 \notin z$, no $x$ has $x \cup a = z$, and the sum is empty. If $1 \in z$, then $x = z$ or $x = z \setminus \{1\}$, and $(-1)^{\lvert z \rvert} + (-1)^{\lvert z \rvert - 1} = 0$. For $a = \{1, 2\}$: if $3 \in w$, no $x$ has $x \cap a = w$. If $w \subseteq \{1, 2\}$, then $x = w$ or $x = w \cup \{3\}$, and $\mu(x, \{1, 2, 3\}) = (-1)^{3 - \lvert x \rvert}$ gives two terms of opposite sign.
:::

::: solution exr:mfl-crosscut-chain
For $n = 1$ there are no atoms, $N_0 = 1$, and $\mu = 1$. For $n = 2$ the only atom is $\hat{1}$, $N_1 = 1$, and $\mu = -1$. For $n \ge 3$ the only atom $c_1$ is not $\hat{1}$, so no set of atoms has the join $\hat{1}$, and $\mu = 0$. For $n \ge 3$ an antichain has at most one element, and the only maximal chain is $L$. So the crosscuts are the sets $\{c\}$ with $\hat{0} < c < \hat{1}$. The empty set has the join $\hat{0}$, and $\{c\}$ has the join $c$. So no set counts in @eq:mfl-crosscut-general, and both sides are $0$.
:::

::: solution exr:mfl-divisors-complement
The pairs $1, 12$ and $3, 4$ are complements. An $x$ with $\gcd(2, x) = 1$ is $1$ or $3$, with $\operatorname{lcm}(2, x) = 2$ or $6$. An $x$ with $\gcd(6, x) = 1$ is $1$, with $\operatorname{lcm} = 6$. So $2$ and $6$ have no complement, and @cor:mfl-no-complement gives $\mu(1, 12) = 0$. The atoms are $2$ and $3$, their joins are $1$, $2$, $3$, $6$, and $12$ is not among them. So @cor:mfl-atoms gives $0$ as well.
:::

::: solution exr:mfl-chain-algebra
On a chain $\mu(y, x)$ is $1$ for $y = x$, $-1$ if $x$ covers $y$, and $0$ otherwise. So $e_0 = 0$, $e_1 = 1 - 0$ and $e_2 = 2 - 1$. Then $e_1 e_1 = 1 - 0 - 0 + 0 = 1 - 0 = e_1$, and $e_1 e_2 = 1 \wedge 2 - 1 \wedge 1 - 0 \wedge 2 + 0 \wedge 1 = 1 - 1 - 0 + 0 = 0$.
:::

::: solution exr:mfl-diamonds
For $n = 1$, $M_1$ is a chain with three elements and $\mu = 0$. Let $n \ge 2$ and let $a$ be an atom. With @eq:mfl-weisner-recursion, the $x < \hat{1}$ with $x \vee a = \hat{1}$ are the other $n - 1$ atoms, so $\mu = n - 1$. With @thm:mfl-crosscut, $N_0 = N_1 = 0$ and $N_k = \binom{n}{k}$ for $k \ge 2$, since two different atoms have the join $\hat{1}$. So $\mu = \sum_{k \ge 2} (-1)^k \binom{n}{k} = 0 - 1 + n$. With @thm:mfl-crapo, the complements of $a$ are the other atoms, which are not comparable, and each gives $(-1)(-1) = 1$. For $n = 1$ the atom has no complement, which gives $0$ again. No element has comparable complements: $\hat{0}$ and $\hat{1}$ have one complement each, and the complements of an atom are atoms. This fits @eq:mfl-crapo-modular, since $M_n$ has rank $2$ and is modular.
:::

::: solution exr:mfl-partitions
Let $n \ge 2$. If a block of $x$ held two elements of $\{1, \dots, n - 1\}$, they would lie in one block of $x \wedge a$. So $x \wedge a = \hat{0}$ means that each block of $x$ has at most one element of $\{1, \dots, n - 1\}$. Then $x = \hat{0}$, or $x$ is the atom with the one block $\{i, n\}$ of size two. By Part 2 of @thm:mfl-weisner with $w = \hat{0}$, $\mu(\hat{0}, \hat{1}) + \sum_{i=1}^{n-1} \mu(\{i, n\}, \hat{1}) = 0$. By @prop:mob-partition-intervals, each interval $[x, \hat{1}]$ with $x$ an atom is a copy of $\Pi_{n-1}$. So $\mu_n = -(n - 1) \mu_{n-1}$, and $\mu_1 = 1$ gives $\mu_n = (-1)^{n-1} (n - 1)!$.
:::

::: solution exr:mfl-subspaces
Let $a$ be a hyperplane, of dimension $n - 1$. If $x \cap a = \{\mathbf{0}\}$, then $\dim x \le 1$, so $x$ is $\{\mathbf{0}\}$ or a line not in $a$. There are $\frac{p^n - 1}{p - 1} - \frac{p^{n-1} - 1}{p - 1} = p^{n-1}$ such lines. For a line $x$, the map $U \mapsto U / x$ is an isomorphism from $[x, \mathbb{F}_p^n]$ onto the subspaces of $\mathbb{F}_p^n / x$, which has dimension $n - 1$. So Part 2 of @thm:mfl-weisner with $w = \{\mathbf{0}\}$ gives $\mu_n + p^{n-1} \mu_{n-1} = 0$. With $\mu_0 = 1$, $\mu_n = (-1)^n p^{0 + 1 + \dots + (n-1)} = (-1)^n p^{\binom{n}{2}}$.
:::

::: solution exr:mfl-coatoms
In the dual lattice $L^{*}$ the atoms are the coatoms of $L$, joins are meets of $L$, and $\mu_{L^{*}}(\hat{1}, \hat{0}) = \mu_L(\hat{0}, \hat{1})$ by @eq:mfl-dual-mu. The set $X$ lies in $L^{*}$ without its least element $\hat{1}$ and contains all atoms of $L^{*}$. So the form of @thm:mfl-crosscut for such sets gives the claim. Directly: let $g(y)$ be the sum of $(-1)^{\lvert S \rvert}$ over the $S \subseteq X$ with $\bigwedge S = y$. For each $z$, $\sum_{y \ge z} g(y)$ is the sum over the subsets of $X^z = \{t \in X : t \ge z\}$. Each $z \ne \hat{1}$ is below a coatom, so $X^z$ is empty only for $z = \hat{1}$. So $\sum_{y \ge z} g(y) = \delta(z, \hat{1})$, the equations of $\mu(\cdot, \hat{1})$, and $g(\hat{0}) = \mu(\hat{0}, \hat{1})$. In $B_3$ two coatoms meet in a set with one element, so only the three coatoms together have the meet $\varnothing$, and $\mu = -1$.
:::

::: solution exr:mfl-lcm
Since $\operatorname{lcm}(i, j) = i j / \gcd(i, j)$, the matrix is $D \, [1 / \gcd(i, j)] \, D$ with $D = \operatorname{diag}(1, \dots, n)$. So the determinant is $(n!)^2$ times the determinant of @eq:mfl-determinant with $f(k) = 1/k$. In the divisor lattice $\mu(d, k) = \mu(k/d)$ by @thm:mob-divisor, so

$$ g(k) = \sum_{d \mid k} \frac{\mu(k/d)}{d} = \frac{1}{k} \sum_{e \mid k} \mu(e) \, e = \frac{1}{k} \prod_{p \mid k} (1 - p) , $$

since $\mu(e) \ne 0$ only for $e$ a product of different primes of $k$. So the determinant is $(n!)^2 \prod_k g(k) = \prod_{k} k \prod_{p \mid k} (1 - p)$. For $n = 3$ the matrix has the rows $(1, 2, 3)$, $(2, 2, 6)$, $(3, 6, 3)$, with determinant $-30 + 24 + 18 = 12$, and the formula gives $1 \cdot (-2) \cdot (-6) = 12$.
:::

::: solution exr:mfl-strict-chain
A strictly order-preserving map is a strictly increasing sequence $f(x_1) < \dots < f(x_n)$ in $[m]$, that is, a subset of size $n$. So $\Omega^{\circ}(P, m) = \binom{m}{n}$. From $\Omega(P, m) = \binom{m + n - 1}{n}$,

$$ \begin{aligned} \Omega(P, -m) &= \frac{(-m + n - 1)(-m + n - 2) \cdots (-m)}{n!} \\ &= (-1)^n \frac{m (m - 1) \cdots (m - n + 1)}{n!} = (-1)^n \binom{m}{n} . \end{aligned} $$
:::

::: solution exr:mfl-intervals
1. The intersection of two intervals is an interval or $\varnothing$, and $\{1, \dots, n\}$ is an interval. So $I_n$ is a closure system on $\{1, \dots, n\}$ (@def:dml-closure-system), and its closed sets form a lattice, as @sec:dml-closure shows.
2. Number the elements of $I_n$, and let `less(x, y)` report proper inclusion. The program prints $-1, 1, 0, 0, 0, 0, 0, 0$.
3. The atoms are the sets $\{i\}$, and the join of a nonempty set of atoms is the least interval that contains them, from the smallest to the largest $i$. So a set of atoms has the join $\{1, \dots, n\}$ exactly when it contains $\{1\}$ and $\{n\}$. For $n = 1$, $N_1 = 1$ and $\mu = -1$. For $n = 2$, $N_2 = 1$ and $\mu = 1$. For $n \ge 3$ the sets are $\{\{1\}, \{n\}\} \cup T$ with $T$ a set of the $n - 2 \ge 1$ middle atoms, and their signs add up to $0$.
:::

::: solution exr:mfl-complemented
1. Loop over `All(n)` for $n \le 7$, keep the lattices `l` with `l.IsComplemented()`, and print `FromLattice(l).MuFrom(Bot)[Top]`, with `Bot` and `Top` of the result of `FromLattice`. No value is $0$.
2. Take $\hat{0}$, atoms $a$, $b$, $c$, elements $p$, $q$, $r$ and $\hat{1}$. Let $p$ lie above $b$ and $c$, $q$ above $a$ and $b$, $r$ above $a$ only, and $\hat{1}$ above all. Each element has a complement, for example: $a$ and $p$, $b$ and $r$, $c$ and $q$, and $\hat{0}$ and $\hat{1}$. The values $\mu(\hat{0}, x)$ are $1$ at $\hat{0}$, $-1$ at each atom, $1$ at $p$ and at $q$, $0$ at $r$, and $\mu(\hat{0}, \hat{1}) = -(1 - 3 + 1 + 1 + 0) = 0$.
:::

::: solution exr:mfl-gcd-power
Let $t \in [m]^k$, and let $e = \gcd(t_1, \dots, t_k, m)$. Then $t = e s$ with $s \in [m/e]^k$ and $\gcd(s_1, \dots, s_k, m/e) = 1$, and each such $s$ gives a $t$. So exactly $J_k(m/e)$ tuples have this $e$, and $m^k = \sum_{e \mid m} J_k(m/e) = \sum_{d \mid m} J_k(d)$. By @thm:mob-inversion-below in the divisor lattice, $J_k$ is the function $g$ of @prop:mfl-determinant for $f(x) = x^k$, and the determinant formula follows with $S = [n]$. For $k = 1$, $J_1(m)$ counts the $i \in [m]$ with $\gcd(i, m) = 1$, which is $\varphi(m)$.
:::

::: solution exr:mfl-nbb
1. The proof of @thm:mfl-crosscut shows this for every $x$, not only for $\hat{1}$.
2. Let $a_0 = a_0(S)$ bound $D \subseteq S$ below. Since $a_0 \lhd d$ for each $d \in D$, $a_0 \notin D$, so $D \subseteq S \setminus \{a_0\}$. Then $a_0 \le \bigvee D \le \bigvee (S \setminus \{a_0\})$, and so $S$, $S \setminus \{a_0\}$ and $S \cup \{a_0\}$ have the same join.
3. If $a_0 \in S$, then $S^{*} = S \setminus \{a_0\}$ still contains $D$, and each atom that bounds a subset of $S^{*}$ bounds a subset of $S$. So $a_0(S^{*}) = a_0$. Let $a_0 \notin S$. Then $S^{*} = S \cup \{a_0\}$ contains $D$. Suppose that $a^{\prime} \lhd a_0$ bounds some $D^{\prime} \subseteq S^{*}$ below. If $a_0 \notin D^{\prime}$, then $D^{\prime} \subseteq S$, which contradicts the choice of $a_0$. If $a_0 \in D^{\prime}$, let $D^{\prime\prime} = (D^{\prime} \setminus \{a_0\}) \cup D \subseteq S$. Then $a^{\prime} \lhd d$ for each $d \in D^{\prime\prime}$, since $a^{\prime} \lhd a_0 \lhd d$ for $d \in D$. Also $\bigvee D^{\prime\prime} \ge \bigvee D^{\prime} \ge a^{\prime}$, since $a_0 \le \bigvee D$. So $a^{\prime}$ bounds $D^{\prime\prime}$ below, again a contradiction. So $a_0(S^{*}) = a_0$.
4. By parts 2 and 3, $S \mapsto S^{*}$ maps the sets with join $x$ that are not NBB to themselves, $S^{**} = S$, and $\lvert S^{*} \rvert = \lvert S \rvert \pm 1$. So these sets add up to $0$, and part 1 gives the theorem. In $\Pi_3$ the set $\{13, 23\}$ is bounded below by $12$. So the NBB sets with join $\hat{1}$ are $\{12, 13\}$ and $\{12, 23\}$, and the sum is $2 = \mu(\hat{0}, \hat{1})$.
:::

::: solution exr:mfl-lean
Expand the determinant with `Matrix.det_fin_three`. The entries are $f(\min(i, j))$, and the simplification procedure `Fin.reduceLE` decides each comparison of two literals in `Fin 3`. What is left is the identity $f_0 f_1 f_2 - f_0 f_1^2 - f_0^2 f_2 + f_0^2 f_1 = f_0 (f_1 - f_0)(f_2 - f_1)$, which `ring` proves.

```lean
import Mathlib

open Matrix

theorem chain_three_det (f : Fin 3 → ℚ) :
    (Matrix.of fun i j : Fin 3 => f (min i j)).det = f 0 * (f 1 - f 0) * (f 2 - f 1) := by
  rw [Matrix.det_fin_three]
  simp only [Matrix.of_apply, min_def, Fin.reduceLE, ↓reduceIte]
  ring
```
:::
