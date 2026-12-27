---
title: Large sets of one colour
---

The first unprovable statement of this kind was found before the Goodstein sequences and the hydra. J. Paris and L. Harrington took a theorem of finite combinatorics that $\mathsf{PA}$ proves, and changed it by a few words [@paris1977]. The new statement is still true, and $\mathsf{PA}$ does not prove it. This section says what the statement is and why it is true.

## The theorem of Ramsey

Six people meet. Any two of them know each other, or they do not. Then there are three who all know each other, or three of whom no two know each other. This is the smallest case of a theorem of Ramsey [@ramsey1930]. We need words for the general case. For a set $X$ let $[X]^k$ be the set of all subsets of $X$ with exactly $k$ members. A *colouring* of $[X]^k$ with $c$ colours is a function $f \colon [X]^k \to \{1, \dots, c\}$. A set $H \subseteq X$ is *homogeneous* for $f$ if all $k$-subsets of $H$ have the same colour. In the example $X$ is the set of six people, $k = 2$ and $c = 2$.

F3 proved a case with an infinite set. If the pairs of natural numbers are coloured with two colours, there is an infinite homogeneous set (@thm:club-ramsey). The proof used an ultrafilter. Now we need all $k$ and all finite numbers of colours. The general theorem has its home in Section 2.8 of F8 as the concept [[infinite-ramsey-theorem|infinite theorem of Ramsey]]. Here we give a proof that needs nothing but the pigeonhole principle, because we have to look at its means later.

::: theorem thm:indp-ramsey (Infinite theorem of Ramsey) {lean="none: Mathlib has the infinite pigeonhole principle, but not the theorem of Ramsey"}
Let $k \ge 1$ and $c \ge 1$, let $X$ be an infinite set of natural numbers, and let $f \colon [X]^k \to \{1, \dots, c\}$. Then $X$ has an infinite subset that is homogeneous for $f$.
:::

::: proof
We use induction on $k$. For $k = 1$ the function $f$ colours the members of $X$. Since $X$ is infinite and there are only $c$ colours, infinitely many members have the same colour.

Let the theorem hold for $k$, and let $f$ be a colouring of $[X]^{k + 1}$. The plan has two steps: first we choose a sequence of members such that the colour of a set depends only on its smallest member. Then we use the case $k = 1$.

*Step 1.* We choose numbers $x_0 < x_1 < x_2 < \dots$, colours $c_0, c_1, c_2, \dots$ and infinite sets $X = X_0 \supseteq X_1 \supseteq X_2 \supseteq \dots$ as follows. If $X_i$ is given, let $x_i$ be its smallest member, and colour the $k$-subsets $s$ of $X_i \setminus \{x_i\}$ by
$$ f_i(s) = f(\{x_i\} \cup s) . $$
By the induction hypothesis there is an infinite set $X_{i + 1} \subseteq X_i \setminus \{x_i\}$ that is homogeneous for $f_i$. Let $c_i$ be the colour of its $k$-subsets.

*Step 2.* For $j > i$ we have $x_j \in X_j \subseteq X_{i + 1}$. So if $s$ is a set of $k + 1$ numbers of the sequence and $x_i$ is its smallest member, then $f(s) = c_i$. There are infinitely many places $i$ and only $c$ colours. So there is an infinite set $I$ of places with one colour $c_i = d$ for all $i \in I$. The set $\{x_i : i \in I\}$ is infinite, and all its subsets with $k + 1$ members have the colour $d$.
:::

There is a finite form of the theorem: for all $k$, $c$ and $m$ there is a number $N$ such that each colouring of the $k$-subsets of $\{1, \dots, N\}$ with $c$ colours has a homogeneous set with $m$ members. For $k = c = 2$ and $m = 3$ the number $N = 6$ is enough. The finite form is a sentence of arithmetic, and $\mathsf{PA}$ proves it. There are explicit bounds for $N$, which are towers of powers whose height depends on $k$, and inductions show that they are right [@graham1990].

