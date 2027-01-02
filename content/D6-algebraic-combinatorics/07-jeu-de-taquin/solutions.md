---
title: Solutions
---

## Check yourself

::: answer chk:jdtq-opening
1. The rows from the bottom are $3\,4$, then $1$, then $2$. So the reading word is $3\,4\,1\,2$.
2. In $\cdot\,1 \mid 2$ the entry $1$ moves left, and we get $1 \mid 2 = P(2\,1)$. In $\cdot\,2 \mid 1$ the entry $1$ moves up, and we get $1\,2 = P(1\,2)$.
3. The only inner corner is $(1, 2)$, and the slide gives $\cdot\,1 \mid 1$. The slide into $(1, 1)$ meets a tie, and the lower $1$ moves up. The result is $1\,1$.
:::

::: answer chk:jdtq-slides
1. Into $(1, 2)$: the entry $2$ moves left, and we get $\cdot\,2 \mid \cdot\,3 \mid 1\,4$. Into $(2, 1)$: the entry $1$ moves up, then $4$ moves left, and we get $\cdot\,\cdot\,2 \mid 1\,3 \mid 4$.
2. From $(1, 3)$: the entries $2$ and then $1$ move right, and we get $\cdot\,1\,2 \mid 3$. From $(2, 2)$: the entry $3$ moves right, and the hole stops at $(2, 1)$. We get $\cdot\,1\,2 \mid \cdot\,3$.
3. Take $\cdot\,1 \mid \cdot$ of shape $(2, 1)/(1, 1)$, and $c = (2, 1)$. The hole has no neighbor to the right or below. So the slide moves nothing, and the result $\cdot\,1$ has the shape $(2)/(1)$.
:::

::: answer chk:jdtq-plactic
1. $P(3\,1\,2\,4) = 1\,2\,4 \mid 3$ and $P(1\,3\,4\,2) = 1\,2\,4 \mid 3$. The tableaux agree, so the words are equivalent by @thm:jdtq-plactic-classes.
2. $P(1\,3\,2\,2) = 1\,2\,2 \mid 3$, with the reading word $3\,1\,2\,2$.
3. The move (K1) with $x = 1$, $y = 2$ and $z = 3$ takes $1\,3\,2$ to $3\,1\,2$. So $1\,3\,2\,2 \equiv 3\,1\,2\,2$. The restrictions are $1\,3$ and $3\,1$. No move applies to a word of length $2$, so they are not equivalent.
:::

::: answer chk:jdtq-rectification
1. $\cdot\,1\,3 \mid 2$ rectifies to $1\,3 \mid 2 = P(2\,1\,3)$, and $\cdot\,2 \mid 1\,3$ rectifies to $1\,2 \mid 3 = P(1\,3\,2)$.
2. $T|_{> 1} = \cdot\,\cdot\,\cdot\,3 \mid \cdot\,2\,2 \mid \cdot\,4$, of shape $(4, 3, 2)/(3, 1, 1)$. Its reading word is $4\,2\,2\,3$, so it rectifies to $P(4\,2\,2\,3) = 2\,2\,3 \mid 4$.
3. The reading word is the row, and it increases weakly. Its insertion puts each letter at the end of row $1$. So $P$ of the word is the row.
:::

::: answer chk:jdtq-product
1. $1\,2 \cdot 1 = P(1\,2\,1) = 1\,1 \mid 2$, and $1 \cdot 1\,2 = P(1\,1\,2) = 1\,1\,2$.
2. $T \ast U = \cdot\,\cdot\,2 \mid \cdot\,\cdot\,3 \mid 1\,1 \mid 2$. Its reading word is $2\,1\,1\,3\,2$, and $T \cdot U = P(2\,1\,1\,3\,2) = 1\,1\,2 \mid 2\,3$.
3. Insertion keeps the letters, so $T \cdot U$ has $\lvert T \rvert + \lvert U \rvert$ cells. This is $0$ only if both sizes are $0$.
:::

