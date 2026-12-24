---
title: Few intersection sizes
---

## Two theorems with one proof

In @thm:ldim-fisher the intersections of two sets have one size. Now we allow $s$ sizes, and all members have the same size $k$. @thm:sset-ekr of Chapter 6 is of this type: there the size 0 is forbidden, and all sizes $1, \dots, k - 1$ are allowed. What does the number $s$ say about the family, if we know nothing else?

::: theorem thm:ldim-ray-chaudhuri-wilson (Ray-Chaudhuri-Wilson)
Let $0 \le k \le n$, let $L \subseteq \{0, 1, \dots, k - 1\}$ be a set of $s$ integers, and let $\mathcal{F}$ be a family of $k$-subsets of $[n]$ such that $\lvert A \cap B \rvert \in L$ for all $A \ne B$ in $\mathcal{F}$. Then $\lvert \mathcal{F} \rvert \le \binom{n}{s}$.
:::

This is the **Ray-Chaudhuri-Wilson theorem** [@raychaudhuri1975]. For $L = \{0, \dots, k - 1\}$ we have $s = k$, and the family of all $k$-sets attains the bound. The next theorem replaces the integers by their classes modulo a prime. It is the **Frankl-Wilson theorem** [@franklwilson1981].

::: theorem thm:ldim-frankl-wilson (Frankl-Wilson)
Let $p$ be a prime, let $0 \le k \le n$, and let $L$ be a set of $s$ residue classes modulo $p$ such that $s \le k$ and the class of $k$ is not in $L$. Let $\mathcal{F}$ be a family of $k$-subsets of $[n]$ such that the class of $\lvert A \cap B \rvert$ is in $L$ for all $A \ne B$ in $\mathcal{F}$. Then $\lvert \mathcal{F} \rvert \le \binom{n}{s}$.
:::

The number of allowed sizes in the second theorem can be large, although $s \le p - 1$ is small. For $p = 3$ and $k = 8$ the sizes $0, 1, 3, 4, 6, 7$ are allowed, and the bound is $\binom{n}{2}$.

The tool for both is a matrix that counts inclusions. Let $\mathcal{F}$ be a family of $k$-subsets of $[n]$. For $0 \le i \le k$ the *inclusion matrix* $N_i$ has a row for each $I \in \binom{[n]}{i}$ and a column for each $A \in \mathcal{F}$. The entry is 1 if $I \subseteq A$, and 0 if not. So $N_0$ is one row of ones, and $N_1$ has the incidence vectors of the members as columns. All entries are integers, and we take all ranks over the field $\mathbb{Q}$.

::: lemma lem:ldim-inclusion (Two facts on inclusion matrices)
Let $\mathcal{F}$ be a family of $k$-subsets of $[n]$.

1. For $0 \le i \le k$ the entry of $N_i^{\mathsf T} N_i$ at $(A, B)$ is $\binom{\lvert A \cap B \rvert}{i}$.
2. For $0 \le i \le s \le k$ each row of $N_i$ is a linear combination of the rows of $N_s$, over $\mathbb{Q}$.
:::

::: proof
The entry at $(A, B)$ in part 1 is the number of $i$-sets $I$ with $I \subseteq A$ and $I \subseteq B$. These are the $i$-subsets of $A \cap B$.

For part 2 fix an $i$-set $I$, and add the rows of $N_s$ that belong to the $s$-sets $S \supseteq I$. The entry of the sum at $A$ is the number of $s$-sets $S$ with $I \subseteq S \subseteq A$. If $I \not\subseteq A$ it is 0. If $I \subseteq A$ it is the number of ways to choose the other $s - i$ elements of $S$ in $A \setminus I$, and this is $\binom{k-i}{s-i}$. So the sum is $\binom{k-i}{s-i}$ times the row $I$ of $N_i$. Since $i \le s \le k$, this number is at least 1, and we can divide by it in $\mathbb{Q}$.
:::

::: proof {of=thm:ldim-ray-chaudhuri-wilson}
Let $f(x) = \prod_{l \in L} (x - l)$. This is a polynomial of degree $s$ with integer coefficients. We write it as a combination of binomial coefficients,

