---
title: The lemmas of Borel and Cantelli
---

Here are two games with infinitely many tosses. In the first game, toss $n$ uses a coin that shows a head with probability $1/n^2$. In the second, toss $n$ uses a coin with probability $1/n$. The tosses are independent. In both games the chance of a head goes to $0$. Do heads stop after some time, or do they keep coming forever?

@fig:cp-borel-cantelli shows twenty runs of each game, up to toss 200. In the first game the heads come early and then stop. In the second game they thin out but do not stop. The two lemmas of this section prove that this is what happens with probability 1. The difference lies in the series $\sum 1/n^2$, which converges, and $\sum 1/n$, which diverges (N1, Chapter 4).

::: figure fig:cp-borel-cantelli {fig=p1-borel-cantelli width=1}
Twenty runs of each game, one run on each row, with a dot at each head among the first 200 tosses. (a) $\mathbb{P}(\text{head at toss } n) = 1/n^2$: the sum of the probabilities is finite, and in each run the heads stop after a few tosses. (b) $\mathbb{P}(\text{head at toss } n) = 1/n$: the sum is infinite, and the heads keep coming.
:::

## Infinitely often {#sec:cp-infinitely-often}

Let $A_1, A_2, \dots$ be events. We want the event "infinitely many of the $A_n$ happen". An outcome $\omega$ is in infinitely many $A_n$ exactly when, for each $m$, it is in some $A_n$ with $n \ge m$: there is no last $n$ with $\omega \in A_n$. This turns the words into unions and intersections.

::: definition def:limsup-events (The limit superior of events)
Let $A_1, A_2, \dots$ be events. The **limit superior of events** $A_n$ is
$$\limsup_{n \to \infty} A_n = \bigcap_{m=1}^{\infty} \bigcup_{n=m}^{\infty} A_n.$$
:::

::: lean def:limsup-events
:::

::: proposition prop:cp-limsup-infinitely-often (The limit superior is "infinitely often")
An outcome $\omega$ lies in $\limsup_n A_n$ exactly when $\omega \in A_n$ for infinitely many $n$. So we read $\limsup_n A_n$ as "$A_n$ infinitely often".
:::

::: proof
If $\omega$ is in $A_n$ for infinitely many $n$, then for each $m$ one of these $n$ is at least $m$, so $\omega \in \bigcup_{n \ge m} A_n$ for each $m$, and $\omega$ is in the intersection. If $\omega$ is in $A_n$ for only finitely many $n$, let $N$ be larger than all of them. Then $\omega \notin \bigcup_{n \ge N} A_n$, so $\omega$ is not in the intersection.
:::

::: lean prop:cp-limsup-infinitely-often
:::

The set $\limsup A_n$ is an event, because a $\sigma$-algebra is closed under countable unions and countable intersections. The unions $U_m = \bigcup_{n \ge m} A_n$ shrink as $m$ grows, and their intersection is $\limsup A_n$. So by the continuity of probability from above (Chapter 1),
$$\mathbb{P}\big(\limsup_{n \to \infty} A_n\big) = \lim_{m \to \infty} \mathbb{P}(U_m).$$
The complement of $\limsup A_n$ is the event that only finitely many $A_n$ happen: $\bigcup_{m} \bigcap_{n \ge m} A_n^c$, "from some $m$ on, no $A_n$ happens".

## The first lemma {#sec:cp-first-lemma}

::: theorem thm:borel-cantelli-first (The first lemma of Borel and Cantelli)
Let $A_1, A_2, \dots$ be events with $\sum_{n=1}^{\infty} \mathbb{P}(A_n) < \infty$. Then $\mathbb{P}(\limsup_n A_n) = 0$: with probability 1, only finitely many of the events $A_n$ happen.
:::

::: proof
For each $m$, the event $\limsup_n A_n$ lies in $U_m = \bigcup_{n \ge m} A_n$. By monotonicity and the union bound for countably many events (Chapter 1),
$$\mathbb{P}\big(\limsup_n A_n\big) \le \mathbb{P}(U_m) \le \sum_{n=m}^{\infty} \mathbb{P}(A_n).$$
The right side is the tail of a convergent series, so it tends to $0$ as $m \to \infty$ (N1, Chapter 4). The left side does not depend on $m$, so it is $0$.
:::

::: lean thm:borel-cantelli-first
:::

The first lemma needs no independence. In the first game, $\sum 1/n^2 = \pi^2/6$ is finite, so with probability 1 only finitely many heads come.

::: example ex:cp-long-runs (Long runs of heads)
Toss a fair coin forever. Let $A_n$ be "the $n$ tosses $n, n+1, \dots, 2n-1$ are all heads". Then $\mathbb{P}(A_n) = 2^{-n}$, and $\sum 2^{-n} = 1$. By the first lemma, with probability 1 only finitely many $A_n$ happen. The stretches of tosses overlap, so the events are not independent, and the lemma does not need them to be.
:::

## The second lemma {#sec:cp-second-lemma}

