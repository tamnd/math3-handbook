---
title: Solutions
---

## Check yourself

::: answer chk:ptab-opening
1. A gets the votes 1, 2, 6, B gets 3, 5 and C gets 4. The tableau is $126|35|4$.
2. All three. If we take the last vote away from A, B or C, the numbers $(2, 2, 1)$, $(3, 1, 1)$ and $(3, 2, 0)$ remain, and each of them decreases weakly.
3. The hook lengths of $(2, 2, 2)$ are $4, 3$ and $3, 2$ and $2, 1$, with the product 144. So there are $720/144 = 5$ good orders.
:::

::: answer chk:ptab-lattice
1. The join is $(4, 3, 1)$ of size 8, and the meet is $(3, 1)$ of size 4. The sizes add up to $6 + 6 = 12$.
2. The chain is $\emptyset, (1), (2), (2, 1), (2, 2), (3, 2)$, and the ballot sequence is $1\,1\,2\,2\,1$.
3. Each chain from $\emptyset$ to $(3, 1)$ goes through $(1)$ at step 1. So the number is $f^{(3, 1)} = 3$.
:::

::: answer chk:ptab-skew
1. $(4, 2)/(2)$ has the cells $(1, 3), (1, 4), (2, 1), (2, 2)$, so it is a horizontal strip and not a vertical one. $(3, 3)/(2)$ has two cells in column 3 and three cells in row 2, so it is neither. $(3, 2, 1)/(2, 1)$ has the cells $(1, 3), (2, 2), (3, 1)$, so it is both.
2. The 1 in column 1 is tied to the 2 below it. Row 1 has two free 1 and one free 2. The 2 in row 2 is tied. The result has the rows $1\,1\,2\,2$ and $2\,3$.
3. The sequences $(0, 2, 1, 0, \dots)$ and $(2, 1, 0, 0, \dots)$ have the same terms in another order, so @thm:ptab-bender-knuth applies.
:::

::: answer chk:ptab-up-down
1. $DU(1^2) = D\big((2, 1) + (1^3)\big) = (2) + (1^2) + (1^2)$ and $UD(1^2) = U(1) = (2) + (1^2)$. The difference is $(1^2)$.
2. In $D\emptyset = 0$. For another start $\lambda$ the term $(U + D)^m D\lambda$ would stay.
3. $t_8 = t_7 + 7\, t_6 = 232 + 7 \cdot 76 = 764$.
:::

::: answer chk:ptab-hillman-grassl
1. The first column that is not 0 is $s = 1$. The path starts at $(2, 1)$, goes right to $(2, 2)$ and up to $(1, 2)$. We record $(1, 1)$, with the hook length 3. The filling is now 0, so $m(1, 1) = 1$ and all other numbers are 0.
2. The rows are $0\,0\,2$ and $0\,0$; $0\,0\,1$ and $0\,1$; $0\,0\,0$ and $1\,1$; $0\,0\,0$ and $0\,2$.
3. In the last paragraph, if $(t, j)$ is the start of the path. There the column to the left must be 0.
:::

::: answer chk:ptab-hook-formula
1. The hook lengths of $(4, 2)$ are $5, 4, 2, 1$ and $2, 1$, with the product 80, so $f^{(4, 2)} = 9$. Those of $(3, 3)$ are $4, 3, 2$ and $3, 2, 1$, with the product 144, so $f^{(3, 3)} = 5$.
2. A filling is a pair $a \leq b$. Those with $a < b$ give $S(q) = \frac{q}{(1 - q)(1 - q^2)}$, and those with $a = b$ give $R(q) = \frac{1}{1 - q^2}$. The sum is $\frac{q + (1 - q)}{(1 - q)(1 - q^2)}$.
3. The chance is $\frac{1}{3}$, by symmetry. It is the volume of $V_{(2, 1)}$.
:::

::: answer chk:ptab-skew-counting
1. The walk is $(3, 1), (2, 1), (2, 2), (1, 2), (1, 3)$, so $w = 3\,2\,5\,1\,4$.
2. The excited diagrams are $\{(1, 1)\}$ and $\{(2, 2)\}$, because $(3, 3)$ is not a cell. The hook lengths are $4, 3, 2$ and $3, 2, 1$, with the product 144. So $f^{(3, 3)/(1)} = 5! \left(\frac{4}{144} + \frac{2}{144}\right) = 5$.
3. No cell of $\lambda$ lies outside $\mu$, so no move is possible. The product over no cells is 1 and $N = 0$, so the formula says $f^{\lambda/\lambda} = 1$. The empty filling is the one tableau.
:::

