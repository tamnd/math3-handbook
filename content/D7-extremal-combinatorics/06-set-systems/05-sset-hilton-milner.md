---
title: Families without a common element
---

A star is a family with a trivial reason to be intersecting: all members have a common element. How large can an intersecting family be if there is no such reason? For $k = 2$ we saw the answer in @sec:sset-opening: three pairs that meet and have no common element are a triangle, so the size is 3 for each $n$. For larger $k$ the answer grows with $n$, but it stays far below the star when $n$ is large.

Here is a family with this property. Let $K = \{2, \dots, k + 1\}$, and take
$$ \mathcal{M} = \{ F \in \tbinom{[n]}{k} : 1 \in F, \; F \cap K \ne \emptyset \} \cup \{ K \} . $$ {#eq:sset-hm-family}
The members with 1 meet each other in 1, and they meet $K$ by their definition. No element is common to all: the element 1 is not in $K$, and for each $z \in K$ there is a member that contains 1 and not $z$, if $k \ge 2$. There are $\binom{n-1}{k-1}$ sets with 1, and $\binom{n-k-1}{k-1}$ of them miss $K$.

::: theorem thm:sset-hilton-milner (Hilton and Milner)
Let $k \ge 2$ and $n > 2k$. Let $\mathcal{F}$ be a nonempty intersecting family of $k$-sets in $[n]$ such that no element lies in all members. Then
$$ \lvert \mathcal{F} \rvert \le \binom{n-1}{k-1} - \binom{n-k-1}{k-1} + 1 . $$ {#eq:sset-hilton-milner}
The family $\mathcal{M}$ shows that this bound is the best possible.
:::

For $k \ge 2$ and $n > 2k$ we have $\binom{n-k-1}{k-1} \ge \binom{k}{k-1} = k \ge 2$. So the bound is smaller than $\binom{n-1}{k-1}$. This gives a second proof that only stars reach equality in @thm:sset-ekr.

::: example ex:sset-hm-numbers (How far below the star?)
For $n = 7$ and $k = 3$ the star has $\binom{6}{2} = 15$ members, and the bound of Hilton and Milner is $15 - \binom{3}{2} + 1 = 13$. For $n = 8$ and $k = 3$ the numbers are 21 and $21 - \binom{4}{2} + 1 = 16$. For $n = 9$ and $k = 4$ they are 56 and $56 - \binom{4}{3} + 1 = 53$. For fixed $k = 3$ the star has about $n^2/2$ members, and the bound is $\binom{n-1}{2} - \binom{n-4}{2} + 1 = 3n - 8$. @fig:sset-hilton-milner shows both families for $n = 7$ and $k = 3$.

For $k = 3$ there is a second family of the size $3n - 8$: all triples that have at least two elements in $\{1, 2, 3\}$. These are the triple $123$ and $3(n-3)$ others.
:::

::: figure fig:sset-hilton-milner {fig=d7-sset-hilton-milner width=1}
Two intersecting families of triples in $[7]$. Each row is one triple, with filled points for its elements. (a) The star of 1 has 15 members, and all rows have the point 1. (b) The family $\mathcal{M}$ has 13 members. It arises from the star when we remove the triples $156, 157, 167$ and add $K = 234$.
:::

## The proof

We follow P. Frankl and Z. Füredi. The plan: we apply shifts as long as the family keeps the property that no element is common. At the end every two members meet inside a set $Y$ with only $2k$ elements. Then we count the members by their traces on $Y$. The traces of size $i < k$ are intersecting families of smaller sets, so we can use induction on $k$.

One thing can go wrong. A shift can create a common element. This happens only in a special case, and there we use fewer shifts.

::: pitfall pit:sset-shift-trivial (A shift can create a common element)
The family $123, 145, 246$ is intersecting and no element is common to all three triples. But $S_{12}$ replaces $246$ by $146$, and the new family $123, 145, 146$ has the common element 1. So the final family of all shifts can be a part of a star, and then it gives no information on @eq:sset-hilton-milner.
:::

::: proof {of=thm:sset-hilton-milner}
We use induction on $k$. So let $k \ge 2$, and assume the theorem for all $i$ with $2 \le i < k$. For $k = 2$ nothing is assumed. Let $\mathcal{F}$ have the largest size among all intersecting families of $k$-sets in $[n]$ without a common element.

*Step 1: shifts.* We apply shifts $S_{ij}$ with $i < j$ that change the family, as long as the result has no common element. By @prop:sset-shift the family stays intersecting, its size stays the same, and the process stops. There are two cases.

*Case 1.* The family at the end is stable under all shifts. We let $Y = [2k]$.

*Case 2.* The family at the end, which we again call $\mathcal{F}$, has no common element, but some $S_{ij}(\mathcal{F})$ has a common element $z$. We show that $z = i$. If $z$ is not $i$ or $j$, then $z$ lies in all members of $\mathcal{F}$, because a shift changes only $i$ and $j$. If $z = j$, then no member has lost $j$, so $S_{ij}(\mathcal{F}) = \mathcal{F}$. Both are impossible. So all members of $S_{ij}(\mathcal{F})$ contain $i$, and each member of $\mathcal{F}$ contains $i$ or $j$.

We keep $\mathcal{F}$ and write $x = i$ and $y = j$. Every member meets $\{x, y\}$. So each $k$-set that contains both $x$ and $y$ meets all members. We can add all these sets, and the family stays intersecting without a common element. Since $\mathcal{F}$ has the largest size, they are all in $\mathcal{F}$ already.

Now we apply only shifts $S_{ab}$ with $a, b \notin \{x, y\}$. They do not change the trace of a member on $\{x, y\}$. The $k$-sets that contain $x$ and $y$ are all in the family, so none of them moves. Their only common elements are $x$ and $y$, since $n > k$. Some member does not contain $x$, and some member does not contain $y$, and this stays true. So no common element appears. At the end the family is stable under all these shifts. We let $Y$ consist of $x$, $y$ and the $2k - 2$ smallest elements of $[n] \setminus \{x, y\}$.

*Step 2: all members meet inside $Y$.* We claim that
$$ F \cap F' \cap Y \ne \emptyset \quad \text{for all } F, F' \in \mathcal{F} . $$ {#eq:sset-meet-in-y}
Suppose that this is false, and take $F, F'$ with $F \cap F' \cap Y = \emptyset$ such that $\lvert F \cap F' \rvert$ is as small as possible. Here $F = F'$ is allowed. The family is intersecting, so there is an element $j \in F \cap F'$, and $j \notin Y$. Both $F$ and $F'$ have at most $k - 1$ elements in $Y$, and these elements are different.

We look for an element $i \in Y$ with $i \notin F \cup F'$. In Case 1 it exists, because $2(k-1) < 2k$. In Case 2 we want $i$ in $Y \setminus \{x, y\}$, which has $2k - 2$ elements. Each of $F$ and $F'$ uses at least one of its places in $Y$ for $x$ or $y$. So at most $2(k-2)$ elements of $Y \setminus \{x, y\}$ are in $F \cup F'$, and $i$ exists.

In both cases $i < j$, because $Y$ was made from the smallest elements, and the family is stable under $S_{ij}$. So $F'' = (F \setminus \{j\}) \cup \{i\}$ is in $\mathcal{F}$. Since $i \notin F'$, we have $F'' \cap F' = (F \cap F') \setminus \{j\}$. This set is smaller and has no element in $Y$. This contradicts the choice of $F$ and $F'$.

*Step 3: traces.* For $0 \le i \le k$ let $\mathcal{A}_i$ be the family of the sets $F \cap Y$ with $F \in \mathcal{F}$ and $\lvert F \cap Y \rvert = i$. By @eq:sset-meet-in-y every two sets in $\mathcal{A}_0 \cup \dots \cup \mathcal{A}_k$ meet. We need three bounds.

- $\mathcal{A}_0 = \emptyset$, and $\mathcal{A}_1 = \emptyset$. For if $\{z\} \in \mathcal{A}_1$, then $z$ lies in every trace, so in every member of $\mathcal{F}$.
- $\lvert \mathcal{A}_k \rvert \le \binom{2k-1}{k-1}$. This is @thm:sset-ekr for $k$-sets in the set $Y$ with $2k$ elements.
- For $2 \le i \le k - 1$ we have $\lvert \mathcal{A}_i \rvert \le \binom{2k-1}{i-1} - \binom{k-1}{i-1}$.

The third bound has two cases, and it is trivial if $\mathcal{A}_i$ is empty. First, let no element be common to all sets in $\mathcal{A}_i$. By the induction hypothesis for $i$-sets in $Y$, which has $2k > 2i$ elements, $\lvert \mathcal{A}_i \rvert \le \binom{2k-1}{i-1} - \binom{2k-i-1}{i-1} + 1$. Here $2k - i - 1 \ge k$, and
$$ \binom{2k-i-1}{i-1} \ge \binom{k}{i-1} = \binom{k-1}{i-1} + \binom{k-1}{i-2} \ge \binom{k-1}{i-1} + 1 . $$
Second, let $z$ be common to all sets in $\mathcal{A}_i$. Some member $F$ of $\mathcal{F}$ does not contain $z$. Let $T = F \cap Y$, so $\lvert T \rvert \le k$. Each set in $\mathcal{A}_i$ contains $z$ and meets $T$. At least $\binom{2k - 1 - k}{i-1} = \binom{k-1}{i-1}$ of the $i$-sets in $Y$ that contain $z$ do not meet $T$. This gives the bound.

*Step 4: the sum.* A member $F$ with $\lvert F \cap Y \rvert = i$ is given by its trace and by $k - i$ elements outside $Y$. The third bound also gives $0$ for $i = 1$, and for $i = k$ we have $\binom{2k-1}{k-1} = \binom{2k-1}{k-1} - \binom{k-1}{k-1} + 1$. So
$$ \lvert \mathcal{F} \rvert \le \sum_{i=1}^{k} \lvert \mathcal{A}_i \rvert \binom{n-2k}{k-i} \le 1 + \sum_{i=1}^{k} \left( \binom{2k-1}{i-1} - \binom{k-1}{i-1} \right) \binom{n-2k}{k-i} . $$
We use the identity of Vandermonde two times. It gives $\sum_i \binom{2k-1}{i-1} \binom{n-2k}{k-i} = \binom{n-1}{k-1}$ and $\sum_i \binom{k-1}{i-1} \binom{n-2k}{k-i} = \binom{n-k-1}{k-1}$. This is @eq:sset-hilton-milner.
:::

## More than one common element

What if every two members must have at least $t$ common elements? A natural candidate is the family of all $k$-sets that contain $[t]$. It is not always the best. For $0 \le r \le k - t$ with $t + 2r \le n$ let
$$ \mathcal{F}_r = \{ F \in \tbinom{[n]}{k} : \lvert F \cap [t + 2r] \rvert \ge t + r \} . $$ {#eq:sset-ak-family}
Two members of $\mathcal{F}_r$ have at least $2(t + r) - (t + 2r) = t$ common elements in $[t + 2r]$. The first candidate is $\mathcal{F}_0$.

::: theorem thm:sset-ahlswede-khachatrian (Ahlswede and Khachatrian, stated without proof)
Let $1 \le t \le k \le n$, and let $\mathcal{F}$ be a family of $k$-sets in $[n]$ such that every two members have at least $t$ common elements. Then $\lvert \mathcal{F} \rvert$ is at most the largest of the numbers $\lvert \mathcal{F}_r \rvert$ with $0 \le r \le k - t$ and $t + 2r \le n$.
:::

We do not prove this theorem here. The proof is in [@ahlswedekhachatrian1997]. It uses shifts and an exchange argument of a new kind. The family $\mathcal{F}_0$ is best exactly for $n \ge (t+1)(k-t+1)$, and the bound in this range is due to R. M. Wilson [@wilson1984]. For $t = 1$ this is $n \ge 2k$.

::: example ex:sset-ak (Two common elements)
Let $n = 8$, $k = 4$ and $t = 2$. The family $\mathcal{F}_0$ has $\binom{6}{2} = 15$ members. The family $\mathcal{F}_1$ consists of the 4-sets with at least 3 elements in $[4]$, and it has $1 + 4 \cdot 4 = 17$. The family $\mathcal{F}_2$ consists of the 4-sets in $[6]$, and it has 15. So the largest size is 17. Here $(t+1)(k-t+1) = 9$, so $n = 8$ is below the range of $\mathcal{F}_0$.
:::

::: check chk:sset-hilton-milner
1. What does @eq:sset-hilton-milner say for $k = 2$?
2. Where does Step 1 use that $\mathcal{F}$ has the largest size?
3. For $n = 9$, $k = 4$ and $t = 2$, compute $\lvert \mathcal{F}_0 \rvert$ and $\lvert \mathcal{F}_1 \rvert$.
:::
