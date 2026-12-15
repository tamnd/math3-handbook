---
title: Solutions
---

## Check yourself

::: answer chk:cnt-meaning
1. The map $k \mapsto k - 36$ is a bijection from the range onto $[177]$, so there are $213 - 37 + 1 = 177$ integers.
2. The multiples are $6j$ with $6j \le 500$, that is $j \le 83$. So there are 83 of them.
3. The map $k \mapsto 2k - 1$ from $[50]$ to the odd numbers from 1 to 99, with the inverse $m \mapsto (m + 1)/2$.
:::

::: answer chk:cnt-sum
1. $5 + 7 + 3 = 15$ ways, by the sum rule.
2. Count the squares by the side: $16 + 9 + 4 + 1 = 30$.
3. There are 15 multiples of 4 in $[60]$, so $60 - 15 = 45$ integers are not multiples of 4.
:::

::: answer chk:cnt-product
1. $26 \cdot 26 \cdot 10^4 = 6{,}760{,}000$.
2. Each digit is one of 1, 3, 5, 7, 9, so there are $5^3 = 125$ such integers.
3. The count $10 \cdot 9 \cdot 8$ lets the first digit be 0, and such words are not three-digit integers. The first digit has 9 choices (1 to 9), the second 9 (any digit but the first), the third 8. So the number is $9 \cdot 9 \cdot 8 = 648$.
:::

::: answer chk:cnt-functions
1. $4^3 = 64$ from the 3-set to the 4-set, and $3^4 = 81$ the other way.
2. These are the subsets of $\{2, 3, 4, 5\}$, so there are $2^4 = 16$.
3. The three middle letters are free, so there are $3^3 = 27$ words.
:::

::: answer chk:cnt-double
1. Count the pairs (student, course) with the student in the course. By students there are $30 \cdot 3 = 90$, by courses $18c$. So $c = 5$ courses.
2. The complement $S \mapsto [n] \setminus S$. It sends a 2-subset to an $(n-2)$-subset, and it is its own inverse.
3. $10 + 5 + 3 + 2 + 2 + 1 + 1 + 1 + 1 + 1 = 27$.
:::

::: answer chk:cnt-handshake
1. Each of the 6 people shakes 5 hands, so $2\lvert H \rvert = 6 \cdot 5 = 30$ and there are 15 handshakes.
2. No. The sum $1 + 1 + 2 + 2 + 2 + 2 + 1 = 11$ is odd, and @eq:cnt-handshake says that it must be even.
3. Count the pairs (face, edge) with the edge on the face. By faces there are $3f$, by edges $2 \cdot 12 = 24$. So $f = 8$; this solid is the octahedron.
:::

## Exercises

::: solution exr:cnt-plates
1. There are 24 letters to use, so $24^3 \cdot 10^3 = 13{,}824{,}000$ plates.
2. $24^3 \cdot 9 \cdot 10 \cdot 10 = 12{,}441{,}600$.
3. The letter is one of 24 and the digits are free: $24 \cdot 10^3 = 24{,}000$.
:::

::: solution exr:cnt-passwords
1. $36^6 = 2{,}176{,}782{,}336$.
2. By the complement rule, $36^6 - 26^6 = 2{,}176{,}782{,}336 - 308{,}915{,}776 = 1{,}867{,}866{,}560$.
3. By the sum rule, $36^6 + 36^7 + 36^8 = 2{,}901{,}650{,}853{,}888$.
:::

::: solution exr:cnt-menu
1. The starter is one of 4 or none, so 5 choices; the main dish has 6; the dessert is one of 3 or none, so 4 choices. The product rule gives $5 \cdot 6 \cdot 4 = 120$ meals.
2. A main dish and a starter give $6 \cdot 4 = 24$ meals, a main dish and a dessert give $6 \cdot 3 = 18$. The sum rule gives 42.
3. Part 1 uses the product rule, with "none" as one more choice. Part 2 uses the product rule in each case and the sum rule for the two cases, which are disjoint.
:::

::: solution exr:cnt-functions-small
1. $aaa$, $aab$, $aba$, $abb$, $baa$, $bab$, $bba$, $bbb$.
2. All but $aaa$ and $bbb$, so 6.
3. The value at 1 has 3 choices and the value at 2 has 2, so there are 6. They are the words 12, 13, 21, 23, 31 and 32.
:::

::: solution exr:cnt-bits
1. The middle 6 letters are free: $2^6 = 64$.
2. The 1 is in one of 8 places: 8.
3. The first 4 letters fix the word, and they are free: $2^4 = 16$.
:::

