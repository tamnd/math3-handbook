---
title: Random vectors and joint distribution functions
---

A dart lands on a board. Let $X$ be its horizontal coordinate and $Y$ its vertical coordinate, both measured from the centre. The question "does the dart hit the bull's eye of radius $r$?" is the event $\{X^2 + Y^2 \le r^2\}$. To answer it, the law of $X$ and the law of $Y$ are not enough. We need to know how likely each region of the plane is for the pair $(X, Y)$. This section makes the pair into one object, with one distribution.

## Random vectors

::: definition def:random-vector (Random vector)
Let $X_1, \ldots, X_n$ be random variables on one probability space $(\Omega, \mathcal{F}, \mathbb{P})$. The map
$$ \omega \mapsto \big(X_1(\omega), \ldots, X_n(\omega)\big) $$
from $\Omega$ to $\mathbb{R}^n$ is a **random vector**. We write it $(X_1, \ldots, X_n)$, and for $n = 2$ we write $(X, Y)$ and speak of a random pair.
:::

The two coordinates of the dart form a random vector. So do the numbers on two dice, the height and the weight of a person drawn from a population, and the times of the first and the second call at a help desk. The variables must live on one probability space. Then for each outcome $\omega$ the vector has one value, a point of $\mathbb{R}^n$.

The events about a random variable are the sets $\{X \in B\}$ for Borel sets $B$ of the line. For a pair we need Borel sets of the plane. The rectangles $(a, b] \times (c, d]$ play the part of the intervals: the σ-algebra $\mathcal{B}(\mathbb{R}^2)$ of the Borel sets of the plane is the smallest σ-algebra of subsets of $\mathbb{R}^2$ that contains all rectangles. Each open set of the plane is a countable union of rectangles with rational corners, so open sets, closed sets, discs, triangles and half-planes are Borel sets. The same construction with boxes gives $\mathcal{B}(\mathbb{R}^n)$.

::: proposition prop:jd-vector-events (Events of a random vector)
Let $(X, Y)$ be a random vector and $B \subseteq \mathbb{R}^2$ a Borel set. Then $\{(X, Y) \in B\}$ is an event. The function
$$ \mu_{X,Y}(B) = \mathbb{P}\big((X, Y) \in B\big) , \qquad B \in \mathcal{B}(\mathbb{R}^2) , $$
is a probability measure on $(\mathbb{R}^2, \mathcal{B}(\mathbb{R}^2))$, the joint distribution of $X$ and $Y$.
:::

::: proof
Let $\mathcal{G}$ be the family of the sets $B \subseteq \mathbb{R}^2$ for which $\{(X, Y) \in B\}$ is an event. The [[preimage]] of a complement is the complement of the preimage, and the preimage of a countable union is the union of the preimages. So $\mathcal{G}$ is a σ-algebra. For a rectangle,
$$ \{(X, Y) \in (a, b] \times (c, d]\} = \{a < X \le b\} \cap \{c < Y \le d\} , $$
an intersection of two events, so $\mathcal{G}$ contains all rectangles. Since $\mathcal{B}(\mathbb{R}^2)$ is the smallest σ-algebra with this property, $\mathcal{B}(\mathbb{R}^2) \subseteq \mathcal{G}$. The function $\mu_{X,Y}$ is a probability: $\mu_{X,Y}(\mathbb{R}^2) = \mathbb{P}(\Omega) = 1$, and the preimages of disjoint sets are disjoint, so countable additivity passes from $\mathbb{P}$ to $\mu_{X,Y}$.
:::

A consequence: if $g : \mathbb{R}^2 \to \mathbb{R}$ is continuous, then $g(X, Y)$ is a random variable. Indeed $\{g(X, Y) \le t\} = \{(X, Y) \in g^{-1}((-\infty, t])\}$, and $g^{-1}((-\infty, t])$ is a closed set of the plane. So $X + Y$, $XY$, $X^2 + Y^2$ and $\max(X, Y)$ are random variables, and the dart question has an answer: $\mathbb{P}(X^2 + Y^2 \le r^2) = \mu_{X,Y}(\text{disc of radius } r)$.

## The joint distribution function

