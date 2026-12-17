---
title: Three models of one coin
---

A fair coin is tossed again and again. P1 used such sequences often, but it worked with the first $n$ tosses, a finite space of $2^n$ outcomes. Some questions need all the tosses at once. "Does a head ever come?" and "Does the frequency of heads tend to $\frac12$?" are two of them. For such questions we need one probability space that carries the whole sequence. This section builds three, and shows that they agree.

## The product model

Write $1$ for a head and $0$ for a tail. An outcome is a sequence $\omega = (\omega_1, \omega_2, \ldots)$ of zeros and ones, so the sample space is $\Omega_A = \{0, 1\}^{\mathbb{N}}$. The $n$-th toss is the coordinate $\xi_n(\omega) = \omega_n$. For $a_1, \ldots, a_n \in \{0, 1\}$, the set
$$ C(a_1, \ldots, a_n) = \{ \omega \in \Omega_A : \omega_1 = a_1, \ldots, \omega_n = a_n \} $$ {#eq:pspace-cylinder}
is a *cylinder set* of length $n$. It fixes the first $n$ tosses and leaves the others free. The σ-algebra $\mathcal{F}_A$ of the model is the σ-algebra that the cylinder sets generate, the product σ-algebra of countably many copies of $\{0, 1\}$. A fair coin should give each cylinder of length $n$ the probability $2^{-n}$, so we ask for a probability $\mathbb{P}_A$ on $\mathcal{F}_A$ with
$$ \mathbb{P}_A \big( C(a_1, \ldots, a_n) \big) = 2^{-n} \quad \text{for all } n \text{ and all } a_1, \ldots, a_n . $$ {#eq:pspace-fair}
The tree of @fig:pspace-opening (a) draws $\Omega_A$: a branch is an outcome, and the node at depth $n$ on the branch is the cylinder of its first $n$ tosses. A cylinder in which some tosses in the middle are free is a finite union of cylinders of @eq:pspace-cylinder. @fig:pspace-cylinders shows the set "a head first and a tail third", which is $C(1, 0, 0) \cup C(1, 1, 0)$ and has the probability $\frac14$.

::: figure fig:pspace-cylinders {fig=p3-pspace-cylinders width=0.9}
The set "a head first and a tail third" in two models. Above, it is the union of the leaves $100$ and $110$ of the tree of three tosses, each of probability $\frac18$. Below, each leaf $d_1 d_2 d_3$ sits over the interval of the points whose binary digits begin with $d_1 d_2 d_3$, and the set is $[\frac12, \frac58) \cup [\frac34, \frac78)$, of length $\frac14$.
:::

The cylinder sets of all lengths, with the empty set, form a π-system: two cylinders are either disjoint or one contains the other. They generate $\mathcal{F}_A$. So the π-λ theorem gives at most one probability with @eq:pspace-fair (@thm:pspace-law-unique). That one exists is a theorem on products of countably many probabilities (N6, Section 7.7). The next model gives a short road to it.

## The model of binary digits

Let $\Omega_B = [0, 1)$ with the Borel sets and Lebesgue measure $\lambda$, the uniform probability of P1, @thm:uniform-interval-exists. Each $x \in [0, 1)$ has a binary expansion $x = \sum_{n \ge 1} d_n(x) 2^{-n}$ with digits $d_n(x) \in \{0, 1\}$, given by $d_n(x) = \lfloor 2^n x \rfloor - 2 \lfloor 2^{n-1} x \rfloor$. This formula picks the expansion that does not end in all ones, so $\frac12 = 0.1000\ldots$ and not $0.0111\ldots$ in base $2$. The $n$-th toss is the digit $d_n$.

The event that the first $n$ digits are $a_1, \ldots, a_n$ is an interval:
$$ \{ x : d_1(x) = a_1, \ldots, d_n(x) = a_n \} = \big[ k 2^{-n}, (k + 1) 2^{-n} \big), \qquad k = \sum_{i=1}^n a_i 2^{n-i} . $$ {#eq:pspace-dyadic}
It has the length $2^{-n}$, the value that @eq:pspace-fair asks for. This is the content of the theorem on binary digits in N6 (@thm:fub-binary-digits): the digits of a uniform point are independent fair tosses. In @fig:pspace-cylinders each leaf of the tree sits over its interval.

## The model of the program

The third model is a program. Go's generator `PCG` with a fixed seed gives a stream of 64-bit words, and each bit is a toss. The functions of the package `examples/P3/laws` draw $n$ tosses with `Toss(rng, n)`. This model is not a probability space at all, since the program is a deterministic map from the seed to the bits. It is useful because its frequencies behave like the probabilities of the other two models, as the tests of P1, Chapter 13 showed for such generators. And it only ever gives a finite prefix of the sequence.

## One question in three models

::: example ex:pspace-first-head-even (The first head at an even place)
Let $E$ be the event "the first head comes at an even place". In the product model, the first head is at place $k$ on the cylinder $C(0, \ldots, 0, 1)$ with $k - 1$ zeros, which has the probability $2^{-k}$. These cylinders are disjoint, and $E$ is their union over the even $k$. So $E \in \mathcal{F}_A$, and
$$ \mathbb{P}_A(E) = \sum_{j \ge 1} 2^{-2j} = \frac{1/4}{1 - 1/4} = \frac13 . $$
In the model of binary digits, the first digit $1$ of $x$ is at place $k$ when $2^{-k} \le x < 2^{-k+1}$. So $E$ is the union of the intervals $[2^{-k}, 2^{-k+1})$ over the even $k$, as in @fig:pspace-opening (b), with the total length $\frac14 + \frac1{16} + \cdots = \frac13$. The point $x = 0$ has no digit $1$ and is in no interval; in the product model, the sequence of all zeros is in no cylinder of the union. Both sets have probability $0$.

The test `TestThreeModels` of the package runs $n = 100\,000$ sequences of $64$ tosses with the seed $1$. The first head came at an even place in a fraction $0.33109$ of them, against $\frac13 = 0.33333$. The set of @fig:pspace-cylinders came up in a fraction $0.25128$ of them, against $0.25$. The standard error of a frequency near $\frac13$ is $\sqrt{(1/3)(2/3)/n} = 0.0015$, and the frequency is $1.5$ standard errors from $\frac13$.
:::

The agreement in @ex:pspace-first-head-even is not an accident. Map a point $x$ to its sequence of digits, $D(x) = (d_1(x), d_2(x), \ldots)$. Then the toss $\xi_n$ of the product model, taken at $D(x)$, is the digit $d_n(x)$. The next result says that $D$ carries the uniform probability to the product probability.

::: proposition prop:pspace-three-models (The digits carry the uniform law to the product law)
The map $D \colon [0, 1) \to \{0, 1\}^{\mathbb{N}}$ is measurable from the Borel sets to $\mathcal{F}_A$. The formula $\mathbb{P}_A(A) = \lambda(D^{-1}(A))$ for $A \in \mathcal{F}_A$ defines a probability on $\mathcal{F}_A$ with @eq:pspace-fair, and it is the only one.
:::

::: proof
By @eq:pspace-dyadic, $D^{-1}(C(a_1, \ldots, a_n))$ is an interval, so a Borel set. The cylinders generate $\mathcal{F}_A$, so $D$ is measurable by @prop:pspace-measurable-generator. The set function $A \mapsto \lambda(D^{-1}(A))$ is a probability: preimages keep complements and disjoint unions, and $\lambda$ is countably additive. On a cylinder of length $n$ it gives the length $2^{-n}$ of the interval of @eq:pspace-dyadic, which is @eq:pspace-fair. Uniqueness is @thm:pspace-law-unique, since the cylinders and $\emptyset$ form a π-system that generates $\mathcal{F}_A$.
:::

So the product model exists, and the model of binary digits is the product model seen through the map $D$. In the language of @sec:pspace-laws, the sequence of digits is a random element of $\{0, 1\}^{\mathbb{N}}$, and its law is $\mathbb{P}_A$. Each question about the tosses is a question about this law, and the two models give it the same answer.

## Events of the whole sequence

A finite prefix decides events such as "a head first and a tail third". Many events of interest are decided by no prefix. Let $S_n = \xi_1 + \cdots + \xi_n$ be the number of heads in the first $n$ tosses. The event that the frequency of heads tends to $\frac12$ is
$$ \Big\{ \frac{S_n}{n} \to \frac12 \Big\} = \bigcap_{k \ge 1} \bigcup_{N \ge 1} \bigcap_{n \ge N} \Big\{ \Big| \frac{S_n}{n} - \frac12 \Big| < \frac1k \Big\} . $$ {#eq:pspace-frequency-event}
Read from the inside: for each $k$, from some $N$ on, the frequency stays within $\frac1k$ of $\frac12$. Each set $\{ |S_n/n - \frac12| < \frac1k \}$ depends on the first $n$ tosses, so it is a finite union of cylinders. The countable unions and intersections keep us in $\mathcal{F}_A$. So the event is in $\mathcal{F}_A$, and it has a probability. Borel showed in 1909 that the probability is $1$ [@borel1909], and P1, Section 10.4 proved it with a fourth moment. In the model of binary digits the event is the set of the $x$ in which the digit $1$ has the frequency $\frac12$.

The program cannot decide this event. It gives a prefix of any length we like, and the frequency in the prefix tells us nothing certain about the limit. The other two models are what make the event precise. The program then shows what the theorems say, as in @fig:pspace-opening (c). This is the division of labour in the volume: the theorems live in a probability space, and the programs test them on prefixes.

::: pitfall pit:pspace-two-expansions (Two expansions of one number)
A dyadic rational such as $\frac12$ has two binary expansions, $0.1000\ldots$ and $0.0111\ldots$. The map $D$ uses the first one, so the sequences that end in all ones are not values of $D$. This does no harm. There are countably many such sequences, each one is the intersection of a decreasing sequence of cylinders of probability $2^{-n} \to 0$, so the set of them has $\mathbb{P}_A$-probability $0$. Forgetting the choice of expansion, on the other hand, makes $d_n$ an ill-defined function.
:::

::: check chk:pspace-three-models
1. Find the interval of the points of $[0, 1)$ whose binary digits begin with $1, 0, 1$, and its length.
2. Write the event "the second toss is a head" as a union of cylinders of length $2$, and as a union of intervals in the model of binary digits.
3. Find the probability that the first head comes at a place divisible by $3$.
:::
