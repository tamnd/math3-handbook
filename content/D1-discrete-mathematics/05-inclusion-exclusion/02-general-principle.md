---
title: The general principle
---

With four or more sets, the pictures of Section 1 stop helping, but the pattern of signs goes on. This section states the pattern for any number of sets and proves it with one idea: fix an element, and count how often the formula counts it.

## The statement

Let $U$ be a finite set, the universe, and let $A_1, \dots, A_n$ be subsets of $U$. We think of $A_i$ as the set of elements with a property $i$ that we want to avoid. For a set $J \subseteq [n]$ of indices let
$$ A_J = \bigcap_{i \in J} A_i , \qquad A_\varnothing = U , $$
the set of elements with all the properties in $J$. So $A_{\{2, 5\}} = A_2 \cap A_5$, and the empty set of properties puts no condition, so $A_\varnothing$ is all of $U$.

::: theorem thm:inclusion-exclusion (Inclusion and exclusion)
Let $A_1, \dots, A_n$ be subsets of a finite set $U$. The number of elements of $U$ that lie in none of the $A_i$ is
$$ \Bigl\lvert U \setminus \bigcup_{i=1}^{n} A_i \Bigr\rvert = \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \, \lvert A_J \rvert . $$ {#eq:ie-general}
Equivalently, $\lvert A_1 \cup \dots \cup A_n \rvert = \sum_{\varnothing \ne J \subseteq [n]} (-1)^{\lvert J \rvert - 1} \lvert A_J \rvert$.
:::

::: lean thm:inclusion-exclusion
:::

The two forms say the same thing: the term $J = \varnothing$ of @eq:ie-general is $\lvert U \rvert$, and the rest is minus the size of the union. This theorem is the **principle of inclusion and exclusion**. For $n = 2$ and $n = 3$ it gives @eq:ie-two-none and @eq:ie-three. The sum has $2^n$ terms, one for each subset of $[n]$.

## The proof: count each element

::: proof
For $x \in U$ let $M(x) = \{ i \in [n] : x \in A_i \}$ be the set of properties of $x$. Then $x \in A_J$ exactly when $J \subseteq M(x)$. Count the pairs $(J, x)$ with $x \in A_J$, each with the weight $(-1)^{\lvert J \rvert}$, in two ways, as in @thm:double-counting. Summing over $J$ first gives the right side of @eq:ie-general. Summing over $x$ first gives
$$ \sum_{J \subseteq [n]} (-1)^{\lvert J \rvert} \lvert A_J \rvert = \sum_{x \in U} \; \sum_{J \subseteq M(x)} (-1)^{\lvert J \rvert} . $$
Fix $x$ and let $m = \lvert M(x) \rvert$. The set $M(x)$ has $\binom{m}{j}$ subsets of size $j$, so the inner sum is
$$ \sum_{j=0}^{m} (-1)^j \binom{m}{j} = (1 - 1)^m $$
by the binomial theorem. This is 1 when $m = 0$ and 0 when $m \ge 1$. So each $x$ with no property adds 1, each other $x$ adds 0, and the sum is the number of elements with no property.
:::

@fig:ie-count shows the count for an element with three properties. Its contributions $+1, -3, +3, -1$ cancel.

::: figure fig:ie-count {fig=d1-inclusion-exclusion-count width=0.8}
An element $x$ with exactly the properties 1, 2 and 3. It lies in $A_J$ for the eight sets $J \subseteq \{1, 2, 3\}$, listed by size. With the signs $(-1)^{\lvert J \rvert}$ the columns give $1 - 3 + 3 - 1 = 0$, so $x$ adds nothing to the count of the elements with no property.
:::

The binomial theorem is not needed for the cancellation. If $m \ge 1$, fix an index $i_0 \in M(x)$ and pair each $J \subseteq M(x)$ with $J \triangle \{i_0\}$, the set $J$ with $i_0$ added if it is missing and taken out if it is there. The two sets of a pair differ in size by one, so their signs are opposite, and the whole sum cancels pair by pair.

## The symmetric case

In many problems the size of $A_J$ depends only on the number of properties in $J$. Then the $2^n$ terms collapse into $n + 1$.

::: corollary cor:ie-symmetric (The symmetric case)
If there are numbers $a_0, a_1, \dots, a_n$ with $\lvert A_J \rvert = a_{\lvert J \rvert}$ for each $J \subseteq [n]$, then the number of elements with none of the properties is
$$ \sum_{j=0}^{n} (-1)^j \binom{n}{j} a_j . $$
:::

::: proof
Group the terms of @eq:ie-general by $j = \lvert J \rvert$. There are $\binom{n}{j}$ sets $J$ of size $j$, each with the term $(-1)^j a_j$.
:::

::: lean cor:ie-symmetric
:::

::: example ex:ie-digits (Strings that contain 1, 2 and 3)
How many strings of 5 decimal digits contain each of the digits 1, 2 and 3 at least once? Let $U$ be the set of all $10^5$ strings, and let $A_i$ be the strings without the digit $i$, for $i = 1, 2, 3$. A string in $A_J$ uses only the $10 - \lvert J \rvert$ other digits, so $\lvert A_J \rvert = (10 - \lvert J \rvert)^5$, which depends only on $\lvert J \rvert$. By @cor:ie-symmetric the answer is
$$ 10^5 - 3 \cdot 9^5 + 3 \cdot 8^5 - 7^5 = 100\,000 - 177\,147 + 98\,304 - 16\,807 = 4350 . $$
:::

To use the principle, ask three questions. What is the universe $U$? Which properties do we want to avoid, so that the answer is the set of elements with none of them? And can we count $A_J$, the elements with all the properties of $J$, for every $J$? The last question decides whether the principle helps. The method trades one hard count, of the elements with no property, for many easy ones, of the elements with some properties forced.

::: pitfall pit:ie-none-or-some (None, at least one, exactly one)
@eq:ie-general counts the elements with none of the properties. The elements with at least one property are the complement, $\lvert U \rvert$ minus that count. The elements with exactly one property need a different sum, which @exr:ie-exactly-k finds. Decide which of the three the question asks for before you compute.
:::

## A program

The function below runs @eq:ie-general for the numbers in $[N]$ that none of the numbers $d_1, \dots, d_r$ divides. A number is in $A_J$ when each $d_i$ with $i \in J$ divides it, that is, when the least common multiple of these $d_i$ divides it. The loop runs over the $2^r$ subsets $J$, coded as the bits of an integer `mask`, and adds $(-1)^{\lvert J \rvert} \lfloor N / \operatorname{lcm} \rfloor$.

```go file=examples/D1/sieve/sieve.go region=none
count := 0
for mask := 0; mask < 1<<len(d); mask++ {
    l, sign := 1, 1
    for i, x := range d {
        if mask>>i&1 == 1 {
            l = l / gcd(l, x) * x // the least common multiple of the chosen numbers
            sign = -sign
        }
    }
    count += sign * (n / l) // n / l multiples of l in 1..n
}
return count
```

The tests of `examples/D1/sieve` compare the function with a direct count for several lists and several $N$. For $N = 100$ and the list 2, 3, 5 it returns 26, as in @ex:ie-none-of-three, and for $N = 1000$ it returns 266.

::: check chk:ie-general
1. Write out @eq:ie-general for $n = 4$ sets. How many terms has it?
2. How many words of length 4 over the alphabet $\{a, b, c\}$ use all three letters?
3. An element lies in exactly 5 of the sets $A_1, \dots, A_8$. In how many terms of @eq:ie-general is it counted, and what do its contributions add up to?
:::