For one variable, the probabilities of the half-lines $(-\infty, x]$ fix the whole distribution. For a pair, the quadrants $(-\infty, x] \times (-\infty, y]$ play the same part.

::: definition def:joint-cdf (Joint distribution function)
The **joint distribution function** of a random vector $(X, Y)$ is the function $F_{X,Y} : \mathbb{R}^2 \to [0, 1]$,
$$ F_{X,Y}(x, y) = \mathbb{P}(X \le x, \ Y \le y) . $$
For a random vector $(X_1, \ldots, X_n)$ it is $F(x_1, \ldots, x_n) = \mathbb{P}(X_1 \le x_1, \ldots, X_n \le x_n)$.
:::

The comma inside $\mathbb{P}$ means "and": $\mathbb{P}(X \le x, Y \le y)$ is the probability of the intersection $\{X \le x\} \cap \{Y \le y\}$.

::: example ex:jd-two-dice-cdf (Two dice)
Roll a red die and a blue die, and let $X$ and $Y$ be their numbers. The 36 outcomes are equally likely. For whole numbers $1 \le i, j \le 6$, the event $\{X \le i, Y \le j\}$ has $ij$ outcomes, so $F_{X,Y}(i, j) = ij / 36$. Between whole numbers the function is constant: $F_{X,Y}(2.5, 4) = F_{X,Y}(2, 4) = \frac{8}{36}$. Below 1 in either coordinate it is 0, and $F_{X,Y}(x, 7) = F_{X,Y}(x, 6)$ is the distribution function of $X$.
:::

The next theorem lists the properties of a joint distribution function. The first one shows how to get the probability of a rectangle.

::: theorem thm:jd-joint-cdf-properties (Properties of a joint distribution function)
Let $F = F_{X,Y}$. Then:

1. for $a < b$ and $c < d$, $\mathbb{P}(a < X \le b, \ c < Y \le d) = F(b, d) - F(a, d) - F(b, c) + F(a, c)$, and this number is at least 0;
2. $F$ is nondecreasing in each variable;
3. $F(x, y) \to 0$ as $x \to -\infty$ (for fixed $y$), and also as $y \to -\infty$ (for fixed $x$);
4. $F(x, y) \to F_X(x)$ as $y \to \infty$, and $F(x, y) \to F_Y(y)$ as $x \to \infty$;
5. $F(x + h, y + k) \to F(x, y)$ as $h, k \to 0$ with $h, k \ge 0$.
:::

::: proof
1. The event $\{X \le b, Y \le d\}$ is the disjoint union of three events: $\{a < X \le b, c < Y \le d\}$, $\{X \le a, Y \le d\}$ and $\{a < X \le b, Y \le c\}$. In the same way $\{X \le b, Y \le c\}$ is the disjoint union of $\{X \le a, Y \le c\}$ and $\{a < X \le b, Y \le c\}$, so the last event has the probability $F(b, c) - F(a, c)$. Additivity gives
$$ F(b, d) = \mathbb{P}(a < X \le b, c < Y \le d) + F(a, d) + F(b, c) - F(a, c) . $$
This is the formula, and a probability is at least 0.

