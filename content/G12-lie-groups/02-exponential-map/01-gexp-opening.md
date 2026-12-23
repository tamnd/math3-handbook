---
title: The product of two rotations
---

For a vector $\mathbf{a} \in \mathbb{R}^3$ let $\hat{\mathbf{a}} \in \mathfrak{so}(3)$ be the matrix of $\mathbf{x} \mapsto \mathbf{a} \times \mathbf{x}$. By [[rodrigues-formula|Rodrigues' formula]] (@prop:lgp-rodrigues), $\exp \hat{\mathbf{a}}$ is the turn by the angle $|\mathbf{a}|$ about the axis $\mathbf{a}$. We call $\mathbf{a}$ a rotation vector of this turn. A rotation by less than $\pi$ has exactly one rotation vector of length less than $\pi$.

Take $\mathbf{a} = (\frac{\pi}{2}, 0, 0)$ and $\mathbf{b} = (0, \frac{\pi}{2}, 0)$. The product $\exp\hat{\mathbf{a}} \exp\hat{\mathbf{b}}$ turns first about the $y$ axis and then about the $x$ axis. The first turn sends $\mathbf{e}_1$ to $-\mathbf{e}_3$, and the second sends $-\mathbf{e}_3$ to $\mathbf{e}_2$. Also $\mathbf{e}_2$ goes to $\mathbf{e}_3$, and $\mathbf{e}_3$ to $\mathbf{e}_1$. This is the turn by $120^\circ$ about $(1, 1, 1)$. Its rotation vector $\mathbf{c} = \frac{2\pi}{3\sqrt{3}} (1, 1, 1)$ is $(1.2092, 1.2092, 1.2092)$. The sum $\mathbf{a} + \mathbf{b} = (1.5708, 1.5708, 0)$ has the length $\pi/\sqrt{2}$, which is $127.28^\circ$. The other order of the turns changes the sign of the third coordinate of $\mathbf{c}$, and the sum does not see the order at all.

## Unit quaternions give the vector

There is a closed formula for rotations. A unit quaternion $q = \cos\frac{\theta}{2} + \sin\frac{\theta}{2} \, \mathbf{n}$ gives the turn by $\theta$ about the unit vector $\mathbf{n}$, and products go to products (@thm:lgp-su2-so3). For $\mathbf{a} = (\alpha, 0, 0)$ and $\mathbf{b} = (0, \beta, 0)$ the product is
$$ \big( \cos\tfrac{\alpha}{2} + i \sin\tfrac{\alpha}{2} \big) \big( \cos\tfrac{\beta}{2} + j \sin\tfrac{\beta}{2} \big) = \cos\tfrac{\alpha}{2} \cos\tfrac{\beta}{2} + i \sin\tfrac{\alpha}{2} \cos\tfrac{\beta}{2} + j \cos\tfrac{\alpha}{2} \sin\tfrac{\beta}{2} + k \sin\tfrac{\alpha}{2} \sin\tfrac{\beta}{2} . $$ {#eq:gexp-quaternion}
So the angle $\theta$ of the product satisfies $\cos\frac{\theta}{2} = \cos\frac{\alpha}{2} \cos\frac{\beta}{2}$, and the axis is the direction of the other three terms. Two turns by $90^\circ$ give $\cos\frac{\theta}{2} = \frac{1}{2}$, which is $\theta = 120^\circ$ again.

::: example ex:gexp-small-turns (Two smaller turns)
Let $\mathbf{a} = (0.3, 0, 0)$ and $\mathbf{b} = (0, 0.4, 0)$. By @eq:gexp-quaternion the product has the rotation vector
$$ \mathbf{c} = (0.29598, 0.39698, 0.06000) . $$
The sum $(0.3, 0.4, 0)$ misses it by $0.0602$. The main part of the error is the third coordinate $0.06000$, and this is half of $\mathbf{a} \times \mathbf{b} = (0, 0, 0.12)$. By @prop:lgp-so3-cross the cross product is the bracket of $\mathfrak{so}(3)$. The sum $\mathbf{a} + \mathbf{b} + \frac{1}{2} \, \mathbf{a} \times \mathbf{b}$ misses $\mathbf{c}$ by $0.00503$ only.
:::

The rest of the error is again made of brackets. Two brackets of three factors are $\frac{1}{12} \, \mathbf{a} \times (\mathbf{a} \times \mathbf{b}) = (0, -0.003, 0)$ and $\frac{1}{12} \, \mathbf{b} \times (\mathbf{b} \times \mathbf{a}) = (-0.004, 0, 0)$. With them the sum is $(0.296, 0.397, 0.06)$, and the error is $0.0000307$. A quaternion belongs to rotations, but a bracket exists in each Lie algebra. So we ask three questions for a Lie group $G$ with the Lie algebra $\mathfrak{g}$.

1. For which $X$ and $Y$ is $\exp X \exp Y = \exp(X + Y)$, and what does this say about abelian groups?
2. How does $\exp X$ change when $X$ moves away from $0$? G4 found the derivative only at $X = 0$.
3. Is there a formula for $\log(\exp X \exp Y)$ that uses only the bracket of $\mathfrak{g}$? If there is, the Lie algebra knows the whole product of the group near $e$.

::: check chk:gexp-opening
1. Turn first by $90^\circ$ about the $x$ axis and then by $90^\circ$ about the $y$ axis. Where do $\mathbf{e}_1$, $\mathbf{e}_2$ and $\mathbf{e}_3$ go, and what is the axis?
2. Two turns by $180^\circ$ about the $x$ axis and the $y$ axis follow each other. Find the angle and the axis of the product from @eq:gexp-quaternion.
3. For which vectors $\mathbf{b}$ do $\exp\hat{\mathbf{a}}$ and $\exp\hat{\mathbf{b}}$ give $\exp(\hat{\mathbf{a}} + \hat{\mathbf{b}})$ for a small vector $\mathbf{a} \ne \mathbf{0}$? Guess from the formulas above.
:::
