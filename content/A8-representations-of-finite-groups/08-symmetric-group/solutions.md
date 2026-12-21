---
title: Solutions
---

## Check yourself

::: answer chk:symr-opening
1. The partitions are $(6)$, $(5, 1)$, $(4, 2)$, $(4, 1, 1)$, $(3, 3)$, $(3, 2, 1)$, $(3, 1^3)$, $(2, 2, 2)$, $(2, 2, 1, 1)$, $(2, 1^4)$ and $(1^6)$. Permutations of these types are $(1\ 2\ 3\ 4\ 5\ 6)$, $(1\ 2\ 3\ 4\ 5)$, $(1\ 2\ 3\ 4)(5\ 6)$, $(1\ 2\ 3\ 4)$, $(1\ 2\ 3)(4\ 5\ 6)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3)$, $(1\ 2)(3\ 4)(5\ 6)$, $(1\ 2)(3\ 4)$, $(1\ 2)$ and $1$.
2. Here $m_3 = 1$ and $m_1 = 3$, so $z_{(3, 1^3)} = 3 \cdot 1! \cdot 1^3 \cdot 3! = 18$. The class of $(1\ 2\ 3)$ has $720/18 = 40$ elements.
3. The columns of $(4, 2, 1)$ have the lengths $3, 2, 1, 1$, so $(4, 2, 1)' = (3, 2, 1, 1)$.
:::

::: answer chk:symr-young-modules
1. A tabloid of shape $(3, 2)$ is fixed by its second row, so $\dim M^{(3, 2)} = \binom{5}{2} = 10$. The tabloid is fixed by $(1\ 2)$ when its second row is $\{1, 2\}$ or a pair from $\{3, 4, 5\}$. So $\xi^{(3, 2)}((1\ 2)) = 1 + 3 = 4$.
2. Here $\xi^{(n - 1, 1)} = \pi$, the permutation character of $S_n$ on $n$ points. For $n \ge 2$, $S_n$ maps any pair of distinct points to any other such pair, so the action is doubly transitive. By @thm:indr-doubly-transitive, $\chi = \pi - 1$ is irreducible.
3. A tabloid fixed by $\sigma$ has each cycle of $\sigma$ inside one row. A cycle longer than $\lambda_1$ fits in no row, so no tabloid is fixed.
:::

::: answer chk:symr-dominance
1. The columns of $(4, 1, 1)$ have the lengths $3, 1, 1, 1$, so $(4, 1, 1)' = (3, 1, 1, 1)$. The partial sums of $(3, 3)$ are $3, 6$, and those of $(3, 1, 1, 1)$ are $3, 4, 5, 6$. So $(3, 3) \trianglerighteq (4, 1, 1)'$. By @prop:symr-dominance-transpose, this is the same as $(4, 1, 1) \trianglerighteq (3, 3)' = (2, 2, 2)$, with the partial sums $4, 5, 6$ against $2, 4, 6$.
2. There is none. The first row of $t$ has $3$ numbers, and they must lie in $3$ different columns of $s$. But $s$ has only $2$ columns. This agrees with part 1 of @lem:symr-row-column, since $(2, 2) \not\trianglerighteq (3, 1)$.
3. Let $\lambda \ne (n)$. Then $\lambda_1 \le n - 1$, and $\lambda_1 + \dots + \lambda_i \le n$ for each $i$. The partial sums of $(n - 1, 1)$ are $n - 1$ and then $n$. So each partial sum of $(n - 1, 1)$ is at least the partial sum of $\lambda$.
:::