2. If $x \le x'$, then $\{X \le x, Y \le y\} \subseteq \{X \le x', Y \le y\}$, so $F(x, y) \le F(x', y)$. The same holds in $y$.

3. Since $F$ is monotone in $x$, it is enough to take $x = -n$ with $n \to \infty$. The events $\{X \le -n, Y \le y\}$ decrease, and their intersection is empty, since $X$ takes a real value. By the continuity of probability (@thm:continuity-of-probability) their probabilities tend to 0. The same argument works in $y$.

4. The events $\{X \le x, Y \le n\}$ increase with $n$, and their union is $\{X \le x\}$, since $Y$ takes a real value. By the continuity of probability, $F(x, n) \to F_X(x)$, and monotonicity gives the limit along all real $y \to \infty$.

5. By monotonicity it is enough to take $h = k = 1/n$. The events $\{X \le x + 1/n, Y \le y + 1/n\}$ decrease, and their intersection is $\{X \le x, Y \le y\}$. The continuity of probability gives the limit.
:::

Part 4 says that the joint distribution function contains the distribution function of each coordinate. The converse is false, as the pitfall below shows. Part 1 is new compared with one variable: monotonicity in each variable is not enough. Take $F(x, y) = 1$ when $x + y \ge 0$ and $F(x, y) = 0$ otherwise. This $F$ is nondecreasing in each variable and has the limits 0 and 1. But for the square $(-1, 1] \times (-1, 1]$ part 1 would give $F(1, 1) - F(-1, 1) - F(1, -1) + F(-1, -1) = 1 - 1 - 1 + 0 = -1$. So this $F$ is not the joint distribution function of any random vector.

As for one variable, the joint distribution function fixes the joint distribution. The rectangles are closed under intersections and generate $\mathcal{B}(\mathbb{R}^2)$, so the uniqueness of measures that we used for @thm:rv-uniqueness applies. N6 proves it.

::: theorem thm:jd-joint-cdf-determines (A joint distribution function determines the joint distribution)
If two random vectors $(X, Y)$ and $(X', Y')$ have the same joint distribution function, then $\mathbb{P}((X, Y) \in B) = \mathbb{P}((X', Y') \in B)$ for each Borel set $B \subseteq \mathbb{R}^2$. (Proof in N6.)
:::

## A worked example

::: example ex:jd-min-max-cdf (A worked example: the smaller and the larger of two points)
Choose a point $(U, V)$ uniformly in the unit square $[0, 1]^2$: each rectangle in the square gets its area as its probability. This probability on the Borel sets of the square exists, by the same theorem of N6 as the uniform probability on an interval (@thm:uniform-interval-exists). So $F_{U,V}(s, t) = st$ for $s, t \in [0, 1]$. Let $X = \min(U, V)$ and $Y = \max(U, V)$. We find $F_{X,Y}$.

Let $0 \le x \le y \le 1$. The larger value is at most $y$ exactly when both values are at most $y$, so $\mathbb{P}(Y \le y) = y^2$. The event $\{X \le x, Y \le y\}$ is $\{Y \le y\}$ without the event $\{X > x, Y \le y\} = \{x < U \le y, x < V \le y\}$, a square of the side $y - x$. Hence
$$ F_{X,Y}(x, y) = y^2 - (y - x)^2 = 2xy - x^2 , \qquad 0 \le x \le y \le 1 . $$
If $x > y$, then $X \le Y \le y < x$, so $F_{X,Y}(x, y) = \mathbb{P}(Y \le y) = y^2$. Part 4 of @thm:jd-joint-cdf-properties gives the two laws: $F_X(x) = F_{X,Y}(x, 1) = 2x - x^2$ and $F_Y(y) = F_{X,Y}(1, y) = y^2$. Check part 1 on the square $(0, \frac12] \times (\frac12, 1]$: $F(\frac12, 1) - F(0, 1) - F(\frac12, \frac12) + F(0, \frac12) = \frac34 - 0 - \frac14 + 0 = \frac12$. This is right: the smaller value is at most $\frac12$ and the larger is above $\frac12$ exactly when the two points are on different sides of $\frac12$.
:::

::: pitfall pit:jd-marginals-not-enough (The laws of X and Y do not fix the law of the pair)
Let $X$ be 0 or 1 with the probability $\frac12$ each. Three pairs: $Y = X$; $Y = 1 - X$; and $Y$ an independent fair coin. In all three, $X$ and $Y$ have the same law. But $\mathbb{P}(X \le 0, Y \le 0)$ is $\frac12$, $0$ and $\frac14$. So the joint law holds more information than the two laws of the coordinates. From the joint law we can always get the two laws (part 4), but not the other way.
:::

::: check chk:jd-random-vectors
1. For the two dice of @ex:jd-two-dice-cdf, find $F_{X,Y}(3.5, 2)$ and $\mathbb{P}(2 < X \le 4, \ 1 < Y \le 3)$ with part 1 of @thm:jd-joint-cdf-properties.
2. Let $Y = X$ for a fair die $X$. Express $F_{X,Y}(x, y)$ with $F_X$.
3. A random vector has $F(x, y) = (1 - e^{-x})(1 - e^{-2y})$ for $x, y \ge 0$, and 0 otherwise. Find $F_X$, $F_Y$ and $\mathbb{P}(X \le 1, Y > 1)$.
:::
