---
title: Same size
---

How do you check that a hall has as many chairs as people, without counting? Ask everyone to sit down. If each person has a chair and no chair is empty, the numbers are equal. You compare the two sets by pairing their elements, and you never use a number. The pairing is a bijection from the set of people to the set of chairs. This idea works for infinite sets too, where counting is not possible.

## Equinumerous sets

::: definition def:equinumerous (Equinumerous sets)
Two sets $A$ and $B$ are **equinumerous**, or have the same size, if there is a bijection $f \colon A \to B$. We write $A \approx B$.
:::

::: lean def:equinumerous
:::

To prove that $A \approx B$, you find a function $f \colon A \to B$ and prove that it is injective and surjective. Often it is easier to find a function $g \colon B \to A$ and check that $g \circ f = \operatorname{id}_A$ and $f \circ g = \operatorname{id}_B$; then $f$ is a bijection by @thm:bijective-iff-inverse. To prove that $A \not\approx B$, you must show that no function from $A$ to $B$ is a bijection. One function that is not a bijection proves nothing.

::: example ex:card-small-sets (Finite examples)
1. $\{a, b, c\} \approx \{1, 2, 3\}$ by the bijection $a \mapsto 1$, $b \mapsto 2$, $c \mapsto 3$. There are $3 \cdot 2 \cdot 1 = 6$ bijections between these two sets, and one is enough.
2. $\{1, 2, 3\} \not\approx \{1, 2\}$. A function from $\{1, 2, 3\}$ to $\{1, 2\}$ gives two of the three elements the same value, so it is not injective. @sec:finite-sets proves this kind of statement in general.
3. $\varnothing \approx \varnothing$ by the empty function, and $\varnothing \not\approx \{1\}$, since there is no function from $\{1\}$ to $\varnothing$.
:::

::: example ex:card-hilbert-hotel (The hotel in symbols)
Let $P = \{1, 2, 3, \dots\}$ be the set of positive integers. The first move in Hilbert's hotel is the function $s \colon P \to P \setminus \{1\}$, $s(n) = n + 1$. It is injective, since $n + 1 = n' + 1$ gives $n = n'$. It is surjective, since each $m \geq 2$ is $s(m - 1)$ with $m - 1 \in P$. So $P \approx P \setminus \{1\}$. The set $P$ has the same size as a part of itself that misses one element.
:::

::: example ex:card-even-numbers (The even numbers)
Let $E = \{0, 2, 4, \dots\}$ be the set of even natural numbers. The function $d \colon \mathbb{N} \to E$, $d(n) = 2n$, is a bijection: its inverse is $m \mapsto m / 2$, which sends $E$ to $\mathbb{N}$. So $\mathbb{N} \approx E$, although $E$ misses every odd number.
:::

::: example ex:card-integers (The integers)
List the integers in the order $0, 1, -1, 2, -2, 3, -3, \dots$. The place of each integer in the list gives the function $z \colon \mathbb{N} \to \mathbb{Z}$,
$$ z(n) = \begin{cases} n/2 & \text{if } n \text{ is even}, \\ -(n + 1)/2 & \text{if } n \text{ is odd}. \end{cases} $$
So $z(0) = 0$, $z(1) = -1$, $z(2) = 1$, $z(3) = -2$, $z(4) = 2$. The even numbers go to the integers $\geq 0$, and the odd numbers go to the negative integers. On each of the two parts, $z$ is a linear function with an inverse: $k \mapsto 2k$ for $k \geq 0$ and $k \mapsto -2k - 1$ for $k < 0$. Together these give the inverse of $z$, so $z$ is a bijection and $\mathbb{N} \approx \mathbb{Z}$.
:::

In each example an infinite set has the same size as a proper subset of itself. This cannot happen for a finite set, as @sec:finite-sets proves, and it is the first surprise of the subject.

## Intervals and the line

Bijections between sets of real numbers can change the length of an interval, and they can even stretch a bounded interval over the whole line.

::: example ex:card-intervals (Two intervals)
Let $a < b$ and $c < d$ be real numbers. The function $f(x) = c + \frac{d - c}{b - a}(x - a)$ is the linear function with $f(a) = c$ and $f(b) = d$. It is increasing, it sends $(a, b)$ onto $(c, d)$, and its inverse is $y \mapsto a + \frac{b - a}{d - c}(y - c)$. So any two open intervals are equinumerous. For example, $(0, 1) \approx (-1, 1)$ by $x \mapsto 2x - 1$, and $(0, 1) \approx (0, 100)$ by $x \mapsto 100x$.
:::

