---
title: Hiraguchi's theorem
---

The width bound is weak when the poset has a large antichain. In that case few elements lie outside the antichain, and this section shows that their number bounds the dimension. Together with the width bound, this gives **Hiraguchi's theorem**: a poset with $n \ge 4$ elements has dimension at most $\lfloor n/2 \rfloor$. The standard example $S_k$, with $2k$ elements and dimension $k$, shows that the bound is exact.

For an element $x$ of $P$, we write $P - x$ for the set $P \setminus \{x\}$ with the order of $P$. By @sec:odm-realizers, $\dim (P - x) \le \dim P$ when $P - x$ is not empty. The next lemma bounds the change in the other direction.

::: lemma lem:odm-remove (Removal of one element) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $P$ be a finite poset with at least two elements, and let $x \in P$. Then $\dim P \le 1 + \dim (P - x)$.
:::

::: proof
Let $t = \dim (P - x)$, so $t \ge 1$, and let $L_1, \dots, L_t$ be a realizer of $P - x$. Let $D$ be the set of the elements strictly below $x$, and $U$ the set of the elements strictly above $x$. We build $t + 1$ linear extensions of $P$.

- $M_1$ lists the elements of $P - x$ that are not in $U$, in the order of $L_1$, then $x$, then the elements of $U$, in the order of $L_1$.
- $M_2$ lists the elements of $D$, in the order of $L_1$, then $x$, then the other elements of $P - x$, in the order of $L_1$.
- For $i = 2, \dots, t$, the list $L_i'$ is $L_i$ with $x$ put directly after the last element of $D$, or at the start when $D$ is empty.

*These are linear extensions.* If $p < q$ in $P - x$ and $p \in U$, then $q \in U$. So $M_1$ never puts $q$ before $p$, and it puts the elements of $D$ before $x$ and those of $U$ after $x$. The same argument with $D$ in place of $U$ works for $M_2$. In $L_i'$, each element of $D$ comes before $x$. Each $u \in U$ is above each element of $D$, so $L_i$ puts $u$ after the last element of $D$, and $u$ comes after $x$ in $L_i'$.

*They form a realizer.* Let $p \parallel q$ in $P - x$. If some $L_i$ with $i \ge 2$ reverses $(p, q)$, then so does $L_i'$. Otherwise $L_1$ puts $q$ before $p$. The list $M_1$ keeps this order unless $p \notin U$ and $q \in U$. The list $M_2$ keeps it unless $p \in D$ and $q \notin D$. Both exceptions together would give $p < x < q$, against $p \parallel q$. So $M_1$ or $M_2$ reverses $(p, q)$. Finally, let $z \parallel x$. Then $z \notin U$, so $M_1$ puts $z$ before $x$. And $z \notin D$, so $M_2$ puts $x$ before $z$.
:::

The main lemma of this section bounds the dimension by the number of elements outside an antichain.

::: lemma lem:odm-antichain (Antichain bound) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $A$ be an antichain of a finite poset $P$. Then $\dim P \le \max(2, \lvert P \setminus A \rvert)$.
:::

The plan of the proof has three steps.

1. When at least three elements lie outside $A$, remove one of them and use @lem:odm-remove and induction.
2. When at most two elements lie outside $A$, write $A$ in one order and in the reversed order, and insert the two elements into both lists.
3. Choose the order of $A$ and the places of insertion by cases on how the two elements are related to each other and to $A$.

::: proof
We use induction on $m = \lvert P \setminus A \rvert$.

*Step 1: $m \ge 3$.* Let $x \in P \setminus A$. Then $A$ is an antichain of $P - x$ with $m - 1 \ge 2$ elements outside it. By induction, $\dim (P - x) \le m - 1$. Since $P$ has at least two elements, @lem:odm-remove gives $\dim P \le m$.

*Step 2: $m \le 2$.* We must show that $\dim P \le 2$. If $P$ has at most one element, this holds. Otherwise remove elements from $A$ until exactly two elements lie outside it; a subset of an antichain is an antichain. So let $P \setminus A = \{x, y\}$ with $x \ne y$, and let $k = \lvert A \rvert \ge 0$. For $z \in \{x, y\}$, let $D_z$ be the set of the elements of $A$ strictly below $z$, and $U_z$ the set of those strictly above $z$. At most one of $D_z$ and $U_z$ is nonempty: $a < z < a'$ with $a, a' \in A$ would give $a < a'$.

