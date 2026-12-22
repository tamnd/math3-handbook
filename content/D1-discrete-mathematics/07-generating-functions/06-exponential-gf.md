---
title: Exponential generating functions
---

The product of ordinary generating functions counts pairs of objects whose sizes add up. Many objects of Chapters 1 to 5 live on a set of labels, such as $[n]$: permutations, derangements, functions and surjections. To build such an object from two smaller ones, we split the labels into two sets and put one object on each set. The number of ways to split adds a binomial coefficient to the count, and a second kind of generating function absorbs it.

::: definition def:exponential-generating-function (Exponential generating function)
The **exponential generating function** of a sequence $(a_n)_{n \ge 0}$ is the formal power series
$$ \hat{A}(x) = \sum_{n \ge 0} a_n \frac{x^n}{n!} = a_0 + a_1 x + a_2 \frac{x^2}{2} + a_3 \frac{x^3}{6} + \dots . $$
:::

::: lean def:exponential-generating-function
:::

So $a_n$ is $n!$ times the coefficient of $x^n$. Some first examples: the sequence $1, 1, 1, \dots$ has the exponential generating function
$$ E(x) = \sum_{n \ge 0} \frac{x^n}{n!} = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \dots , $$
and the sequence $n!$ of the numbers of permutations of $[n]$ has $\sum_{n \ge 0} n! \frac{x^n}{n!} = \frac{1}{1 - x}$. In N1 the series $E(x)$ is the exponential function $e^x$. Here it is a formal series with a name.

## The product

