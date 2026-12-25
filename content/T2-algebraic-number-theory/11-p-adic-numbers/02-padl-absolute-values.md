---
title: Absolute values on a field
---

## The definition

The usual absolute value and the $p$-adic one satisfy the same three rules. We take them as a definition and ask what else satisfies them.

::: definition def:padl-absolute-value (Absolute value)
Let $F$ be a field. An **absolute value on a field** $F$ is a function that gives each $x \in F$ a real number $\lvert x \rvert \geq 0$ such that for all $x, y \in F$:

1. $\lvert x \rvert = 0$ exactly when $x = 0$;
2. $\lvert xy \rvert = \lvert x \rvert \lvert y \rvert$;
3. $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$.

It is *trivial* if $\lvert x \rvert = 1$ for all $x \neq 0$. It is a **nonarchimedean absolute value** if it satisfies the stronger rule $\lvert x + y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$. Otherwise it is *archimedean*.
:::

::: lean def:padl-absolute-value
:::

Rule 2 gives $\lvert 1 \rvert = 1$ and $\lvert {-1} \rvert = 1$, so $\lvert x - y \rvert$ is a distance on $F$. For a nonarchimedean absolute value this distance is an [[ultrametric]]. We use one fact about it all the time (N3, @prop:ms-p-adic-rules):
$$ \lvert x + y \rvert = \max(\lvert x \rvert, \lvert y \rvert) \quad \text{if } \lvert x \rvert \neq \lvert y \rvert . $$ {#eq:padl-isosceles}
Indeed let $\lvert x \rvert > \lvert y \rvert$. Then $\lvert x \rvert = \lvert (x + y) - y \rvert \leq \max(\lvert x + y \rvert, \lvert y \rvert)$, and the maximum cannot be $\lvert y \rvert$. So in every triangle the two longest sides are equal, as in @fig:padl-triangles. In a sum with exactly one largest term, this term decides the size.

::: figure fig:padl-triangles {fig=t2-padl-triangles width=0.95}
Three triangles with corners in $\mathbb{Q}$ and their side lengths in the $5$-adic distance. In each of them the two longest sides are equal.
:::

::: proposition prop:padl-nonarchimedean (A test on the integers) {lean="none: Mathlib has no lemma that an absolute value bounded by 1 on the integers satisfies the ultrametric inequality, and the proof is a binomial estimate"}
An absolute value on $F$ is nonarchimedean exactly when $\lvert n \rvert \leq 1$ for all integers $n$. Here $n$ stands for the element $n \cdot 1$ of $F$.
:::

::: proof
If it is nonarchimedean, then $\lvert 1 + \dots + 1 \rvert \leq 1$. Conversely let $\lvert n \rvert \leq 1$ for all integers $n$, let $x, y \in F$ and $M = \max(\lvert x \rvert, \lvert y \rvert)$. The binomial formula gives for each $k \geq 1$
$$ \lvert x + y \rvert^k \leq \sum_{i = 0}^{k} \Bigl\lvert \binom ki \Bigr\rvert \lvert x \rvert^i \lvert y \rvert^{k - i} \leq (k + 1)M^k . $$
We take the $k$-th root and let $k \to \infty$. Then $\sqrt[k]{k + 1} \to 1$, and $\lvert x + y \rvert \leq M$.
:::

## Places

If $\lvert x \rvert$ is an absolute value and $0 < s \leq 1$, then $\lvert x \rvert^s$ is one too, because $(a + b)^s \leq a^s + b^s$ for $a, b \geq 0$. For a nonarchimedean one every $s > 0$ is allowed. These powers have the same convergent sequences, so we do not want to count them apart.

::: definition def:padl-place (Equivalent absolute values, places)
Two absolute values on $F$ are *equivalent* if there is $s > 0$ with $\lvert x \rvert_1 = \lvert x \rvert_2^s$ for all $x \in F$. Let $K$ be a number field. A **place of a number field** $K$ is a class of equivalent nontrivial absolute values on $K$.
:::

::: lean def:padl-place
:::

::: pitfall pit:padl-square
Not every power of an absolute value is an absolute value. The square of the usual one fails rule 3, since $\lvert 1 + 1 \rvert^2 = 4 > 1 + 1$. We will meet this square in @sec:padl-places.
:::

::: proposition prop:padl-equivalent (Equivalence by the unit ball)
For two nontrivial absolute values $\lvert x \rvert_1$ and $\lvert x \rvert_2$ on a field $F$ the following are equivalent:

1. they are equivalent;
2. a sequence in $F$ converges to $0$ for the first exactly when it converges to $0$ for the second;
3. for every $x \in F$ with $\lvert x \rvert_1 < 1$ we have $\lvert x \rvert_2 < 1$.
:::

::: lean prop:padl-equivalent
:::

The step from 1 to 2 follows from the definition. The step from 2 to 3 uses the sequence $x, x^2, x^3, \dots$. The step from 3 to 1 is @exr:padl-equivalent.

## The places of the rational numbers

::: theorem thm:padl-ostrowski (Ostrowski)
Let $\lvert x \rvert$ be a nontrivial absolute value on $\mathbb{Q}$. Then exactly one of the following holds:

1. there is $s$ with $0 < s \leq 1$ and $\lvert x \rvert = \lvert x \rvert_\infty^s$ for all $x \in \mathbb{Q}$;
2. there are one prime $p$ and one $s > 0$ with $\lvert x \rvert = \lvert x \rvert_p^s$ for all $x \in \mathbb{Q}$.

So the places of $\mathbb{Q}$ are $\infty$ and the primes.
:::

::: lean thm:padl-ostrowski
:::

This is **Ostrowski's theorem**. By rule 2 it is enough to find $\lvert n \rvert$ for the positive integers $n$. The proof has two cases, which @prop:padl-nonarchimedean separates.

::: proof
*Case 1: $\lvert n \rvert \leq 1$ for all integers $n$.* Then the absolute value is nonarchimedean. The set $\mathfrak{a} = \{n \in \mathbb{Z} : \lvert n \rvert < 1\}$ is an ideal of $\mathbb{Z}$ and does not contain $1$. It is not $0$, because otherwise all nonzero fractions would have the absolute value $1$. If $m, n \notin \mathfrak{a}$, then $\lvert mn \rvert = 1$ and $mn \notin \mathfrak{a}$. So $\mathfrak{a}$ is a nonzero prime ideal, and $\mathfrak{a} = p\mathbb{Z}$ for one prime $p$. Now let $x = p^k\frac ab$ with integers $a, b$ that are not divisible by $p$. Then $\lvert a \rvert = \lvert b \rvert = 1$ and $\lvert x \rvert = \lvert p \rvert^k$. With $\lvert p \rvert = p^{-s}$ this is $\lvert x \rvert_p^s$. The prime $p$ is the only prime with $\lvert p \rvert < 1$, so it is unique, and $s$ is unique too.

*Case 2: $\lvert n_0 \rvert > 1$ for some integer $n_0$.* Since $\lvert {-1} \rvert = 1$, we may take $n_0 > 1$. Let $a, b > 1$ be integers. We write $b^k = c_0 + c_1a + \dots + c_ma^m$ in base $a$, with $0 \leq c_i < a$ and $a^m \leq b^k$. So $m \leq k\frac{\log b}{\log a}$. By rule 3, $\lvert c_i \rvert \leq c_i < a$. So
$$ \lvert b \rvert^k \leq (m + 1)\, a \max(1, \lvert a \rvert)^m \leq \Bigl(k\frac{\log b}{\log a} + 1\Bigr)\, a \max(1, \lvert a \rvert)^{k\log b/\log a} . $$
We take the $k$-th root and let $k \to \infty$. This gives
$$ \lvert b \rvert \leq \max(1, \lvert a \rvert)^{\log b/\log a} . $$ {#eq:padl-compare}
For $b = n_0$ it follows that $\lvert a \rvert > 1$ for every integer $a > 1$. So the maximum in @eq:padl-compare is always $\lvert a \rvert$, and $\lvert b \rvert^{1/\log b} \leq \lvert a \rvert^{1/\log a}$. We exchange $a$ and $b$ and get equality. So $\lvert a \rvert^{1/\log a} = e^s$ with one number $s > 0$ for all $a$, and $\lvert a \rvert = a^s$. From $2^s = \lvert 1 + 1 \rvert \leq 2$ we get $s \leq 1$. By rule 2 the formula holds for all rational numbers.

The two cases exclude each other.
:::

## The product formula

For one rational number, look at all places at once (@fig:padl-product). For $x = \frac{12}{35}$ we have
$$ \lvert x \rvert_2 = \tfrac14 , \quad \lvert x \rvert_3 = \tfrac13 , \quad \lvert x \rvert_5 = 5 , \quad \lvert x \rvert_7 = 7 , \quad \lvert x \rvert_\infty = \tfrac{12}{35} , $$
and all other $\lvert x \rvert_p$ are $1$. The product of the numbers is $\frac{1}{12} \cdot 35 \cdot \frac{12}{35} = 1$.

::: figure fig:padl-product {fig=t2-padl-product width=0.95}
The number $\frac{12}{35}$ at the places of $\mathbb{Q}$, on a logarithmic scale. The bars to the right and the bars to the left have the same total length.
:::

::: proposition prop:padl-product (Product formula)
Let $x$ be a nonzero rational number. Then $\lvert x \rvert_p = 1$ for all primes $p$ but finitely many, and
$$ \lvert x \rvert_\infty \cdot \prod_p \lvert x \rvert_p = 1 . $$ {#eq:padl-product}
:::

::: lean prop:padl-product
:::

This is the **product formula**. It is the unique factorization of $x$ in another form (@exr:padl-product). It says that a rational number cannot be small at all places. This is the reason for the exact powers $\lvert p \rvert_p = p^{-1}$: if we keep the usual absolute value at $\infty$, then every other choice of the exponents $s$ breaks the formula.

::: check chk:padl-absolute-values
1. Find $\lvert x \rvert$ for $x = \frac{18}{25}$ at all places of $\mathbb{Q}$, and check the product formula.
2. Let $\lvert x \rvert$ be an absolute value on $\mathbb{Q}$ with $\lvert 6 \rvert = \frac12$ and $\lvert 5 \rvert = 1$. Which place can it belong to? Is it determined?
3. Show that every absolute value on a finite field is trivial.
:::