$$ f(x) = \sum_{i=0}^{s} a_i \binom{x}{i} \quad \text{with integers } a_0, \dots, a_s . $$ {#eq:ldim-binomial-basis}

This is possible, by induction on the number of factors. The empty product is $\binom{x}{0}$, and $(x - l) \binom{x}{i} = (i + 1) \binom{x}{i+1} + (i - l) \binom{x}{i}$.

Define $M = \sum_{i=0}^{s} a_i N_i^{\mathsf T} N_i$. This is a square integer matrix with a row and a column for each member of $\mathcal{F}$. By @lem:ldim-inclusion and @eq:ldim-binomial-basis its entry at $(A, B)$ is $f(\lvert A \cap B \rvert)$. For $A \ne B$ this is 0, because $\lvert A \cap B \rvert \in L$. For $A = B$ it is $f(k)$, and this is not 0, because $k \notin L$. So $M$ is a nonzero multiple of the identity matrix, and its rank is $\lvert \mathcal{F} \rvert$.

Each row of $M$ is a combination of rows of $N_0, \dots, N_s$. Here $s \le k$, since $L$ has $s$ elements in $\{0, \dots, k - 1\}$. By @lem:ldim-inclusion all these rows are in the row space of $N_s$ over $\mathbb{Q}$. So $\lvert \mathcal{F} \rvert = \operatorname{rank} M \le \operatorname{rank} N_s \le \binom{n}{s}$.
:::

::: proof {of=thm:ldim-frankl-wilson}
For each class in $L$ choose the representative $l \in \{0, \dots, p - 1\}$, and define $f$, the integers $a_i$ and the integer matrix $M$ as in the last proof. The entry of $M$ at $(A, B)$ is again $f(\lvert A \cap B \rvert)$. For $A \ne B$ one factor is divisible by $p$, so the entry is divisible by $p$. For $A = B$ the entry is $f(k) = \prod_l (k - l)$. No factor is divisible by $p$, and $p$ is prime, so $f(k)$ is not divisible by $p$.

So modulo $p$ the matrix $M$ is a nonzero multiple of the identity matrix, and $\det M$ is not divisible by $p$. Then $\det M \ne 0$ as an integer, and $M$ has the rank $\lvert \mathcal{F} \rvert$ over $\mathbb{Q}$. The last step is the same as before, since $s \le k$ is given: the row space of $M$ over $\mathbb{Q}$ is contained in the row space of $N_s$, so $\lvert \mathcal{F} \rvert \le \binom{n}{s}$.
:::

The second proof uses two fields. The prime $p$ shows that the determinant is not 0. The rank is taken over $\mathbb{Q}$, where we can divide by $\binom{k-i}{s-i}$. This number may be divisible by $p$, so the second step can fail over $\mathbb{F}_p$.

::: pitfall pit:ldim-rank-mod-p (Do not take the rank modulo $p$)
Let $\mathcal{F}$ be all 10 triples in $[5]$. The matrix $N_2$ has 10 rows and 10 columns. Over $\mathbb{Q}$ its rank is 10, but over $\mathbb{F}_2$ its rank is only 6. The condition $s \le k$ is needed too. For $k = 1$, $p = 5$ and $L = \{0, 2\}$ the two sets $\{1\}$ and $\{2\}$ in $[2]$ are allowed. We have $s = 2$ and $\binom{2}{2} = 1$, so the bound would be false.
:::

@fig:ldim-intersections shows the matrices of the proof for the same family of triples.

::: figure fig:ldim-intersections {fig=d7-ldim-intersections width=1}
The family of all 10 triples in $[5]$ with $L = \{1, 2\}$. Left: the inclusion matrix $N_2$. Its rows are the 10 pairs and its columns the 10 triples, and a filled cell is a 1. Middle: $N_2^{\mathsf T} N_2$, with the entries 3 on the diagonal, 1 for two triples with 2 common elements, and 0 for 1 common element. Right: the combination $M = 2 N_2^{\mathsf T} N_2 - 2 N_1^{\mathsf T} N_1 + 2 N_0^{\mathsf T} N_0$ is twice the identity matrix, so its determinant is $2^{10} \ne 0$.
:::

::: example ex:ldim-triples (All triples in $[5]$)
Two different triples in $[5]$ have 1 or 2 common elements, so $L = \{1, 2\}$ and $s = 2$. The bound is $\binom{5}{2} = 10$, and it is attained. Here $f(x) = (x - 1)(x - 2) = 2 \binom{x}{2} - 2 \binom{x}{1} + 2 \binom{x}{0}$. For $x = 3$ the value is $6 - 6 + 2 = 2$, for $x = 2$ it is $2 - 4 + 2 = 0$, and for $x = 1$ it is $0 - 2 + 2 = 0$. These are the numbers in the right part of @fig:ldim-intersections.
:::

## What the bounds say

For large $n$ the bound of @thm:ldim-ray-chaudhuri-wilson has the order $n^s$, and it does not depend on $k$. A simple family shows that the order can be right. For $L = \{0, 1\}$ and $k = 3$ the triples with at most one common point each use 3 pairs, and no pair is used twice. So there are at most $\frac13 \binom{n}{2}$ of them, and triple systems of this size exist for infinitely many $n$. The bound $\binom{n}{2}$ has the right order and a constant that is 3 times too large. For other sets $L$ the right order can be smaller than $n^s$.

A special case of equality has $n = 23$ and $k = 7$. There are 253 sets with 7 elements in $[23]$ such that every two of them have 1 or 3 common elements, and $253 = \binom{23}{2}$. This is the Steiner system with the parameters $(4, 7, 23)$. We state this without proof [@witt1938; @raychaudhuri1975].

How do the bounds compare with Chapter 6? For $n \ge 2k$ @thm:sset-ekr gives $\binom{n-1}{k-1}$ for families with $L = \{1, \dots, k - 1\}$. The theorem of this section gives $\binom{n}{k-1}$, and this is $\frac{n}{n-k+1}$ times larger. So for the full interval of sizes the older theorem is better. The strength of the new bounds is that they accept every set $L$, and that a prime can put many sizes into few classes.

The members may also have different sizes. Then the bound is $\sum_{i \le s} \binom{n}{i}$, and @exr:ldim-nonuniform proves it with polynomials instead of matrices. For a modulus that is not prime, the product $\prod_l (k - l)$ can be divisible by the modulus although no factor is. The proof breaks at this point, and the bound is false too: see @exr:ldim-mod-six.

::: check chk:ldim-intersections
1. What do @thm:ldim-ray-chaudhuri-wilson and @thm:ldim-fisher say about 4-sets in $[n]$ with exactly 2 common elements for each two?
2. Let $p = 2$ and let $k$ be odd. Which rule on intersections does $L = \{0\}$ give, and what is the bound?
3. For $L = \{0, 2\}$ write $f(x) = x(x - 2)$ in the form of @eq:ldim-binomial-basis.
:::