::: answer chk:jdtq-ring
1. The products are $1 \cdot 1 = 1\,1$, $1 \cdot 2 = 1\,2$, $2 \cdot 1 = 1 \mid 2$ and $2 \cdot 2 = 2\,2$. The sum is $(1\,1 + 1\,2 + 2\,2) + 1 \mid 2 = S_{(2)} + S_{(1,1)}$.
2. The horizontal strips of one cell on $(1, 1)$ give $(2, 1)$ and $(1, 1, 1)$. So $S_{(1,1)} S_{(1)} = S_{(2,1)} + S_{(1,1,1)}$.
3. A tableau with entries at most $1$ has one row, since its columns strictly increase. So the tableaux are the rows $1 \cdots 1$, and the row with $a$ cells times the row with $b$ cells is the row with $a + b$ cells. This product is commutative. The only tableau of shape $(p)$ is the row with $p$ cells.
:::

::: answer chk:jdtq-evacuation
1. $P(1\,3\,2) = 1\,2 \mid 3$ and $P(2\,3\,1) = 1\,3 \mid 2$. The word $2\,3\,1$ is the reverse of $1\,3\,2$, and $1\,3 \mid 2$ is the transpose of $1\,2 \mid 3$.
2. By the word: $w = 1\,1\,2$ and $w^* = 2\,3\,3$, so $\operatorname{ev}_3(1\,1\,2) = 2\,3\,3$. By slides: $T_1 = 2$, so the cells $(1, 2)$ and $(1, 3)$ get $3$. Then $T_2 = \varnothing$, so $(1, 1)$ gets $2$, and no cell gets $1$.
3. Let $T = a_1 \cdots a_p$ with $a_1 \le \dots \le a_p$. Then $w(T)^* = (m + 1 - a_p) \cdots (m + 1 - a_1)$ increases weakly. So its insertion tableau is this row.
:::

## Exercises

::: solution exr:jdtq-one-slide
Into $(1, 2)$: the right neighbor $1$ is smaller than the lower neighbor $2$, so $1$ moves left. Now the hole at $(1, 3)$ has the neighbors $3$ and $3$. This is a tie, and the lower $3$ moves up. The hole stops at $(2, 3)$, and we get $\cdot\,1\,3\,3 \mid \cdot\,2 \mid 1\,4$.

Into $(2, 1)$: the lower neighbor $1$ is smaller than the right neighbor $2$, so $1$ moves up. Then $4$ moves left, and the hole stops at $(3, 2)$. We get $\cdot\,\cdot\,1\,3 \mid 1\,2\,3 \mid 4$. So only the slide into $(1, 2)$ meets a tie.

Both results rectify to $1\,1\,3\,3 \mid 2 \mid 4$. The reading word of $T$ is $1\,4\,2\,3\,1\,3$, and its insertion gives the same tableau, as @thm:jdtq-rectification says.
:::

::: solution exr:jdtq-border-strip
The only inner corner is $(1, 2)$. There the lower neighbor $2$ is smaller than $3$, so $2$ moves up, and then $4$ moves left. We get $\cdot\,2\,3 \mid 1\,4$. The slide into $(1, 1)$ moves $1$ up and then $4$ left. The result is $1\,2\,3 \mid 4$. The reading word is $1\,2\,4\,3$, and $P(1\,2\,4\,3) = 1\,2\,3 \mid 4$.
:::

::: solution exr:jdtq-reading-word
The rows from the bottom give $w(T) = 5\,2\,4\,1\,1\,3$. The insertion gives $5$, then $2 \mid 5$, then $2\,4 \mid 5$. The first $1$ bumps $2$, which bumps $5$, and we get $1\,4 \mid 2 \mid 5$. The second $1$ bumps $4$ into row $2$, and we get $1\,1 \mid 2\,4 \mid 5$. Last, $3$ goes to the end of row $1$, and the result is $1\,1\,3 \mid 2\,4 \mid 5 = T$.
:::

::: solution exr:jdtq-row-product
By insertion, $1\,2\,4 \leftarrow 1 = 1\,1\,4 \mid 2$, and then $3$ bumps $4$. So $1\,2\,4 \cdot 1\,3 = 1\,1\,3 \mid 2\,4$.

