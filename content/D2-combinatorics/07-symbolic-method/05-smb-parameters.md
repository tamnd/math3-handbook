---
title: Parameters
---

A count by size says how many objects there are. Often we also want to know what a typical object looks like: how many parts a composition has, or how many leaves a tree has. A second variable $u$ records such a parameter. The dictionary of the constructions carries over to the series in two variables, and the derivatives in $u$ give the mean and the variance of the parameter.

## Bivariate generating functions

::: definition def:smb-bgf (Bivariate generating function) {lean="none: this library has the series only for a class with finitely many objects in all"}
Let $\mathcal{A}$ be a class and let $\chi$ be a function from $\mathcal{A}$ to the integers $k \ge 0$, a parameter. Let $a_{n,k}$ be the number of objects of size $n$ with $\chi = k$. The **bivariate generating function** of $\mathcal{A}$ and $\chi$ is
$$ A(x, u) = \sum_{\alpha \in \mathcal{A}} x^{\lvert \alpha \rvert} u^{\chi(\alpha)} = \sum_{n, k \ge 0} a_{n,k} \, x^n u^k . $$ {#eq:smb-bgf}
:::

There are finitely many objects of size $n$, so the coefficient of $x^n$ is a polynomial $A_n(u) = \sum_k a_{n,k} u^k$, and $A(x, 1) = A(x)$. To find $A(x, u)$, mark the parts that $\chi$ counts. Each such part gets the weight $u$ beside its $x$. When $\chi$ adds up over the components of a sum, a product or a sequence, the proofs of @thm:smb-sum-product and @thm:smb-sequence go through with $x^{\lvert \alpha \rvert}$ replaced by $x^{\lvert \alpha \rvert} u^{\chi(\alpha)}$.

For example, a composition is a sequence of parts, and to count the parts, mark each part by $u$:
$$ C(x, u) = \frac{1}{1 - u \frac{x}{1 - x}} = \sum_{k \ge 0} u^k \frac{x^k}{(1 - x)^k} . $$ {#eq:smb-composition-bgf}
The coefficient of $x^n u^k$ is $\binom{n-1}{k-1}$, the count of @prop:smb-compositions. In the same way, the words over $\{0, 1\}$ with a mark on each letter 1 have the series $1/(1 - x - ux)$, and the coefficient of $x^n u^k$ is $\binom{n}{k}$.

## Narayana numbers

::: definition def:smb-narayana (Narayana numbers)
For $n \ge 1$ and $1 \le k \le n$, the **Narayana number** $N(n, k)$ is the number of plane trees with $n$ edges and $k$ leaves. A leaf is a vertex with no child.
:::

::: lean def:smb-narayana
:::

In the contour map of @thm:invol-catalan-bijections, a leaf is a step down followed at once by the step back, a peak $UD$ of the Dyck path. So $N(n, k)$ also counts the Dyck paths of semilength $n$ with $k$ peaks, as in @exr:invol-narayana-count. @fig:smb-narayana sorts the 14 plane trees with 4 edges by their leaves.

::: figure fig:smb-narayana {fig=d2-smb-narayana width=1.0}
The 14 plane trees with 4 edges in four rows, by the number of leaves from 1 to 4. The rows have $1, 6, 6, 1$ trees, the Narayana numbers $N(4, k)$. The leaves are coloured.
:::

With $x$ for the vertices and $u$ for the leaves, a plane tree is a leaf or a root with a nonempty sequence of trees. So
$$ P(x, u) = xu + x \frac{P(x, u)}{1 - P(x, u)} , $$ {#eq:smb-narayana-bgf}
and @exr:smb-narayana-bgf computes the first rows from this equation. The cycle lemma of Chapter 1 gives a closed form.

::: proposition prop:smb-narayana (The Narayana formula) {lean="none: needs a bijection or Lagrange inversion"}
For $n \ge 1$ and $1 \le k \le n$,
$$ N(n, k) = \frac{1}{n} \binom{n}{k} \binom{n}{k-1} . $$ {#eq:smb-narayana}
:::

::: proof
We count Dyck paths with $k$ peaks. Let $W$ be the set of words with $n + 1$ letters $U$ and $n$ letters $D$, and read each word around a circle of $2n + 1$ places. A circular word has as many maximal runs of $U$ as of $D$, alternating around the circle, and its cyclic peaks are the places where a run of $U$ meets the next run of $D$. Let $W_k$ be the words with $k$ cyclic peaks.

Count the pairs of a word of $W_k$ and one of its $k$ runs of $U$. From the marked run, read around the circle. This gives a composition of $n + 1$ into $k$ parts, the lengths of the runs of $U$, and a composition of $n$ into $k$ parts, those of $D$. Together with the place of the marked run, from 0 to $2n$, these data determine the pair, and each choice of the data occurs. So by @prop:smb-compositions,
$$ k \, \lvert W_k \rvert = (2n + 1) \binom{n}{k-1} \binom{n-1}{k-1} . $$
A rotation keeps the cyclic peaks. By the cycle lemma (@thm:invol-cycle-lemma) with the sum 1, each word has exactly one good rotation among its $2n + 1$ rotations. So these rotations are different words, since a word equal to another of its rotations would have more than one good rotation. As in the proof of @cor:invol-catalan-third-proof, the good words are the words $UP$ with $P$ a Dyck path, and the good words of $W_k$ are $\lvert W_k \rvert/(2n + 1)$ in number. The word $UP$ has as many cyclic peaks as $P$ has peaks. It starts with $U$ and ends with $D$, so the junction of its ends is not a peak, and the first letter of $P$ is $U$. So
$$ N(n, k) = \frac{1}{k} \binom{n}{k-1} \binom{n-1}{k-1} = \frac{1}{n} \binom{n}{k} \binom{n}{k-1} , $$
since $\frac{1}{k} \binom{n-1}{k-1} = \frac{1}{n} \binom{n}{k}$.
:::

The formula is symmetric under $k \mapsto n + 1 - k$, as the rows $1, 6, 6, 1$ of @fig:smb-narayana are. The sum of the row $n$ is $C_n$.

## Mean and variance

Fix $n$ with $a_n > 0$, and pick an object of size $n$ at random, each with the probability $1/a_n$. This is a finite probability space in the sense of D1, Chapter 15, and $\chi$ is a [[random-variable-finite|random variable]] on it. Its [[expectation-finite|expectation]] and [[variance-finite|variance]] come from the derivatives of $A(x, u)$ in $u$, taken one coefficient at a time.

::: theorem thm:smb-mean-variance (Mean and variance from derivatives) {lean="none: this library has it only for a class with finitely many objects in all"}
Let $A_u$ and $A_{uu}$ be the first and second derivatives of $A(x, u)$ in $u$. Then
$$ \mathbb{E} \chi = \frac{[x^n] A_u(x, 1)}{a_n} , \qquad \mathbb{E} \bigl( \chi (\chi - 1) \bigr) = \frac{[x^n] A_{uu}(x, 1)}{a_n} , $$ {#eq:smb-mean}
and $\operatorname{Var} \chi = \mathbb{E} \bigl( \chi(\chi - 1) \bigr) + \mathbb{E} \chi - (\mathbb{E} \chi)^2$.
:::

::: proof
The coefficient of $x^n$ in $A_u$ is $A_n'(u) = \sum_k k \, a_{n,k} u^{k-1}$, which is $\sum_k k \, a_{n,k}$ at $u = 1$. Each object with $\chi = k$ has the probability $1/a_n$, so this sum is $a_n \mathbb{E} \chi$. In the same way $A_n''(1) = \sum_k k(k - 1) a_{n,k}$. Finally $\operatorname{Var} \chi = \mathbb{E}(\chi^2) - (\mathbb{E} \chi)^2$ and $\chi^2 = \chi(\chi - 1) + \chi$.
:::

For the number of parts of a composition, @eq:smb-composition-bgf gives
$$ C_u(x, 1) = \frac{\frac{x}{1 - x}}{\bigl( 1 - \frac{x}{1 - x} \bigr)^2} = \frac{x (1 - x)}{(1 - 2x)^2} , $$
whose coefficient of $x^n$ is $n 2^{n-1} - (n - 1) 2^{n-2} = (n + 1) 2^{n-2}$. Divided by $2^{n-1}$, the mean number of parts is $(n + 1)/2$. @exr:smb-parts-variance finds the variance $(n - 1)/4$. So the parts of a typical composition of $n$ are about $n/2$ in number, within a few times $\sqrt{n}/2$. @fig:smb-parameter shows the distribution for $n = 20$.

::: figure fig:smb-parameter {fig=d2-smb-parameter width=0.8}
The number of compositions of 20 with $k$ parts, $\binom{19}{k-1}$, as bars for $k = 1, \dots, 20$. The dashed line marks the mean $10.5$, and the shaded band is one standard deviation $\sqrt{19}/2 \approx 2.18$ on each side.
:::

The bars are a binomial distribution, since a composition is a choice of cuts, each of the $n - 1$ gaps cut or not. The method of @thm:smb-mean-variance does not need such a picture. It works for the leaves of plane trees (@exr:smb-mean-leaves), and in Chapter 11 for parameters whose distribution has no simple formula.

::: check chk:smb-parameters
1. Find the bivariate series of the words over $\{a, b, c\}$ with a mark on each letter $a$, and the mean number of letters $a$ in a word of length $n$.
2. Use @eq:smb-narayana to compute the row $N(5, k)$ for $k = 1, \dots, 5$, and check that its sum is $C_5$.
3. In the composition series, what does $C(x, -1)$ count?
:::
