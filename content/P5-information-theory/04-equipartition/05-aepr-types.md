---
title: Types
---

A coin does not care about the order of the ones. All words with the same number of ones have the same probability, for each value of the chance $a$. This idea works for each alphabet. We sort the words by the number of times that each letter occurs.

::: definition def:aepr-type (Type and type class) {lean="none: not in Mathlib"}
The type of a word $x^n \in \mathcal{X}^n$ is the law $P$ on $\mathcal{X}$ with
$$ P(a) = \frac{\text{number of places } i \text{ with } x_i = a}n \qquad (a \in \mathcal{X}) . $$ {#eq:aepr-type}
A type for the length $n$ is a law whose values are multiples of $\frac1n$. The set $T(P)$ of all words of length $n$ with the type $P$ is the **type class** of $P$.
:::

The word $abacadab$ has the type $(\frac48, \frac28, \frac18, \frac18)$ on the letters $a, b, c, d$. Its class has $\frac{8!}{4! \, 2! \, 1! \, 1!} = 840$ words, by @thm:multinomial-count.

How many types exist for the length $n$? Each of the $\lvert \mathcal{X} \rvert$ values is one of $0, \frac1n, \ldots, 1$, so there are at most $(n + 1)^{\lvert \mathcal{X} \rvert}$ of them. The exact number is smaller. For four letters and $n = 100$ a type is a solution of $n_1 + n_2 + n_3 + n_4 = 100$ in whole numbers $\ge 0$, and there are $\binom{103}3 = 176{,}851$ solutions (@thm:stars-and-bars). The simple bound is $101^4$, about $10^8$. This does not matter here. The number of words is $4^{100}$, and the number of types grows only like a power of $n$.

So the number of classes is small and the words are many, and some classes must be exponentially large. The next lemma gives the size of each class, up to a factor that is only a power of $n$.

::: lemma lem:aepr-type-class (Size and probability of a type class) {lean="none: not in Mathlib"}
Let $P$ be a type for the length $n$, and let $q$ be any law on $\mathcal{X}$. Write $c_n = (n + 1)^{\lvert \mathcal{X} \rvert}$.

1. Each word of $T(P)$ has under $q$ the probability $2^{-n(H(P) + D(P \,\Vert\, q))}$, which is $0$ if $D(P \,\Vert\, q) = \infty$.
2. $\frac1{c_n} \, 2^{nH(P)} \le \lvert T(P) \rvert \le 2^{nH(P)}$.
3. $\frac1{c_n} \, 2^{-nD(P \,\Vert\, q)} \le q^n(T(P)) \le 2^{-nD(P \,\Vert\, q)}$.
:::

::: proof
*Part 1.* The letter $a$ occurs $nP(a)$ times, so the probability is $\prod_a q(a)^{nP(a)}$, where $0^0 = 1$. If $q(a) = 0 < P(a)$ for some $a$, this is $0$, and $D(P \,\Vert\, q) = \infty$. Otherwise its logarithm is $n \sum_a P(a) \log q(a)$, with the sum over $P(a) > 0$, and $-\sum_a P(a) \log q(a) = H(P) + D(P \,\Vert\, q)$ by @eq:mutu-cross.

*Part 2, upper bound.* Take $q = P$ in part 1. Each word of $T(P)$ has the probability $2^{-nH(P)}$ under $P$, and together they have at most $1$.

*Part 2, lower bound.* We show that $T(P)$ is the most likely class under $P$ itself. Let $R$ be another type for the length $n$, and write $k_a = nP(a)$ and $m_a = nR(a)$. If $m_a > 0 = k_a$ for some $a$, then $P^n(T(R)) = 0$. Otherwise the products below run over the letters with $k_a > 0$, and
$$ \frac{P^n(T(P))}{P^n(T(R))} = \frac{\frac{n!}{\prod_a k_a!} \prod_a \bigl( \frac{k_a}n \bigr)^{k_a}}{\frac{n!}{\prod_a m_a!} \prod_a \bigl( \frac{k_a}n \bigr)^{m_a}} = \prod_a \frac{m_a!}{k_a!} \Bigl( \frac{k_a}n \Bigr)^{k_a - m_a} . $$
For whole numbers $k \ge 1$ and $m \ge 0$ we have $\frac{m!}{k!} \ge k^{m - k}$. For $m \ge k$ the left side is a product of $m - k$ factors that are larger than $k$. For $m < k$ it is $1$ divided by a product of $k - m$ factors that are at most $k$. So the quotient is at least
$$ \prod_a k_a^{m_a - k_a} \Bigl( \frac{k_a}n \Bigr)^{k_a - m_a} = \prod_a n^{m_a - k_a} = n^{n - n} = 1 , $$
since $\sum_a m_a = \sum_a k_a = n$. The probabilities of all classes under $P$ have the sum $1$. There are at most $c_n$ classes, and $T(P)$ has the largest probability. So $P^n(T(P)) \ge \frac1{c_n}$. By part 1 with $q = P$, this is $\lvert T(P) \rvert \, 2^{-nH(P)} \ge \frac1{c_n}$.

*Part 3.* Multiply part 2 by the probability in part 1.
:::

For two letters and $100$ ones among $1000$ places, the class has $2^{464.4}$ words, and $nH(P) = 469.0$. So the loss is $4.6$ bits, and the bound allows $2 \log 1001 = 19.9$. For $100$ letters over four letters with the type $(0.3, 0.3, 0.2, 0.2)$, the class has $2^{187.2}$ words, and $nH(P) = 197.1$.

Part 3 is the reason that divergence appears in so many limits. If the letters have the law $q$, the chance to see the type $P$ falls like $2^{-nD(P \,\Vert\, q)}$. @fig:aepr-types shows all types for $n = 12$ and three letters as points of a triangle.

::: figure fig:aepr-types {fig=p5-aepr-types width=0.8}
The $91$ types for the length $12$ and the letters $a, b, c$. A corner is the type of a word with one letter only. The filled points are the $51$ types with the entropy at most $1.2$ bits. They hold only $28{,}521$ of the $531{,}441$ words, since the large classes lie in the middle.
:::

For two letters the lemma gives a bound for the start of a row of Pascal's triangle. A direct proof has no extra factor.

::: corollary cor:aepr-ball (Size of a ball) {lean="none: not in Mathlib"}
For $n \ge 1$ and $0 \le a \le \frac12$, with $h$ the binary entropy function,
$$ \sum_{0 \le k \le an} \binom nk \le 2^{n h(a)} . $$ {#eq:aepr-ball}
The number $an$ does not have to be whole.
:::

::: proof
For $a = 0$ both sides are $1$. Let $0 < a \le \frac12$. For $k \le an$ we have $\bigl( \frac a{1 - a} \bigr)^k \ge \bigl( \frac a{1 - a} \bigr)^{an}$, because $\frac a{1 - a} \le 1$. By the binomial theorem
$$ 1 = (a + (1 - a))^n \ge \sum_{k \le an} \binom nk (1 - a)^n \Bigl( \frac a{1 - a} \Bigr)^k \ge (1 - a)^n \Bigl( \frac a{1 - a} \Bigr)^{an} \sum_{k \le an} \binom nk , $$
and $(1 - a)^n \bigl( \frac a{1 - a} \bigr)^{an} = a^{an} (1 - a)^{(1 - a)n} = 2^{-n h(a)}$.
:::

The sum counts the words that differ from a given word in at most $an$ places. This set is called a ball, and Chapters 7 and 11 need its size. For $n = 1000$ and $a = 0.1$ the exact size is $2^{464.6}$, and the bound is $2^{469.0}$. The condition $a \le \frac12$ is needed: for $a = 1$ the sum is $2^n$ and the right side is $1$. In @fig:aepr-ball the exponents for $n = 20$, $100$ and $1000$ come close to $h(a)$ from below.

::: figure fig:aepr-ball {fig=p5-aepr-ball width=1.0}
The exponent $\frac1n \log \sum_{k \le an} \binom nk$ of the size of a ball, for $n = 20$ (steps), $n = 100$ (thin curve) and $n = 1000$ (dashed), against $a$. The upper curve is $h(a)$ for $a \le \frac12$. Beyond $\frac12$ a ball has at least half of all words, and its exponent stays near $1$.
:::

## One list for all sources

The typical set depends on $p$. What can we do if $p$ is not known? We know only that the entropy is small, for example below $0.6$ bits. The surprise is that one list of words serves all such sources. It costs about $0.6$ bits for each letter, which is no more than the worst of these sources needs.

::: theorem thm:aepr-universal (One set of words for all sources) {lean="none: not in Mathlib"}
Let $R > 0$, and let $A_n$ be the set of all words in $\mathcal{X}^n$ whose type $P$ has $H(P) \le R$. Then $\lvert A_n \rvert \le (n + 1)^{\lvert \mathcal{X} \rvert} \, 2^{nR}$ for all $n$. For each law $p$ on $\mathcal{X}$ with $H(p) < R$ there is an exponent $E$ with $0 < E \le \infty$ such that for all $n$
$$ p^n(A_n^c) \le (n + 1)^{\lvert \mathcal{X} \rvert} \, 2^{-nE} . $$ {#eq:aepr-universal}
Here $E$ is the least value of $D(P \,\Vert\, p)$ over the laws $P$ on $\mathcal{X}$ with $H(P) \ge R$. If there is no such law, or if all these divergences are infinite, then $E = \infty$ and $p^n(A_n^c) = 0$.
:::

::: proof
The set $A_n$ consists of type classes. There are at most $(n + 1)^{\lvert \mathcal{X} \rvert}$ of them, and each has at most $2^{nH(P)} \le 2^{nR}$ words by @lem:aepr-type-class.

The set $A_n^c$ consists of the classes with $H(P) > R$. By part 3 of the lemma each has at most the probability $2^{-nD(P \,\Vert\, p)} \le 2^{-nE}$, and there are at most $(n + 1)^{\lvert \mathcal{X} \rvert}$ of them. This gives @eq:aepr-universal. It remains to show that the least value exists and is positive.

Let $S$ be the support of $p$, and let $K$ be the set of the laws $P$ with $H(P) \ge R$ and $P(a) = 0$ for all $a \notin S$. For a law with $H(P) \ge R$ outside $K$ we have $D(P \,\Vert\, p) = \infty$. If $K$ is empty, then $E = \infty$. This happens for example if $R > \log \lvert \mathcal{X} \rvert$. If $K$ is not empty, regard it as a subset of $\mathbb{R}^{\mathcal{X}}$. It is bounded. It is also closed: its conditions are equations and weak inequalities between continuous functions, because $H$ is continuous by @eq:entr-small. So $K$ is compact (@thm:cpt-heine-borel). On $K$ the function $D(P \,\Vert\, p) = -H(P) + \sum_{a \in S} P(a) \log \frac1{p(a)}$ is continuous and finite, so it has a least value $E$ (@thm:mcont-extreme-value). If $E$ were $0$, then $P = p$ for some $P \in K$, by @thm:mutu-nonnegative. But $H(p) < R$, so $p \notin K$.
:::

For bits and $R = 0.6$ the set $A_{1000}$ has at most $2^{620}$ words, and the exact number is $2^{596.2}$. The words with at most $146$ ones belong to it, and those with at most $146$ zeros. For the coin with the chance $0.1$ the exponent is $E = d(0.1461 \,\Vert\, 0.1) = 0.0151$, because $h(0.1461) = 0.6$. There are only $n + 1$ types for two letters, so $p^n(A_n^c) \le 1001 \cdot 2^{-15.1} = 0.028$. The exact value is $1.8 \cdot 10^{-6}$. For the chance $0.05$ the exponent is $0.0946$, with the same set.

If the entropy of the source is larger than $R$, then the set $A_n$ is of no use: its probability tends to $0$ by @thm:aepr-source-coding. So $R$ is a guess that must be right. Chapter 6 removes this last guess and lets the length of the code follow the word.

::: check chk:aepr-types
1. How many types are there for three letters and the length $n$? How many words of length $4$ over $\{a, b, c\}$ have the type $(\frac12, \frac12, 0)$?
2. A fair die is thrown $n$ times. What is the exponent of the chance that each throw is a $6$? Find it with @lem:aepr-type-class and also directly.
3. Which part of @cor:aepr-ball fails for $a > \frac12$, and what is a good bound for the sum in that case?
:::