The skew tableau is $\cdot\,\cdot\,\cdot\,1\,3 \mid 1\,2\,4$, of shape $(5, 3)/(3)$. The slide into $(1, 3)$ moves $1$ and $3$ left, and gives $\cdot\,\cdot\,1\,3 \mid 1\,2\,4$. The slide into $(1, 2)$ moves $1$ and then $3$ left, and gives $\cdot\,1\,3 \mid 1\,2\,4$. The slide into $(1, 1)$ meets the tie between $1$ and $1$, so the lower $1$ moves up. Then $2$ and $4$ move left. The result is $1\,1\,3 \mid 2\,4$, as before.
:::

::: solution exr:jdtq-ev-21
The tableaux are $1\,a \mid b$ with $a \le 3$ and $1 < b \le 3$, and $2\,2 \mid 3$, $2\,3 \mid 3$. The map $\operatorname{ev}_3$ exchanges them in four pairs:

$$ \begin{aligned} 1\,1 \mid 2 &\leftrightarrow 2\,3 \mid 3 , & 1\,1 \mid 3 &\leftrightarrow 1\,3 \mid 3 , \\ 1\,2 \mid 2 &\leftrightarrow 2\,2 \mid 3 , & 1\,2 \mid 3 &\leftrightarrow 1\,3 \mid 2 . \end{aligned} $$

For example, $w(1\,1 \mid 2) = 2\,1\,1$ and $(2\,1\,1)^* = 3\,3\,2$. Then $P(3\,3\,2) = 2\,3 \mid 3$. The weight $(2, 1, 0)$ becomes $(0, 1, 2)$. Each pair is listed in both directions, so $\operatorname{ev}_3$ is an involution with no fixed point on this set.
:::

::: solution exr:jdtq-class-2132
On the first three letters, (K2) with $x = 1$, $y = 2$ and $z = 3$ takes $2\,1\,3\,2$ to $2\,3\,1\,2$. On the last three letters, (K1) with $x = 1$, $y = 2$ and $z = 3$ gives the same word. From $2\,3\,1\,2$ the only moves lead back to $2\,1\,3\,2$. So the class is $\{2\,1\,3\,2,\ 2\,3\,1\,2\}$. Both words have the insertion tableau $1\,2 \mid 2\,3$, and $2\,3\,1\,2$ is its reading word. The shape $(2, 2)$ has the two standard tableaux $1\,2 \mid 3\,4$ and $1\,3 \mid 2\,4$.
:::

::: solution exr:jdtq-reverse-knuth
Let $S'$ come from $S$ by the reverse slide from an outer cell $d$, and let it stop at $c$. By part 3 of @prop:jdtq-slide, $c$ is an inner corner of $S'$, and the forward slide of $S'$ into $c$ gives $S$. By @prop:jdtq-slide-knuth, $w(S') \equiv w(S)$.

Now let $S$ come from $U$ by reverse slides. By the first paragraph and induction on their number, $w(S) \equiv w(U)$. By @thm:jdtq-rectification and @thm:jdtq-plactic-classes, $\operatorname{Rect}(S) = P(w(S)) = P(w(U))$. This is $U$ by part 3 of @prop:rskc-knuth-word.
:::

::: solution exr:jdtq-not-commutative
For $m \ge 2$, the letters $1$ and $2$ lie in $\operatorname{Tab}_m$, and $1 \cdot 2 = 1\,2 \ne 1 \mid 2 = 2 \cdot 1$.

By @cor:jdtq-product-count, the first number is $c^\nu_{\lambda\mu}$ and the second is $c^\nu_{\mu\lambda}$. The ring $\Lambda$ is commutative, so $s_\lambda s_\mu = s_\mu s_\lambda$. The Schur functions form a basis, so the coefficients agree.

