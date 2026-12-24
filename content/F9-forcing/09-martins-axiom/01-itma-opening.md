---
title: Between $\aleph_0$ and the continuum
---

Let $x_0, x_1, x_2, \dots$ be a list of real numbers, and let $\varepsilon > 0$. Put an open interval of length $\varepsilon / 2^{n + 2}$ around $x_n$. The intervals cover the set, and their total length is $\varepsilon / 2$. So a countable set has measure zero.

Now let $X$ be a set of $\aleph_1$ reals. We can list $X$ as $x_\alpha$ with $\alpha < \omega_1$. But there are no positive lengths $\ell_\alpha$ for $\alpha < \omega_1$ with a finite sum. For some $n$, uncountably many of them would be larger than $1 / n$. So the simple cover does not work. Is there a better one, with only countably many intervals?

## The answer depends on the model

If CH is true, then the interval $[0, 1]$ has $\aleph_1$ elements, and it does not have measure zero (@thm:leb-interval-not-null). So the question is interesting only when CH is false. Here is what the models of this volume say.

- Take a model of CH and add $\aleph_2$ *random* reals, with sets of positive measure as conditions. Then CH is false, and there is a set of $\aleph_1$ reals that does *not* have measure zero [@blass2010]. We only mention this. It is not needed below.
- At the end of Section 9.7 we have a model in which CH is false and *every* set of $\aleph_1$ reals has measure zero.

So if ZFC is consistent, then ZFC with the negation of CH does not decide the question. The same happens with other questions of this kind.

1. Does each set of $\aleph_1$ reals have measure zero?
2. Is the union of $\aleph_1$ sets of measure zero a set of measure zero?
3. For $\aleph_1$ functions $f_\alpha: \omega \to \omega$, is there one function $g$ such that, for each $\alpha$, $f_\alpha(n) \le g(n)$ for all but finitely many $n$?

With $\aleph_0$ in place of $\aleph_1$ the answer is yes three times. With $2^{\aleph_0}$ it is no three times: take all reals, all sets with one point, and all functions.

## What a cover has to do

Go back to question 1, and let us look for a cover as we look for a generic object. Fix $\varepsilon > 0$. A *condition* is a finite union $p$ of open intervals with rational end points whose total length is less than $\varepsilon$. It is a promise: the points of $p$ will be covered. A stronger condition is a larger union. Say $\varepsilon = 1$, and
$$ p = \left(0, \tfrac{1}{4}\right) \cup \left(1, \tfrac{3}{2}\right) . $$
The total length is $\frac{3}{4}$, so there is length $\frac{1}{4}$ left. Whatever real $x$ somebody names, we can add an interval of length $\frac{1}{8}$ around $x$, with rational end points. So for each $x$ the set
$$ D_x = \{p : x \in p\} $$
is dense. If a filter $G$ meets $D_x$, then the open set $U = \bigcup G$ contains $x$.

For countably many points $x$ such a filter exists by the lemma of Rasiowa and Sikorski (@lem:fpos-rasiowa-sikorski). That is the proof above in other words. For the $\aleph_1$ points of $X$ we need a filter that meets $\aleph_1$ dense sets. The lemma does not give one. Its proof goes down a sequence $p_0 \ge p_1 \ge p_2 \ge \dots$, one step for each dense set. After infinitely many steps there is no reason that a condition is below all of them. Here is such a sequence: let $p_n$ be a chain of unions whose lengths tend to $1$.

Suppose nevertheless that a filter $G$ meets $D_x$ for each $x \in X$. Then $X \subseteq U$. Any finite number of conditions in $G$ lie in one condition of $G$. So any finite part of $U$ has length less than $\varepsilon$, and we shall see that $U$ is covered by intervals of total length at most $\varepsilon$. This is possible for each $\varepsilon$, and so $X$ has measure zero.

So a set-theoretic hypothesis on *one* poset, "there is a filter that meets these $\aleph_1$ dense sets", answers question 1. Each of the other two questions leads to a poset too, a little larger. Must we add one axiom for each of them? Here the common property of all these posets helps. None of them has an uncountable antichain. Martin's axiom says that for all such posets the filter exists.

::: pitfall
In this chapter "small" means "of size less than $2^{\aleph_0}$". It does not say that ZFC treats such a set as small. That is the content of the axiom, and in a model without the axiom a set of $\aleph_1$ reals can fail to have measure zero although $\aleph_1 < 2^{\aleph_0}$.
:::

::: check chk:itma-opening
1. Let $\varepsilon = 1$ and $p = (0, \frac{1}{4}) \cup (1, \frac{3}{2})$. Give an extension of $p$ that contains the points $2$, $3$ and $4$.
2. Write down a sequence $p_0 \ge p_1 \ge \dots$ of conditions for $\varepsilon = 1$ that has no lower bound in this poset.
3. Why does the answer to question 3 for all functions $f: \omega \to \omega$ have to be no? For a given $g$, name a function that is not below $g$ at almost all places.
4. Assume CH. What are the answers to the three questions?
:::