::: answer chk:symr-characters
1. Here $(2, 1, 1) = (3, 1)'$, so part 3 of @thm:symr-unique-common gives $\langle \xi^{(3, 1)}, \varepsilon\xi^{(2, 1, 1)} \rangle = 1$. Next $(3, 1) = (2, 1, 1)'$, and $(2, 1, 1) \not\trianglerighteq (2, 2)$, so part 2 gives $\langle \xi^{(2, 2)}, \varepsilon\xi^{(3, 1)} \rangle = 0$.
2. By @prop:symr-conjugate, $\chi^\lambda$ vanishes at all odd permutations exactly when $\chi^\lambda = \varepsilon\chi^\lambda = \chi^{\lambda'}$, that is, when $\lambda = \lambda'$. The only self-conjugate partition of $5$ is $(3, 1, 1)$.
3. The columns of $(n - 1, 1)$ have the lengths $2, 1, \dots, 1$, so $(n - 1, 1)' = (2, 1^{n - 2})$. By @prop:symr-conjugate, $\chi^{(2, 1^{n - 2})} = \varepsilon\chi^{(n - 1, 1)} = \varepsilon(\pi - 1)$.
:::

::: answer chk:symr-tables
1. The matrices have the rows $(2, 0, 0), (0, 1, 1)$, rows $(1, 1, 0), (1, 0, 1)$, rows $(1, 0, 1), (1, 1, 0)$ and rows $(0, 1, 1), (2, 0, 0)$. So there are $4$ of them, and $\langle \xi^{(2, 2)}, \xi^{(2, 1, 1)} \rangle = 4$ by @prop:symr-gram.
2. Only the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$ give nonzero terms, so $\langle \xi^{(3, 1, 1)}, \chi^{(4, 1)} \rangle = \frac{1}{120}(20 \cdot 4 + 10 \cdot 6 \cdot 2 + 20 \cdot 2 \cdot 1) = \frac{240}{120} = 2$.
3. Since $(2, 2, 1) = (3, 2)'$, @prop:symr-conjugate gives $\chi^{(2, 2, 1)}((1\ 2)) = -\chi^{(3, 2)}((1\ 2)) = -1$.
:::

::: answer chk:symr-lattice
1. The corners of $(3, 2, 1)$ give $f^{(3, 2, 1)} = f^{(3, 2)} + f^{(3, 1, 1)} + f^{(2, 2, 1)} = 5 + 6 + 5 = 16$.
2. With the first row before the bar, the fillings are $1\,2\,3 \mid 4\,5$, $1\,2\,4 \mid 3\,5$, $1\,2\,5 \mid 3\,4$, $1\,3\,4 \mid 2\,5$ and $1\,3\,5 \mid 2\,4$.
3. A permutation with square $1$ is a product of disjoint transpositions. There is $1$ with no transposition, $\binom{5}{2} = 10$ with one, and $15$ with two, since there are $5$ choices of the fixed point and $3$ ways to pair the other four. So there are $26$.
:::

::: answer chk:symr-alternating
1. The partitions of $8$ into distinct odd parts are $(7, 1)$ and $(5, 3)$. The hook of length $7$ has arm $3$ and leg $3$, and the next hook of length $1$ is one box. So $(7, 1)$ gives $(4, 2, 1, 1)$. In the same way $(5, 3)$ gives $(3, 3, 2)$. Both are self-conjugate.
2. The partitions of $7$ into distinct odd parts are only $(7)$, so $(4, 1, 1, 1)$ is the only self-conjugate partition of $7$. The other $14$ partitions of $7$ form $7$ pairs. So $A_7$ has $7 + 2 = 9$ irreducible characters.
3. The partition $(3, 2, 1)$ is self-conjugate, so $\chi^{(3, 2, 1)} = \varepsilon\chi^{(3, 2, 1)}$ by @prop:symr-conjugate. At $(1\ 2)$ this says $\chi^{(3, 2, 1)}((1\ 2)) = -\chi^{(3, 2, 1)}((1\ 2))$, so the value is $0$.
:::

## Exercises

::: solution exr:symr-five-classes
The partitions of $5$ and the class sizes $120/z_\lambda$ are as follows: $(5)$ with $120/5 = 24$; $(4, 1)$ with $120/4 = 30$; $(3, 2)$ with $120/6 = 20$; $(3, 1, 1)$ with $120/6 = 20$; $(2, 2, 1)$ with $120/8 = 15$; $(2, 1, 1, 1)$ with $120/12 = 10$; and $(1^5)$ with $120/120 = 1$. The sizes add up to $120$. A cycle of length $k$ has the sign $(-1)^{k - 1}$, so a permutation is even when it has an even number of cycles of even length. The classes in $A_5$ are $(5)$, $(3, 1, 1)$, $(2, 2, 1)$ and $(1^5)$, with $24 + 20 + 15 + 1 = 60$ elements.
:::

::: solution exr:symr-z-221
Here $m_2 = 2$ and $m_1 = 1$, so $z_{(2, 2, 1)} = 2^2 \cdot 2! \cdot 1 = 8$. A permutation commutes with $\sigma = (1\ 2)(3\ 4)$ exactly when it maps each cycle of $\sigma$ to a cycle of $\sigma$ of the same length. So it fixes $5$ and permutes the two sets $\{1, 2\}$ and $\{3, 4\}$. The centralizer is
$$ \{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3), (1\ 3\ 2\ 4), (1\ 4\ 2\ 3)\}, $$
with $8$ elements. The class of $\sigma$ has $120/8 = 15$ elements.
:::

::: solution exr:symr-dim-m32
A tabloid of shape $(3, 2)$ is fixed by its second row, a set of $2$ of the $5$ numbers. So $\dim M^{(3, 2)} = \binom{5}{2} = 10$. A tabloid is fixed by $\sigma$ exactly when its second row is a union of cycles of $\sigma$. Count these unions of total length $2$ in the order $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3\ 4)$, $(1\ 2\ 3\ 4\ 5)$.

