---
title: Solutions
---

## Check yourself

::: answer chk:ytab-opening
1. The first column holds $1$ and two more numbers, and the tableaux are $12|34|5$, $12|35|4$, $13|24|5$, $13|25|4$ and $14|25|3$. There are $5$ of them.
2. The rows are $\{1, 3\}$ and $\{2, 4\}$, so $R_t = \{1, (1\ 3), (2\ 4), (1\ 3)(2\ 4)\}$. The columns are $\{1, 2\}$ and $\{3, 4\}$, so $C_t = \{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$.
3. The reflection sends column $j$ of $t$ to row $j$ of $t'$, with the same numbers. So the permutations that keep each column of $t$ are those that keep each row of $t'$.
:::

::: answer chk:ytab-specht
1. Here $C_t = \{1, (1\ 2)\}$, and $(1\ 2)t = 23|1$. So $e_t = \{13|2\} - \{23|1\}$.
2. If $\{qt\} = \{q't\}$ for $q, q' \in C_t$, then $q^{-1}q' \in R_t \cap C_t = 1$. So $e_t$ has $|C_t|$ tabloids. The columns of $(3, 2)$ have the lengths $2, 2, 1$, which gives $2! \cdot 2! = 4$. For $(2, 2, 1)$ the lengths are $3, 2$, which gives $3! \cdot 2! = 12$.
3. We have $e_{12|3} = \{12|3\} - \{23|1\}$, $e_{23|1} = \{23|1\} - \{13|2\}$ and $e_{31|2} = \{13|2\} - \{12|3\}$. The sum is $0$.
:::

::: answer chk:ytab-submodule
1. Here $\kappa_t = 1 - (1\ 3)$, and $(1\ 3)$ fixes $\{13|2\}$. So $\kappa_t\{s\} = \{13|2\} - \{13|2\} = 0$. The numbers $1$ and $3$ lie in a row of $s$ and in a column of $t$, as part 1 predicts.
2. A submodule of $M^{(2, 2)}$ isomorphic to $S^{(2, 1, 1)}$ gives a nonzero homomorphism $S^{(2, 1, 1)} \to M^{(2, 2)}$. Then $(2, 1, 1) \trianglerighteq (2, 2)$. But the partial sums are $2, 3$ against $2, 4$, so this fails.
3. $M^{(n - 1, 1)} = \mathbb{C}^n$, and $S^{(n - 1, 1)}$ is the space of vectors with coordinate sum $0$. Its orthogonal complement is the line of $(1, 1, \dots, 1)$.
:::

::: answer chk:ytab-basis
1. The numbers $m_{1k}$ for $k = 1, 2, 3, 4$ are $1, 1, 2, 2$ for $\{13|24\}$, $1, 1, 1, 2$ for $\{14|23\}$, and $0, 1, 2, 2$ for $\{23|14\}$. So $\{13|24\} \trianglerighteq \{14|23\}$. The tabloids $\{14|23\}$ and $\{23|14\}$ are not comparable, since $1 > 0$ at $k = 1$ and $1 < 2$ at $k = 3$.
2. The column of $21|3$ is $\{2, 3\}$, so $e_{21|3} = \{12|3\} - \{13|2\}$. Since $e_{12|3} = \{12|3\} - \{23|1\}$ and $e_{13|2} = \{13|2\} - \{23|1\}$, we get $e_{21|3} = e_{12|3} - e_{13|2}$.
3. The product is $\begin{pmatrix} 0 & 1 \\ -1 & -1 \end{pmatrix}$, the matrix of $(1\ 2)(2\ 3) = (1\ 2\ 3)$. Its trace is $-1$, and $\chi^{(2, 1)}$ at a $3$-cycle is $-1$.
:::

::: answer chk:ytab-rules
1. The corners of $(3, 2)$ lie in the rows $1$ and $2$. Removing them leaves $(2, 2)$ and $(3, 1)$. So the restriction is $\chi^{(2, 2)} + \chi^{(3, 1)}$, with the degrees $5 = 2 + 3$.
2. The two $1$s start the first row. The fillings are $112|23$ and $113|22$, so $K_{(3, 2)(2, 2, 1)} = 2$.
3. $K_{\lambda(2, 2)} \ne 0$ needs $\lambda \trianglerighteq (2, 2)$, so $\lambda = (4), (3, 1), (2, 2)$. The fillings $1122$, $112|2$ and $11|22$ give $\xi^{(2, 2)} = \chi^{(4)} + \chi^{(3, 1)} + \chi^{(2, 2)}$.
:::

::: answer chk:ytab-hooks
1. The hook lengths are $4, 2$ in the first row, $3, 1$ in the second and $1$ in the third. So $f^{(2, 2, 1)} = 120/24 = 5$.
2. The box $(1, 1)$ has the hook length $n$, the other boxes of the first row have $n - 2, n - 3, \dots, 1$, and the box $(2, 1)$ has $1$. So $f^{(n - 1, 1)} = n!/(n \cdot (n - 2)!) = n - 1$.
3. The hook of $(1, 1)$ has $7$ boxes, so the walk moves to each of the other $6$ with the probability $1/6$.
:::

::: answer chk:ytab-mn
1. The only one is the second row, which leaves $(3)$, with the height $0$. The boxes $(1, 3)$ and $(2, 2)$ are not adjacent, and the other pairs do not leave a diagram.
2. By 1, $\chi^{(3, 2)}$ at $(2, 2, 1)$ equals $\chi^{(3)}$ at $(2, 1)$, which is $1$.
3. $(2, 1, 1) = (4 - 2, 1^2)$, so $\chi^{(2, 1, 1)}$ is $(-1)^2 = 1$ at a $4$-cycle. $(2, 2)$ is not a hook, so $\chi^{(2, 2)}$ is $0$ there.
:::

## Exercises

::: solution exr:ytab-small-shapes
For $(2, 2)$ the tableaux are $12|34$ and $13|24$. For $(3, 1, 1)$ the first column is $1, a, b$ with $2 \le a < b \le 5$, and the other numbers fill the first row: $123|4|5$, $124|3|5$, $125|3|4$, $134|2|5$, $135|2|4$ and $145|2|3$. The hook lengths are $3, 2, 2, 1$ and $5, 2, 1, 2, 1$, so the formula gives $24/12 = 2$ and $120/20 = 6$.
:::

::: solution exr:ytab-hook-lengths
For $(3, 3)$ the hook lengths are $4, 3, 2$ and $3, 2, 1$, with the product $144$, so $f^{(3, 3)} = 720/144 = 5$. For $(4, 2, 1)$ they are $6, 4, 2, 1$, then $3, 1$, then $1$, with the product $144$, so $f^{(4, 2, 1)} = 5040/144 = 35$.
:::

::: solution exr:ytab-polytabloid-21
The column of $t = 31|2$ is $\{3, 2\}$, and $(2\ 3)t = 21|3$. So $e_t = \{13|2\} - \{12|3\}$. With $e_{12|3} = \{12|3\} - \{23|1\}$ and $e_{13|2} = \{13|2\} - \{23|1\}$, this is $e_t = e_{13|2} - e_{12|3}$.
:::

::: solution exr:ytab-kostka-four
List the partitions as $(4), (3, 1), (2, 2), (2, 1, 1), (1^4)$. The rows of the matrix $(K_{\lambda\mu})$, for $\lambda$ in this order and $\mu$ in this order, are $1, 1, 1, 1, 1$; then $0, 1, 1, 2, 3$; then $0, 0, 1, 1, 2$; then $0, 0, 0, 1, 3$; then $0, 0, 0, 0, 1$. For example, $K_{(3, 1)(1^4)} = 3$ counts $123|4$, $124|3$ and $134|2$. Reading the columns, $\xi^{(3, 1)} = \chi^{(4)} + \chi^{(3, 1)}$, $\xi^{(2, 2)} = \chi^{(4)} + \chi^{(3, 1)} + \chi^{(2, 2)}$ and $\xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)}$, as in @sec:symr-tables. The last column gives the regular character $\chi^{(4)} + 3\chi^{(3, 1)} + 2\chi^{(2, 2)} + 3\chi^{(2, 1, 1)} + \chi^{(1^4)}$.
:::