::: example ex:card-interval-line (An interval and the line)
The function $k \colon \mathbb{R} \to (-1, 1)$, $k(t) = \frac{t}{1 + \lvert t \rvert}$, is a bijection. First, $\lvert k(t) \rvert = \frac{\lvert t \rvert}{1 + \lvert t \rvert} < 1$, so $k(t)$ lies in $(-1, 1)$. Next, let $h \colon (-1, 1) \to \mathbb{R}$, $h(s) = \frac{s}{1 - \lvert s \rvert}$, which is defined since $\lvert s \rvert < 1$. Since $1 - \lvert k(t) \rvert = \frac{1}{1 + \lvert t \rvert}$, we get
$$ h(k(t)) = \frac{t}{1 + \lvert t \rvert} \cdot (1 + \lvert t \rvert) = t . $$
In the same way $1 + \lvert h(s) \rvert = \frac{1}{1 - \lvert s \rvert}$, so $k(h(s)) = s$. Hence $h$ is the inverse of $k$, and $\mathbb{R} \approx (-1, 1)$. With @ex:card-intervals, the line $\mathbb{R}$ has the same size as each open interval.
:::

@fig:interval-to-line gives a picture of a different bijection from $(-1, 1)$ onto $\mathbb{R}$. Bend the interval into a half circle and project it from the centre of the circle onto the line. Points near the ends of the interval go far out along the line.

::: figure fig:interval-to-line {fig=f1-interval-to-line width=0.8}
A bijection from $(-1, 1)$ onto $\mathbb{R}$ by projection. The point $s$ of the interval drops to the point $P$ of the lower half circle with centre $C = (0, 1)$ and radius 1. The ray from $C$ through $P$ meets the line at $s / \sqrt{1 - s^2}$. Each point of the line is hit exactly once.
:::

## Same size is an equivalence relation

::: proposition prop:card-equinumerous-equivalence (Equinumerous is an equivalence relation)
For all sets $A$, $B$ and $C$:

1. $A \approx A$;
2. if $A \approx B$, then $B \approx A$;
3. if $A \approx B$ and $B \approx C$, then $A \approx C$.
:::

::: proof
1. The identity function $\operatorname{id}_A$ is a bijection from $A$ to $A$.
2. Let $f \colon A \to B$ be a bijection. By @thm:bijective-iff-inverse it has an inverse $f^{-1} \colon B \to A$, and $f^{-1}$ is a bijection, since $f$ is its inverse.
3. Let $f \colon A \to B$ and $g \colon B \to C$ be bijections. Then $g \circ f \colon A \to C$ is a bijection by @cor:fun-comp-bijective.
:::

::: lean prop:card-equinumerous-equivalence
:::

The proposition says that $\approx$ has the three properties of an equivalence relation (@def:equivalence-relation). There is one difference: $\approx$ is not a relation on one given set, since there is no set of all sets (@thm:russell). In practice the proposition lets you build bijections in steps. In @ex:card-intervals and @ex:card-interval-line we found $(0, 1) \approx (-1, 1)$ and $(-1, 1) \approx \mathbb{R}$, so $(0, 1) \approx \mathbb{R}$, by the composite $t \mapsto h(2t - 1)$.

::: pitfall pit:card-one-map
To prove $A \not\approx B$, it is not enough to find one function from $A$ to $B$ that is not a bijection. The function $n \mapsto n + 1$ from $\mathbb{N}$ to $\mathbb{N}$ is injective and not surjective, but $\mathbb{N} \approx \mathbb{N}$ by the identity. You must prove that no bijection exists, and the proof needs an argument about all functions, as in @thm:no-injection-succ and @thm:cantor-diagonal.
:::

::: pitfall pit:card-proper-subset
For finite sets, a proper subset has fewer elements. For infinite sets this rule fails: $E \subsetneq \mathbb{N}$ but $E \approx \mathbb{N}$ in @ex:card-even-numbers. A proof about infinite sets must not use "the part is smaller than the whole".
:::

::: check chk:card-same-size
1. Give a bijection from $\{1, 2, 3, \dots\}$ to $\mathbb{N}$.
2. Give a bijection from $(0, 1)$ to $(3, 7)$, and its inverse.
3. Compute $k(3)$ and $h(-\frac12)$ for the functions of @ex:card-interval-line.
:::