::: proposition prop:gf-binomial-convolution (Product of exponential generating functions)
Let $\hat{A}(x)$ and $\hat{B}(x)$ be the exponential generating functions of $(a_n)$ and $(b_n)$. Then $\hat{A}(x) \hat{B}(x)$ is the exponential generating function of the sequence
$$ c_n = \sum_{k=0}^{n} \binom{n}{k} a_k b_{n-k} . $$ {#eq:gf-binomial-convolution}
:::

::: proof
By @eq:gf-convolution, the coefficient of $x^n$ in $\hat{A}(x) \hat{B}(x)$ is
$$ \sum_{k=0}^{n} \frac{a_k}{k!} \cdot \frac{b_{n-k}}{(n-k)!} = \frac{1}{n!} \sum_{k=0}^{n} \frac{n!}{k! \, (n-k)!} a_k b_{n-k} = \frac{c_n}{n!} . $$
:::

::: lean prop:gf-binomial-convolution
:::

The counting meaning is the labelled form of the product rule. Suppose that $a_k$ counts the structures of a kind $\mathcal{A}$ on each set of $k$ labels, and $b_k$ the structures of a kind $\mathcal{B}$. On the set $[n]$, choose the set $S$ of labels for the $\mathcal{A}$ part, put an $\mathcal{A}$ structure on $S$ and a $\mathcal{B}$ structure on $[n] \setminus S$. If $\lvert S \rvert = k$, there are $\binom{n}{k}$ choices of $S$, then $a_k$ choices on $S$ and $b_{n-k}$ choices on the rest. So the number of such pairs of structures on $[n]$ is $c_n$, and their exponential generating function is $\hat{A}(x)\hat{B}(x)$.

By induction the product of $j$ exponential generating functions counts the ways to split $[n]$ into $j$ labelled sets $S_1, \dots, S_j$, some possibly empty, and to put a structure of the $i$th kind on $S_i$.

::: proposition prop:gf-exp-add (The series $E$ turns sums into products)
For all numbers $a$ and $b$, $E(ax) E(bx) = E((a + b) x)$. In particular $E(x) E(-x) = 1$, and $E(x)^j = E(jx) = \sum_{n \ge 0} j^n \frac{x^n}{n!}$ for each integer $j \ge 0$.
:::

::: proof
The series $E(ax)$ is the exponential generating function of $a^n$. By @prop:gf-binomial-convolution the product $E(ax)E(bx)$ is the exponential generating function of $\sum_k \binom{n}{k} a^k b^{n-k} = (a + b)^n$, by the binomial theorem (@prop:bin-expansion). For $a = 1$ and $b = -1$ this gives $E(0 \cdot x) = 1$, and induction on $j$ gives $E(x)^j = E(jx)$.
:::

::: lean prop:gf-exp-add
:::

For integers $j$ the last formula also has a counting proof. A function from $[n]$ to $[j]$ splits $[n]$ into the $j$ labelled sets $f^{-1}(1), \dots, f^{-1}(j)$, with one structure on each set, so $E(x)^j$ counts the functions, and there are $j^n$ of them by @thm:count-functions.

## Derangements again

A permutation $\sigma$ of $[n]$ splits $[n]$ into two sets: the set $S$ of its fixed points, and the rest, on which $\sigma$ is a derangement (@def:derangement). Conversely, a set $S$ and a derangement of $[n] \setminus S$ give a permutation of $[n]$ with the fixed point set $S$. @fig:gf-egf-derangements shows the split for one permutation of $[7]$.

::: figure fig:gf-egf-derangements {fig=d1-egf-derangements width=0.85}
A permutation of $[7]$ as arrows from the top row to the bottom row. Its fixed points are 2 and 5, with grey arrows. On the other five numbers 1, 3, 4, 6 and 7 the permutation is a derangement.
:::

On a set $S$ there is one structure "all points fixed", with the exponential generating function $E(x)$. Let $\hat{D}(x) = \sum D_n x^n/n!$. By @prop:gf-binomial-convolution,
$$ n! = \sum_{k=0}^{n} \binom{n}{k} D_{n-k} \qquad \text{and} \qquad \frac{1}{1 - x} = E(x) \, \hat{D}(x) . $$
Multiply by $E(-x)$, the inverse of $E(x)$ by @prop:gf-exp-add:
$$ \hat{D}(x) = \frac{E(-x)}{1 - x} . $$ {#eq:gf-derangement-egf}
By the table of Section 2, dividing by $1 - x$ forms partial sums. So the coefficient of $x^n$ is $\sum_{k=0}^n \frac{(-1)^k}{k!}$, and $D_n = n! \sum_{k=0}^{n} (-1)^k/k!$. This is @thm:derangement-count, which Chapter 5 proved by inclusion and exclusion. The equation also gives a recurrence: $(1 - x)\hat{D}(x) = E(-x)$ says $\frac{D_n}{n!} - \frac{D_{n-1}}{(n-1)!} = \frac{(-1)^n}{n!}$ for $n \ge 1$, that is, $D_n = n D_{n-1} + (-1)^n$.

## Surjections and set partitions

A surjection from $[n]$ onto $[k]$ splits $[n]$ into the $k$ labelled sets $f^{-1}(1), \dots, f^{-1}(k)$, and now each of them must be nonempty. On a set of $m$ labels there is one structure "a nonempty set" if $m \ge 1$ and none if $m = 0$. Its exponential generating function is $E(x) - 1$.

::: proposition prop:gf-surjection-egf (The series of the surjections)
For each $k \ge 0$,
$$ \sum_{n \ge 0} \operatorname{Sur}(n, k) \, \frac{x^n}{n!} = \bigl( E(x) - 1 \bigr)^k . $$
:::

::: proof
By the counting meaning of the product of $k$ exponential generating functions, the coefficient of $x^n/n!$ in $(E(x) - 1)^k$ is the number of ways to split $[n]$ into $k$ labelled sets $S_1, \dots, S_k$, each nonempty. These splits match the surjections $f$ onto $[k]$, by $S_i = f^{-1}(i)$ (@def:surjection-count).
:::

::: lean prop:gf-surjection-egf
:::

Expand the power by the binomial theorem, and use $E(x)^{k-j} = E((k-j)x)$:
$$ \bigl( E(x) - 1 \bigr)^k = \sum_{j=0}^{k} \binom{k}{j} (-1)^j E(x)^{k-j} = \sum_{n \ge 0} \Bigl( \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n \Bigr) \frac{x^n}{n!} . $$
Compare the coefficients with @prop:gf-surjection-egf: this is the formula @eq:ie-surjections of Chapter 5, found again with no inclusion and exclusion.

If we forget the labels $1, \dots, k$ of the blocks, a surjection onto $[k]$ becomes a partition of $[n]$ into $k$ nonempty blocks. Each partition comes from $k!$ surjections, so the Stirling number of the second kind is $S(n, k) = \operatorname{Sur}(n, k)/k!$ (@prop:ie-stirling-formula). Chapter 8 studies these numbers (@def:stirling-second). Their exponential generating function in $n$ is
$$ \sum_{n \ge 0} S(n, k) \, \frac{x^n}{n!} = \frac{\bigl( E(x) - 1 \bigr)^k}{k!} . $$ {#eq:gf-stirling-egf}
For $k = 2$ this is $\frac12 (E(2x) - 2E(x) + 1)$, so $S(n, 2) = \frac12 (2^n - 2) = 2^{n-1} - 1$ for $n \ge 1$. The series $(E(x) - 1)^k$ has no terms below $x^k$, so only the terms with $k \le n$ add to the coefficient of $x^n$. So the sum of @eq:gf-stirling-egf over all $k \ge 0$ is a formal power series, as the infinite product of Section 5 is, and it counts all partitions of $[n]$ into nonempty blocks. @exr:gf-bell-egf works with it.

## Which kind to use

Both kinds of generating function hold the same sequence, and the choice is a matter of which product fits the count. Use the ordinary kind when objects are glued by their sizes only, with no labels to share out: tilings, words built from pieces, sums of coins, partitions of an integer and trees with unlabelled nodes. Use the exponential kind when the objects live on labelled points and a split of the labels is part of the construction: permutations, functions, surjections and set partitions. The sequence $n!$ shows the difference. Its ordinary generating function $\sum n! \, x^n$ has no simple form, but its exponential generating function is $\frac{1}{1 - x}$.

::: check chk:gf-egf
1. Write the exponential generating function of the sequence $2^n$ and of the sequence $(-1)^n$.
2. Use @eq:gf-derangement-egf to compute $D_4$.
3. Use @eq:gf-stirling-egf to find $S(4, 2)$.
:::