- For $1$, all $10$ pairs.
- For $(1\ 2)$, the pair $\{1, 2\}$ and the $3$ pairs from $\{3, 4, 5\}$, so $4$.
- For $(1\ 2)(3\ 4)$, the pairs $\{1, 2\}$ and $\{3, 4\}$, so $2$.
- For $(1\ 2\ 3)$ and for $(1\ 2\ 3)(4\ 5)$, the pair $\{4, 5\}$, so $1$.
- For $(1\ 2\ 3\ 4)$ and $(1\ 2\ 3\ 4\ 5)$, no pair.

So $\xi^{(3, 2)} = 10, 4, 2, 1, 1, 0, 0$, as in @sec:symr-tables.
:::

::: solution exr:symr-incomparable
In decreasing lexicographic order, the partitions of $5$ are $(5)$, $(4, 1)$, $(3, 2)$, $(3, 1, 1)$, $(2, 2, 1)$, $(2, 1, 1, 1)$ and $(1^5)$. Each one dominates the next: compare the partial sums, for example $3, 5$ against $3, 4, 5$, and $3, 4, 5$ against $2, 4, 5$. Dominance is transitive, so this list is a chain, and any two partitions of $5$ are comparable.

For $6$, compare the partial sums of each pair. There are two pairs that are not comparable. The first is $(4, 1, 1)$ and $(3, 3)$, with the partial sums $4, 5, 6$ and $3, 6$. The second is $(3, 1, 1, 1)$ and $(2, 2, 2)$, with the partial sums $3, 4, 5, 6$ and $2, 4, 6$. These are the conjugates of the first pair, as @prop:symr-dominance-transpose predicts. All the other pairs are comparable.
:::

::: solution exr:symr-centralizer-count
A filling of the brackets gives a permutation of type $\lambda$, and each permutation of type $\lambda$ comes from some filling. Two fillings give the same permutation when one comes from the other by these changes:

- a rotation of the numbers inside a bracket of length $i$, with $i$ choices for each bracket;
- a permutation of the $m_i$ brackets of length $i$ among themselves, with $m_i!$ choices.

These changes act freely on the fillings, and they give all the fillings of one permutation, since a permutation fixes its set of cycles and each cycle has exactly $i$ ways to be written. So each permutation of type $\lambda$ comes from exactly $\prod_i i^{m_i}m_i! = z_\lambda$ fillings. There are $n!$ fillings, so the class has $n!/z_\lambda$ elements, and the centralizer has the order $z_\lambda$ by the orbit-stabilizer theorem.
:::

::: solution exr:symr-transpose-min
The number $\lambda'_1 + \dots + \lambda'_j$ counts the boxes in the first $j$ columns of $\lambda$. Row $i$ has $\min(\lambda_i, j)$ of them, so
$$ \lambda'_1 + \dots + \lambda'_j = \sum_i \min(\lambda_i, j). $$
For each $r \ge 0$, $\min(\lambda_i, j) \le j$ for $i \le r$ and $\min(\lambda_i, j) \le \lambda_i$ for $i > r$. So the sum is at most $rj + \sum_{i > r}\lambda_i$. Equality holds when $r$ is the number of parts $\lambda_i \ge j$. This proves the formula.

Now let $\mu \trianglerighteq \lambda$. Then $\sum_{i > r}\mu_i = n - (\mu_1 + \dots + \mu_r) \le n - (\lambda_1 + \dots + \lambda_r) = \sum_{i > r}\lambda_i$ for each $r$. So $rj + \sum_{i > r}\mu_i \le rj + \sum_{i > r}\lambda_i$, and the minima over $r$ satisfy $\mu'_1 + \dots + \mu'_j \le \lambda'_1 + \dots + \lambda'_j$. This holds for each $j$, so $\lambda' \trianglerighteq \mu'$. The converse follows from this direction applied to $\lambda'$ and $\mu'$, since $\lambda'' = \lambda$.
:::

::: solution exr:symr-hook-character
The columns of $(n - 1, 1)$ have the lengths $2, 1, \dots, 1$, so $(2, 1^{n - 2}) = (n - 1, 1)'$. By @prop:symr-conjugate, $\chi^{(2, 1^{n - 2})} = \varepsilon\chi^{(n - 1, 1)} = \varepsilon(\pi - 1)$.

A transposition fixes $n - 2$ points and has the sign $-1$, so the value is $-(n - 3) = 3 - n$. An $n$-cycle fixes no point and has the sign $(-1)^{n - 1}$, so the value is $(-1)^{n - 1}(0 - 1) = (-1)^n$. For $n = 5$ these are $-2$ and $-1$, as in the row $\chi^{(2, 1^3)}$ of @fig:symr-s5-table.
:::

::: solution exr:symr-rational-powers
Let $c$ be a cycle of $\sigma$ of length $l$. Then $l$ divides $m$, so $k$ is prime to $l$, and $c^k$ is again a cycle of length $l$ on the same points. So $\sigma^k$ has the same cycle type as $\sigma$, and it is conjugate to $\sigma$ by A3, @thm:alt-conjugacy.

