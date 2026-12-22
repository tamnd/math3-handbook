---
title: Bijections and double counting
---

List the subsets of $[3]$ by the parity of their size. The even ones are $\varnothing$, $\{1, 2\}$, $\{1, 3\}$ and $\{2, 3\}$. The odd ones are $\{1\}$, $\{2\}$, $\{3\}$ and $\{1, 2, 3\}$. Four and four. Is this an accident of $n = 3$? @fig:bijection-proof pairs the two lists by one rule: put 1 in if it is out, and take it out if it is in. The rule changes the size by one, so it sends even to odd and odd to even.

::: figure fig:bijection-proof {fig=d1-bijection-proof width=0.75}
The subsets of $\{1, 2, 3\}$ of even size (left) and of odd size (right). Each arrow toggles the element 1. The arrows pair the two columns, so they have the same size.
:::

## Proofs by bijection

::: proposition prop:cnt-even-odd (Even and odd subsets)
Let $n \ge 1$. Then $[n]$ has as many subsets of even size as of odd size, namely $2^{n-1}$ of each.
:::

::: proof
Let $E$ and $O$ be the sets of subsets of $[n]$ of even and of odd size. For a subset $S$, let $t(S) = S \setminus \{1\}$ if $1 \in S$ and $t(S) = S \cup \{1\}$ if $1 \notin S$. Then $\lvert t(S) \rvert = \lvert S \rvert \pm 1$, so $t$ maps $E$ into $O$ and $O$ into $E$. Also $t(t(S)) = S$, since toggling 1 twice changes nothing. So $t$ restricted to $E$ is a bijection from $E$ to $O$, with the inverse $t$ restricted to $O$. By @prop:cnt-same-size, $\lvert E \rvert = \lvert O \rvert$. The two sets are disjoint and together hold all $2^n$ subsets (@thm:count-subsets), so the sum rule gives $\lvert E \rvert + \lvert O \rvert = 2^n$, and each is $2^{n-1}$.
:::

::: lean prop:cnt-even-odd
:::

The proof shows a method. A **bijective proof** shows that two finite sets have the same size by a bijection between them, and so moves a count from a set we do not know to one we know. A good bijection also explains why the sizes agree, which a computation often does not. The condition $n \ge 1$ is needed: for $n = 0$ the only subset is $\varnothing$, which is even, and the map $t$ needs the element 1 to exist.

::: example ex:cnt-complement-bijection (Large and small subsets)
Let $s(n, k)$ be the number of subsets of $[n]$ with $k$ elements. The complement $S \mapsto [n] \setminus S$ sends a $k$-subset to an $(n - k)$-subset, and applying it twice gives $S$ back. So it is a bijection, and $s(n, k) = s(n, n - k)$. For example, $[5]$ has as many subsets with 4 elements as with 1, namely 5. Chapter 3 shows that $s(n, k)$ is the binomial coefficient of F1 Chapter 7.
:::

## One set, two counts

A club has 4 members and runs 5 activities. Each member takes part in some of them. @fig:double-count-matrix writes the facts as a table of 0s and 1s: the entry in row $i$ and column $j$ is 1 if member $i$ takes part in activity $j$. Count the 1s by rows and you get the number of activities of each member. Count them by columns and you get the number of members of each activity. Both counts give the number of 1s in the table, so the row sums and the column sums have the same total.

::: figure fig:double-count-matrix {fig=d1-double-count-matrix width=0.6}
A table of 0s and 1s for 4 members and 5 activities. The row sums on the right and the column sums below are different lists, but both add up to 11, the number of 1s.
:::

A table of 0s and 1s is a [[relation]] in the sense of F1 Chapter 6: the set $R$ of pairs (member, activity) with a 1. The theorem below says the same thing for any relation between two finite sets.

::: theorem thm:double-counting (Double counting)
Let $A$ and $B$ be finite sets and $R \subseteq A \times B$. For $a \in A$ let $r(a)$ be the number of $b \in B$ with $(a, b) \in R$, and for $b \in B$ let $c(b)$ be the number of $a \in A$ with $(a, b) \in R$. Then
$$ \sum_{a \in A} r(a) = \lvert R \rvert = \sum_{b \in B} c(b) . $$ {#eq:cnt-double}
:::

::: proof
For $a \in A$, let $R_a = \{(a, b) \in R : b \in B\}$, the pairs of $R$ that start with $a$. Each pair of $R$ lies in exactly one $R_a$, so the sets $R_a$ are disjoint with union $R$. The map $(a, b) \mapsto b$ is a bijection from $R_a$ to the set of $b$ with $(a, b) \in R$, so $\lvert R_a \rvert = r(a)$. The sum rule (@thm:sum-rule) gives $\lvert R \rvert = \sum_a r(a)$. The same argument with the pairs that end in $b$ gives $\lvert R \rvert = \sum_b c(b)$.
:::

::: lean thm:double-counting
:::

To prove an identity by **double counting**, find one set that both sides count, and count it in two ways. The set $R$ is the whole idea, so name it in the proof.

::: example ex:cnt-committees (Committees)
A society of 10 members runs committees of 4 members each, and each member sits on exactly 6 committees. How many committees are there? Let $R$ be the set of pairs (member, committee) with the member on the committee. By members, $\lvert R \rvert = 10 \cdot 6 = 60$. By committees, $\lvert R \rvert = 4c$, where $c$ is the number of committees. So $c = 15$. Double counting also gives a test: with 10 members, committees of 4 and 5 committees for each member there would be $50/4$ committees, which is not an integer, so no such society exists.
:::

::: example ex:cnt-divisor-sum (A sum of divisor counts)
Let $d(k)$ be the number of positive divisors of $k$. Then
$$ d(1) + d(2) + \dots + d(n) = \Bigl\lfloor \frac{n}{1} \Bigr\rfloor + \Bigl\lfloor \frac{n}{2} \Bigr\rfloor + \dots + \Bigl\lfloor \frac{n}{n} \Bigr\rfloor , $$ {#eq:cnt-divisor-sum}
where $\lfloor x \rfloor$ is the integer part of $x$. Take $A = B = [n]$ and let $R$ be the set of pairs $(k, j)$ with $j$ a divisor of $k$. The row of $k$ holds the $d(k)$ divisors of $k$, so the left side is $\lvert R \rvert$. The column of $j$ holds the multiples of $j$ in $[n]$, namely $j, 2j, \dots, qj$ with $q = \lfloor n/j \rfloor$, so the right side is $\lvert R \rvert$ too. For $n = 6$ the left side is $1 + 2 + 2 + 3 + 2 + 4 = 14$, and the right side is $6 + 3 + 2 + 1 + 1 + 1 = 14$.
:::

The right side of @eq:cnt-divisor-sum has $n$ easy terms, while each term on the left needs a search for divisors. The function `FloorSum` in `examples/D1/enumerate/count.go` uses the right side, and the tests compare it with a direct count for each $n$ up to 500.

::: pitfall pit:cnt-name-the-set (Name the set)
"Count the pairs in two ways" is not a proof until you say which pairs. In @ex:cnt-committees the pairs (member, committee) work. The pairs (member, member) with both on a common committee count something else, and with them the computation goes wrong.
:::

::: check chk:cnt-double
1. In a school, each of 30 students takes 3 courses, and each course has 18 students. How many courses are there?
2. Give a bijection that shows that $[n]$ has as many subsets with 2 elements as with $n - 2$ elements.
3. Compute $d(1) + \dots + d(10)$ with @eq:cnt-divisor-sum.
:::