::: solution exr:cnt-divisors
1. A positive divisor of $n$ has the form $p_1^{b_1} \cdots p_k^{b_k}$ with $0 \le b_i \le a_i$, by unique factorization (F1, Chapter 9). The map from the divisor to the word $(b_1, \dots, b_k)$ is a bijection onto $\{0, \dots, a_1\} \times \dots \times \{0, \dots, a_k\}$, and the product rule counts this set.
2. $360 = 2^3 \cdot 3^2 \cdot 5$, so $d(360) = 4 \cdot 3 \cdot 2 = 24$.
3. The ways to write 12 as a product of factors of at least 2 are $12$, $6 \cdot 2$, $4 \cdot 3$ and $3 \cdot 2 \cdot 2$, and they give the exponents $11$; $5, 1$; $3, 2$; $2, 1, 1$. The smallest numbers with these forms are $2^{11}$, $2^5 \cdot 3 = 96$, $2^3 \cdot 3^2 = 72$ and $2^2 \cdot 3 \cdot 5 = 60$. So $n = 60$.
:::

::: solution exr:cnt-even-subsets
1. For $n = 1$, $\varnothing$ is even and $\{1\}$ is odd. Suppose that $[n]$ has $2^{n-1}$ even and $2^{n-1}$ odd subsets. An even subset of $[n + 1]$ is either an even subset of $[n]$ or an odd subset of $[n]$ with $n + 1$ added. These two cases are disjoint, so there are $2^{n-1} + 2^{n-1} = 2^n$ even subsets of $[n + 1]$, and the other $2^{n+1} - 2^n = 2^n$ are odd.
2. The map $t$ of @prop:cnt-even-odd adds 1 to the sum or takes 1 away, so it changes the parity of the sum. As in the proof of the proposition, $t$ pairs the subsets with an even sum with the subsets with an odd sum.
:::

::: solution exr:cnt-distinct-digits-four
1. $9 \cdot 9 \cdot 8 \cdot 7 = 4536$, as in @ex:cnt-distinct-digits.
2. Split by the last digit. If it is 0, the others give $9 \cdot 8 \cdot 7 = 504$. If it is 2, 4, 6 or 8, the first digit has 8 choices (not 0, not the last digit), then $8 \cdot 7$: $4 \cdot 8 \cdot 8 \cdot 7 = 1792$. The total is 2296.
3. Without a 7, the first digit has 8 choices and the others $8 \cdot 7 \cdot 6$, so 2688. By the complement rule, $4536 - 2688 = 1848$.
:::

::: solution exr:cnt-handshake-parity
1. Modulo 10 the numbers $i + 1$, $i - 1$, $i + 5$ are different from each other and from $i$. The rule is symmetric: $j = i + 1$ exactly when $i = j - 1$, and $j = i + 5$ exactly when $i = j + 5$, since $10 = 5 + 5$. So the handshakes are well defined, and each person has exactly the three partners named.
2. Exactly for the even $n \ge 4$. If each of $n$ people shakes 3 hands, the sum $3n$ is even by @prop:handshake-count, so $n$ is even, and $n \ge 4$ since each person needs 3 others. Conversely, for $n = 2m \ge 4$ seat the people at $0, \dots, n - 1$ and let $i$ shake hands with $i + 1$, $i - 1$ and $i + m$ modulo $n$. As in part 1 these are three different people, since $m \ne 1$ and $n \ne 2$.
:::

::: solution exr:cnt-divisor-sum
Let $R$ be the set of pairs $(k, j)$ in $[n] \times [n]$ with $j$ a divisor of $k$, and add up $j$ over $R$. By rows, the row of $k$ gives $\sigma(k)$. By columns, the column of $j$ has $\lfloor n/j \rfloor$ pairs, each with the value $j$. The proof of @thm:double-counting works the same for sums of values as for counts. For $n = 6$: $1 + 3 + 4 + 7 + 6 + 12 = 33$, and $6 + 2 \cdot 3 + 3 \cdot 2 + 4 + 5 + 6 = 33$.
:::

::: solution exr:cnt-committee-pairs
1. Fix a member $x$ and count the pairs ($y$, committee) with $y \ne x$ and both $x$ and $y$ on the committee. By $y$: each of the 8 other members shares exactly one committee with $x$, so there are 8 pairs. By committees: each of the $r$ committees of $x$ holds 2 other members, so there are $2r$. Thus $r = 4$ for each member. As a test, the pairs (member, committee) number $9 \cdot 4 = 36 = 12 \cdot 3$.
2. Each committee holds 3 pairs of members, and each pair lies on exactly one committee, so there are $12 \cdot 3 = 36$ pairs, and $9 \cdot 8 / 2 = 36$.
:::