Let $\chi$ be the character of a representation $\rho$. Since $\rho(\sigma)^m = I$, the matrix $\rho(\sigma)$ is diagonalizable with eigenvalues $\eta_1, \dots, \eta_d$ that are $m$th roots of unity. Then $\chi(\sigma^k) = \sum_i \eta_i^k$, and $\chi(\sigma^k) = \chi(\sigma)$ for $k$ prime to $m$. Let $\varphi(m)$ be the number of $k \in \{0, \dots, m - 1\}$ prime to $m$. So
$$ \varphi(m)\chi(\sigma) = \sum_{i = 1}^{d} \; \sum_{\gcd(k, m) = 1} \eta_i^k . $$
It is sufficient to show that $S(\eta) = \sum_{\gcd(k, m) = 1}\eta^k$ is an integer for each $m$th root of unity $\eta$. For a divisor $e$ of $m$, let $A(e) = \sum_{0 \le k < m,\ e \mid k}\eta^k$. This is a geometric sum in $\eta^e$ with $m/e$ terms, so $A(e) = m/e$ if $\eta^e = 1$ and $A(e) = 0$ if not. Let $p_1, \dots, p_r$ be the primes that divide $m$. By inclusion and exclusion over these primes,
$$ S(\eta) = \sum_{I \subseteq \{1, \dots, r\}} (-1)^{|I|}A\Bigl(\prod_{i \in I}p_i\Bigr), $$
which is an integer. So $\chi(\sigma)$ is an integer divided by $\varphi(m)$, and it is rational. By @prop:bpq-character-values, $\chi(\sigma)$ is also an algebraic integer, so @prop:bpq-rational gives the integer values of @cor:symr-rational again.
:::

::: solution exr:symr-sum-z
The class of type $\lambda$ has $n!/z_\lambda$ elements, and the classes fill $S_n$. So $\sum_\lambda n!/z_\lambda = n!$, which gives the first sum. For the second, $\sum_\lambda \varepsilon(\lambda)\,n!/z_\lambda = \sum_{\sigma \in S_n}\varepsilon(\sigma)$. For $n \ge 2$, multiplication by $(1\ 2)$ is a bijection from the even permutations to the odd ones, so the sum is $0$. In the language of characters, the two sums are $\langle 1, 1 \rangle = 1$ and $\langle \varepsilon, 1 \rangle = 0$.
:::

::: solution exr:symr-s4-matrices
Order the partitions as $(4), (3, 1), (2, 2), (2, 1, 1), (1^4)$. Counting the matrices gives the symmetric table of the $\langle \xi^\lambda, \xi^\mu \rangle$ with the rows
$$ (1, 1, 1, 1, 1), \quad (1, 2, 2, 3, 4), \quad (1, 2, 3, 4, 6), \quad (1, 3, 4, 7, 12), \quad (1, 4, 6, 12, 24) . $$
For example, the matrices with the row sums $(3, 1)$ and the column sums $(2, 1, 1)$ have the second row $(1, 0, 0)$, $(0, 1, 0)$ or $(0, 0, 1)$, so there are $3$. The last row is $\xi^\mu(1) = 24/|S_\mu|$.

Write $\xi^\lambda = \sum_\mu m_{\lambda\mu}\chi^\mu$, with $m_{\lambda\lambda} = 1$ and $m_{\lambda\mu} = 0$ unless $\mu \trianglerighteq \lambda$ (@prop:symr-triangular). Then $\langle \xi^\lambda, \xi^\mu \rangle = \sum_\nu m_{\lambda\nu}m_{\mu\nu}$, and the rows of $m$ follow one by one.

- $\xi^{(4)} = \chi^{(4)}$.
- $\langle \xi^{(3, 1)}, \xi^{(4)} \rangle = 1$ and the norm is $2$, so $\xi^{(3, 1)} = \chi^{(4)} + \chi^{(3, 1)}$.
- The inner products of $\xi^{(2, 2)}$ with the two rows so far are $1$ and $2$, so its coefficients at $\chi^{(4)}$ and $\chi^{(3, 1)}$ are $1$ and $1$. The norm $3 = 1 + 1 + 1$ leaves $\chi^{(2, 2)}$ once.
- For $\xi^{(2, 1, 1)}$ the inner products $1, 3, 4$ give the coefficients $1, 2, 1$, and the norm $7 = 1 + 4 + 1 + 1$ leaves $\chi^{(2, 1, 1)}$ once.
- For $\xi^{(1^4)}$ the inner products $1, 4, 6, 12$ give the coefficients $1, 3, 2, 3$, and the norm $24 = 1 + 9 + 4 + 9 + 1$ leaves $\chi^{(1^4)}$ once.

