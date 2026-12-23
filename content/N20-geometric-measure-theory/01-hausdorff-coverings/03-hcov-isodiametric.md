---
title: The isodiametric inequality
---

N6 stated the exact constant between Hausdorff measure and volume and did not prove it. The missing step is a theorem about one set. We prove it with a construction that makes a set rounder step by step.

## A set of diameter d is not in a ball of diameter d

::: pitfall pit:hcov-ball (The wrong proof)
"A set of diameter $d$ lies in a ball of diameter $d$, so it has at most the volume of this ball." The first half is false. An equilateral triangle with side $1$ has the diameter $1$. The smallest disc that contains it has the radius $\frac{1}{\sqrt3} = 0.577$ and not $\frac12$.
:::

The claim is true for a set $A$ with $A = -A$. If $x \in A$, then $-x \in A$, so $2|x| \le \operatorname{diam} A$. So the plan is to replace a set by a symmetric one with the same volume, without a larger diameter.

::: definition def:hcov-steiner (Steiner symmetrization)
Let $e \in \mathbb{R}^n$ be a unit vector, let $e^\perp$ be the space of the vectors orthogonal to $e$, and let $A \subset \mathbb{R}^n$ be a Borel set. For $x \in e^\perp$ let $A_x = \{ t \in \mathbb{R} : x + te \in A \}$. The **Steiner symmetrization** of $A$ in the direction $e$ is
$$ A^s = \big\{ x + te : x \in e^\perp , \ A_x \ne \varnothing , \ |t| \le \tfrac12 |A_x| \big\} . $$ {#eq:hcov-steiner}
:::

Each line parallel to $e$ meets $A$ in a set of some length. The symmetrization replaces this set by one segment of the same length, with its midpoint in $e^\perp$. The letter $s$ stands for "symmetrization" here, and it is not a dimension.

::: example ex:hcov-triangle (A triangle in two directions)
Let $T$ be the triangle with the corners $(0, 0)$, $(4, 0)$ and $(1, 3)$. It has the area $6$ and the diameter $\sqrt{18} = 4.243$. In the direction $(0, 1)$ the chord over $x$ has the length $3x$ for $0 \le x \le 1$ and $4 - x$ for $1 \le x \le 4$. So $T^s$ is the kite with the corners $(0, 0)$, $(1, \pm\frac32)$ and $(4, 0)$. Its area is $6$, and its diameter is $4$.

Now symmetrize the kite in the direction $(1, 0)$. Its chord at the height $y$ has the length $4 - \frac83 |y|$ for $|y| \le \frac32$. The result is the rhombus with the corners $(\pm 2, 0)$ and $(0, \pm\frac32)$, again with the area $6$ and the diameter $4$. It is symmetric about the origin, so it lies in the disc with radius $2$ around the origin. @fig:hcov-steiner shows the first step.
:::

::: figure fig:hcov-steiner {fig=n20-hcov-steiner width=0.95}
Steiner symmetrization in the vertical direction. The chord of the triangle over $x = 2$ has the length $2$. It moves down along its line until its midpoint is on the horizontal axis. All chords together form the kite. The longest side of the triangle, $4.243$, is longer than the longest distance in the kite, $4$.
:::

::: lemma lem:hcov-steiner (Volume and diameter)
Let $A \subset \mathbb{R}^n$ be compact and let $e$ be a unit vector. Then

1. $A^s$ is compact and $|A^s| = |A|$;
2. $\operatorname{diam} A^s \le \operatorname{diam} A$;
3. $A^s$ is symmetric for the reflection in $e^\perp$. If $A$ is symmetric for the reflection in $v^\perp$ with a unit vector $v$ orthogonal to $e$, then so is $A^s$.
:::

::: proof
*Part 1.* We can take $A \ne \varnothing$. Let $P \subset e^\perp$ be the set of the $x$ with $A_x \ne \varnothing$. It is the orthogonal projection of $A$, so it is compact. All sets $A_x$ lie in one bounded interval $J$. Let $x_k \to x$ in $P$. If $t \in A_{x_k}$ for infinitely many $k$, then $x + te \in A$, since $A$ is closed. So $\limsup_k 1_{A_{x_k}} \le 1_{A_x}$ on $J$. By Fatou's lemma for the functions $1 - 1_{A_{x_k}} \ge 0$ on $J$,
$$ \limsup_{k \to \infty} |A_{x_k}| \le |A_x| . $$ {#eq:hcov-usc}
Now let $x_k + t_k e \in A^s$ converge to $x + te$. Then $x \in P$ and $|t| = \lim_k |t_k| \le \limsup_k \frac12 |A_{x_k}| \le \frac12 |A_x|$. So $A^s$ is closed, and it is bounded. By Tonelli's theorem (@thm:fub-tonelli) in coordinates along $e^\perp$ and $e$, both volumes are $\int_P |A_x| \, dx$.

*Part 2.* Let $x + te$ and $y + ue$ be points of $A^s$. Let $a$ and $b$ be the least and the greatest number in $A_x$, and let $c$ and $d$ be those of $A_y$. Then $|t| \le \frac12 (b - a)$ and $|u| \le \frac12 (d - c)$, so
$$ |t - u| \le \tfrac12 \big( (b - a) + (d - c) \big) = \tfrac12 \big( (b - c) + (d - a) \big) \le \max(b - c, d - a) . $$ {#eq:hcov-chords}
Suppose that the maximum is $b - c$. The points $x + be$ and $y + ce$ belong to $A$, so
$$ |x - y|^2 + (t - u)^2 \le |x - y|^2 + (b - c)^2 \le (\operatorname{diam} A)^2 . $$
If the maximum is $d - a$, use $x + ae$ and $y + de$.

*Part 3.* The first statement follows from @eq:hcov-steiner. Let $R$ be the reflection in $v^\perp$. It maps $e^\perp$ to itself and keeps $e$. If $R(A) = A$, then $A_{Rx} = A_x$ for all $x \in e^\perp$, and so $R(A^s) = A^s$.
:::

## The theorem

::: theorem thm:hcov-isodiametric (Isodiametric inequality)
For every set $A \subset \mathbb{R}^n$,
$$ |A| \le \omega_n \Big( \frac{\operatorname{diam} A}{2} \Big)^n , $$ {#eq:hcov-isodiametric}
where $|A|$ is the outer Lebesgue measure and $\operatorname{diam} \varnothing = 0$.
:::

::: proof
For the empty set and for an unbounded set there is nothing to show. Otherwise the closure $K$ of $A$ is compact, it has the same diameter, and $|A| \le |K|$. Symmetrize $K$ in the direction $e_1$, the result in the direction $e_2$, and so on up to $e_n$. By @lem:hcov-steiner the last set $K'$ is compact with $|K'| = |K|$ and $\operatorname{diam} K' \le \operatorname{diam} K$. Each step keeps the symmetries of the steps before it, so $K'$ is symmetric for all $n$ reflections $x_i \mapsto -x_i$. Together they give $K' = -K'$. So $2|x| \le \operatorname{diam} K'$ for every $x \in K'$, and $K'$ lies in the ball with the radius $\frac12 \operatorname{diam} K$ around $0$. Hence $|A| \le |K'| \le \omega_n (\frac12 \operatorname{diam} A)^n$.
:::

This is the **isodiametric inequality**: among all sets with a given diameter the ball has the largest volume. The volume alone does not decide the shape of the set, since we can remove a null set from the ball. Among compact convex sets only balls give equality (@exr:hcov-isodiametric-equality).

::: example ex:hcov-reuleaux (The triangle of Reuleaux)
Draw an equilateral triangle with side $1$, and around each corner the disc with radius $1$. The intersection of the three discs is the *triangle of Reuleaux*. It consists of the triangle and three caps. Each disc sector with the angle $\frac\pi3$ has the area $\frac\pi6$, so each cap has the area $\frac\pi6 - \frac{\sqrt3}4$, and the total area is
$$ \frac{\sqrt3}4 + 3 \Big( \frac\pi6 - \frac{\sqrt3}4 \Big) = \frac{\pi - \sqrt3}2 = 0.7048 . $$ {#eq:hcov-reuleaux}
Its diameter is $1$, and between two parallel lines that touch it the distance is always $1$. The disc has the same two properties and the area $\frac\pi4 = 0.7854$. In the count of @ex:hcov-four-numbers the triangle of Reuleaux gives $1/0.7048 = 1.419$.
:::

::: figure fig:hcov-isodiametric {fig=n20-hcov-isodiametric width=0.95}
Six sets of diameter $1$ with their areas. The square has less area than the regular pentagon, and the regular pentagon has more than the regular hexagon. The triangle of Reuleaux has the diameter $1$ in every direction, but only $90$ percent of the area of the disc.
:::

@fig:hcov-isodiametric compares six sets. More corners do not always help. The hexagon has three pairs of corners at the distance $1$, and the pentagon has five.

::: check chk:hcov-isodiametric
1. Symmetrize the segment from $(0, 0)$ to $(1, 1)$ in the direction $(0, 1)$. What are the length and the diameter before and after?
2. Why does the proof of @thm:hcov-isodiametric pass to the closure first?
3. A set in the plane has the area $1$. What is the least possible diameter?
4. In @eq:hcov-chords, why is the maximum at least $0$?
:::