::: solution exr:ytab-lean-transpose
```lean
import Mathlib.Combinatorics.Young.YoungDiagram

example (μ ν : YoungDiagram) (h : μ.transpose = ν.transpose) : μ = ν := by
  rw [← YoungDiagram.transpose_transpose μ, h, YoungDiagram.transpose_transpose]
```
The first rewrite turns the goal into `μ.transpose.transpose = ν`. The hypothesis turns it into `ν.transpose.transpose = ν`, and the lemma closes it.
:::

::: solution exr:ytab-n-cycle-mn
A border strip of size $n$ of $\lambda \vdash n$ is $\lambda/\emptyset$, the whole diagram. It is connected, so it is a border strip exactly when it has no $2 \times 2$ square, that is, when $\lambda_2 \le 1$ and $\lambda = (n - k, 1^k)$. It covers $k + 1$ rows, so its height is $k$. The rule with $\rho = (n)$ gives $\chi^\lambda(c) = (-1)^k\chi^\emptyset = (-1)^k$ for this $\lambda$, and the empty sum $0$ for the other $\lambda$.
:::

::: solution exr:ytab-sum-squares-lattice
For $\lambda \vdash n + 1$, reciprocity and the branching rule give $\langle \operatorname{Ind}\chi^\mu, \chi^\lambda \rangle = \langle \chi^\mu, \operatorname{Res}\chi^\lambda \rangle$, which is $1$ if $\lambda$ covers $\mu$ and $0$ otherwise. The degree of $\operatorname{Ind}\chi^\mu$ is $[S_{n + 1} : S_n]f^\mu = (n + 1)f^\mu$, so $\sum_{\lambda \text{ covers } \mu} f^\lambda = (n + 1)f^\mu$. Then
$$ \sum_{\lambda \vdash n + 1}(f^\lambda)^2 = \sum_\lambda f^\lambda\sum_{\lambda \text{ covers } \mu} f^\mu = \sum_{\mu \vdash n} f^\mu\sum_{\lambda \text{ covers } \mu} f^\lambda = (n + 1)\sum_\mu (f^\mu)^2 , $$
and induction from $(f^{(1)})^2 = 1$ gives $n!$.
:::

