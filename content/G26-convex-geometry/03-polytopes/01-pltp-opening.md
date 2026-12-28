---
title: The shadow of a cube
---

## One hexagon, two lists

Let $C = [-1, 1]^3$. The cube $C$ is the set of solutions of the six inequalities $-1 \le x_i \le 1$, and it is the convex hull of its eight corners $(\pm 1, \pm 1, \pm 1)$. Look at the cube along the diagonal $\mathbb{1} = (1, 1, 1)$. Its shadow is the orthogonal projection onto the plane $x_1 + x_2 + x_3 = 0$. The left part of @fig:pltp-shadow shows that this shadow is a regular hexagon.

For computation we use the linear map $\pi(x) = (x_1 - x_3, x_2 - x_3)$ from $\mathbb{R}^3$ to $\mathbb{R}^2$. Its kernel is the line $\mathbb{R}\mathbb{1}$, so $\pi$ maps the plane $x_1 + x_2 + x_3 = 0$ one to one onto $\mathbb{R}^2$, and $\pi(C)$ is a linear image of the shadow. The two descriptions of $C$ give two descriptions of $\pi(C)$.

The corners give the points at once. A linear map keeps convex combinations, so by @prop:cvxh-combinations the image of a convex hull is the convex hull of the images. The corners $\pm \mathbb{1}$ go to $0$, and the other six corners go to
$$ (2, 2), \ (2, 0), \ (0, -2), \ (-2, -2), \ (-2, 0), \ (0, 2) . $$
So $\pi(C)$ is the hull of these six points. The point $0$ is the midpoint of $(2, 0)$ and $(-2, 0)$, so it adds nothing.

The inequalities need more work. A point $y$ lies in $\pi(C)$ if and only if some number $t = x_3$ gives $|y_1 + t| \le 1$, $|y_2 + t| \le 1$ and $|t| \le 1$. Each condition gives a lower and an upper bound for $t$:
$$ -1 - y_1 \le t \le 1 - y_1 , \quad -1 - y_2 \le t \le 1 - y_2 , \quad -1 \le t \le 1 . $$
Such a $t$ exists if and only if each lower bound is at most each upper bound. The $3 \cdot 3 = 9$ pairs give $9$ inequalities. Three of them say $0 \le 2$, and the other six say
$$ |y_1| \le 2 , \quad |y_2| \le 2 , \quad |y_1 - y_2| \le 2 . $$
These are the six edges of the hexagon in the right part of @fig:pltp-shadow. The method is called Fourier-Motzkin elimination of $t$. Section 3.2 makes it a theorem, and our program confirms the counts $9$, $3$ and $6$.

::: figure fig:pltp-shadow {fig=g26-pltp-shadow width=0.85}
Left: the cube $[-1, 1]^3$ seen along the diagonal $(1, 1, 1)$. Its outline is a regular hexagon, and the two corners $\pm(1, 1, 1)$ lie on the line of sight through the center. Right: the image of the cube under $\pi(x) = (x_1 - x_3, x_2 - x_3)$. It is the hexagon with the edges $|y_1| = 2$, $|y_2| = 2$ and $|y_1 - y_2| = 2$.
:::

## Points or inequalities

The cube $[-1, 1]^n$ has $2n$ inequalities and $2^n$ corners. The cross-polytope in $\mathbb{R}^n$ is the hull $\operatorname{conv}\{\pm e_1, \dots, \pm e_n\}$ of the $2n$ points $\pm e_i$. It is the set
$$ \{ x : |x_1| + \dots + |x_n| \le 1 \} = \{ x : \varepsilon_1 x_1 + \dots + \varepsilon_n x_n \le 1 \text{ for all } \varepsilon \in \{-1, 1\}^n \} , $$
with $2^n$ inequalities. For the proof, the second equality holds because $\sum_i |x_i|$ is the largest value of $\sum_i \varepsilon_i x_i$. The set on the left is convex and holds each $\pm e_i$, so it holds the hull. Conversely, if $s = \sum_i |x_i| \le 1$, then
$$ x = \sum_i |x_i| \, (\operatorname{sign} x_i) e_i + \tfrac{1 - s}{2} \, e_1 + \tfrac{1 - s}{2} \, (-e_1) $$
is a convex combination of the points $\pm e_i$, where $\operatorname{sign} 0 = 1$.

So one of the two lists can be exponentially longer than the other. No method that writes out the other list can be fast for all polytopes. But two questions remain. Does the hull of each finite set have a finite list of inequalities? Is each bounded set of solutions of finitely many linear inequalities the hull of finitely many points? Section 3.3 proves that both answers are yes.

::: check chk:pltp-opening

1. Which corners of the cube go to the corner $(2, 0)$ of the hexagon?
2. Write $(\frac12, \frac14, 0)$ as a convex combination of the corners $\pm e_i$ of the cross-polytope in $\mathbb{R}^3$.
3. The cube $[-1, 1]^4$ has $8$ inequalities. How many does the cross-polytope in $\mathbb{R}^4$ have, and how many corners?
:::