For $V = 1\,1 \mid 2$: the letters of $T$ and $U$ are $1, 1, 2$, and a column has distinct entries. So $U = 1 \mid 2$ and $T = 1$, and indeed $1 \cdot (1 \mid 2) = P(1\,2\,1) = 1\,1 \mid 2$. In the other order, $(1 \mid 2) \cdot 1 = P(2\,1\,1) = 1\,1 \mid 2$. Both numbers are $1$.
:::

::: solution exr:jdtq-class-size
Let $n = \lvert \lambda \rvert$. By @thm:jdtq-plactic-classes, a word $u$ lies in the class of $w(T)$ if and only if $P(u) = P(w(T))$. This is $T$ by part 3 of @prop:rskc-knuth-word. By part 1 of @thm:rskc-robinson-schensted, $u \mapsto (P(u), Q(u))$ is a bijection from the words of length $n$ onto the pairs of the same shape. So the words with $P(u) = T$ match the standard tableaux $Q$ of shape $\lambda$. There are $f^\lambda$ of them.
:::

::: solution exr:jdtq-center
The move (K1) with $x = y = 1$ and $z = 2$ gives $1\,2\,1 \equiv 2\,1\,1$. The move (K2) with $x = 1$ and $y = z = 2$ gives $2\,1\,2 \equiv 2\,2\,1$. So

$$ [2\,1][1] = [2\,1\,1] = [1\,2\,1] = [1][2\,1] , \qquad [2\,1][2] = [2\,1\,2] = [2\,2\,1] = [2][2\,1] . $$

Every element of $\operatorname{Pl}_2$ is a product of the classes $[1]$ and $[2]$, so $[2\,1]$ commutes with all of them. The word $2\,1$ is the reading word of $1 \mid 2$, so the class matches the tableau $1 \mid 2$. In $\operatorname{Tab}_2$ this says that $(1 \mid 2) \cdot T = T \cdot (1 \mid 2)$ for every $T$.
:::

::: solution exr:jdtq-orders-compute
The test `TestRandomOrders` in `examples/D6/slides/slides_test.go` does the check. With the seed $7$, it picks $200$ skew shapes $\lambda/\mu$ with $\lvert \lambda \rvert \le 14$, at most $8$ cells in $\lambda/\mu$ and $\lvert \mu \rvert \ge 4$. It fills each shape with a random standard skew tableau $T$. The function `AllRectifications` does the slides in all orders. The test checks that all orders end in one tableau, and that this tableau is $P(w(T))$.

Now the count. An order is a sequence $c_1, \dots, c_k$ with $k = \lvert \mu \rvert$. Here $c_i$ is an inner corner after the first $i - 1$ slides. By part 1 of @prop:jdtq-slide, the inner shape after these slides is $\mu^{(i-1)} = \mu \setminus \{ c_1, \dots, c_{i-1} \}$, whatever the entries are. So an order is a sequence of partitions $\mu = \mu^{(0)} \supset \mu^{(1)} \supset \dots \supset \mu^{(k)} = \varnothing$, each with one cell less than the one before. Write $k + 1 - i$ in the cell $c_i$. The cell $c_i$ is a corner of $\mu^{(i-1)}$, so the cells right of it and below it were removed before it, and they carry larger numbers. So we get a standard tableau of shape $\mu$. Conversely, in a standard tableau of shape $\mu$, the cells of $k, k - 1, \dots, 1$ form such a sequence of corners. So there are $f^\mu$ orders.
:::

::: solution exr:jdtq-lean-smaller
We state the fact for natural numbers, with `if a < b then a else b` for $s$. After the case split on `a < b`, the lemmas `ite_eq_left` and `ite_eq_right` replace $s$ by $a$ or by $b$. Each of the five parts is then an inequality that `omega` proves. The proof uses only the core of Lean 4 and needs no import. The example applies the third part to $a = 2$ and $b = 3$.

