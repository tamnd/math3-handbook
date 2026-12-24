---
title: Slice rank
---

## From two variables to three

A function $M(x, y)$ of two variables on finite sets $A$ and $B$ is a matrix. It has rank at most $r$ if and only if it is a sum of $r$ products $u(x) \, g(y)$. This gives a way to bound the size of a set. If $M$ is a diagonal matrix with rows and columns in $A$ and with no 0 on the diagonal, then it has rank $\lvert A \rvert$. If we can also write $M$ as a sum of few products, then $A$ is small.

For lines in $\mathbb{F}_3^n$ we have three points and not two, so we need a rank for functions of three variables. In a product we split off only one of the variables.

::: definition def:capm-slice-rank (Slice rank)
Let $A$, $B$ and $C$ be finite sets, and let $F$ be a field. A *slice* is a function on $A \times B \times C$ with values in $F$ that has one of the three forms
$$ u(x) \, g(y, z) , \qquad u(y) \, g(x, z) , \qquad u(z) \, g(x, y) . $$
The **slice rank** of a function $T : A \times B \times C \to F$ is the smallest number $r \ge 0$ such that $T$ is a sum of $r$ slices. The zero function has slice rank 0, as the empty sum.
:::

@fig:capm-slice-rank shows the layers of the three forms.

::: figure fig:capm-slice-rank {fig=d7-capm-slice-rank width=1}
A function on $A \times B \times C$ with $\lvert A \rvert = \lvert B \rvert = \lvert C \rvert = 3$ as a cube of 27 numbers. In a slice of the first form the three layers with constant $x$ are multiples of one table $g(y, z)$. The second and the third form have such layers for $y$ and for $z$.
:::