::: answer chk:ptab-map
1. The tableaux have the columns $1, 2$ and $1, 3$ and $2, 3$. The sum is $x_1 x_2 + x_1 x_3 + x_2 x_3$, which is symmetric.
2. They are $132$, $213$, $231$ and $312$. There are $4 = 2^2$ of them, and $f^{(2, 1)} = 2$.
3. The elements of order 2 are $(2, 0)$, $(0, 1)$ and $(2, 1)$. Each generates one subgroup of order 2, so there are $3 = p + 1$.
:::

## Exercises

::: solution exr:ptab-partitions-five
The partitions are $(5)$, $(4, 1)$, $(3, 2)$, $(3, 1^2)$, $(2^2, 1)$, $(2, 1^3)$ and $(1^5)$. Conjugation exchanges $(5)$ and $(1^5)$, $(4, 1)$ and $(2, 1^3)$, and $(3, 2)$ and $(2^2, 1)$. The partition $(3, 1^2)$ is its own conjugate.
:::

::: solution exr:ptab-list-three-two
The tableaux and their ballot sequences are

$$ \begin{aligned} 123|45 &: 1\,1\,1\,2\,2, & \quad 124|35 &: 1\,1\,2\,1\,2, & \quad 125|34 &: 1\,1\,2\,2\,1, \\ 134|25 &: 1\,2\,1\,1\,2, & \quad 135|24 &: 1\,2\,1\,2\,1 . \end{aligned} $$

So $f^{(3, 2)} = 5$. The partition $(3, 2)$ covers $(2, 2)$ and $(3, 1)$, with $f^{(2, 2)} = 2$ and $f^{(3, 1)} = 3$, and $2 + 3 = 5$.
:::

::: solution exr:ptab-hooks-four-two-one
The conjugate is $(3, 2, 1, 1)$. The hook lengths are $6, 4, 2, 1$ in row 1, $3, 1$ in row 2 and $1$ in row 3. Their product is $48 \cdot 3 = 144$. So $f^{(4, 2, 1)} = 5040/144 = 35$.
:::

::: solution exr:ptab-weight-chain
The rows $1\,1\,2\,4$, $2\,3$ and $4$ increase weakly. The columns are $1, 2, 4$ and $1, 3$ and $2$ and $4$, and they increase strictly. The weight is $(2, 2, 1, 2)$. The chain is

$$ \emptyset \subseteq (2) \subseteq (3, 1) \subseteq (3, 2) \subseteq (4, 2, 1) . $$

The strips are $\{(1, 1), (1, 2)\}$, $\{(1, 3), (2, 1)\}$, $\{(2, 2)\}$ and $\{(1, 4), (3, 1)\}$. In each of them the cells lie in different columns.
:::

::: solution exr:ptab-du-three-one
Adding a cell gives $U(3, 1) = (4, 1) + (3, 2) + (3, 1, 1)$. So

$$ DU(3, 1) = \big((4) + (3, 1)\big) + \big((3, 1) + (2, 2)\big) + \big((3, 1) + (2, 1, 1)\big) . $$

Removing a cell gives $D(3, 1) = (2, 1) + (3)$. So

$$ UD(3, 1) = \big((3, 1) + (2, 2) + (2, 1, 1)\big) + \big((4) + (3, 1)\big) . $$

The first sum has $(3, 1)$ three times and the second twice. The other terms agree.
:::

::: solution exr:ptab-catalan
The hook lengths of $(n, n)$ are $n + 1, n, \dots, 2$ in row 1 and $n, n - 1, \dots, 1$ in row 2. Their products are $(n + 1)!$ and $n!$. So

$$ f^{(n, n)} = \frac{(2n)!}{(n + 1)!\, n!} = \frac{1}{n + 1} \binom{2n}{n} . $$

For the bijection, let step $k$ of the path go up if $k$ is in row 1 of the tableau, and down if $k$ is in row 2. By part 3 of @prop:ptab-chains the tableaux correspond to the ballot sequences with $n$ letters 1 and $n$ letters 2. The ballot condition says that no beginning of the path has more steps down than up. That is the condition on a Dyck path.
:::