List $A$ in an order $a_1, \dots, a_k$ that we choose later. For $z \in \{x, y\}$, choose numbers $g_z \in \{0, \dots, k\}$ and $h_z \in \{1, \dots, k + 1\}$. Let $L_1$ be the list $a_1, \dots, a_k$ with $z$ put directly after $a_{g_z}$, or at the start when $g_z = 0$. Let $L_2$ be the reversed list $a_k, \dots, a_1$ with $z$ put directly after $a_{h_z}$, or at the start when $h_z = k + 1$. When $x$ and $y$ get the same place in a list, we choose their order there. Then $a_i$ comes before $z$ in $L_1$ exactly when $i \le g_z$, and in $L_2$ exactly when $i \ge h_z$. So:

- $a_i$ comes before $z$ in both lists exactly when $h_z \le i \le g_z$;
- $a_i$ comes after $z$ in both lists exactly when $g_z < i < h_z$;
- for each other $i$, the lists put $a_i$ and $z$ in different orders.

The two lists form a realizer of $P$ if each comparable pair is in its order in both lists and each incomparable pair is in different orders. Then each list is a linear extension, and the pairs in the same order in both are exactly the relations of $P$. Two elements of $A$ are always in different orders. For the pairs with $z \in \{x, y\}$, the three rules above show what we need. If $D_z = \{a_p, \dots, a_q\}$ is nonempty, take $g_z = q$ and $h_z = p$. If $U_z = \{a_p, \dots, a_q\}$ is nonempty, take $g_z = p - 1$ and $h_z = q + 1$. If both are empty, take any $g_z$ and $h_z = g_z + 1$. In each case $D_z$ and $U_z$ must be blocks of consecutive places. For the pair $x, y$ the rule is the following. If $x < y$, we need $g_x \le g_y$ and $h_x \ge h_y$, and we put $x$ first at a shared place. If $x \parallel y$, it is sufficient that $g_x \le g_y$ and $h_x \le h_y$: we put $x$ first at a shared place of $L_1$ and $y$ first at a shared place of $L_2$.

*Step 3: the cases.* If $y < x$, we exchange the names, so we can assume that $x < y$ or $x \parallel y$. Let $R$ be the set of the other elements of $A$, in any order, and $r = \lvert R \rvert$. The table gives the order of $A$ and the numbers in each case.

| Case | Order of $A$ | $g_x$, $h_x$ | $g_y$, $h_y$ |
| --- | --- | --- | --- |
| 1a: $x < y$, $D_x \ne \varnothing$ | $D_x$, $D_y \setminus D_x$, $R$ | $\lvert D_x \rvert$, $1$ | $\lvert D_y \rvert$, $1$ |
| 1b: $x < y$, $U_y \ne \varnothing$ | $R$, $U_x \setminus U_y$, $U_y$ | $k - \lvert U_x \rvert$, $k + 1$ | $k - \lvert U_y \rvert$, $k + 1$ |
| 1c: $x < y$, other | $R$, $U_x \setminus D_y$, $U_x \cap D_y$, $D_y \setminus U_x$ | $r$, $r + \lvert U_x \rvert + 1$ | $k$, $r + \lvert U_x \setminus D_y \rvert + 1$ |
| 2a: $x \parallel y$, $U_x = U_y = \varnothing$ | $D_x \setminus D_y$, $D_x \cap D_y$, $D_y \setminus D_x$, $R$ | $\lvert D_x \rvert$, $1$ | $\lvert D_x \cup D_y \rvert$, $\lvert D_x \setminus D_y \rvert + 1$ |
| 2b: $x \parallel y$, $D_x = D_y = \varnothing$ | $R$, $U_x \setminus U_y$, $U_x \cap U_y$, $U_y \setminus U_x$ | $r$, $r + \lvert U_x \rvert + 1$ | $r + \lvert U_x \setminus U_y \rvert$, $k + 1$ |
| 2c: $x \parallel y$, other | $D_x$, $R$, $U_y$ | $\lvert D_x \rvert$, $1$ | $k - \lvert U_y \rvert$, $k + 1$ |