```lean
/-- The hole of a slide has the right neighbor `a` and the lower neighbor `b`.
The entry `l` left of the hole and the entry `t` above it satisfy `l ≤ a`, `l < b`,
`t < a` and `t < b`. The entry that moves is the smaller neighbor, and the lower one
if they are equal. It keeps the row and the column sorted. -/
theorem d6_jdtq_smaller (l t a b : Nat) (hla : l ≤ a) (hlb : l < b) (hta : t < a) (htb : t < b) :
    l ≤ (if a < b then a else b) ∧ t < (if a < b then a else b) ∧
      (a < b → (if a < b then a else b) < b) ∧
      (¬ a < b → (if a < b then a else b) ≤ a) ∧
      (a = b → (if a < b then a else b) = b) := by
  by_cases h : a < b
  · rw [ite_eq_left h]
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> intros <;> omega
  · rw [ite_eq_right h]
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> intros <;> omega

example : (if 2 < 3 then 2 else 3) < 3 :=
  (d6_jdtq_smaller 1 1 2 3 (by decide) (by decide) (by decide) (by decide)).2.2.1 (by decide)
```
:::

::: solution exr:jdtq-two-row-evacuation
Write $M(T)$ for the matching. For a set $I$ of consecutive numbers, the entries of $T$ in $I$ form a sequence of parentheses, and we match it in the same way. Let $e(x)$ be the number of openers at most $x$ minus the number of closers at most $x$. A standard tableau has $e(x) \ge 0$ for all $x$, since the entries at most $x$ form a tableau. So every closer is matched, and the openers that are open at time $x$ number $e(x)$.

Step 1. The matching of a final interval $I = \{j + 1, \dots, n\}$ consists of the pairs of $M(T)$ inside $I$. The open entries form a stack, with the largest on top. By induction on the time, the stack for $I$ is the part above $j$ of the stack for $T$. If the top of the full stack is above $j$, both matchings pop it. Otherwise the stack for $I$ is empty, and the closer stays unmatched in $I$.

Step 2. Let $I$ be an interval, let $A$ be its openers and $B$ its closers. The number $p$ of pairs of its matching is the least value of $f(x) = \lvert A \cap [1, x] \rvert + \lvert B \cap (x, n] \rvert$, over $x$ in $I$ or $x = j$. Each pair $\{a, b\}$ with $a < b$ has $a \le x$ or $b > x$, so $f(x) \ge p$. Let $x$ be the last unmatched closer, or $x = j$ if there is none. A pair $a < x < b$, or an unmatched opener $a < x$, would be open at time $x$, and the closer $x$ would be matched. So $x$ separates the unmatched closers from the unmatched openers, and no pair passes over it. Then each pair counts once in $f(x)$, and $f(x) = p$.

Step 3. The reading word of $T|_{> j}$ is $u = b_1 \cdots b_s\, a_1 \cdots a_r$, with the closers $b_i$ and the openers $a_i$ above $j$ in increasing order. An increasing subsequence of $u$ is some $b_i$ up to a value $x$, followed by some $a_i$ above $x$. So $a_1(u) = \max_x (r + s - f(x))$. A decreasing subsequence of $u$ has at most one $b_i$ and at most one $a_i$, so $d_1(u) \le 2$. By @thm:jdtq-rectification, $\operatorname{Rect}(T|_{> j}) = P(u)$. By @thm:rskc-greene, this tableau has at most two rows, and its second row has $r + s - a_1(u) = \min_x f(x)$ cells. By steps 1 and 2, this is the number of pairs of $M(T)$ inside $\{j + 1, \dots, n\}$.

Step 4. Let $\rho(i) = n + 1 - i$, and let $M' = \rho(M(T))$. Use part 4 of @thm:jdtq-evacuation with $j = n - k$. It says that row $2$ of $\operatorname{ev}_n(T)$ has as many entries at most $k$ as $M(T)$ has pairs inside $\{n - k + 1, \dots, n\}$. This is the number of pairs of $M'$ inside $\{1, \dots, k\}$. Compare $k$ with $k - 1$: the entry $k$ lies in row $2$ of $\operatorname{ev}_n(T)$ exactly when $k$ is the larger end of a pair of $M'$.