::: solution exr:ytab-standard-rep
A standard tableau of shape $(n - 1, 1)$ has the first column $1, k$ with $2 \le k \le n$, so $e_t = v_k - v_1 = b_k$ by @sec:ytab-specht. Let $c = (1\ 2\ \cdots\ n)$. Then $cv_k = v_{k + 1}$ with $v_{n + 1} = v_1$. So $cb_k = v_{k + 1} - v_2 = b_{k + 1} - b_2$ for $k < n$, and $cb_n = v_1 - v_2 = -b_2$. The column of $b_k$ has $-1$ in the row of $b_2$ and, for $k < n$, $1$ in the row of $b_{k + 1}$. The only diagonal entry that is not $0$ is the $-1$ at $b_2$. So the trace is $-1$, which is $\chi^{(n - 1, 1)}(c)$ by @prop:ytab-n-cycle with $k = 1$.
:::

::: solution exr:ytab-straighten
Let $t = 123|54$. Its second row has a descent in column $1$, so take $A = \{5\}$ and $B = \{2, 4\}$. The Garnir relation is $e_t = e_{(2\ 5)t} + e_{(4\ 5)t} = e_{153|24} + e_{123|45}$. Sorting the second column, $e_{153|24} = -e_{143|25}$. Now $143|25$ has the descent $4 > 3$ in its first row, at column $2$. Take $A = \{4, 5\}$ and $B = \{3\}$: $e_{143|25} = e_{134|25} + e_{145|23}$, and $e_{145|23} = -e_{135|24}$. Together,
$$ e_{123|54} = e_{123|45} - e_{134|25} + e_{135|24} . $$
:::