The cases cover all possibilities. If $x < y$, then $D_x \subseteq D_y$ and $U_y \subseteq U_x$, and $D_x$ and $U_y$ are not both nonempty, since $a < x < y < a'$ would give $a < a'$. In case 1a, $U_x$ and so $U_y$ are empty. In case 1b, $D_y$ and so $D_x$ are empty. In case 1c, $D_x = U_y = \varnothing$. If $x \parallel y$ and neither 2a nor 2b holds, then some $U_z$ and some $D_{z'}$ are nonempty, with $z \ne z'$. We name the elements so that $D_x \ne \varnothing$ and $U_y \ne \varnothing$. Then $U_x = D_y = \varnothing$, and $D_x \cap U_y = \varnothing$, since $y < a < x$ would give $y < x$.

In each row, $D_z$ or $U_z$ is a block of consecutive places, and the numbers follow the rule of Step 2. For example, in case 1c the set $U_x$ fills the places $r + 1, \dots, r + \lvert U_x \rvert$, and $D_y$ fills the places from $r + \lvert U_x \setminus D_y \rvert + 1$ to $k$. When $U_x$ is empty, the numbers $g_x = r$ and $h_x = r + 1$ fit the rule for an element with no relation to $A$; the same check works for the other empty sets. The conditions on the pair $x, y$ also hold. In case 1c, $r \le k$ and $\lvert U_x \setminus D_y \rvert \le \lvert U_x \rvert$. In case 2c, $\lvert D_x \rvert \le k - \lvert U_y \rvert$, since $D_x$ and $U_y$ are disjoint. The other rows are similar. So in each case the two lists form a realizer, and $\dim P \le 2$.
:::

::: example ex:odm-two-outside (Two elements outside an antichain)
Let $A = \{a_1, a_2, a_3\}$, and add $x$ and $y$ with $a_1 < x$ and $y < a_3$ as the only relations. Then $x \parallel y$, $D_x = \{a_1\}$ and $U_y = \{a_3\}$, so we are in case 2c with $R = \{a_2\}$. The order of $A$ is $a_1, a_2, a_3$, with $g_x = 1$, $h_x = 1$, $g_y = 2$ and $h_y = 4$. So
$$ L_1 = a_1 \, x \, a_2 \, y \, a_3, \qquad L_2 = y \, a_3 \, a_2 \, a_1 \, x . $$
Both lists put $a_1$ before $x$ and $y$ before $a_3$, and they put each other pair in different orders. So $L_1, L_2$ is a realizer.
:::

The program of this chapter builds these two lists for each antichain $A$ with $\lvert P \setminus A \rvert = 2$ in each poset with at most $6$ elements, and checks that they form a realizer.

::: theorem thm:odm-hiraguchi (Hiraguchi's theorem) {lean="none: planned for Math3/D13/Ch03Dimension.lean, which is not written yet"}
Let $P$ be a finite poset with $n \ge 4$ elements. Then $\dim P \le \lfloor n/2 \rfloor$.
:::

Here is the plan of the whole proof, with the two lemmas above.

1. Removing one element lowers the dimension by at most $1$ (@lem:odm-remove).
2. Two lists are sufficient when at most two elements lie outside an antichain $A$. With step 1, this gives $\dim P \le \max(2, \lvert P \setminus A \rvert)$ (@lem:odm-antichain).
3. If the width is at most $n/2$, then @prop:odm-width gives the bound.
4. Otherwise a largest antichain leaves fewer than $n/2$ elements outside it, and step 2 gives the bound.

::: proof
Let $w = w(P)$. If $w \le n/2$, then $\dim P \le w \le \lfloor n/2 \rfloor$ by @prop:odm-width, since $w$ is an integer. Otherwise let $A$ be an antichain with $w > n/2$ elements. Then $\lvert P \setminus A \rvert = n - w < n/2$, so $n - w \le \lfloor n/2 \rfloor$. Since $n \ge 4$, also $2 \le \lfloor n/2 \rfloor$. By @lem:odm-antichain, $\dim P \le \max(2, n - w) \le \lfloor n/2 \rfloor$.
:::

The condition $n \ge 4$ is needed. An antichain with two or three elements has dimension $2 > \lfloor n/2 \rfloor$, and a poset with one element has dimension $1$. For $n = 2k$ the standard example $S_k$ reaches the bound. For $n = 2k + 1$ with $k \ge 2$, the poset $S_k$ with one more element apart reaches it, since it contains $S_k$. So every poset with $4$ or $5$ elements has dimension at most $2$, and $S_3$ is a poset with $6$ elements and dimension $3$.

::: check chk:odm-hiraguchi

1. Apply @lem:odm-antichain to $S_3$ with $A = \{a_1, a_2, a_3\}$. Is the bound exact?
2. Let $P$ be the chain $x < y$ and $A = \varnothing$. Which case of the table applies, and which two lists does the proof give?
3. Why does Step 1 of the proof need at least three elements outside $A$, and not two?
:::
