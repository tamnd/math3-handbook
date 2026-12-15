---
title: Why the rationals are not enough
---

The rational numbers are the fractions $p/q$ with integers $p$ and $q \neq 0$. They form the set $\mathbb{Q}$. You can add, subtract, multiply and divide them (except by 0), and you can compare any two of them. Between two rationals $a < b$ lies a third, their average $(a + b)/2$, so between any two rationals there are infinitely many. For drawing and measuring, the rationals seem to be enough: every length that a ruler shows is a rational number of millimetres.

But the rationals have a gap where the square root of 2 should be. F1, Chapter 3 proves that no rational number has the square 2, and F1, Chapter 11 looks at the set
$$ A = \{ q \in \mathbb{Q} : q > 0 \text{ and } q^2 < 2 \} . $$ {#eq:reals-set-a}
The set $A$ holds 1, $1.4$ and $1.41$, because $1.41^2 = 1.9881$. Each of its elements is less than 2, since $q \ge 2$ gives $q^2 \ge 4$. So $A$ is bounded above in $\mathbb{Q}$. The question is whether $A$ has a least upper bound in $\mathbb{Q}$: a rational number that is an upper bound of $A$ and is smaller than every other upper bound. We show that it has none.

## A map that improves an approximation

Take a rational $q > 0$ and form
$$ p = \frac{2q + 2}{q + 2} . $$ {#eq:reals-improve}
Two lines of algebra give
$$ p - q = \frac{2 - q^2}{q + 2}, \qquad p^2 - 2 = \frac{2(q^2 - 2)}{(q + 2)^2} . $$ {#eq:reals-improve-facts}
The first identity says that $p$ lies to the right of $q$ when $q^2 < 2$, and to the left when $q^2 > 2$. The second says that $p^2 - 2$ has the same sign as $q^2 - 2$. So the map $q \mapsto p$ moves a rational toward the gap, and never across it.

::: example ex:reals-improve-numbers (The map at work)
Start at $q = 1$, which lies in $A$. The map gives $4/3$, then $7/5$, then $24/17$, then $41/29$:
$$ 1 < \tfrac{4}{3} < \tfrac{7}{5} < \tfrac{24}{17} < \tfrac{41}{29} \approx 1.41379, \qquad \Bigl(\tfrac{41}{29}\Bigr)^2 - 2 = -\tfrac{1}{841} . $$
Start at $q = 2$, where $q^2 > 2$. The map gives $3/2$, then $10/7$, then $17/12$, then $58/41$:
$$ 2 > \tfrac{3}{2} > \tfrac{10}{7} > \tfrac{17}{12} > \tfrac{58}{41} \approx 1.41463, \qquad \Bigl(\tfrac{58}{41}\Bigr)^2 - 2 = \tfrac{2}{1681} . $$
The two chains close in on the same gap from the two sides. After four steps they are $58/41 - 41/29 = 1/1189$ apart.
:::

::: proposition prop:reals-rationals-gap (The gap in the rationals)
The set $A$ of @eq:reals-set-a has no largest element, and the set of its upper bounds in $\mathbb{Q}$ has no smallest element. So $A$ has no least upper bound in $\mathbb{Q}$.
:::

::: proof
Let $q \in A$. Then $q^2 < 2$, and @eq:reals-improve-facts gives a rational $p$ with $p > q$ and $p^2 < 2$. So $p \in A$ and $q$ is not the largest element of $A$.

Now let $b$ be a rational upper bound of $A$. Then $b > 0$, since $1 \in A$. We claim that $b^2 > 2$. The case $b^2 = 2$ is impossible, because no rational squares to 2. If $b^2 < 2$, then $b \in A$, and the first part gives an element of $A$ larger than $b$, which contradicts the choice of $b$. So $b^2 > 2$. Let $p$ be the image of $b$ under @eq:reals-improve. By @eq:reals-improve-facts, $p < b$ and $p^2 > 2$. Each $q \in A$ has $q^2 < 2 < p^2$, and so $q < p$, because $0 < p \le q$ would give $p^2 \le q^2$. So $p$ is an upper bound of $A$ smaller than $b$, and $b$ is not the least upper bound.
:::

::: lean prop:reals-rationals-gap
:::

In words: the elements of $A$ climb toward $\sqrt{2}$ and never reach it, and the upper bounds come down toward $\sqrt{2}$ and never reach it. The point where the two would meet is missing from $\mathbb{Q}$.

## What the real numbers must do

The same gap appears wherever a process should end at an irrational number. The lengths $1$, $1.4$, $1.41$, $1.414$ and so on of the decimal expansion of $\sqrt{2}$ are rational, and so are the areas of the polygons that Archimedes drew inside a circle. Calculus is built on such processes, so it needs a number system in which every such process has a place to end. The real numbers are that system. They keep all the rules of arithmetic and order of $\mathbb{Q}$ and add one rule: every nonempty set that is bounded above has a least upper bound. The next two sections state these rules as axioms.

::: pitfall pit:reals-decimal-is-not-a-proof
"The number $1.41421356\ldots$ squares to 2" is not yet a proof that $\sqrt{2}$ exists. The dots stand for infinitely many digits, and an infinite decimal is a limit of rational numbers. Without the completeness axiom we do not know that such a limit exists, or what its square is. @sec:real-roots gives the proof.
:::

::: check chk:rationals-not-enough
1. Apply the map @eq:reals-improve to $q = 41/29$. Is the result in $A$?
2. Is $1.415$ an upper bound of $A$? Find a smaller rational upper bound.
3. Does the set $\{q \in \mathbb{Q} : q^2 < 4\}$ have a least upper bound in $\mathbb{Q}$?
:::