Step 5. It remains to show that the greedy matching of $\operatorname{ev}_n(T)$ is $M'$. The matching $M(T)$ has no crossing pairs $a < a' < b < b'$, since at time $b$ the opener $a'$ would be on top of $a$. It has no unmatched entry $c$ with $a < c < b$ for a pair $\{a, b\}$, since at time $b$ the entry $c$ would be open and above $a$. The map $\rho$ reverses the order, so it keeps both properties, and $M'$ has them. By step 4, the closers of $\operatorname{ev}_n(T)$ are the larger ends of the pairs of $M'$. Go through the closers in increasing order, and let $b$ be a closer with the partner $a$ in $M'$. Assume that the greedy matching agrees with $M'$ at the closers before $b$. Then at time $b$ the open entries are $a$ and the unmatched entries of $M'$ before $b$. The other open entries are the smaller ends $a'$ of the pairs $\{a', b'\}$ with $a' < b < b'$. No crossing gives $a' < a$, and the second property puts the unmatched entries before $a$. So $a$ is the nearest open entry, and the greedy matching pairs $b$ with $a$.
:::

::: solution exr:jdtq-skew-count
Let $n = \lvert \lambda/\mu \rvert$, and call a permutation $\sigma \in S_n$ good if it is the reading word of a standard skew tableau of shape $\lambda/\mu$. Place the letters of a word in the cells of $\lambda/\mu$ in the order of reading. The result is a skew tableau if and only if some pairs of places $p < q$ satisfy $u_p \le u_q$, and other pairs satisfy $u_p > u_q$. The first pairs are the neighbors in a row, and the second pairs are the two cells of a column. For $\sigma = \operatorname{std}(u)$ and $p < q$, we have $\sigma_p < \sigma_q$ if and only if $u_p \le u_q$. So $u$ is the reading word of a skew tableau of shape $\lambda/\mu$ if and only if $\operatorname{std}(u)$ is good.

