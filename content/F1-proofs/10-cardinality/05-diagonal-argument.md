---
title: The diagonal argument
---

So far each infinite set of the chapter has been countable. Is every infinite set countable? In 1891 Georg Cantor gave a short proof that the answer is no [@cantor1891]. Take a sequence of 0s and 1s, such as $0, 1, 1, 0, 1, 0, 0, \dots$, an infinite row of switches, each on or off. Cantor showed that no list contains all such sequences. Whatever list you give him, he builds a sequence that is not on it.

## Uncountable sets

::: definition def:uncountable (Uncountable set)
A set is **uncountable** if it is not countable.
:::

::: lean def:uncountable
:::

An uncountable set is infinite, since finite sets are countable. By @prop:countable-iff-injection, a set $A$ is uncountable exactly when it is not empty and no function from $\mathbb{N}$ to $A$ is surjective: each list of elements of $A$ misses some element. By @cor:card-subset-countable, a set that contains an uncountable subset is uncountable.

We write $\{0, 1\}^{\mathbb{N}}$ for the set of all sequences $x = (x_0, x_1, x_2, \dots)$ with each $x_k \in \{0, 1\}$, that is, the set of functions from $\mathbb{N}$ to $\{0, 1\}$, as in @sec:sequences-families.

## The theorem

