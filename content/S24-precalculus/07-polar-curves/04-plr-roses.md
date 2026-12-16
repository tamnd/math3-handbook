---
title: "Roses"
---

The equation $r = \cos 2\theta$ draws four petals, and $r = \cos 3\theta$ draws only three. In this section we explain the count, with the help of symmetry and of negative radii, and we find the area of a petal by cutting it into thin sectors.

## Symmetry tests

A table for a polar curve is half as long if we know a symmetry in advance.

::: proposition prop:plr-symmetry (Symmetry tests)
Let $C$ be the curve $r = f(\theta)$, where $f$ is defined for all real $\theta$.

1. If $f(-\theta) = f(\theta)$ for all $\theta$, then $C$ is symmetric in the $x$-axis.
2. If $f(\pi - \theta) = f(\theta)$ for all $\theta$, then $C$ is symmetric in the $y$-axis.
3. If $f(\theta + \pi) = f(\theta)$ for all $\theta$, then $C$ is symmetric about the pole: a half turn about $O$ maps it onto itself.
:::

::: proof
The point named $(r, \theta)$ is $(r\cos\theta, r\sin\theta)$. Its mirror image in the $x$-axis is
$$ (r\cos\theta, -r\sin\theta) = \big(r\cos(-\theta), r\sin(-\theta)\big), $$
the point named $(r, -\theta)$. If $f(-\theta) = f(\theta)$, the mirror image of the point named $\big(f(\theta), \theta\big)$ is named $\big(f(-\theta), -\theta\big)$, so it lies on $C$. In the same way, the mirror image in the $y$-axis is $(-r\cos\theta, r\sin\theta)$, named $(r, \pi - \theta)$, and the half turn gives $(-r\cos\theta, -r\sin\theta)$, named $(r, \theta + \pi)$.
:::

The cardioid passes the first test, and the circle $r = 2\sin\theta$ the second.

::: pitfall pit:plr-tests (A failed test proves nothing)
The tests are sufficient, not necessary, because a point has other names. For $r = \sin 2\theta$ the first test fails: $f(-\theta) = -f(\theta)$. Yet the curve is symmetric in the $x$-axis. The mirror image of the point named $(r, \theta)$ also has the name $(-r, \pi - \theta)$, and $f(\pi - \theta) = \sin(2\pi - 2\theta) = -\sin 2\theta = -f(\theta)$. So the mirror image of $\big(f(\theta), \theta\big)$ is named $\big(f(\pi - \theta), \pi - \theta\big)$, a point of the curve.
:::

## Rose curves

::: definition def:plr-rose (Rose curve)
Let $k \ge 2$ be a whole number. The polar curve $r = \cos k\theta$ is called a **rose curve**, or a rose with the parameter $k$.
:::

The rose $r = \sin k\theta$ is the same curve turned: $\sin k\theta = \cos\left(k\theta - \frac{\pi}{2}\right) = \cos k\left(\theta - \frac{\pi}{2k}\right)$, so by @prop:plr-turn it is the rose $r = \cos k\theta$ turned through $\frac{\pi}{2k}$. And $r = a\cos k\theta$ is the same rose enlarged by the factor $|a|$.

@fig:plr-roses shows four roses. Between two neighbouring zeros of $\cos k\theta$, the point leaves the pole, goes out to the distance 1 and comes back. The arc that it draws is a petal. The zeros of $\cos k\theta$ are the angles $\frac{\pi}{2k} + \frac{j\pi}{k}$, spaced $\frac{\pi}{k}$ apart, so a full turn $0 \le \theta < 2\pi$ is cut into $2k$ intervals, and each draws a petal. But the pictures show $2k$ petals only for even $k$.

::: figure fig:plr-roses {fig=s24-plr-roses width=0.95}
The roses $r = \cos k\theta$ for $k = 2, 3, 4, 5$. For even $k$ there are $2k$ petals, for odd $k$ only $k$. The arcs drawn while $r < 0$ are darker. For even $k$ they fill the gaps between the others. For odd $k$ only $0 \le \theta \le \pi$ is drawn, since the second half turn retraces the rose.
:::

::: theorem thm:plr-petals (The number of petals)
The rose $r = \cos k\theta$ has $2k$ petals if $k$ is even and $k$ petals if $k$ is odd. For odd $k$ the whole rose is drawn once while $\theta$ runs from 0 to $\pi$.
:::

::: proof
For $j = 0, 1, \dots, 2k - 1$ let $I_j$ be the interval of the angles $\theta$ with $\frac{(2j - 1)\pi}{2k} < \theta < \frac{(2j + 1)\pi}{2k}$, of width $\frac{\pi}{k}$ and centre $\frac{j\pi}{k}$. On $I_j$ the angle $k\theta$ lies between $j\pi - \frac{\pi}{2}$ and $j\pi + \frac{\pi}{2}$, so $\cos k\theta$ is not 0 there and has the sign of $\cos j\pi = (-1)^j$. Let $P_j$ be the petal drawn for $\theta$ in $I_j$. It lies in a sector of angle $\frac{\pi}{k}$ at the pole, and its tip, at the distance 1, is at the centre of that sector.

If $j$ is even, $r > 0$ on $I_j$, so $P_j$ lies in the sector of the directions $I_j$, with its tip in the direction $\frac{j\pi}{k}$. If $j$ is odd, $r < 0$ on $I_j$, so $P_j$ lies in the opposite sector, with its tip in the direction $\frac{j\pi}{k} + \pi = \frac{(j + k)\pi}{k}$.