Dual moves. Let $\sigma$ be good, with the tableau $S$, and let the letter $i - 1$ or $i + 2$ stand between the letters $i$ and $i + 1$ in $\sigma$. We show that the exchange of $i$ and $i + 1$ gives a good word. It changes no comparison except the one of $i$ with $i + 1$. If they lie in one row, they are neighbors there, and they are neighbors in $\sigma$, which is false. Let $i$ lie at $(r, c)$ and $i + 1$ at $(r + 1, c)$. Between them in $\sigma$ stand the cells of row $r + 1$ right of $c$ and the cells of row $r$ left of $c$. An entry at $(r + 1, c')$ with $c' > c$ exceeds the entry at $(r, c')$, which is at least $i + 2$. So it is at least $i + 3$. Next, let row $r$ have a cell of $\lambda/\mu$ left of $c$. Then $(r, c - 1)$ and $(r + 1, c - 1)$ lie in $\lambda/\mu$, since $\mu$ is a partition. Let $y$ be the entry at $(r + 1, c - 1)$. It is less than $i + 1$, it is not $i$, and it exceeds the entry at $(r, c - 1)$. So the entries of row $r$ left of $c$ are at most $i - 2$. So neither $i - 1$ nor $i + 2$ stands between $i + 1$ and $i$, against the choice of $i$. Thus $i$ and $i + 1$ lie in different rows and columns, and the exchange gives a standard skew tableau.

Let $\pi = \sigma^{-1}$, so $\pi_k$ is the place of the letter $k$ in $\sigma$. The exchange of the letters $i$ and $i + 1$ in $\sigma$ exchanges the letters $\pi_i$ and $\pi_{i+1}$ in $\pi$. The condition says that $\pi_{i-1}$ or $\pi_{i+2}$ lies between them in value. These are exactly the moves (K1) and (K2) on a permutation. So the set $G$ of the inverses of the good words is closed under Knuth moves, and it is a union of Knuth classes. By @thm:jdtq-plactic-classes, a Knuth class is the set of the $\pi$ with a given $P(\pi)$. So there is a set $\mathcal{Q}$ of standard tableaux such that $\pi \in G$ if and only if $P(\pi) \in \mathcal{Q}$. By part 1 of @thm:rskc-symmetry, $P(\sigma^{-1}) = Q(\sigma)$. So $\sigma$ is good if and only if $Q(\sigma) \in \mathcal{Q}$.

Now let $u$ be any word of length $n$. By @lem:rskc-standardize, $Q(u) = Q(\operatorname{std}(u))$. So $u$ is the reading word of a skew tableau of shape $\lambda/\mu$ if and only if $Q(u) \in \mathcal{Q}$. Such a skew tableau $S$ has $\operatorname{Rect}(S) = P(u)$ by @thm:jdtq-rectification. By part 1 of @thm:rskc-robinson-schensted, the words with $P(u) = V$ match the standard tableaux of shape $\nu$. So the number of the $S$ is the number of tableaux of shape $\nu$ in $\mathcal{Q}$, which depends only on $\nu$.
:::

::: solution exr:jdtq-column-insertion
Distinct letters. Let $T$ have distinct entries, and let $x$ not be among them. Let $v = w(T)^r$. Then $x\, w(T) = (v\, x)^r$. By @thm:jdtq-reversal, used twice,

$$ x \cdot T = P\bigl( (v\, x)^r \bigr) = P(v\, x)^{\mathsf{T}} = \bigl( P(v) \leftarrow x \bigr)^{\mathsf{T}} = \bigl( T^{\mathsf{T}} \leftarrow x \bigr)^{\mathsf{T}} . $$

The rows of $T^{\mathsf{T}}$ are the columns of $T$. With distinct letters, row insertion into $T^{\mathsf{T}}$ replaces the leftmost entry greater than $x$ in a row. In $T$ this is the topmost entry greater than $x$ in a column. So the right side is $x \to T$.

All letters. Let $u = x\, w(T)$ with $N$ letters, and let $\sigma = \operatorname{std}(u)$. Let $f$ map $\sigma_k$ to $u_k$ for each place $k$. It is weakly increasing, and $\sigma_p < \sigma_q$ for $p < q$ exactly when $u_p \le u_q$. By @lem:rskc-standardize, $f(P(\sigma)) = P(u) = x \cdot T$.

The word $\sigma_2 \cdots \sigma_N$ is the standardization of $w(T)$, with the values $\{1, \dots, N\} \setminus \{\sigma_1\}$ in place of $1, \dots, N - 1$. So @lem:rskc-standardize applies to it, and $T' = P(\sigma_2 \cdots \sigma_N)$ is the standardization of $P(w(T)) = T$ with these values. Thus $f(T') = T$, and the entries of $T'$ at the copies of one value of $T$ increase from left to right. By part 2 of @prop:rskc-knuth-word, $w(T') \equiv \sigma_2 \cdots \sigma_N$. So $\sigma_1 w(T') \equiv \sigma$, and $P(\sigma) = \sigma_1 \cdot T'$ by @thm:jdtq-plactic-classes. By the first case, $P(\sigma) = \sigma_1 \to T'$. So it is enough to show that $f(\sigma_1 \to T') = x \to T$.

