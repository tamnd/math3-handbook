---
title: Exercises
---

::: exercise exr:rskc-25314 {level=1}
Compute $P(w)$ and $Q(w)$ for $w = 2\,5\,3\,1\,4$, and write down the tableau after each letter. Check @thm:rskc-schensted for this word.
:::

::: exercise exr:rskc-inverse-pair {level=1}
Find the permutation $w \in S_5$ with $P(w) = 1\,3\,5 \mid 2\,4$ and $Q(w) = 1\,2\,4 \mid 3\,5$ by reverse bumping. Then check your answer by insertion.
:::

::: exercise exr:rskc-word-11221 {level=1}
Insert the word $1\,1\,2\,2\,1$ letter by letter, and give $P$ and $Q$. Which row does each letter end in?
:::

::: exercise exr:rskc-matrix-array {level=1}
Let $A$ be the matrix with the rows $1\;0\;1$, $1\;1\;0$ and $0\;1\;1$. Write down its two-line array and its pair $(P, Q)$. Then compute the pair of $A^{\mathsf{T}}$, and compare with part 2 of @thm:rskc-symmetry.
:::

::: exercise exr:rskc-knuth-s3 {level=1}
Split $S_3$ into Knuth classes by direct calculation. Check that the words of each class have one insertion tableau $P$, and that the class has $f^\lambda$ elements, where $\lambda$ is the shape of $P$.
:::

::: exercise exr:rskc-u2 {level=2}
Let $\lambda = (n - k, k)$. For a standard tableau $T$ of shape $\lambda$ and $1 \le i \le n$, let $\varepsilon_i(T) = +1$ if $i$ lies in row $1$ and $\varepsilon_i(T) = -1$ if $i$ lies in row $2$. To a pair $(P, Q)$ of standard tableaux of shape $\lambda$, attach the path with the $2n$ steps $\varepsilon_1(P), \dots, \varepsilon_n(P), -\varepsilon_n(Q), \dots, -\varepsilon_1(Q)$. Show that this gives a bijection from these pairs, for all $k$, to the [[dyck-path|Dyck paths]] with $2n$ steps. Deduce $u_2(n) = C_n$.
:::

::: exercise exr:rskc-erdos-szekeres {level=2}
Let $a, b \ge 1$. Use the Robinson-Schensted correspondence to show that every sequence of $ab + 1$ different real numbers has an increasing subsequence of length $a + 1$ or a decreasing subsequence of length $b + 1$. Find a permutation of $ab$ letters that has neither.
:::

::: exercise exr:rskc-odd-small {level=2}
List the involutions in $S_4$ with their insertion tableaux. Check that the number of fixed points equals the number of columns of odd length of the shape.
:::

::: exercise exr:rskc-tail {level=2}
Let $1 \le k \le n$. Show that

$$ \Pr(l_n \ge k) \le \binom{n}{k} \frac{1}{k!} \le \frac{n^k}{(k!)^2} . $$

Use $k! \ge (k/e)^k$ to deduce that $\Pr(l_n \ge 3\sqrt{n}) \to 0$ as $n \to \infty$.
:::

::: exercise exr:rskc-u3-compute {level=2 compute=true}
Expand the determinant of @thm:rskc-gessel for $k = 3$ as a polynomial in $I_0$, $I_1$ and $I_2$. With the package `rsk`, compute $u_3(n)$ for $n \le 15$ from it, and compare with the sum over shapes.
:::

::: exercise exr:rskc-lean-row {level=2}
In Lean, define the insertion of $x$ into a row as a function `rowInsert (x : Nat) : List Nat → List Nat × Option Nat`, which returns the new row and the bumped letter. Prove that it maps a weakly increasing row to a weakly increasing row, written with `List.Pairwise (· ≤ ·)`. How does it differ from `List.orderedInsert` of Mathlib?
:::

::: exercise exr:rskc-major {level=3}
Show that $\sum_{w \in S_n} q^{\operatorname{maj}(w)} = [n]!$. Put $x = (1, q, q^2, \dots)$ in $h_1^n = \sum_\lambda f^\lambda s_\lambda$, and use @prop:rskc-descents and the results of @sec:qsym-major-index.
:::

::: exercise exr:rskc-odd-columns {level=3}
Let $w \in S_n$ be an involution with $k$ fixed points. Show that the shape of $P(w)$ has exactly $k$ columns of odd length. Look at the corners $(i, i)$ of the growth diagram, and at the number $\lambda_1 - \lambda_2 + \lambda_3 - \lambda_4 + \cdots$.
:::

::: exercise exr:rskc-even-columns {level=3}
Show that in $\mathbb{Z}[\![x]\!]$

$$ \sum_{\lambda \colon \text{all columns of even length}} s_\lambda(x) = \prod_{i < j} \frac{1}{1 - x_i x_j} . $$

First show that the number of columns of odd length of $P$ is the trace of $A$ for a symmetric matrix $A$. Standardize the array of $A$, and use @exr:rskc-odd-columns.
:::

::: exercise exr:rskc-greedy {level=3}
Let $w = 2\,3\,6\,1\,4\,5$. Find $a_1(w)$ and $a_2(w)$. Show that no two disjoint increasing subsequences with $a_2(w)$ places in all contain one with $a_1(w)$ places. So a best union for $k = 2$ need not contain a best one for $k = 1$.
:::

::: exercise exr:rskc-descent-pairs {level=3}
Let $\alpha, \beta \vDash n$. Show that the number of $w \in S_n$ with $\operatorname{Des}(w) = D(\alpha)$ and $\operatorname{Des}(w^{-1}) = D(\beta)$ is $\langle r_\alpha, r_\beta \rangle$. Check this for $n = 3$ and $\alpha = \beta = (1, 2)$.
:::

::: exercise exr:rskc-column-word {level=3}
The column reading word $\operatorname{col}(T)$ of a semistandard tableau $T$ reads the columns from left to right, each from the bottom to the top. Show that $P(\operatorname{col}(T)) = T$, and deduce $\operatorname{col}(T) \equiv w(T)$. Find a chain of Knuth moves from $\operatorname{col}(T)$ to $w(T)$ for $T = 1\,2 \mid 3\,4$.
:::