::: solution exr:ytab-conjugate
Reflecting a standard tableau of shape $\lambda$ in the diagonal gives a filling of $\lambda'$ whose rows are the old columns and whose columns are the old rows, so it is standard. Reflecting twice gives back the tableau, so this is a bijection. For the formula, the hook of $(i, j)$ in $\lambda$ reflects to the hook of $(j, i)$ in $\lambda'$, so the products of the hook lengths agree. By @prop:symr-conjugate, $\chi^{\lambda'}(1) = \varepsilon(1)\chi^\lambda(1) = \chi^\lambda(1)$, which is the same fact.
:::

::: solution exr:ytab-dominance-tabloids
1. The tabloid $\{t\}$ has the rows $\{1, 3\}$ and $\{2\}$, and $s = (2\ 3)t$ gives $\{s\}$ with the rows $\{1, 2\}$ and $\{3\}$. For $r = 1, 2, 3$, the first row holds $m_{1r}(t) = 1, 1, 2$ and $m_{1r}(s) = 1, 2, 2$ numbers at most $r$. Both tableaux have $m_{2r} = r$. So $m_{ir}(s) \ge m_{ir}(t)$ for all $i$ and $r$, with a strict inequality only at $i = 1$, $r = 2$. This is the case $a = 1$, $b = 2$ and $k \le r < l$ of the proof, so $\{s\} \triangleright \{t\}$.
2. Let $t$ have the rows $3\ 1$ and $2$. Its first column holds $3$ above $2$, so $t$ is not standard. Then $q = (2\ 3)$ lies in $C_t$, and $qt$ has the rows $2\ 1$ and $3$. So $\{t\}$ has the rows $\{1, 3\}$ and $\{2\}$, and $\{qt\}$ has the rows $\{1, 2\}$ and $\{3\}$. These are the tabloids of part 1, so $\{qt\} \triangleright \{t\}$. In the proof of the lemma, removing the inversions of $qt$ ends at the tableau with increasing columns, which is $t$ only when $t$ is standard.
:::

::: solution exr:ytab-hooks-ten
The test `TestHooks` in `examples/A8/young/young_test.go` lists the $42$ partitions of $10$ with `symmetric.Partitions(10)`, sums the squares of `Dim`, and compares with $10! = 3628800$. The largest value is $f^{(4, 3, 2, 1)} = 768$, and no other partition of $10$ attains it. The test checks only the sum of squares; the two largest values come from sorting the same list. The next value is $567$, at $(5, 3, 1, 1)$ and at its conjugate $(4, 2, 2, 1, 1)$.
:::

::: solution exr:ytab-submodule-field
Let $u = \{1|2\}$ and $w = \{2|1\}$, so $M^{(1, 1)} = \mathbb{F}_2u \oplus \mathbb{F}_2w$, and $(1\ 2)$ swaps $u$ and $w$.

1. For $t = 1|2$, $e_t = u - w = u + w$, and $S^{(1, 1)}$ is the line of $u + w$. Then $\langle u + w, u + w \rangle = 1 + 1 = 0$.
2. A submodule of dimension $1$ is spanned by a vector $au + bw$ fixed by $(1\ 2)$, so $a = b$, and the only such line is $S^{(1, 1)}$. So there is no complement.
3. Part 1 uses $S^\lambda \cap (S^\lambda)^\perp = 0$, and part 2 uses $M^\lambda = S^\lambda \oplus (S^\lambda)^\perp$. Both fail, since the form is not positive definite. Here $S^{(1, 1)}$ is still irreducible, but it is the trivial module, as is $S^{(2)}$.
:::

::: solution exr:ytab-branching-young
1. In a filling of $\lambda$ with content $(\mu, 1)$, the largest entry $l + 1$ occurs once. It ends its row, since the rows increase weakly, and it ends its column, since the columns increase strictly. So it lies in a corner, and removing it gives a filling of some $\nu$ covered by $\lambda$, with content $\mu$. This is a bijection.
2. The Young subgroup $S_{(\mu, 1)} = S_\mu \times S_1$ lies in $S_{n - 1}$. By @prop:indr-transitivity, $\operatorname{Ind}_{S_\mu \times 1}^{S_n}1 = \operatorname{Ind}_{S_{n - 1}}^{S_n}\operatorname{Ind}_{S_\mu}^{S_{n - 1}}1$.
3. By Young's rule and 1, $\sum_\nu K_{\nu\mu}\operatorname{Ind}\chi^\nu = \xi^{(\mu, 1)} = \sum_\nu K_{\nu\mu}\sum_{\lambda \text{ covers } \nu}\chi^\lambda$. The Kostka matrix of $S_{n - 1}$ is invertible, so $\operatorname{Ind}\chi^\nu = \sum_{\lambda \text{ covers } \nu}\chi^\lambda$. By reciprocity, $\langle \operatorname{Res}\chi^\lambda, \chi^\nu \rangle$ is $1$ if $\lambda$ covers $\nu$ and $0$ otherwise, which is @thm:ytab-branching for characters.
:::

::: solution exr:ytab-hook-frobenius
In row $i$, the hook lengths $h(i, c)$ decrease strictly in $c$, and $h(i, 1) = \lambda_i + k - i = l_i$. The numbers $l_i - l_j$ for $j > i$ are distinct and lie in $1, \dots, l_i$. Together there are $\lambda_i + (k - i) = l_i$ numbers. Suppose $h(i, c) = l_i - l_j$ with $j > i$. Then $\lambda'_c - j = c - 1 - \lambda_j$. If $\lambda_j \ge c$, the box $(j, c)$ lies in $\lambda$, so the left side is $\ge 0$ and the right side is $< 0$. If $\lambda_j < c$, the left side is $< 0$ and the right side is $\ge 0$. So the $l_i$ numbers are distinct, and they are $1, \dots, l_i$. The product of the hook lengths of row $i$ is $l_i!/\prod_{j > i}(l_i - l_j)$, and @thm:ytab-hook-length gives the formula.
:::

::: solution exr:ytab-basis-count
1. Let $\mu$ have $d$ distinct part sizes. The last row of each size ends in a removable box, so there are $d$ of them. A box can be added at the end of the first row of each size and below the last row, so there are $d + 1$ of them. The coefficient of $\mu$ in $DU\mu$ is the number of addable boxes, and in $UD\mu$ the number of removable boxes. For $\kappa \ne \mu$ of the same size, the coefficient in $DU\mu$ is the number of $\lambda$ that cover both. This is $1$ if $\kappa$ and $\mu$ differ in one box each way, and $0$ otherwise. The same holds for $UD\mu$, with $\mu \cap \kappa$ in the place of $\mu \cup \kappa$. So $DU - UD = 1$.
2. The coefficient of $\lambda$ in $U^n\emptyset$ counts the paths from $\emptyset$ to $\lambda$. By 1 and induction, $DU^m = U^mD + mU^{m - 1}$. Since $D\emptyset = 0$, $D^nU^n\emptyset = nD^{n - 1}U^{n - 1}\emptyset = \dots = n!\,\emptyset$.
3. With the partitions orthonormal, $D$ is the adjoint of $U$. So $\sum_\lambda (f^\lambda)^2 = \langle U^n\emptyset, U^n\emptyset \rangle = \langle D^nU^n\emptyset, \emptyset \rangle = n!$. Independence gives $\dim S^\lambda \ge f^\lambda$. By @thm:ytab-irreducible and @cor:chor-sum-squares, $\sum_\lambda (\dim S^\lambda)^2 = n! = \sum_\lambda (f^\lambda)^2$. So $\dim S^\lambda = f^\lambda$ for each $\lambda$, and the standard polytabloids span.
:::

::: solution exr:ytab-mn-proof
This follows [@sagan2001, Chapter 4].

1. Walk along the lower right edge of $\lambda$ from the bottom of the first column to the top of the last column, with $k$ upward and $\lambda_1$ rightward unit steps, numbered $0, 1, 2, \dots$. Before the upward step of row $i$ come $\lambda_i$ rightward steps and the $k - i$ upward steps of the lower rows, so it has the place $l_i$. A border strip of size $r$ is cut off by moving one upward step from the place $l$ to a free place $l - r$ and moving the rightward step there to $l$. The rows of the strip are the upward steps between the two places, plus the moved one, so the height counts the elements of $L$ strictly between $l - r$ and $l$.
2. By @exr:symr-frobenius-formula, $\chi^\lambda(\rho) = \sum_w \varepsilon(w)\xi^{\lambda + \delta - w(\delta)}(\rho)$, and $\xi^\alpha(\rho)$ is the coefficient of $x^\alpha$ in $P = \prod_m p_{\rho_m}$, where $p_r = x_1^r + \dots + x_k^r$. So $\chi^\lambda(\rho)$ is the coefficient of $x^{\lambda + \delta}$ in $\sum_w \varepsilon(w)x^{w(\delta)}P = \det(x_i^{k - j})P = \prod_{i < j}(x_i - x_j)P$, and $\lambda + \delta = (l_1, \dots, l_k)$.
3. Write $P = p_{\rho_1}P'$ and $F = \prod_{i < j}(x_i - x_j)P'$. The coefficient of $x^L$ in $p_{\rho_1}F$ is the sum over $i$ of the coefficient of $x^{L - \rho_1e_i}$ in $F$. The polynomial $F$ is alternating. So this coefficient is $0$ if $l_i - \rho_1 < 0$ or $l_i - \rho_1 \in L$, and otherwise it is $(-1)^m$ times the coefficient at the sorted exponent, where $m$ is the number of the $l_j$ passed. By 1, the sorted exponent belongs to $\lambda \setminus \gamma$, and $m = \operatorname{ht}(\gamma)$. By 2 for $n - \rho_1$, the coefficient is $\chi^{\lambda \setminus \gamma}(\rho_2, \dots)$.
:::

::: solution exr:ytab-jucys-murphy
This follows [@okounkovvershik1996].

1. For $\sigma \in S_{k - 1}$, $\sigma(i\ k)\sigma^{-1} = (\sigma(i)\ k)$, so $\sigma$ commutes with $X_k$. Since $X_j \in \mathbb{C}[S_{k - 1}]$ for $j < k$, the $X_k$ commute. Conjugation permutes the transpositions of $S_k$, so their sum $T_k$ is central.
2. With the inner product of @sec:ytab-submodule, the coefficient is $\langle \tau e_t, \{t\} \rangle = \langle e_t, \tau\{t\} \rangle$, the coefficient of $\tau\{t\}$ in $e_t$. If $\tau$ lies in $R_t$, then $\tau\{t\} = \{t\}$, with the coefficient $1$. If $\tau$ lies in $C_t$, the coefficient is $\varepsilon(\tau) = -1$. Otherwise $\tau = (a\ b)$ with $a$ in the box $(i, j)$ and $b$ in the box $(i', j')$, $i \ne i'$ and $j \ne j'$. Each row of a tabloid $\{qt\}$ of $e_t$ holds one number from each of the columns of $t$ that meet it. Row $i$ of $\tau\{t\}$ holds no number from column $j$, which meets row $i$, so the coefficient is $0$. Since $T_n$ commutes with every $\sigma \in S_n$, it is an intertwining map of the irreducible module $S^\lambda$, so it acts by a scalar by Schur's lemma (A6, @prop:ssm-schur-closed). This scalar is which is the coefficient of $\{t\}$ in $T_ne_t$. This is the number of pairs in a row minus the number of pairs in a column, $\sum_i\binom{\lambda_i}{2} - \sum_j\binom{\lambda'_j}{2} = \sum_{(i, j)}(j - i)$.
3. Let $\lambda^{(k)}$ be the shape of the numbers $\le k$ in $t$. The line of $t$ lies in a submodule for $S_k$ isomorphic to $S^{\lambda^{(k)}}$, and in one for $S_{k - 1}$ isomorphic to $S^{\lambda^{(k - 1)}}$. By 2, $T_k$ and $T_{k - 1}$ act on it by the content sums of these shapes. So $X_k = T_k - T_{k - 1}$ acts by the content of the box $\lambda^{(k)}/\lambda^{(k - 1)}$, the box of $k$.
:::