Two facts about $T'$ help. First, the letter $\sigma_1$ is the leftmost copy of $x$ in $u$, so it is smaller than every entry $v$ of $T'$ with $f(v) = x$. Second, let $v$ and $v'$ be entries of $T'$ in the columns $c < c'$, with $f(v) = f(v')$. Then $v < v'$. Now follow both insertions, column by column. Let the letter $z$, with $f(z) = y$, enter the column $c$ of the current tableau. This column is still the column $c$ of $T'$, and every entry $v$ in it with $f(v) = y$ is greater than $z$. So an entry $v$ of the column is greater than $z$ if and only if $f(v) \ge y$. The topmost entry greater than $z$ therefore sits where the topmost entry at least $y$ sits in $T$. Both insertions replace the same cell, and $f$ maps the new letter in $T'$ to the new letter in $T$. The replaced letter of $T'$ comes from column $c$, so the second fact gives the first property again for the column $c + 1$. If no entry qualifies, both letters go to the same new cell. So $f(\sigma_1 \to T') = x \to T$.
:::

::: solution exr:jdtq-commuting-insertions
By part 1 of @prop:jdtq-product, $T \leftarrow y = T \cdot y$. By @exr:jdtq-column-insertion, $x \to T = x \cdot T$. By the associative law,

$$ (x \to T) \leftarrow y = (x \cdot T) \cdot y = x \cdot (T \cdot y) = x \to (T \leftarrow y) . $$

Both sides are $P(x\, w(T)\, y)$.
:::

::: solution exr:jdtq-promotion
Let $\operatorname{SYT}(n, n)$ be the set of standard tableaux of shape $(n, n)$, and match each $T$ as in @exr:jdtq-two-row-evacuation. Row $1$ has $n$ openers and row $2$ has $n$ closers, so all $2n$ entries are matched. The closers are the larger ends of the pairs, so $M(T)$ determines $T$. Let $\rho$ map $i$ to $i - 1$ for $i \ge 2$, and $1$ to $2n$.

Step 1: $M(\partial T) = \rho(M(T))$. Let the rows of $T$ be $a_1 < \dots < a_n$ and $c_1 < \dots < c_n$, with $a_1 = 1$. Delete $1$. The hole moves right along row $1$ while $a_{i+1} < c_i$. Let $j$ be the least index with $c_j < a_{j+1}$, with $a_{n+1} = \infty$. At $(1, j)$ the hole moves down, and then right along row $2$ to $(2, n)$. So $c_j$ moves to row $1$, and $2n + 1$ goes into $(2, n)$. After we subtract $1$, the openers of $\partial T$ are the $a_i - 1$ with $i \ge 2$ and $c_j - 1$. The closers are the $c_i - 1$ with $i \ne j$ and $2n$.

Now $c_j$ is the partner $b$ of $1$. Indeed, $e(c_j) = 0$, since the entries up to $c_j$ are $a_1, \dots, a_j$ and $c_1, \dots, c_j$. For $x < c_j$ with $i$ closers up to $x$, we have $i < j$ and $a_{i+1} < c_i \le x$ if $i \ge 1$. So $e(x) \ge 1$. The entry $1$ is at the bottom of the stack, and it leaves when $e$ first becomes $0$, at $b = c_j$. So the word of $T$ is $(\, X\, )\, Y$ with $X$ and $Y$ balanced, and $)$ at $b$. The word of $\partial T$ is $X\, (\, Y\, )$, shifted by one place. Its matching pairs $X$ and $Y$ inside as before, and $b - 1$ with $2n$. This is $\rho(M(T))$.

Step 2. So $\partial^k T = T$ if and only if $\rho^k$ fixes $M(T)$. Since $\rho^{2n}$ is the identity, $\partial^{2n}$ is the identity. For $n \ge 4$, let $T_0$ have row $2$ equal to $2, 5, 7, \dots, 2n - 1, 2n$. Its word is $(\,)\,(\,(\,)\,(\,) \cdots (\,)\,)$, and $M(T_0)$ is $\{1, 2\}$, $\{3, 2n\}$, $\{4, 5\}, \dots, \{2n - 2, 2n - 1\}$. On the circle of $2n$ points, $\{3, 2n\}$ is its only pair with the distance $3$, and the others have the distance $1$. The rotation $\rho^k$ keeps distances. If it fixes $M(T_0)$, it fixes the pair $\{3, 2n\}$. Then either $k \equiv 0$, or $k \equiv 3$ and $k \equiv -3$ modulo $2n$, which needs $2n \mid 6$. So the orbit of $T_0$ has $2n$ elements, and the order of $\partial$ is $2n$.

For $n = 3$ there are five matchings. The two with three short pairs form an orbit of size $2$, and the three with a diameter form an orbit of size $3$. So the order is $6 = 2n$. For $n = 2$ the two tableaux are exchanged, as in @sec:jdtq-evacuation, and the order is $2$. For $n \le 1$ there is at most one tableau, and the order is $1$. Our test program found these orders for $n \le 7$.
:::
