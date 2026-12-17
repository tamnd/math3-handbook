---
title: The Vitali set
---

The three rules of @sec:riem-length cannot hold together. Vitali found the set that breaks them in 1905 [@vitali1905]. This section builds it on a circle, where the idea can be drawn, and then shows that it has no length.

## Classes on a circle

Glue the ends of $[0, 1)$ to make a circle, and call two points $x$ and $y$ of $[0, 1)$ related, $x \sim y$, when $x - y$ is rational. This is an [[equivalence-relation|equivalence relation]], since $x - x = 0$, and sums and negatives of rationals are rational. The [[equivalence-class|class]] of $x$ is the set of the points $x + r$ taken mod $1$, for $r$ rational. @fig:riem-vitali-circle shows eight points of each of three classes, those of $0$, $\sqrt 2 - 1$ and $\pi - 3$.

::: figure fig:riem-vitali-circle {fig=n6-riem-vitali-circle width=0.5}
The circle $[0, 1)$ with its ends glued, and the points $x_0 + k/8$ mod $1$, $k = 0, \dots, 7$, for $x_0 = 0$, $\sqrt 2 - 1$ and $\pi - 3$. Each colour is part of one class of the relation $x - y \in \mathbb{Q}$. The arrow is the turn by $\frac14$, which moves each class onto itself. The rings mark one point of each class, the choice that a Vitali set makes.
:::

The picture shows four facts.

1. No two classes meet; the classes of $0$ and $\sqrt 2 - 1$ differ because $\sqrt 2 - 1$ is irrational.
2. Each class is countable, and dense: it meets every arc of the circle.
3. There are uncountably many classes. The classes cover $[0, 1)$, which is an [[uncountable-set|uncountable set]] (@ex:card-reals-uncountable), and a countable union of countable sets is countable.
4. Turning the circle by a rational amount moves every class onto itself.

## Choosing one point from each class

Pick one point from each class. No rule tells us which point to take from uncountably many classes, but the [[axiom-of-choice|axiom of choice]] (@def:zfc-choice) says that a choice can be made.

::: definition def:riem-vitali-set (Vitali set)
A **Vitali set** is a set $V \subseteq [0, 1)$ that contains exactly one point of each class of the relation $x \sim y \iff x - y \in \mathbb{Q}$.
:::

In @fig:riem-vitali-circle the rings show three of the choices. No two points of $V$ differ by a rational, so $V$ contains no interval.

## The contradiction

On the line, without the gluing, the rational translates of $V$ fill $[0, 1)$ without overlap. @fig:riem-vitali-tiles shows six of them, with a dust of points standing in for $V$, since no picture of $V$ exists.

::: figure fig:riem-vitali-tiles {fig=n6-riem-vitali-tiles width=0.85}
The translates $V + q$ for $q = -1$, $-\frac12$, $0$, $\frac13$, $\frac12$ and $1$, six of the countably many rationals $q \in [-1, 1]$. A dust of $40$ points stands in for $V$. The rows are disjoint, together they cover the shaded band $[0, 1)$, and they all lie in $[-1, 2)$. If $V$ had a length, the total length of the rows would be $0$ or infinite, and it would also lie between $1$ and $3$.
:::

::: theorem thm:riem-vitali (Vitali)
No function $m$ on all subsets of $\mathbb{R}$ with values in $[0, \infty]$ extends length (L1), is translation invariant (L2) and is countably additive (L3).
:::

::: proof
Suppose that $m$ satisfies the three rules, and let $V$ be a Vitali set. List the rationals of $[-1, 1]$ as $q_1, q_2, q_3, \dots$ (@thm:rationals-countable), and let $V_n = V + q_n$.

The sets $V_n$ are disjoint. If $v + q_n = w + q_k$ with $v, w \in V$, then $v - w = q_k - q_n$ is rational, so $v$ and $w$ lie in one class. Then $v = w$, since $V$ has one point in each class, and so $q_n = q_k$.

Their union contains $[0, 1)$. Let $x \in [0, 1)$, and let $v$ be the point of $V$ in the class of $x$. Then $x - v$ is rational and lies in $(-1, 1)$, so $x - v = q_n$ for some $n$, and $x = v + q_n \in V_n$.

Their union lies in $[-1, 2)$, since $V \subseteq [0, 1)$ and $q_n \in [-1, 1]$.

By L2 every $V_n$ has $m(V_n) = m(V)$. By L3 and monotonicity (@prop:riem-wish-consequences) and by L1,
$$ 1 = m([0, 1)) \le m\left(\bigcup_n V_n\right) = \sum_{n=1}^\infty m(V) \le m([-1, 2)) = 3 . $$
The sum is $0$ if $m(V) = 0$ and infinite if $m(V) > 0$. Neither lies in $[1, 3]$.
:::

## Which rule to give up

Something must go. L1 and L2 are what we mean by length, so the candidates are these.

1. Give up countable additivity. Banach showed in 1923 that a finitely additive, translation invariant function on all subsets of the line extends length [@banach1923]. But it is not unique, and it lacks part 3 of @prop:riem-wish-consequences, which limits need.
2. Give up the axiom of choice. Without choice no Vitali set need exist, and there are models of set theory without choice in which every subset of the line has a length [@tomkowiczwagon2016]. But analysis uses choice in many places, for example in the Hahn-Banach theorem of N7 Functional Analysis, and giving it up costs more than it saves.
3. Give up the demand that every subset has a length. Keep all three rules, but only for a collection of sets, the measurable sets, that is closed under the countable operations that limits use. This is the way of Lebesgue [@lebesgue1902] and of this book.

Chapter 2 describes such collections, the $\sigma$-algebras, and Chapter 3 extends length to one of them. Whatever collection carries Lebesgue measure, $V$ is not in it.

::: check chk:riem-vitali
1. Is $\frac12$ related to $\frac13$? Is $\frac12$ related to $\frac{\sqrt 2}{2}$?
2. Why are the sets $V + q_n$ in the proof of @thm:riem-vitali not all inside $[0, 1)$, and why does the proof not take them mod $1$?
3. Run the proof with the rationals of $[-\frac12, \frac12]$ in place of those of $[-1, 1]$. Which step fails?
:::