::: solution exr:ptab-two-rows
By @lem:ptab-strips with single cells, $f^{\lambda/\mu}$ is the number of saturated chains from $(c, d)$ to $(a, b)$. Such a chain is a path in the plane with $N$ steps from the point $(c, d)$ to $(a, b)$, where each step adds 1 to one coordinate and all points $(x, y)$ satisfy $x \geq y$.

Without the condition there are $\binom{N}{a - c}$ paths, by the choice of the steps in the direction $x$. A path that breaks the condition meets the line $y = x + 1$. Reflect the part of the path before the first meeting point in this line. The reflection sends $(x, y)$ to $(y - 1, x + 1)$, so the new path starts at $(d - 1, c + 1)$ and ends at $(a, b)$. Conversely, a path from $(d - 1, c + 1)$ to $(a, b)$ starts on or above the line, since $c + 1 \geq d = (d - 1) + 1$, and ends below it, since $a \geq b$. So it meets the line, and the reflection of its first part gives a bad path back. The number of bad paths is the number of all paths from $(d - 1, c + 1)$ to $(a, b)$. These have $N$ steps, and $a - d + 1$ of them go in the direction $x$. So there are $\binom{N}{a - d + 1}$ bad paths. If $a - d + 1 > N$, that is $b < c + 1$, there are none.
:::

::: solution exr:ptab-distributive

1. Meet and join are the intersection and the union of sets of cells. A cell lies in the left side if and only if it lies in $\lambda$ and in at least one of $\mu$ and $\nu$. The same holds for the right side.
2. The partitions that $\lambda$ covers arise by taking a corner away. So their number is the number of corners. By the proof of @prop:ptab-commutation this is the number of different values among the nonzero parts of $\lambda$. It is 1 if and only if all nonzero parts are equal and there is at least one. Then the diagram is a rectangle.
:::

::: solution exr:ptab-inverse-hg
In the order of the proof, the recorded cells are $(1, 1)$, $(2, 2)$, $(1, 3)$, $(1, 3)$. We go through this list from the end and add 1 along the reverse path each time.

1. For $(1, 3)$ the reverse path is the cell $(1, 3)$. After two such steps the rows are $0\,0\,2$ and $0\,0$.
2. For $(2, 2)$ the reverse path is the cell $(2, 2)$. The rows are $0\,0\,2$ and $0\,1$.
3. For $(1, 1)$ the reverse path starts at $(1, 3)$ and goes left to $(1, 2)$. The entry 1 below differs from 0, so it goes left to $(1, 1)$. The entry 0 below is equal, so it goes down to $(2, 1)$ and stops. The rows are $1\,1\,3$ and $1\,1$.

The size is $7 = 4 + 1 + 1 + 1$. To check, the path in the last filling starts at $(2, 1)$ and goes up to the equal entry in $(1, 1)$. Then it goes right to $(1, 2)$ and to $(1, 3)$. It has 4 cells and records $(1, 1)$. Then $(2, 2)$ is recorded, and $(1, 3)$ twice.
:::

::: solution exr:ptab-small-walks

1. After the first step each walk is at $(1)$. The three walks are $\emptyset, (1), \emptyset, (1), \emptyset$, then $\emptyset, (1), (2), (1), \emptyset$ and $\emptyset, (1), (1^2), (1), \emptyset$.
2. The walks of length 3 from $\emptyset$ end at $(3)$, $(2, 1)$, $(1^3)$ or $(1)$. There is one to $(3)$, there are two to $(2, 1)$, and there is one to $(1^3)$. To $(1)$ there are three, since after two steps the walk is at $\emptyset$, $(2)$ or $(1^2)$, and there is one walk to each. A closed walk of length 6 consists of a walk of length 3 and the reverse of another one with the same end. So there are $1 + 4 + 1 + 9 = 15 = 1 \cdot 3 \cdot 5$ closed walks.
:::

::: solution exr:ptab-involution-compute
The recursion gives $1, 1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496$ for $n = 0, \dots, 10$. For $n = 11, \dots, 20$ it gives

$$ \begin{aligned} & 35696, \quad 140152, \quad 568504, \quad 2390480, \quad 10349536, \\ & 46206736, \quad 211799312, \quad 997313824, \quad 4809701440, \quad 23758664096 . \end{aligned} $$

