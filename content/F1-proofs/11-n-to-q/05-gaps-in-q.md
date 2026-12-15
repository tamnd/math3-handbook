---
title: The gaps in ℚ
---

The rational numbers form an ordered field, and they lie dense: between any two of them there is a third. Still, they have gaps. @thm:no-rational-square-two says that no rational number has the square 2. Chapter 6 used this to say, without a full proof, that a set of rationals can be bounded above and have no least upper bound in $\mathbb{Q}$. This section gives the proof. Let
$$ A = \{ q \in \mathbb{Q} : q^2 < 2 \} . $$

::: proposition prop:rationals-gap (The rationals with square less than 2)
1. The set $A$ is not empty, and it is bounded above in $\mathbb{Q}$.
2. The set $A$ has no greatest element.
3. The set of the upper bounds of $A$ in $\mathbb{Q}$ has no least element.

So $A$ has no least upper bound in $\mathbb{Q}$.
:::

::: lean prop:rationals-gap
:::

The proof uses one map. For a rational $b > 0$, let
$$ N(b) = \frac{b^2 + 2}{2b} = \frac12 \left( b + \frac{2}{b} \right) , $$
the average of $b$ and $\frac{2}{b}$. If $b$ is too large, in the sense $b^2 > 2$, then $\frac{2}{b}$ is too small, and the average lies between them. Two lines of algebra give
$$ N(b)^2 - 2 = \left( \frac{b^2 - 2}{2b} \right)^2, \qquad b - N(b) = \frac{b^2 - 2}{2b} . $$ {#eq:nq-newton}
The first identity says $N(b)^2 > 2$ for each rational $b > 0$, since $b^2 \neq 2$. The second says that $N(b) < b$ when $b^2 > 2$.

::: proof
1. $0 \in A$. The number 2 is an upper bound of $A$: if $q \geq 2$, then $q^2 \geq 4$, so $q \notin A$.

2. Let $q \in A$. If $q \leq 0$, then $1 \in A$ and $q < 1$. Let $q > 0$, and let $p = \frac{2}{N(q)} = \frac{4q}{q^2 + 2}$. By @eq:nq-newton, $N(q)^2 > 2$, so $p^2 = \frac{4}{N(q)^2} < 2$, and $p \in A$. And
$$ p - q = \frac{4q - q^3 - 2q}{q^2 + 2} = \frac{q(2 - q^2)}{q^2 + 2} > 0 , $$
since $q > 0$ and $q^2 < 2$. So $p$ is an element of $A$ larger than $q$.

3. Let $b$ be a rational upper bound of $A$. Since $1 \in A$, $b \geq 1 > 0$. By @thm:no-rational-square-two, $b^2 \neq 2$. If $b^2 < 2$, then $b \in A$, and part 2 gives an element of $A$ larger than $b$, which contradicts the choice of $b$. So $b^2 > 2$. Let $c = N(b)$. Then $c > 0$, $c^2 > 2$, and $c < b$ by @eq:nq-newton. The number $c$ is an upper bound of $A$: if $q \in A$ and $q > c$, then $q^2 > c^2 > 2$, since $c > 0$, and this contradicts $q \in A$. So $c$ is an upper bound of $A$ that is smaller than $b$.

A least upper bound of $A$ would be the least element of the set of the upper bounds (@def:least-upper-bound). By part 3, this set has no least element.
:::

The proof gives more than the claim: it gives two ways to approach the gap. Start at $1 \in A$ and apply $q \mapsto \frac{4q}{q^2 + 2}$ of part 2, and start at the upper bound 2 and apply $N$:
$$ 1 < \frac43 < \frac{24}{17} < \frac{816}{577} \qquad \text{and} \qquad 2 > \frac32 > \frac{17}{12} > \frac{577}{408} . $$
The two chains close in from the two sides. The squares of the left chain are below 2, and the squares of the right chain are above 2. After three steps the chains are $\frac{577}{408} - \frac{816}{577} = \frac{1}{235416}$ apart, and no rational number fits the place where they would meet. @fig:rationals-gap draws the first points.

::: figure fig:rationals-gap {fig=f1-rationals-gap width=1.0}
The gap at $\sqrt2$. The coloured points $1$, $\frac43$, $\frac{24}{17}$ are elements of $A$, and each comes from the one before by the map of part 2. The black points $2$, $\frac32$, $\frac{17}{12}$ are upper bounds, and each comes from the one before by $N$. The lower line enlarges the part from 1.39 to 1.43. The hollow circle marks the place where the two chains would meet: no rational number lies there.
:::

The map $N$ is old. It is the Babylonian method for square roots, and in calculus it is Newton's method for the equation $x^2 - 2 = 0$. Each step about doubles the number of correct digits: $\frac{577}{408} = 1.4142156\ldots$ agrees with $\sqrt2 = 1.4142135\ldots$ to five decimal places.

The gap is not special to 2. The same proof works for $\{q \in \mathbb{Q} : q^2 < 3\}$ (@exr:nq-gap-three), and in fact for $\{q \in \mathbb{Q} : q^2 < n\}$ for each natural number $n$ that is not a square. Such a set, together with the set of its upper bounds, cuts $\mathbb{Q}$ into a lower part and an upper part. When no rational number sits at the cut, there is a gap. Dedekind took these cuts as the starting point of the real numbers, as the next section explains.

::: check chk:nq-gap
1. Compute $N(\frac32)$, and check that its square is larger than 2.
2. The set $\{q \in \mathbb{Q} : q^2 < 4\}$ has the least upper bound 2 in $\mathbb{Q}$. Which step of the proof of @prop:rationals-gap fails for this set?
3. Show that the set $\{q \in \mathbb{Q} : q < 1\}$ has a least upper bound in $\mathbb{Q}$, although it has no greatest element.
:::
