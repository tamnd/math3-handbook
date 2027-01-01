---
title: The major index of standard tableaux
---

The opening counted fillings by the sum of their entries, with one variable $q$. In this section we put $x_i = q^{i-1}$ in a quasisymmetric function. Each function $F_{n, D}$ then becomes one power of $q$ over a fixed denominator. Applied to Schur functions, this turns the hook formula of @cor:schf-stable-hook into a statement about the descents of standard tableaux.

## The principal specialization

We use the $q$-Pochhammer symbol $(q)_n = (q; q)_n = (1 - q)(1 - q^2) \cdots (1 - q^n)$ of @eq:ptid-q-pochhammer. For $f \in \operatorname{QSym}$ we write $f(1, q, q^2, \dots)$ for the power series that we get from $x_i = q^{i-1}$. Each power of $q$ comes from finitely many monomials, since $x_i$ with $i > m + 1$ only gives powers above $q^m$. The map $f \mapsto f(1, q, q^2, \dots)$ is a ring homomorphism, because it substitutes values for the variables, as in @def:symf-principal for $\Lambda$.

::: proposition prop:qsym-principal (The principal specialization of F) {lean="none: Mathlib has no quasisymmetric functions"}
Let $n \ge 0$ and $D \subseteq \{1, \dots, n - 1\}$. In $\mathbb{Z}[\![q]\!]$,

$$ F_{n, D}(1, q, q^2, \dots) = \frac{q^{\sum_{j \in D} (n - j)}}{(q)_n} . $$ {#eq:qsym-principal}
:::

::: proof
A sequence $i_1 \le \dots \le i_n$ in @eq:qsym-fundamental gives $q^{\sum_m (i_m - 1)}$. Put $g_0 = i_1 - 1$ and $g_j = i_{j+1} - i_j$ for $1 \le j \le n - 1$. All $g_j$ are $\ge 0$, and $g_j \ge 1$ for $j \in D$. Conversely, such numbers $g_0, \dots, g_{n-1}$ give back the sequence by $i_m = 1 + g_0 + \dots + g_{m-1}$. Each $g_j$ occurs in the terms $i_m - 1$ with $m > j$, that is in $n - j$ terms. So

$$ \sum_{m=1}^{n} (i_m - 1) = \sum_{j=0}^{n-1} (n - j) \, g_j . $$

The numbers $g_j$ are free, so the sum over the sequences is a product of geometric series. The factor of $j$ is $1/(1 - q^{n-j})$ for $j \notin D$, and $q^{n-j}/(1 - q^{n-j})$ for $j \in D$. The denominators together give $(q)_n$, because $n - j$ runs through $1, \dots, n$.
:::

For a word $w$ of length $n$ we put $\operatorname{comaj}(w) = \sum_{j \in \operatorname{Des}(w)} (n - j)$. Together with @eq:qsym-from-zero and @thm:qsym-fundamental-lemma, the proposition counts the P-partitions with values from $0$:

$$ \sum_{\sigma \colon P \to \{0, 1, \dots\}} q^{\sum_t \sigma(t)} = \frac{1}{(q)_n} \sum_{w \in \mathcal{L}(P, \theta)} q^{\operatorname{comaj}(w)} . $$ {#eq:qsym-p-partition-q}

For the poset $V$ with the natural labeling, the words are $123$ and $132$, with $\operatorname{comaj} = 0$ and $1$. So the sum is $(1 + q)/(q)_3$, which is @eq:qsym-opening-second. The one strict step of the word $132$ sits at the place $2$, and it gives the factor $q^{3 - 2}$.

## The major index of a tableau

For $T \in \operatorname{SYT}(\lambda/\mu)$ with $n$ cells, the major index is $\operatorname{maj}(T) = \sum_{j \in \operatorname{Des}(T)} j$, as for permutations in @def:pst-major-index. We also put $\operatorname{comaj}(T) = \sum_{j \in \operatorname{Des}(T)} (n - j)$. The two statistics differ on single tableaux. The tableau with rows $1\,2 \mid 3$ has the descent set $\{2\}$, so $\operatorname{maj} = 2$ and $\operatorname{comaj} = 1$. The tableau with rows $1\,3 \mid 2$ has $\operatorname{maj} = 1$ and $\operatorname{comaj} = 2$. The two sums over the shape $(2, 1)$ agree, and both are $q + q^2$. The next theorem shows that this holds for every shape.

We write $[m] = [m]_q$ for the $q$-integer of @def:qan-q-integer and $[n]!$ for the $q$-factorial of @def:qan-q-factorial. As in @cor:schf-stable-hook, $h(c)$ is the hook length of the cell $c$, and $n(\lambda) = \sum_i (i - 1) \lambda_i$.

::: theorem thm:qsym-major-hook (The major index and the hooks) {lean="none: Mathlib has no ring of symmetric functions in infinitely many variables"}
Let $\lambda$ be a partition of $n$. Then

$$ \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{maj}(T)} = \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{comaj}(T)} = \frac{q^{n(\lambda)} \, [n]!}{\prod_{c \in \lambda} [h(c)]} . $$ {#eq:qsym-major-hook}
:::

::: proof
The plan of the proof has four steps:

1. specialize @thm:qsym-schur with @prop:qsym-principal;
2. compare with @eq:schf-stable-hook, which gives the sum of $q^{\operatorname{comaj}(T)}$;
3. reverse the order of the variables, which turns each descent $j$ into $n - j$;
4. conclude that the sum of $q^{\operatorname{maj}(T)}$ is the same.

For $n = 0$ both sides are $1$, so let $n \ge 1$.

Step 1. By @eq:qsym-schur and @eq:qsym-principal,

$$ s_\lambda(1, q, q^2, \dots) = \frac{1}{(q)_n} \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{comaj}(T)} . $$