The converse of the first lemma fails without independence. Take one event $A$ with $\mathbb{P}(A) = 1/2$ and put $A_n = A$ for all $n$. Then $\sum \mathbb{P}(A_n) = \infty$, but $\limsup A_n = A$ has probability $1/2$, not $1$. With independence the converse holds. In the proof we use the inequality
$$1 - x \le e^{-x} \quad \text{for all real } x.$$
To prove it, let $g(x) = e^{-x} - 1 + x$. Then $g(0) = 0$ and $g'(x) = 1 - e^{-x}$, which is negative for $x < 0$ and positive for $x > 0$. So $g$ falls to its value $0$ at $x = 0$ and rises after it, and $g(x) \ge 0$ for all $x$.

::: theorem thm:borel-cantelli-second (The second lemma of Borel and Cantelli)
Let $A_1, A_2, \dots$ be mutually independent events with $\sum_{n=1}^{\infty} \mathbb{P}(A_n) = \infty$. Then $\mathbb{P}(\limsup_n A_n) = 1$: with probability 1, infinitely many of the events $A_n$ happen.
:::

::: proof
We show that the complement $\bigcup_{m} \bigcap_{n \ge m} A_n^c$ has probability $0$. By the union bound it is enough to show $\mathbb{P}\big(\bigcap_{n \ge m} A_n^c\big) = 0$ for each $m$.

Fix $m$, and let $N \ge m$. By @prop:cp-independent-complements the events $A_n^c$ are mutually independent, so
$$\mathbb{P}\Big(\bigcap_{n=m}^{N} A_n^c\Big) = \prod_{n=m}^{N} \big(1 - \mathbb{P}(A_n)\big) \le \prod_{n=m}^{N} e^{-\mathbb{P}(A_n)} = \exp\Big(-\sum_{n=m}^{N} \mathbb{P}(A_n)\Big).$$
The series diverges, so its partial sums from $m$ to $N$ tend to $\infty$ as $N \to \infty$, and the right side tends to $0$. The events $\bigcap_{n=m}^{N} A_n^c$ shrink as $N$ grows, and their intersection is $\bigcap_{n \ge m} A_n^c$. By the continuity of probability from above, $\mathbb{P}\big(\bigcap_{n \ge m} A_n^c\big) = \lim_{N} \mathbb{P}\big(\bigcap_{n=m}^{N} A_n^c\big) = 0$.
:::

::: lean thm:borel-cantelli-second
:::

In the second game the tosses are independent and $\sum 1/n = \infty$, so with probability 1 infinitely many heads come. The two lemmas together give a sharp rule for independent events: infinitely many happen with probability $0$ or $1$, according as $\sum \mathbb{P}(A_n)$ is finite or infinite.

::: example ex:cp-monkey (A monkey at a keyboard)
A monkey types forever on a keyboard with 26 keys. Each keystroke hits each key with probability $1/26$, independently of the other keystrokes. Does the word MATH appear in the text, and how often?

Cut the text into blocks of four letters: letters 1 to 4, letters 5 to 8, and so on. Let $A_k$ be "block $k$ spells MATH". The blocks use disjoint sets of keystrokes, so the events $A_k$ are mutually independent (we prove this in @exr:cp-blocks), and $\mathbb{P}(A_k) = 26^{-4} = 1/456976$ for each $k$. The sum of these equal positive numbers is infinite. By the second lemma, with probability 1 the word MATH fills infinitely many blocks. @fig:cp-infinite-monkey shows the cut into blocks. The word can also appear across two blocks; those extra places only add to the count.
:::

::: figure fig:cp-infinite-monkey {fig=p1-infinite-monkey width=1}
A random text cut into blocks of four letters. The events "block $k$ spells MATH" use disjoint letters, so they are independent, each with probability $26^{-4}$. Their probabilities add up to infinity, and the second lemma says that MATH fills infinitely many blocks.
:::

The same argument works for any finite word, for example the text of a book, as long as the keystrokes are independent and each key has a positive probability. The wait is long. For MATH it is about $26^4$, near half a million letters; for a book it is far longer than the age of the universe. But with probability 1 the word comes, and comes again.

::: pitfall
The second lemma needs independence. A common error is to apply it to events that are not independent, such as $A_n = \{U < 1/n\}$ for one uniform point $U$ in $[0, 1]$. Here $\sum \mathbb{P}(A_n) = \sum 1/n = \infty$, but an outcome with $U > 0$ lies in only finitely many $A_n$, and $\mathbb{P}(U = 0) = 0$. So $\mathbb{P}(\limsup A_n) = 0$.
:::

::: check chk:cp-borel-cantelli
1. Independent events have $\mathbb{P}(A_n) = 1/n^{3/2}$. Do infinitely many of them happen?
2. Independent events have $\mathbb{P}(A_n) = 1/\sqrt{n}$. Do infinitely many of them happen? What if the events are not independent?
3. Write the event "all but finitely many of the $A_n$ happen" with unions and intersections.
:::