::: theorem thm:cantor-diagonal (Cantor's diagonal argument)
The set $\{0, 1\}^{\mathbb{N}}$ of all sequences of 0s and 1s is uncountable.
:::

::: proof
The set is not empty. By @prop:countable-iff-injection it is enough to show that no function $f \colon \mathbb{N} \to \{0, 1\}^{\mathbb{N}}$ is surjective. Let $f$ be any such function, and write the sequence $f(k)$ as $(f(k)_0, f(k)_1, f(k)_2, \dots)$. Define a sequence $d$ by
$$ d_k = 1 - f(k)_k \qquad \text{for each } k \in \mathbb{N} . $$
So $d_k$ is 1 when $f(k)_k = 0$, and 0 when $f(k)_k = 1$. For each $k$, the sequences $d$ and $f(k)$ differ at the place $k$, since $d_k \neq f(k)_k$. So $d \neq f(k)$ for each $k$, and $d$ is not a value of $f$. Hence $f$ is not surjective.
:::

::: lean thm:cantor-diagonal
:::

Write the list $f$ as a table, as in @fig:diagonal-table. Row $k$ is the sequence $f(k)$. The proof reads the diagonal of the table, the entries $f(k)_k$, and flips each one. The flipped diagonal differs from row 0 in column 0, from row 1 in column 1, and so on, so it is no row of the table. This is the **diagonal argument**. The proof does not say that the list $f$ is bad; it shows that every list misses something.

::: figure fig:diagonal-table {fig=f1-diagonal-table width=0.7}
The diagonal argument. Row $k$ is the sequence $f(k)$, and the shaded entries form the diagonal. The row $d$ below the table flips each diagonal entry, so $d$ differs from row $k$ in column $k$, for every $k$.
:::

::: example ex:card-diagonal-compute (A diagonal by hand)
Suppose the list begins with $f(0) = (0, 0, 0, 0, \dots)$, $f(1) = (1, 1, 1, 1, \dots)$, $f(2) = (0, 1, 0, 1, \dots)$ and $f(3) = (1, 0, 0, 1, \dots)$. The diagonal entries are $f(0)_0 = 0$, $f(1)_1 = 1$, $f(2)_2 = 0$ and $f(3)_3 = 1$. The flipped diagonal begins $d = (1, 0, 1, 0, \dots)$. It differs from $f(2)$ at place 2, although the two sequences agree at the places 1 and 3.
:::

## Subsets of the natural numbers

A subset $S$ of $\mathbb{N}$ is described by a sequence of 0s and 1s: put 1 at the places of the elements of $S$ and 0 elsewhere. This sequence is the **indicator function** of $S$,
$$ \chi_S(n) = \begin{cases} 1 & \text{if } n \in S, \\ 0 & \text{if } n \notin S. \end{cases} $$
For example, the set of even numbers has the indicator $(1, 0, 1, 0, 1, \dots)$, and the empty set has $(0, 0, 0, \dots)$.

::: corollary cor:card-power-nat-uncountable (The subsets of the natural numbers)
The function $S \mapsto \chi_S$ is a bijection from $\mathcal{P}(\mathbb{N})$ to $\{0, 1\}^{\mathbb{N}}$. Hence $\mathcal{P}(\mathbb{N})$ is uncountable.
:::

::: proof
The inverse function sends a sequence $x$ to the set $\{n \in \mathbb{N} \mid x_n = 1\}$. The set of the places of the 1s of $\chi_S$ is $S$, and the indicator of $\{n \mid x_n = 1\}$ is $x$. So the two functions are inverse to each other, and $\mathcal{P}(\mathbb{N}) \approx \{0, 1\}^{\mathbb{N}}$. If $\mathcal{P}(\mathbb{N})$ were countable, then so would be $\{0, 1\}^{\mathbb{N}}$, which contradicts @thm:cantor-diagonal.
:::

::: lean cor:card-power-nat-uncountable
:::

In the language of sets, the diagonal argument reads: for a list $S_0, S_1, S_2, \dots$ of subsets of $\mathbb{N}$, the set $D = \{k \in \mathbb{N} \mid k \notin S_k\}$ differs from each $S_k$ at the element $k$. The next section uses this form for any set in place of $\mathbb{N}$.

## The real numbers

Each sequence $x \in \{0, 1\}^{\mathbb{N}}$ gives the real number $0.x_0 x_1 x_2 \dots$ in decimal notation, a number in $[0, 1)$ whose digits are all 0 or 1. Two different sequences give different numbers. The only numbers with two decimal expansions have one expansion that ends in a row of 9s, such as $0.0999\dots = 0.1$, and these sequences have no 9s. N1, Chapter 1 shows that each list of digits is the decimal expansion of a real number. We use the fact about two expansions without proof. So the function from $\{0, 1\}^{\mathbb{N}}$ to $[0, 1)$ is injective.

::: example ex:card-reals-uncountable (The real numbers are uncountable)
If $[0, 1)$ were countable, there would be an injection $g \colon [0, 1) \to \mathbb{N}$. Composed with the injection above, it would give an injection from $\{0, 1\}^{\mathbb{N}}$ to $\mathbb{N}$, so $\{0, 1\}^{\mathbb{N}}$ would be countable, which is false. So $[0, 1)$ is uncountable, and so is $\mathbb{R}$, which contains it. N1, Chapter 1 gives a second proof, by nested intervals.
:::

Since $\mathbb{Q}$ is countable and $\mathbb{R}$ is not, most real numbers are irrational (@exr:card-irrationals-uncountable). And since the set of finite texts is countable (@sec:unions-products), most real numbers have no finite description at all. Each number that you can name or compute is one of countably many.

::: pitfall pit:card-diagonal-rationals
Apply the argument to a list $r_0, r_1, r_2, \dots$ of the rational numbers in $[0, 1)$, written as decimals: change the digit $k$ of $r_k$. You get a real number that is not on the list. This is no contradiction. The new number is not rational, so it does not need to be on a list of the rationals. The diagonal argument shows that a list misses some element of the set you want; you must check that the new object belongs to that set.
:::

::: pitfall pit:card-diagonal-nines
With all ten decimal digits, the rule "change each diagonal digit" can fail. If the new digits end in 9s, the new number may have a second expansion that is on the list. For instance, $0.1999\dots$ and $0.2000\dots$ are the same number. Choose the new digit from two digits that are not 0 or 9, say $d_k = 5$ unless the diagonal digit is 5, and $d_k = 4$ if it is. Our proof avoids the problem, since it uses only the digits 0 and 1.
:::

::: check chk:card-diagonal
1. The list begins $f(0) = (1, 1, 0, 0, \dots)$, $f(1) = (0, 0, 0, 0, \dots)$, $f(2) = (1, 0, 1, 1, \dots)$. Give the first three terms of $d$.
2. Write the indicator of the set of multiples of 3 up to its seventh term.
3. Is the set of all sequences of 0s and 1s that are 0 from some place on countable? Use @sec:unions-products.
:::