The slice rank is at most $\lvert A \rvert$, because
$$ T(x, y, z) = \sum_{a \in A} \delta_a(x) \, T(a, y, z) , $$ {#eq:capm-trivial-slices}
where $\delta_a(x)$ is 1 for $x = a$ and 0 otherwise. In the same way it is at most $\lvert B \rvert$ and at most $\lvert C \rvert$. If we restrict $T$ to smaller sets $A' \subseteq A$, $B' \subseteq B$, $C' \subseteq C$, then each slice stays a slice. So the slice rank does not increase.

::: example ex:capm-exactly-one (A function with slice rank 2)
Let $T(x, y, z)$ on $\{0, 1\}^3$ be 1 if exactly one of the three numbers $x, y, z$ is 1, and 0 otherwise. The slice rank is at most 2, since the sets have two elements. It is not 0. Suppose that it is 1, say $T(x, y, z) = u(x) \, g(y, z)$. Then $T(1, 0, 0) = 1$ gives $u(1) \ne 0$, and $T(0, 1, 0) = 1$ gives $g(1, 0) \ne 0$. So $T(1, 1, 0) = u(1) \, g(1, 0) \ne 0$. But $T(1, 1, 0) = 0$. The function is symmetric, so the other two forms are impossible for the same reason. The slice rank is 2.
:::

::: pitfall pit:capm-tensor-rank (Slice rank is not the number of products of three functions)
Let $\lvert A \rvert = m$, and let $T(x, y, z)$ on $A \times A \times A$ be 1 for $y = z$ and 0 otherwise. This function does not depend on $x$, so it is one slice $1 \cdot g(y, z)$ and has slice rank 1. But if $T$ is a sum of $r$ products $u(x) \, v(y) \, w(z)$, then we fix $x$ and get the unit matrix as a sum of $r$ products $v(y) \, w(z)$. So $r \ge m$. A slice may contain an arbitrary function of two variables.
:::

## Diagonal functions

A diagonal matrix without 0 on the diagonal has full rank. For slice rank the same is true, but the proof needs one more step. We write $F^A$ for the vector space of all functions $A \to F$. The *support* of $v \in F^A$ is the set of all $x \in A$ with $v(x) \ne 0$.

::: lemma lem:capm-support (A vector with large support)
Let $A$ be a finite set, and let $V$ be a subspace of $F^A$ of dimension $d$. Then $V$ contains a vector whose support has at least $d$ elements.
:::

::: proof
Let $v \in V$ have a support $S$ with as many elements as possible, and suppose that $\lvert S \rvert < d$. The linear map $V \to F^S$ that restricts a function to $S$ is not injective, because $\dim F^S = \lvert S \rvert < d$. So there is a $w \ne 0$ in $V$ with $w(x) = 0$ for all $x \in S$. The vector $v + w$ is equal to $v$ on $S$ and to $w$ outside $S$. So its support contains $S$ and at least one more element. This contradicts the choice of $v$.
:::

::: lemma lem:capm-diagonal (Diagonal functions have full slice rank)
Let $A$ be a finite set, $F$ a field, and $T : A \times A \times A \to F$ a function with
$$ T(x, y, z) \ne 0 \iff x = y = z . $$
Then the slice rank of $T$ is $\lvert A \rvert$.
:::

The plan: we take a sum over $x$ with weights that remove all slices of the first form. A matrix in $y$ and $z$ remains. It is diagonal, and the weights are chosen so that many of its diagonal entries are not 0.

::: proof
By @eq:capm-trivial-slices the slice rank is at most $\lvert A \rvert$. Suppose that it is smaller. Then
$$ T(x, y, z) = \sum_{i=1}^{a} u_i(x) \, f_i(y, z) + \sum_{j=1}^{b} v_j(y) \, g_j(x, z) + \sum_{k=1}^{c} w_k(z) \, h_k(x, y) $$
with $a + b + c < \lvert A \rvert$. Let $V$ be the space of all $\lambda \in F^A$ with $\sum_{x \in A} \lambda(x) \, u_i(x) = 0$ for $i = 1, \dots, a$. These are $a$ linear equations, so $\dim V \ge \lvert A \rvert - a$. By @lem:capm-support there is a $\lambda \in V$ with a support of at least $\lvert A \rvert - a$ elements.

Consider the matrix $M(y, z) = \sum_{x \in A} \lambda(x) \, T(x, y, z)$. For $y \ne z$ all terms are 0. For $y = z$ only the term with $x = y$ remains, so $M(y, y) = \lambda(y) \, T(y, y, y)$. This is not 0 exactly for $y$ in the support of $\lambda$. So $M$ is a diagonal matrix of rank at least $\lvert A \rvert - a$.

On the other hand, we put in the sum for $T$. The first group gives 0, since $\lambda \in V$. So
$$ M(y, z) = \sum_{j=1}^{b} v_j(y) \Big( \sum_{x \in A} \lambda(x) \, g_j(x, z) \Big) + \sum_{k=1}^{c} w_k(z) \Big( \sum_{x \in A} \lambda(x) \, h_k(x, y) \Big) . $$
This is a sum of $b + c$ products of a function of $y$ and a function of $z$, so $M$ has rank at most $b + c$. Hence $\lvert A \rvert - a \le b + c$, a contradiction.
:::

The lemma turns a bound for the slice rank into a bound for the size of a set. We need a function $T$ on $\mathbb{F}_3^n$ whose restriction to every cap $A$ is nonzero exactly on the diagonal, and which is a sum of few slices. The next section finds one. T. Tao gave the proof this symmetric form in a post in May 2016 [@tao2016slice].

::: check chk:capm-slice-rank
1. Let $T(x, y, z) = 1$ for all $x, y, z$ in a finite nonempty set $A$. What is its slice rank?
2. Let $V \subseteq \mathbb{R}^3$ be the plane of all $(v_1, v_2, v_3)$ with $v_1 + v_2 + v_3 = 0$. Which supports occur in $V$? Does $V$ contain a vector with more than $\dim V$ nonzero coordinates?
3. Where does the proof of @lem:capm-diagonal use that $T(x, x, x) \ne 0$, and where that $T$ is 0 outside the diagonal?
:::