Let $k$ be even. Then $j + k$ is odd when $j$ is odd. The tips of the petals with even $j$ point in the directions $\frac{m\pi}{k}$ with even $m$, and those with odd $j$ in the directions $\frac{m\pi}{k}$ with odd $m$. So the $2k$ tips point in the $2k$ different directions $\frac{m\pi}{k}$, $0 \le m < 2k$. Their sectors have the width $\frac{\pi}{k}$ and are centred $\frac{\pi}{k}$ apart, so they do not overlap, and the $2k$ petals are different.

Let $k$ be odd. Then $\cos(k\theta + k\pi) = -\cos k\theta$, so the point named $\big(r(\theta + \pi), \theta + \pi\big)$ is named $\big(-r(\theta), \theta + \pi\big)$, which is the point named $\big(r(\theta), \theta\big)$ by @prop:plr-names. So for $\pi \le \theta < 2\pi$ the point runs again over the curve drawn for $0 \le \theta < \pi$. On $[0, \pi)$ we meet the petals $P_0, P_1, \dots, P_{k-1}$, up to the ends of the intervals, and the end piece of $[0, \pi)$ belongs to $P_k$, which retraces $P_0$. For $j < k$ the tips point in the directions $\frac{m\pi}{k}$ with $m = j$ for even $j$ and $m = j + k$ for odd $j$, and these $m$ are $k$ different even numbers between 0 and $2k$. So the $k$ tips point in $k$ different directions, $\frac{2\pi}{k}$ apart, and there are $k$ different petals.
:::

::: example ex:plr-rose3 (Tracing the three-petal rose)
For $r = \cos 3\theta$, the table
$$ \begin{array}{c|ccccccc} \theta & 0 & \frac{\pi}{6} & \frac{\pi}{3} & \frac{\pi}{2} & \frac{2\pi}{3} & \frac{5\pi}{6} & \pi \\ \hline r & 1 & 0 & -1 & 0 & 1 & 0 & -1 \end{array} $$
shows the order. Up to $\frac{\pi}{6}$ the point draws the upper half of the petal at 0. Up to $\frac{\pi}{2}$, with $r \le 0$, it draws the petal at $\frac{\pi}{3} + \pi = \frac{4\pi}{3}$. Up to $\frac{5\pi}{6}$ it draws the petal at $\frac{2\pi}{3}$, and the last piece, with $r < 0$, draws the lower half of the petal at 0.
:::

## The area of a petal

A sector of a disc with the radius $r$ and the angle $\Delta\theta$ has the area $\frac{1}{2}r^2\Delta\theta$, by @prop:rad-arc-sector. Cut the angles $0 \le \theta < 2\pi$ into $N$ equal steps $\Delta\theta = \frac{2\pi}{N}$ at the angles $\theta_i = \frac{2\pi i}{N}$. Over each step, replace the curve $r = f(\theta)$ by a thin sector of the radius $|f(\theta_i)|$, as in @fig:plr-sectors. The sum of their areas,
$$ S_N = \sum_{i = 0}^{N - 1} \frac{1}{2}f(\theta_i)^2\,\Delta\theta, $$
comes close to the area swept by the curve as $N$ grows. N1 makes this precise and writes the limit as the integral $\int \frac{1}{2}r^2\,d\theta$. For the rose, the sums do not even change with $N$.

::: figure fig:plr-sectors {fig=s24-plr-sectors width=0.45}
The petal of $r = \cos 2\theta$ for $-\frac{\pi}{4} \le \theta \le \frac{\pi}{4}$, covered by 12 thin sectors of the angle $\frac{\pi}{24}$. Each sector has the area $\frac{1}{2}r^2\Delta\theta$, where $r$ is the radius of the curve at its first edge.
:::

::: proposition prop:plr-rose-area (The sector sums of a rose)
Let $k \ge 1$ and $N > 2k$ be whole numbers. For $f(\theta) = \cos k\theta$, the sector sum is $S_N = \frac{\pi}{2}$.
:::

::: proof
By the double-angle formula, $\cos^2 k\theta_i = \frac{1}{2}(1 + \cos 2k\theta_i)$. So
$$ S_N = \frac{1}{2} \cdot \frac{2\pi}{N} \sum_{i = 0}^{N - 1} \frac{1 + \cos 2k\theta_i}{2} = \frac{\pi}{2N}\left(N + \sum_{i = 0}^{N - 1} \cos\left(i \cdot \frac{4\pi k}{N}\right)\right). $$
The last sum is the sum of @thm:moivre-cos-sum with the angle $\varphi = \frac{4\pi k}{N}$. Since $0 < 2k < N$, the number $\frac{\varphi}{2\pi} = \frac{2k}{N}$ is not a whole number, so the theorem applies, and its factor $\sin\frac{N\varphi}{2} = \sin 2\pi k$ is 0. So the sum is 0, and $S_N = \frac{\pi}{2N} \cdot N = \frac{\pi}{2}$.
:::

Since all the sector sums equal $\frac{\pi}{2}$, so does their limit. For even $k$, a full turn draws each of the $2k$ petals once, so the petals have the total area $\frac{\pi}{2}$: half of the disc of radius 1 in which the rose lies. For odd $k$, a full turn draws each of the $k$ petals twice, so their total area is $\frac{\pi}{4}$. In both cases a single petal has the area $\frac{\pi}{4k}$.

::: check chk:plr-roses
1. How many petals do $r = \cos 6\theta$, $r = \sin 7\theta$ and $r = 3\cos 2\theta$ have?
2. Which of the three tests of @prop:plr-symmetry does $r = 1 + \sin\theta$ pass?
3. Find the area of one petal of $r = \cos 3\theta$, and of one petal of $r = 2\cos 2\theta$.
4. Through which angle must $r = \cos 3\theta$ be turned to give $r = \sin 3\theta$?
:::