Step 2. By @eq:schf-stable-hook the left side is $q^{n(\lambda)} / \prod_{c} (1 - q^{h(c)})$. Multiply by $(q)_n$. Now $1 - q^m = (1 - q)[m]$, so $(q)_n = (1 - q)^n [n]!$. The shape has $n$ cells, so $\prod_c (1 - q^{h(c)}) = (1 - q)^n \prod_c [h(c)]$. The factors $(1 - q)^n$ cancel, and the sum of $q^{\operatorname{comaj}(T)}$ is the right side of @eq:qsym-major-hook.

Step 3. Fix $N \ge n$ and work in the variables $x_1, \dots, x_N$. For $D \subseteq \{1, \dots, n - 1\}$ let $n - D = \{n - j : j \in D\}$. The map $x_i \mapsto x_{N+1-i}$ sends $F_{n, D}(x_1, \dots, x_N)$ to $F_{n, n - D}(x_1, \dots, x_N)$. Indeed, a sequence $i_1 \le \dots \le i_n$ with strict steps at $D$ goes to the sequence $N + 1 - i_n \le \dots \le N + 1 - i_1$. Its step from place $n - j$ to $n - j + 1$ is the old step from $j$ to $j + 1$, read backward. So it has its strict steps at $n - D$. The function $s_\lambda(x_1, \dots, x_N)$ is symmetric, so the map does not change it. By @eq:qsym-schur,

$$ \sum_{T} F_{n, \operatorname{Des}(T)}(x_1, \dots, x_N) = \sum_{T} F_{n, n - \operatorname{Des}(T)}(x_1, \dots, x_N) . $$

The $F_{n, D}(x_1, \dots, x_N)$ are linearly independent. Indeed, for $\alpha \vDash n$ we have $\ell(\alpha) \le n \le N$, so $M_\alpha(x_1, \dots, x_N)$ contains the monomial $x_1^{\alpha_1} \cdots x_k^{\alpha_k}$. So these $M_\alpha$ are nonzero, and they are independent, because no monomial lies in two of them. Part 2 of @prop:qsym-bases holds in $N$ variables too, and its triangular matrix is invertible. Hence each set $D$ occurs as often among the sets $\operatorname{Des}(T)$ as among the sets $n - \operatorname{Des}(T)$.

Step 4. For each $T$, $\operatorname{comaj}(T)$ is the sum of the elements of $n - \operatorname{Des}(T)$. By step 3, the multiset of these sets is the multiset of the sets $\operatorname{Des}(T)$. So the sum of $q^{\operatorname{comaj}(T)}$ equals the sum of $q^{\operatorname{maj}(T)}$, and step 2 ends the proof.
:::

The shape $(3, 2)$ has five standard tableaux:

| $T$ | $\operatorname{Des}(T)$ | $\operatorname{maj}(T)$ |
| --- | --- | --- |
| $1\,2\,3 \mid 4\,5$ | $\{3\}$ | $3$ |
| $1\,2\,5 \mid 3\,4$ | $\{2\}$ | $2$ |
| $1\,2\,4 \mid 3\,5$ | $\{2, 4\}$ | $6$ |
| $1\,3\,5 \mid 2\,4$ | $\{1, 3\}$ | $4$ |
| $1\,3\,4 \mid 2\,5$ | $\{1, 4\}$ | $5$ |

The sum is $q^2 + q^3 + q^4 + q^5 + q^6 = q^2 [5]$. On the other side, $n(\lambda) = 2$ and the hook lengths are $4, 3, 1$ in the first row and $2, 1$ in the second. So the right side of @eq:qsym-major-hook is $q^2 [5]! / ([4][3][2]) = q^2 [5]$. At $q = 1$ the theorem is the hook length formula $f^\lambda = n! / \prod_c h(c)$. The package computes both sides of @eq:qsym-major-hook as polynomials for all partitions with $\lvert \lambda \rvert \le 9$, and they agree.

::: check chk:qsym-major-index
1. Use @eq:qsym-principal to find $e_n(1, q, q^2, \dots)$ and $h_n(1, q, q^2, \dots)$.
2. Find the sum of $q^{\operatorname{maj}(T)}$ over the two standard tableaux of shape $(2, 2)$, and compare with @eq:qsym-major-hook.
3. For the poset $V$ with the strict labeling, use @eq:qsym-p-partition-q to count the maps $\sigma \colon V \to \{0, 1, \dots\}$ with $\sigma(a) < \sigma(b)$ and $\sigma(a) < \sigma(c)$ by their sum.
:::