::: solution exr:cnt-sum-k-subsets
Count the pairs $(x, S)$ with $x \in S \subseteq [n]$. For a fixed $S$ there are $\lvert S \rvert$ choices of $x$, so the count is $\sum_S \lvert S \rvert = \sum_k k \, s(n, k)$. For a fixed $x$, the sets $S$ that contain $x$ are in bijection with the subsets of $[n] \setminus \{x\}$ by $S \mapsto S \setminus \{x\}$, so there are $2^{n-1}$ of them, and the count is $n \, 2^{n-1}$.
:::

::: solution exr:cnt-onto-two
1. There are $2^m$ functions to $\{a, b\}$, and exactly 2 of them are not onto: the two constant ones. So $2^m - 2$.
2. The set of values is $\{a, b\}$, $\{a, c\}$ or $\{b, c\}$, and for each set there are $2^m - 2$ functions onto it. So $3(2^m - 2)$.
3. A function to $\{a, b, c\}$ takes one, two or three values. There are 3 constant ones, so $3^m - 3 - 3(2^m - 2) = 3^m - 3 \cdot 2^m + 3$ functions are onto. For $m = 3$ this is $27 - 24 + 3 = 6$. Chapter 5 finds the general count.
:::

::: solution exr:cnt-subset-pairs
Give each element of $[n]$ the label "in $A$", "in $B$ but not in $A$" or "not in $B$". This is a bijection from the pairs $A \subseteq B$ onto the words of length $n$ over three labels, so there are $3^n$ pairs. For the disjoint pairs use the labels "in $A$", "in $B$" and "in neither": again $3^n$.
:::

::: solution exr:cnt-brute-force
For each $m$ and $n$, run through `Functions(m, n)` and count the different values of each function, for example with a set. The first count is $n^m$. The number of functions that take $n$ values is $2^m - 2$ for $n = 2$ and $3^m - 3 \cdot 2^m + 3$ for $n = 3$, as in @exr:cnt-onto-two. The number that take $m$ values is 0 for $m > n$, and for $m \le n$ it is $n(n-1) \cdots (n - m + 1)$, which Chapter 2 proves.
:::

::: solution exr:cnt-product-rule-lean
1. The type `α × β × γ` is `α × (β × γ)`, so two uses of `Fintype.card_prod` give `Fintype.card α * (Fintype.card β * Fintype.card γ)`, and `Nat.mul_assoc` turns this into the form of the statement.

```lean
example (α β γ : Type) [Fintype α] [Fintype β] [Fintype γ] :
    Fintype.card (α × β × γ) =
      Fintype.card α * Fintype.card β * Fintype.card γ := by
  rw [Fintype.card_prod, Fintype.card_prod, Nat.mul_assoc]
```

2. `Fintype.card_fun` and `Fintype.card_fin` turn the left side into `n ^ m`.

```lean
example (m n : Nat) : Fintype.card (Fin m → Fin n) = n ^ m := by
  simp [Fintype.card_fun]
```
:::

::: solution exr:cnt-permutation-matrices
1. Send the table to the function that maps row $i$ to the column of its single 1. Each column has one 1, so the function is a bijection of $[n]$, and each bijection gives exactly one table.
2. For $n = 1$ the single row has one entry, so it cannot hold two 1s. For $n = 2$ all four entries are 1. For $n = 3$ each row and each column has exactly one 0, so the 0s form a table of the kind in part 1, and there are $3! = 6$ of them.
3. The first row has its ones in columns $j < k$, and there are $n(n-1)/2$ choices. Remove the first row and replace the columns $j$ and $k$ by their sum. The new table has $n - 1$ rows and $n - 1$ columns. Each row has the sum 2, and so does each column: the columns $j$ and $k$ each lost the 1 of the first row, so their sum, the new column, has the sum $1 + 1 = 2$. There are two cases. If the new column has a 2 in some row, that row has no other 1, and the rest is a table of size $n - 2$ with sums 2. The row has $n - 1$ choices, so this case gives $(n - 1) a_2(n - 2)$ tables, and each comes from one table of size $n$. If the new column has two 1s, the new table is a table of 0s and 1s with sums 2. It comes from exactly 2 tables of size $n$: one of the two rows had its 1 in column $j$, and the other had it in column $k$. So $a_2(n) = \frac{n(n-1)}{2}(2 a_2(n - 1) + (n - 1) a_2(n - 2))$.
4. $a_2(4) = 6 (2 \cdot 6 + 3 \cdot 1) = 90$, $a_2(5) = 10(2 \cdot 90 + 4 \cdot 6) = 2040$ and $a_2(6) = 15(2 \cdot 2040 + 5 \cdot 90) = 67{,}950$. A computer count of all tables agrees for $n \le 5$.
:::