So $\xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)}$, and $\xi^{(1^4)} = \chi^{(4)} + 3\chi^{(3, 1)} + 2\chi^{(2, 2)} + 3\chi^{(2, 1, 1)} + \chi^{(1^4)}$. The last one is the regular character, with each $\chi^\mu$ as often as its degree.
:::

::: solution exr:symr-lean-inverse
```lean
import Mathlib.GroupTheory.Perm.Cycle.Type

example {n : ℕ} (σ : Equiv.Perm (Fin n)) : IsConj σ σ⁻¹ :=
  Equiv.Perm.isConj_iff_cycleType_eq.mpr (Equiv.Perm.cycleType_inv σ).symm
```
The lemma `Equiv.Perm.cycleType_inv` says that `σ⁻¹.cycleType = σ.cycleType`, since the inverse of a cycle is a cycle on the same points. Then `isConj_iff_cycleType_eq` turns the equal cycle types into a conjugacy. For a character $\chi$ of $S_n$, $\chi(\sigma^{-1}) = \overline{\chi(\sigma)}$, and $\chi(\sigma^{-1}) = \chi(\sigma)$ since $\sigma^{-1}$ is conjugate to $\sigma$. So $\chi(\sigma)$ is real.
:::

::: solution exr:symr-s6-table
The test `TestS6` in `examples/A8/symmetric/symmetric_test.go` calls `Table(6)` and checks the degrees and that $(3, 2, 1)$ is the only self-conjugate partition of $6$. With the check $\chi^{\lambda'} = \varepsilon\chi^\lambda$ of `TestTables`, this gives the rows that vanish at the odd permutations. `TestTables` checks that the rows are orthonormal. Take the classes of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2)(3\ 4)(5\ 6)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3)(4\ 5\ 6)$, $(1\ 2\ 3\ 4)$, $(1\ 2\ 3\ 4)(5\ 6)$, $(1\ 2\ 3\ 4\ 5)$ and $(1\ 2\ 3\ 4\ 5\ 6)$. The table is as follows.

| | $1$ | $2$ | $2^2$ | $2^3$ | $3$ | $3\,2$ | $3^2$ | $4$ | $4\,2$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| size | $1$ | $15$ | $45$ | $15$ | $40$ | $120$ | $40$ | $90$ | $90$ | $144$ | $120$ |
| $(6)$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $(5, 1)$ | $5$ | $3$ | $1$ | $-1$ | $2$ | $0$ | $-1$ | $1$ | $-1$ | $0$ | $-1$ |
| $(4, 2)$ | $9$ | $3$ | $1$ | $3$ | $0$ | $0$ | $0$ | $-1$ | $1$ | $-1$ | $0$ |
| $(4, 1, 1)$ | $10$ | $2$ | $-2$ | $-2$ | $1$ | $-1$ | $1$ | $0$ | $0$ | $0$ | $1$ |
| $(3, 3)$ | $5$ | $1$ | $1$ | $-3$ | $-1$ | $1$ | $2$ | $-1$ | $-1$ | $0$ | $0$ |
| $(3, 2, 1)$ | $16$ | $0$ | $0$ | $0$ | $-2$ | $0$ | $-2$ | $0$ | $0$ | $1$ | $0$ |
| $(3, 1^3)$ | $10$ | $-2$ | $-2$ | $2$ | $1$ | $1$ | $1$ | $0$ | $0$ | $0$ | $-1$ |
| $(2, 2, 2)$ | $5$ | $-1$ | $1$ | $3$ | $-1$ | $-1$ | $2$ | $1$ | $-1$ | $0$ | $0$ |
| $(2, 2, 1, 1)$ | $9$ | $-3$ | $1$ | $-3$ | $0$ | $0$ | $0$ | $1$ | $1$ | $-1$ | $0$ |
| $(2, 1^4)$ | $5$ | $-3$ | $1$ | $1$ | $2$ | $0$ | $-1$ | $-1$ | $-1$ | $0$ | $1$ |
| $(1^6)$ | $1$ | $-1$ | $1$ | $-1$ | $1$ | $-1$ | $1$ | $-1$ | $1$ | $1$ | $-1$ |

The odd classes are the columns $2$, $2^3$, $3\,2$, $4$ and $6$. Only the row of $(3, 2, 1)$ is $0$ in all of them, and $(3, 2, 1)$ is the only self-conjugate partition of $6$. The squares of the degrees add up to $1 + 25 + 81 + 100 + 25 + 256 + 100 + 25 + 81 + 25 + 1 = 720$.
:::

::: solution exr:symr-row-column-sort
Say that a number has level $j$ when it is in row $j$ of $t$. By the hypothesis, each column of $s$ holds at most one number of each level. Change $s$ inside each column, step by step for $i = 1, 2, \dots$. At step $i$, move the number of level $i$ in each column, if there is one, to the highest place below the numbers of the levels $1, \dots, i - 1$. This keeps the set of numbers in each column, so the hypothesis still holds.

After step $i$, the column holds the numbers of the levels $1, \dots, i$ in its top places, and there are at most $i$ of them. So they lie in the first $i$ rows of the new filling. All the $\lambda_1 + \dots + \lambda_i$ numbers of the first $i$ rows of $t$ now lie in the first $i$ rows of a filling of $\mu$, which have $\mu_1 + \dots + \mu_i$ places. So $\mu_1 + \dots + \mu_i \ge \lambda_1 + \dots + \lambda_i$ for each $i$, and $\mu \trianglerighteq \lambda$.
:::

::: solution exr:symr-unique-orbits
Since $\varepsilon\operatorname{Ind}_{S_{\lambda'}}1 = \operatorname{Ind}_{S_{\lambda'}}\operatorname{Res}\varepsilon$, reciprocity gives $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = \langle \operatorname{Res}_{S_{\lambda'}}\xi^\lambda, \varepsilon \rangle$. The character $\operatorname{Res}_{S_{\lambda'}}\xi^\lambda$ is the permutation character of $S_{\lambda'}$ on the tabloids of shape $\lambda$. It is the sum of $\operatorname{Ind}_K^{S_{\lambda'}}1$ over the orbits, where $K$ is the stabilizer of a tabloid in the orbit. By reciprocity, $\langle \operatorname{Ind}_K 1, \varepsilon \rangle = \langle 1, \operatorname{Res}_K\varepsilon \rangle_K$, which is $1$ when $\varepsilon$ is trivial on $K$ and $0$ if not.

