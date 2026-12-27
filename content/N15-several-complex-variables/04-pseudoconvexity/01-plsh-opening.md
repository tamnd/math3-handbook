---
title: A test at the boundary
---

The ball $B_2$ passes each test of Chapter 3. It is convex, so it is a domain of holomorphy by part 1 of @prop:dhol-operations. Now take the shell
$$ S = \{ (z, w) \in \mathbb{C}^2 : \tfrac12 < \lvert (z, w) \rvert < 1 \} . $$ {#eq:plsh-shell}
By @thm:hart-extension each $f \in \mathcal{O}(S)$ extends to $B_2$, so $S$ is not a domain of holomorphy. The outer sphere is not the reason, since the ball has it too. The reason lies at the inner sphere.

Locally, both spheres are the same surface. A dilation carries one onto the other. The only difference is the side: near the outer sphere the shell lies inside, and near the inner sphere it lies outside, as in @fig:plsh-two-sides. So one side of the surface is good and the other side is bad, and we can see this near one point.

## A line that touches the sphere

Let $p = (\frac12, 0)$, a point of the inner sphere. The complex line $\{ (\frac12, \tau) : \tau \in \mathbb{C} \}$ goes through $p$, and
$$ \bigl\lvert (\tfrac12, \tau) \bigr\rvert^2 = \tfrac14 + \lvert \tau \rvert^2 . $$ {#eq:plsh-line}
So the line meets the closed ball of radius $\frac12$ in the point $p$ only. Now move the line a little. For $\frac12 \le x \le \frac35$ let
$$ \varphi_x(\zeta) = (x, \tfrac12 \zeta) , \qquad \lvert \zeta \rvert \le 1 . $$
Each $\varphi_x$ is a disc in $\mathbb{C}^2$. The boundary circles of all these discs together form the compact set
$$ K = \{ (x, w) : \tfrac12 \le x \le \tfrac35 , \ \lvert w \rvert = \tfrac12 \} . $$
Its points have norms between $\sqrt{0.5} \approx 0.707$ and $\sqrt{0.61} \approx 0.781$, so $K \subset S$. For $x > \frac12$ the whole disc lies in $S$. The maximum principle on this disc gives $\lvert f(x, 0) \rvert \le \max_K \lvert f \rvert$ for each $f \in \mathcal{O}(S)$. So the points $(x, 0)$ with $\frac12 < x \le \frac35$ belong to the hull $\hat K_S$. They tend to $p \notin S$ as $x \to \frac12$, so the hull is not compact.

This proof uses only a small part of $S$ near $p$. It works because the center of the disc $\varphi_x$ falls out of the domain first, while its boundary stays inside. At the outer sphere the same line does no harm: near $(1, 0)$ it lies outside the ball, except for one point.

## What number decides?

Let us look at a surface that is curved in another way. Let $\alpha \in \mathbb{C}$ and $c \in \mathbb{R}$, and take the domain
$$ \Omega = \{ (z, w) : \operatorname{Re} w + \operatorname{Re}(\alpha z^2) + c \lvert z \rvert^2 < 0 \} $$ {#eq:plsh-model}
near the boundary point 0. The line $w = 0$ touches the boundary there. On it the left side is $\operatorname{Re}(\alpha z^2) + c \lvert z \rvert^2$, and for $\lvert \alpha \rvert > \lvert c \rvert$ this function takes both signs near 0. So the line is partly inside and partly outside. But the term with $\alpha$ is not a real difference. The map $(z, w) \mapsto (z, w + \alpha z^2)$ is biholomorphic, and it removes this term. The number $c$ cannot be removed in this way, and it alone will decide.

There is a formula for $c$ that does not see $\alpha$. The mean of $\operatorname{Re}(\alpha z^2)$ over a circle around 0 is 0. So $c$ is the mean of the left side over the circle $\lvert z \rvert = r$, $w = 0$, divided by $r^2$.

This suggests the plan of the chapter. Convexity compares the value of a function in the middle of a segment with its two values at the ends. In the complex theory we compare the value at the center of a disc with the mean over the boundary circle. The functions with a good inequality on one plane disc are the subject of Section 4.2. Section 4.4 asks for the same inequality on each complex line in $\mathbb{C}^n$. In Section 4.5 these functions replace the functions $\lvert f \rvert$ of Chapter 3, and in Section 4.7 the number $c$ becomes the test at the boundary.

::: check chk:plsh-opening
1. Why does the shell in one variable, $\{ \frac12 < \lvert z \rvert < 1 \} \subset \mathbb{C}$, not have the fault of $S$? Which part of the argument is missing?
2. Take $c = -1$ in @eq:plsh-model. Find discs in $\Omega$ whose centers tend to 0 while the boundary circles stay in a compact subset of $\Omega$.
:::