The functions `Involutions` and `HookCount` of `examples/D6/tableaux` compute both ways, and the test compares them for all $n \leq 20$. For $n = 20$ the second way needs all $p(20) = 627$ partitions of 20.
:::

::: solution exr:ptab-hook-sum
By @eq:ptab-hook the sum of the hook lengths is the sum of three terms. The numbers $\lambda_i - j$ for $j = 1, \dots, \lambda_i$ are $0, 1, \dots, \lambda_i - 1$, with the sum $\binom{\lambda_i}{2}$. In column $j$ of $\lambda'$ the numbers $i - 1$ for the rows $i = 1, \dots, \lambda_j$ also have the sum $\binom{\lambda_j}{2}$. Summed over all columns of $\lambda'$ this is $n(\lambda')$, because $n(\lambda')$ is the sum of the number $i - 1$ over all cells $(i, j)$ of $\lambda'$. So $\sum_{c}(\lambda_i - j) = n(\lambda')$. By reflection $\sum_c (\lambda'_j - i) = n(\lambda)$. The third term 1 gives $\lvert \lambda \rvert$.
:::

::: solution exr:ptab-square-rpp
Let $x$ be the entry in $(1, 1)$, let $x + u$ and $x + v$ be the entries in $(1, 2)$ and $(2, 1)$, and let $x + \max(u, v) + w$ be the entry in $(2, 2)$. The numbers $x, u, v, w \geq 0$ are free, and the size is $4x + u + v + \max(u, v) + w$.

Sum over $u$ and $v$ first. Let $k = \min(u, v)$ and let $i = \lvert u - v \rvert$. Then $u + v + \max(u, v) = 3k + 2i$. For $i = 0$ there is one pair $(u, v)$, and for $i \geq 1$ there are two. So the sum over $u$ and $v$ is

$$ \frac{1}{1 - q^3} \left( 1 + \frac{2q^2}{1 - q^2} \right) = \frac{1 + q^2}{(1 - q^2)(1 - q^3)} . $$

The sums over $x$ and $w$ give the factors $\frac{1}{1 - q^4}$ and $\frac{1}{1 - q}$. Since $1 - q^4 = (1 - q^2)(1 + q^2)$, the product is $\frac{1}{(1 - q)(1 - q^2)^2(1 - q^3)}$.
:::

::: solution exr:ptab-lean-conjugate
Mathlib has these facts under the names `YoungDiagram.card_transpose`, `YoungDiagram.transpose_transpose` and `YoungDiagram.transpose_le_iff`. The proofs below use only the description of the cells of the conjugate. The cell $(i, j)$ lies in the conjugate of $\mu$ if and only if $(j, i)$ lies in $\mu$.

```lean
example (μ : YoungDiagram) : μ.transpose.card = μ.card :=
  Finset.card_map _

example (μ : YoungDiagram) : μ.transpose.transpose = μ := by
  ext ⟨i, j⟩
  simp only [YoungDiagram.mem_cells, YoungDiagram.mem_transpose, Prod.swap_swap]

example (μ ν : YoungDiagram) : μ.transpose ≤ ν.transpose ↔ μ ≤ ν := by
  constructor
  · intro h c hc
    have hc' : c.swap ∈ μ.transpose := by simpa using hc
    have hν : c.swap ∈ ν.transpose := h hc'
    simpa using hν
  · intro h c hc
    exact YoungDiagram.mem_transpose.mpr (h (YoungDiagram.mem_transpose.mp hc))
```

The first proof uses that the cells of the conjugate are the image of the cells of $\mu$ under an injective map. The other two turn each claim into a claim about single cells.
:::

::: solution exr:ptab-walks-any-end
Let $c_n(\lambda)$ be the coefficient of $\lambda$ in $(U + D)^n \emptyset$. The formula $D(U + D)^n \emptyset = n (U + D)^{n-1} \emptyset$ from the proof of @prop:ptab-closed-walks gives for $n \geq 1$

$$ (U + D)^{n+1} \emptyset = U (U + D)^n \emptyset + n (U + D)^{n-1} \emptyset . $$

So $c_{n+1}(\lambda) = \sum_\mu c_n(\mu) + n\, c_{n-1}(\lambda)$, where $\mu$ runs over the partitions that $\lambda$ covers. We use induction on $n$. For $n = 0$ and $n = 1$ the sums are $\emptyset$ and $(1)$, as claimed. Let $k = \lvert \lambda \rvert$. If $n + 1 - k$ is odd or negative, all terms are 0. Otherwise the claim for $n$ and $n - 1$ and @eq:ptab-recurrence give for $1 \leq k \leq n - 1$

$$ c_{n+1}(\lambda) = \binom{n}{k-1} (n - k)!!\, f^\lambda + n \binom{n-1}{k} (n - k - 2)!!\, f^\lambda . $$

Now $n \binom{n-1}{k} = (n - k) \binom{n}{k}$ and $(n - k)(n - k - 2)!! = (n - k)!!$. So

$$ c_{n+1}(\lambda) = \left( \binom{n}{k-1} + \binom{n}{k} \right) (n - k)!!\, f^\lambda = \binom{n+1}{k} (n - k)!!\, f^\lambda . $$

For $k = 0$ the first term is missing, and the second is $n\,(n - 2)!! = n!!$. For $k = n + 1$ only the first term is there, with $\binom{n}{n} (-1)!! f^\lambda = f^\lambda$. Both agree with the claim.

The coefficient $c_n(\lambda)$ is the number of walks of length $n$ from $\emptyset$ to $\lambda$. The formula looks like a choice of $k$ of the $n$ steps, a chain to $\lambda$, and a pairing of the other $n - k$ steps.
:::

::: solution exr:ptab-two-row-count
The shapes are $(n - b, b)$ with $0 \leq b \leq \lfloor n/2 \rfloor$. The formula of @exr:ptab-two-rows with $c = d = 0$ gives $f^{(n - b, b)} = \binom{n}{n - b} - \binom{n}{n - b + 1} = \binom{n}{b} - \binom{n}{b - 1}$. The sum over $b$ telescopes, and $\binom{n}{\lfloor n/2 \rfloor}$ remains.

By part 3 of @prop:ptab-chains the number counts the words of length $n$ in the letters 1 and 2 in which no beginning has more letters 2 than letters 1. If 1 is a step up and 2 a step down, these are the paths with $n$ steps that start at height 0 and never go below 0. They may end at any height.
:::

::: solution exr:ptab-naruse-strip
A step of a path raises $j - i$ by 1. So a path has one cell on each diagonal $j - i = d$ for $d$ from $1 - \ell$ to $\lambda_1 - 1$. That makes $N = \lambda_1 + \ell - 1$ cells. The rim has the last cell of $\lambda$ on each of these diagonals, so it also has $N$ cells.

*Part 1.* Let $D$ be a set of cells such that $\lambda \setminus D$ is a path, and make an excited move from $(i, j)$ to $(i + 1, j + 1)$. The cells $(i + 1, j)$, $(i + 1, j + 1)$, $(i, j + 1)$ lie on neighbor diagonals, so they follow each other on the path. The move replaces the middle one by $(i, j)$, and the result is again a path.

Conversely, let $A$ be a path that is not contained in the rim. Call a cell $(a, b)$ of $A$ inner if $(a + 1, b + 1) \in \lambda$. The first and the last cell of $A$ are not inner. Let $(a, b)$ be inner. If the path leaves it upward, then $(a - 1, b)$ is also inner, because $(a, b + 1) \in \lambda$. If the path comes to it from the left, then $(a, b - 1)$ is also inner, because $(a + 1, b) \in \lambda$. So start at an inner cell and go forward along the path until it leaves an inner cell to the right. Then go backward until the path comes to an inner cell from below. All cells on this way back are left to the right. The cell $(i, j)$ that we reach is inner, and the path goes from $(i + 1, j)$ to $(i, j)$ and to $(i, j + 1)$. The cell $(i + 1, j + 1)$ is in $\lambda$ and not on the path. Replace $(i, j)$ by $(i + 1, j + 1)$. This gives a path $A'$, and $\lambda \setminus A$ arises from $\lambda \setminus A'$ by the excited move from $(i, j)$ to $(i + 1, j + 1)$.

Repeat this. The sum of $i + j$ over the cells grows, so we stop at a path that is contained in the rim. Both have $N$ cells, so it is the rim. There is at least one path, namely up column 1 and then along row 1. So the rim is a path, and it is $\lambda \setminus \mu$. Hence each path $A$ is $\lambda \setminus D$ for an excited diagram $D$, and by the first paragraph the complement of each excited diagram is a path.

*Part 2.* By @eq:ptab-hook we can write $h(i, j) = x_i + y_j$ with $x_i = \lambda_i - i + 1$ and $y_j = \lambda'_j - j$. Let the valleys in the order of the path be $(i_1, j_1), \dots, (i_r, j_r)$. Before the first valley the path only goes up, so $j_1 = 1$. After the last one it only goes right, so $i_r = 1$. Between two valleys there is one peak, and it is the cell $(i_k, j_{k+1})$. So the sum over the valleys minus the sum over the peaks is

$$ \sum_{k=1}^r (x_{i_k} + y_{j_k}) - \sum_{k=1}^{r-1} (x_{i_k} + y_{j_{k+1}}) = x_{i_r} + y_{j_1} = x_1 + y_1 = h(1, 1) . $$

And $h(1, 1) = \lambda_1 + \ell - 1 = N$.

*Part 3.* Write $F(A \setminus p)$ for the product of $\frac{1}{h(c)}$ over the cells $c \neq p$ of $A$. By part 2

$$ N\, G(\lambda) = \sum_A \sum_{p \text{ valley of } A} F(A \setminus p) - \sum_A \sum_{p \text{ peak of } A} F(A \setminus p) . $$

If $(i + 1, j + 1)$ is a peak of $A$, replace it by $(i, j)$. This gives a path $A'$ with the valley $(i, j)$, and the remaining cells are the same. The valley is inner. Conversely, each inner valley of a path becomes a peak in this way. So the peaks cancel all inner valleys. The valleys that are not inner lie in the rim, and they remain.

Let $p = (i, j)$ be such a valley of $A$. The cells of $A$ before $p$ lie in the rows below row $i$, and the cells after $p$ lie in the columns to the right of column $j$. Let $B$ be the partition that consists of the rows of $\lambda$ below row $i$, and let $C$ be the partition that consists of the columns of $\lambda$ to the right of column $j$. If $p$ is not the first cell of $A$, then $(i + 1, j) \in \lambda$ and $(i + 1, j + 1) \notin \lambda$, so $\lambda_{i+1} = j$. The cells before $p$ form a path of $B$ from its cell in the lower left corner to the end $(i + 1, j)$ of its first row. If $p$ is the first cell, then $i = \ell$ and $B$ is empty. In the same way, the cells after $p$ form a path of $C$, and $C$ is empty if $p$ is the last cell. Conversely, a path of $B$, the cell $p$ and a path of $C$ together form a path of $\lambda$ with the valley $p$. The hook of a cell in $B$ or in $C$ is the same as in $\lambda$. The possible cells $p$ are the valleys of the rim itself, since the neighbors $(i + 1, j)$ and $(i, j + 1)$ of $p$ on the path also lie in the rim. So

$$ N\, G(\lambda) = \sum_{p \text{ valley of the rim}} G(B_p)\, G(C_p) . $$

*Part 4.* Let $g(\lambda) = \frac{1}{N!} f^{\lambda/\mu}$, with $g(\emptyset) = 1$. In a filling of the rim the conditions are conditions on neighbors on the path: a step up goes to a smaller entry and a step to the right goes to a larger one. In a standard tableau the entry 1 stands in a valley $p$ of the rim. The other cells form the rims of $B_p$ and $C_p$. There is no condition between the two parts, so we choose which $\lvert A \cap B_p \rvert$ of the other $N - 1$ numbers go to $B_p$. This gives

$$ f^{\lambda/\mu} = \sum_p \frac{(N - 1)!}{N_B!\, N_C!} f_B f_C , $$

where $N_B$ and $N_C$ are the sizes of the rims of $B_p$ and $C_p$, and $f_B$ and $f_C$ are the numbers of their standard tableaux. Divide by $(N - 1)!$: we get $N\, g(\lambda) = \sum_p g(B_p)\, g(C_p)$. This is the recursion of part 3 with the same start. The rims of $B_p$ and $C_p$ are smaller, so induction on $N$ gives $g = G$. Hence

$$ f^{\lambda/\mu} = N!\, G(\lambda) = N! \sum_D \prod_{c \in \lambda \setminus D} \frac{1}{h(c)} . $$
:::