Take a filling $s$ of $\lambda$, and let $S_{\lambda'}$ be the group of the permutations that map each column of $s$ onto itself. The column lengths are $\lambda'_1, \lambda'_2, \dots$, so this group is conjugate to the Young subgroup $S_{\lambda'}$, and inducing from either gives the same character. The stabilizer of a tabloid $\{t\}$ in it is the group of the permutations that map each set (row $i$ of $t$) $\cap$ (column $j$ of $s$) onto itself. If one of these sets has two numbers, $K$ holds their transposition and $\varepsilon$ is not trivial on $K$. If not, $K = 1$. So the inner product is the number of orbits of the tabloids $\{t\}$ with no two numbers of a row of $t$ in one column of $s$.

By part 2 of @lem:symr-row-column, row $i$ of such a $t$ has one number in each of the columns $1, \dots, \lambda_i$ of $s$. So $\{t\}$ gives, for each column $j$, a bijection between the numbers of column $j$ and the rows $i$ with $\lambda_i \ge j$. The column group acts on these bijections freely and with one orbit. One element of this orbit is the tabloid of $s$ itself. So there is exactly one orbit, and $\langle \xi^\lambda, \varepsilon\xi^{\lambda'} \rangle = 1$.
:::

::: solution exr:symr-split-direct
Let $\chi = \chi^\lambda$. The function $\frac{1}{2}(1 + \varepsilon)$ is $1$ on $A_n$ and $0$ outside, so
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_{A_n} = \frac{2}{n!}\sum_{\sigma \in S_n}\frac{1 + \varepsilon(\sigma)}{2}|\chi(\sigma)|^2 = \langle \chi, \chi \rangle + \langle \chi, \varepsilon\chi \rangle = 1 + \langle \chi, \varepsilon\chi \rangle . $$
Here $\varepsilon\chi = \chi^{\lambda'}$ is irreducible by @prop:symr-conjugate. If $\lambda' \ne \lambda$, then $\langle \chi, \varepsilon\chi \rangle = 0$, so $\operatorname{Res}\chi$ has norm $1$ and is irreducible. It equals $\operatorname{Res}\chi^{\lambda'}$, since $\varepsilon = 1$ on $A_n$. This is part 1.

If $\lambda' = \lambda$, then $\operatorname{Res}\chi$ has norm $2$, so $\operatorname{Res}\chi = \theta_1 + \theta_2$ with distinct irreducible characters $\theta_1, \theta_2$ of $A_n$. Let $\tau = (1\ 2)$, and ${}^\tau\theta(a) = \theta(\tau^{-1}a\tau)$. For $a \in A_n$, the formula for the induced character gives $(\operatorname{Ind}\theta_1)(a) = \theta_1(a) + {}^\tau\theta_1(a)$, and $\operatorname{Ind}\theta_1 = 0$ outside $A_n$. By reciprocity, $\langle \operatorname{Ind}\theta_1, \chi \rangle = \langle \theta_1, \operatorname{Res}\chi \rangle = 1$. So $\operatorname{Ind}\theta_1 = \chi + \psi$ for a character $\psi$ or $\psi = 0$.

The character $\chi$ is a class function on $S_n$, so ${}^\tau\theta_1 + {}^\tau\theta_2 = \operatorname{Res}\chi = \theta_1 + \theta_2$, and ${}^\tau\theta_1$ is $\theta_1$ or $\theta_2$. Suppose ${}^\tau\theta_1 = \theta_1$. Then ${}^\tau\theta_2 = \theta_2$, and the restriction of $\operatorname{Ind}\theta_1$ is $2\theta_1$. But it also contains $\operatorname{Res}\chi = \theta_1 + \theta_2$, which is not possible. So ${}^\tau\theta_1 = \theta_2$. Then $\theta_1(1) = \theta_2(1) = \chi(1)/2$, and $\theta_1$ and $\theta_2$ are conjugate under $S_n$. This is part 2.
:::

::: solution exr:symr-s5-gram-schmidt
Use the class order of @sec:symr-tables. Counting the ways to put cycles into rows gives
$$ \xi^{(2, 2, 1)} = 30, 6, 2, 0, 0, 0, 0, \qquad \xi^{(2, 1^3)} = 60, 6, 0, 0, 0, 0, 0, \qquad \xi^{(1^5)} = 120, 0, 0, 0, 0, 0, 0 . $$
With the class sizes $1, 10, 15, 20, 20, 30, 24$, the inner products of $\xi^{(2, 2, 1)}$ with $\chi^{(5)}, \chi^{(4, 1)}, \chi^{(3, 2)}, \chi^{(3, 1, 1)}$ are $1, 2, 2, 1$. For example, $\langle \xi^{(2, 2, 1)}, \chi^{(4, 1)} \rangle = \frac{1}{120}(30 \cdot 4 + 10 \cdot 6 \cdot 2) = 2$. So
$$ \chi^{(2, 2, 1)} = \xi^{(2, 2, 1)} - 1 - 2\chi^{(4, 1)} - 2\chi^{(3, 2)} - \chi^{(3, 1, 1)} = 5, -1, 1, -1, -1, 1, 0 . $$
Next $\langle \xi^{(2, 1^3)}, \chi \rangle = \frac{1}{2}(\chi(1) + \chi((1\ 2)))$, which gives $1, 3, 3, 3, 2$ for the five rows so far. So
$$ \chi^{(2, 1^3)} = \xi^{(2, 1^3)} - 1 - 3\chi^{(4, 1)} - 3\chi^{(3, 2)} - 3\chi^{(3, 1, 1)} - 2\chi^{(2, 2, 1)} = 4, -2, 0, 1, 1, 0, -1 . $$
Last, $\langle \xi^{(1^5)}, \chi \rangle = \chi(1)$, which gives $1, 4, 5, 6, 5, 4$, and
$$ \chi^{(1^5)} = \xi^{(1^5)} - \sum_{\mu \ne (1^5)}\chi^\mu(1)\chi^\mu = 1, -1, 1, 1, -1, -1, 1 . $$
The sign $\varepsilon$ is $1, -1, 1, 1, -1, -1, 1$. So the three rows are $\varepsilon\chi^{(3, 2)}$, $\varepsilon\chi^{(4, 1)}$ and $\varepsilon$, as @prop:symr-conjugate says, since $(2, 2, 1) = (3, 2)'$, $(2, 1^3) = (4, 1)'$ and $(1^5) = (5)'$.
:::

::: solution exr:symr-frobenius-formula
1. Let $\alpha_i \ge 0$. The tabloids with the row sizes $\alpha_1, \dots, \alpha_k$ form a basis of a permutation module isomorphic to $M^\mu$: renumber the rows in the order of the sizes. Such a tabloid is fixed by $\sigma$ exactly when each cycle of $\sigma$ lies inside one row. So $\xi^\alpha(\sigma)$ is the number of ways to put each cycle into a row $i$, with the lengths in row $i$ adding up to $\alpha_i$. When the product $\prod_j (x_1^{\rho_j} + \dots + x_k^{\rho_j})$ is expanded, a choice of the term $x_i^{\rho_j}$ in factor $j$ puts cycle $j$ into row $i$. So the coefficient of $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$ counts the same assignments. When some $\alpha_i < 0$, both sides are $0$.
2. Let $w \ne 1$, and let $\alpha = \lambda + \delta - w(\delta)$ with all $\alpha_i \ge 0$. For each $r$,
$$ \alpha_1 + \dots + \alpha_r = \lambda_1 + \dots + \lambda_r + (\delta_1 + \dots + \delta_r) - (\delta_{w(1)} + \dots + \delta_{w(r)}) \ge \lambda_1 + \dots + \lambda_r , $$
since $\delta_1, \dots, \delta_r$ are the $r$ largest entries of $\delta$. The inequality is strict for some $r$, since $w$ does not map $\{1, \dots, r\}$ onto itself for all $r$. Let $\mu$ be $\alpha$ sorted. Sorting can only raise the sum of the first $r$ entries, so $\mu \trianglerighteq \lambda$ and $\mu \ne \lambda$. So $\omega_\lambda = \xi^\lambda + \sum_{\mu \triangleright \lambda} b_\mu\xi^\mu$ with integers $b_\mu$. By @prop:symr-triangular, $\xi^\lambda = \chi^\lambda$ plus characters $\chi^\nu$ with $\nu \triangleright \lambda$, and each $\xi^\mu$ with $\mu \triangleright \lambda$ is a sum of characters $\chi^\nu$ with $\nu \trianglerighteq \mu \triangleright \lambda$. This gives the form of $\omega_\lambda$.
3. Use the decompositions of @prop:symr-triangular for $S_4$ and of @exr:symr-s4-matrices. For $\lambda = (4)$, $\omega = \xi^{(4)} = \chi^{(4)}$. For $(3, 1)$ and $(2, 2)$, with $\delta = (1, 0)$, $\omega_{(3, 1)} = \xi^{(3, 1)} - \xi^{(4)} = \chi^{(3, 1)}$ and $\omega_{(2, 2)} = \xi^{(2, 2)} - \xi^{(3, 1)} = \chi^{(2, 2)}$. For $(2, 1, 1)$, with $\delta = (2, 1, 0)$, the four nonzero terms give $\omega = \xi^{(2, 1, 1)} - \xi^{(2, 2)} - \xi^{(3, 1)} + \xi^{(4)} = \chi^{(2, 1, 1)}$. For $(1^4)$, with $\delta = (3, 2, 1, 0)$, eight of the $24$ terms are nonzero, and they give
$$ \omega_{(1^4)} = \xi^{(1^4)} - 3\xi^{(2, 1, 1)} + \xi^{(2, 2)} + 2\xi^{(3, 1)} - \xi^{(4)} . $$
The coefficient of $\chi^{(4)}$ is $1 - 3 + 1 + 2 - 1 = 0$, of $\chi^{(3, 1)}$ it is $3 - 6 + 1 + 2 = 0$, of $\chi^{(2, 2)}$ it is $2 - 3 + 1 = 0$, and of $\chi^{(2, 1, 1)}$ it is $3 - 3 = 0$. So $\omega_{(1^4)} = \chi^{(1^4)}$.
:::

::: solution exr:symr-column-sums
1. A permutation $q$ maps each column of $t$ onto itself exactly when $\sigma q\sigma^{-1}$ maps each column of $\sigma t$ onto itself. Since $\varepsilon(\sigma q\sigma^{-1}) = \varepsilon(q)$ and $\sigma\{qt\} = \{(\sigma q\sigma^{-1})\sigma t\}$, the sum for $\sigma e_t$ is the sum for $e_{\sigma t}$.
2. Write a tabloid as its two rows, with a bar between them. The columns of $t_1$ are $\{1, 3\}$ and $\{2, 4\}$, and those of $t_2$ are $\{1, 2\}$ and $\{3, 4\}$. So
$$ e_1 = e_{t_1} = \{12|34\} - \{14|23\} - \{23|14\} + \{34|12\}, \qquad e_2 = e_{t_2} = \{13|24\} - \{14|23\} - \{23|14\} + \{24|13\} . $$
They are independent, since only $e_1$ has the tabloid $\{12|34\}$. If $q$ maps each column of $t$ onto itself, then $e_{qt} = \varepsilon(q)e_t$. By part 1, $(1\ 2)e_2 = e_{(1\ 2)t_2} = -e_2$, and in the same way $(3\ 4)e_2 = -e_2$. The filling $(1\ 2)t_1$ has the columns $\{2, 3\}$ and $\{1, 4\}$, and $e_{(1\ 2)t_1} = \{12|34\} - \{13|24\} - \{24|13\} + \{34|12\} = e_1 - e_2$. The same holds for $(3\ 4)t_1$. Last, $(2\ 3)t_1 = t_2$ and $(2\ 3)t_2 = t_1$. So the matrices are
$$ (1\ 2), (3\ 4) \mapsto \begin{pmatrix} 1 & 0 \\ -1 & -1 \end{pmatrix}, \qquad (2\ 3) \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
These three transpositions generate $S_4$, so the span of $e_1$ and $e_2$ is a submodule.
3. Let $A$ and $B$ be the matrices of $(1\ 2)$ and $(2\ 3)$. The traces at $1$ and $(1\ 2)$ are $2$ and $0$. The matrix of $(3\ 4)$ is also $A$, and $A^2 = I$, so $(1\ 2)(3\ 4)$ has the trace $2$. The products $AB$ and $ABA$ are the matrices of $(1\ 2)(2\ 3)$ and $(1\ 2)(2\ 3)(3\ 4)$, a $3$-cycle and a $4$-cycle. Their traces are $-1$ and $0$. So the character is $2, 0, 2, -1, 0$ on the classes of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4)$. This is $\chi^{(2, 2)}$, the character of degree $2$ of @sec:ctab-opening.
:::