## Relatively large

In the finite theorem the wanted size $m$ is fixed before the colouring is given. Paris and Harrington let the set itself say how large it has to be.

::: definition def:indp-relatively-large (Relatively large set) {lean="none: planned in math3-lean, one line in Finset"}
A finite nonempty set $H$ of natural numbers is a **relatively large set** if it has at least as many members as its smallest member says: $|H| \ge \min H$.
:::

The sets $\{2, 17\}$ and $\{3, 50, 1000\}$ are relatively large, and $\{4, 5, 6\}$ is not. Of the 31 nonempty subsets of $\{1, \dots, 5\}$, 24 are relatively large. A set that begins late has to be long. Each infinite set $H$ of natural numbers has relatively large subsets: take its first $\min H$ members, or its first member if this is 0.

::: definition def:indp-paris-harrington (Principle of Paris and Harrington) {lean="none: planned in math3-lean, a statement on Finset"}
Let $k, c \ge 1$ and $n \le N$. We write
$$ [n, N] \to_* (m)^k_c $$ {#eq:indp-arrow}
if for each colouring of the $k$-subsets of $\{n, n + 1, \dots, N\}$ with $c$ colours there is a homogeneous set $H$ that is relatively large and has at least $m$ members. The **Paris-Harrington principle** says: for all $k, c \ge 1$ and all $m$ and $n$ there is a number $N$ with $[n, N] \to_* (m)^k_c$.
:::

If $N$ has the property, then each larger number has it too: we look only at the numbers up to $N$. A set with fewer than $k$ members has no $k$-subsets, and it is homogeneous for a silly reason. So the interesting case is $m > k$.

::: example ex:indp-small-intervals (Pairs, two colours, three members)
Let $k = c = 2$ and $m = 3$.

*From 1.* Of the numbers $1, \dots, 6$ take a homogeneous set with three members. Its smallest member is at most 4. If it is at most 3, the set is relatively large. The only triple with the smallest member 4 is $\{4, 5, 6\}$, and it is not relatively large. But there are always at least two homogeneous triples. To see this, count the angles with sides of different colours. At each point there are 5 pairs, so there are at most $2 \cdot 3 = 6$ such angles, and at most 36 in all. A triple that is not homogeneous has exactly two of them. So at most 18 of the 20 triples are not homogeneous. One of the two others is different from $\{4, 5, 6\}$, and so $[1, 6] \to_* (3)^2_2$. The number 5 is not enough: 12 colourings of the pairs of $1, \dots, 5$ have no homogeneous triple.

*From 2.* The numbers $2, \dots, 7$ are six numbers again, and each colouring has a homogeneous triple. But the triple may be among $4, 5, 6, 7$, and then it is too short. A program finds 24 colourings without a relatively large homogeneous set of at least three members. For the numbers $2, \dots, 8$ it finds none, so $[2, 8] \to_* (3)^2_2$.

*From 3.* The numbers $3, \dots, 9$ are not enough. There are 7230 colourings without such a set.

@fig:indp-relatively-large shows a colouring for the first case.
:::

::: figure fig:indp-relatively-large {fig=f13-indp-relatively-large width=0.75}
A colouring of the pairs of $1, \dots, 6$ with two colours, drawn as thick and thin lines. The triangle with the corners 2, 4 and 6 is thick on all sides. Its smallest corner is 2, and it has three corners, so it is relatively large.
:::

The start $n$ matters. When it grows, the triples and later the sets with 4, 5, 6 members are too short, and larger homogeneous sets are needed. So $N$ must grow with $n$, and faster than in the finite theorem of Ramsey, because the wanted size grows while we search.

## Why it is true

::: theorem thm:indp-paris-harrington-true (The principle is true) {lean="none: it needs the infinite theorem of Ramsey, which Mathlib does not have"}
For all $k, c \ge 1$ and all $m$ and $n$ there is a number $N$ with $[n, N] \to_* (m)^k_c$.
:::

::: proof
Fix $n$, $m$, $k$ and $c$. We call a colouring of the $k$-subsets of $\{n, \dots, N\}$ with $c$ colours *bad* if it has no homogeneous set that is relatively large and has at least $m$ members. Suppose that for each $N \ge n$ there is a bad colouring. The plan: we glue bad colourings together to one colouring of all $k$-subsets of $\{n, n + 1, \dots\}$, and then @thm:indp-ramsey gives a contradiction.

*Step 1: restrictions.* Let $f$ be a bad colouring for $N$ and let $n \le N' \le N$. Then the restriction of $f$ to the $k$-subsets of $\{n, \dots, N'\}$ is bad too, because a homogeneous set of the restriction is a homogeneous set of $f$.

