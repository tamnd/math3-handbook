---
title: Toponogov's theorem
---

## Two forms

::: theorem thm:rtop-toponogov (Toponogov)
Let $M$ be a complete connected Riemannian manifold of dimension $n \ge 2$ with $K \ge k$. All geodesics below have unit speed.

1. *Hinges.* Let $\gamma \colon [0, a] \to M$ be a shortest geodesic from $q$ to $p$, and let $c \colon [0, b] \to M$ be any geodesic from $q$, with $b \le D_k$. Let $\alpha$ be the angle between $\gamma'(0)$ and $c'(0)$. Then
$$ d(p, c(b)) \le \operatorname{side}_k(a, b, \alpha) . $$ {#eq:rtop-toponogov}
2. *Triangles.* Let three different points of $M$ be joined by three shortest geodesics, with a perimeter less than $2D_k$. Then there is a triangle in $M_k^2$ with the same sides, and each angle of the triangle in $M$ is at least the angle of the triangle in $M_k^2$ at the same place.
:::

This is **Toponogov's theorem**. If $k \le 0$, then $D_k = \infty$, and the conditions $b \le D_k$ and on the perimeter are empty. In part 1 we have $a \le D_k$ by @thm:svar-bonnet-myers, so $\operatorname{side}_k(a, b, \alpha)$ is defined.

In part 2 the triangle in $M_k^2$ exists: each side is at most the sum of the other two, so it is at most half of the perimeter and less than $D_k$. Then @prop:rtop-cosines gives the angles.

::: lemma lem:rtop-equivalent (The two forms are equivalent)
Let $0 < a, b < D_k$, and let $d > 0$ satisfy $|a - b| \le d \le a + b$ and $a + b + d < 2D_k$. Then for $\alpha \in [0, \pi]$
$$ d \le \operatorname{side}_k(a, b, \alpha) \quad \Longleftrightarrow \quad \alpha \ge \angle_k(a, b, d) . $$ {#eq:rtop-equivalent}
:::

The reason is that $\operatorname{side}_k(a, b, \cdot)$ increases strictly. The details are @exr:rtop-equivalent. Let part 1 hold. Take two sides of a triangle as in part 2, with the lengths $a$ and $b$ and the angle $\alpha$ between them, and let $d$ be the length of the third. By part 1 $d \le \operatorname{side}_k(a, b, \alpha)$, so $\alpha \ge \angle_k(a, b, d)$. This proves part 2. So in the next section only part 1 is left.

## What the hypotheses do

*One side is shortest.* The other side can be any geodesic, also one that is not shortest. But if neither side is shortest, the theorem is false. On the sphere of radius $\frac23$ we have $K = \frac94 \ge 1$. Two geodesics of length $\pi$ from one point with a right angle end at the distance $\frac{\pi}{3}$. The model for $k = 1$ gives $0$ (@exr:rtop-long-sides).

*The length of the other side.* For $k = 1$ and $b = 2\pi$ the model side $c$ closes up, and the end distance in $S^2$ is $a$. On the sphere of radius $\frac23$ the point $c(2\pi)$ is $-q$. Its distance from $p$ is $\frac{2\pi}{3} - a$, which is larger than $a$ for $a < \frac{\pi}{3}$.

*The perimeter.* For $K \ge k > 0$ the perimeter of a triangle with shortest sides is always at most $2D_k$. Berger proved this, and @exr:rtop-perimeter derives it from part 1. If it is $2D_k$ and the sides are shorter than $D_k$, the triangle in the model is a great circle and all its angles are $\pi$.

*The dimension.* For $n = 1$ there are no planes, and $K \ge k$ says nothing. A circle of length $10$ has shortest geodesics of length $5 > \pi$.

*Completeness.* The proof needs shortest geodesics from $p$ to all points of $c$.

## Examples

::: example ex:rtop-paraboloid-hinge (A hinge on a paraboloid)
Take the paraboloid $z = \frac12(x^2 + y^2)$, its lowest point $q$, and the hinge with the sides $1$, $1$ and the angle $60°$. The sides are meridians, which are shortest. The curvature is $1$ at $q$ and positive everywhere. So $k = 0$ gives $d \le 1$. A program (@sec:rtop-computing) finds $d = 0.910548$. This is also more than $0.86851$, the value for the curvature $1$. The curvature at the ends of the sides is only $0.30972$, so the true value is in the middle.
:::

::: figure fig:rtop-toponogov {fig=g8-rtop-toponogov width=1.0}
(a) A triangle with shortest sides on the ellipsoid with the half axes $1$, $1.2$, $1.5$, where $K \ge 0.30864$. Two sides have the length $1$, the third has $0.92143$. The angles are $60°$, $69.60°$ and $68.15°$. (b) The triangle with the same sides in the model plane for $k = 0.30864$, on a sphere of radius $1.8$. Its angles are smaller: $57.37°$, $65.07°$ and $65.07°$.
:::

::: example ex:rtop-cpn (Equality in some directions)
In $\mathbb{C}P^n$, $n \ge 2$, we have $K \ge 1$. Take two geodesics $[\cos t \, z + \sin t \, w]$ and $[\cos t \, z + \sin t \, w']$ of length $a < \frac{\pi}{2}$, with unit vectors $z$, $w$, $w'$, both $w$ and $w'$ horizontal at $z$, and $w' \perp w$ for the real inner product. The ends have the distance $\arccos |\cos^2 a + \sin^2 a \, \langle w, w' \rangle_{\mathbb{C}}|$ (@ex:rgeo-cpn). If $\langle w, w' \rangle_{\mathbb{C}} = 0$, then the distance is $\arccos(\cos^2 a) = \operatorname{side}_1(a, a, \frac{\pi}{2})$. So there is equality. If $w' = iw$, then it is $\arccos \sqrt{\cos^4 a + \sin^4 a}$, which is smaller. This is $\operatorname{side}_4(a, a, \frac{\pi}{2})$: the hinge lies in a $\mathbb{C}P^1$, a sphere of radius $\frac12$.
:::

::: check chk:rtop-statement
1. Let $K \ge 0$, let $\gamma$ be a shortest geodesic of length $3$ and $c$ a geodesic of length $4$, with a right angle. What is the largest possible end distance?
2. A triangle with shortest sides of length $1$ lies on a manifold with $K \ge 1$. What do you know of its angles?
3. Does the theorem say anything for $K \le k$?
:::