*Step 2: rich colourings.* We call a bad colouring $f$ for $N$ *rich* if for each $M \ge N$ there is a bad colouring for $M$ whose restriction to $\{n, \dots, N\}$ is $f$. We show two things.

- There is a rich colouring for $N = n$. There are only finitely many colourings $f$ for $n$. If none of them were rich, each bad $f$ would have a number $M_f$ without a bad extension for $M_f$. By step 1 it would then have none for any larger number. Let $M$ be the largest of these numbers. There is a bad colouring for $M$, and its restriction to $n$ is one of the $f$. This is a contradiction.
- Each rich colouring $f$ for $N$ is the restriction of a rich colouring for $N + 1$. The colouring $f$ has only finitely many extensions to $N + 1$. If none of them were rich, there would again be a number $M > N$ for which none of them has a bad extension. But $f$ is rich and has a bad extension $h$ for $M$. The restriction of $h$ to $N + 1$ extends $f$, and $h$ extends it. This is a contradiction.

*Step 3: the limit.* By step 2 there are rich colourings $f_n, f_{n + 1}, f_{n + 2}, \dots$ such that $f_N$ is a colouring for $N$ and each one extends the one before. Together they give a colouring $F$ of all $k$-subsets of $\{n, n + 1, n + 2, \dots\}$, and the restriction of $F$ to each $N$ is bad.

*Step 4: a contradiction.* By @thm:indp-ramsey there is an infinite set $H$ that is homogeneous for $F$. Let $a = \min H$, and let $H'$ consist of the first $\max(a, m, 1)$ members of $H$. Then $\min H' = a$, so $H'$ is relatively large, and it has at least $m$ members. With $N = \max H'$, the set $H'$ is homogeneous for $f_N$. So $f_N$ is not bad.
:::

Steps 2 and 3 are the argument of the lemma of Kőnig. In @thm:psc-konig of F2 the tree consists of binary strings. Here the nodes of the tree are the bad colourings, a restriction stands below its extensions, and each node has finitely many successors.

The proof does not tell us how large $N$ is. It supposes that there is no $N$ and builds an infinite object. Two of its means are out of reach for $\mathsf{PA}$ in this form. It speaks about a colouring $F$ of an infinite set, and it uses the theorem of Ramsey for all $k$ at once. For the finite theorem of Ramsey one can use the same proof, and there the infinite sets can be avoided. Can they be avoided here too?

::: check chk:indp-ramsey

1. Which of the sets $\{1\}$, $\{2, 3\}$, $\{5, 6, 7, 8\}$ and $\{0\}$ are relatively large?
2. Let $k = 1$, $c = 2$ and $m = 1$. Find the smallest $N$ with $[2, N] \to_* (1)^1_2$.
3. In step 1 of the proof of @thm:indp-ramsey the set $X_{i + 1}$ is homogeneous for $f_i$. Why is it not enough to choose it homogeneous for $f_0$?
4. Where does the proof of @thm:indp-paris-harrington-true use that $H$ is infinite?
:::
