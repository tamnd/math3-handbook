---
title: A random walk of rotations
---

Take a ball and mark its north pole. Choose a point of the sphere at random as an axis, and turn the ball about this axis by $90^\circ$. Then choose a new axis, and do it again. Each turn is a random element of $SO(3)$, and after $n$ turns the position of the ball is the product $g_n \cdots g_2g_1$.

After one turn we know a lot about the position. It is a turn by $90^\circ$ about some axis, and the marked point cannot be in the lower half of the sphere. Indeed, if $\mathbf{n}$ is the axis, then the turned pole $R(\mathbf{n}, 90^\circ)\mathbf{e}_3$ has the height
$$ \langle \mathbf{e}_3, R(\mathbf{n}, 90^\circ)\mathbf{e}_3 \rangle = n_3^2 \ge 0 . $$ {#eq:pewe-first-height}
This is the formula $R(\mathbf{n}, \theta)v = (\cos\theta)v + (1 - \cos\theta)\langle \mathbf{n}, v \rangle\mathbf{n} + (\sin\theta)\,\mathbf{n} \times v$ for $\theta = 90^\circ$ and $v = \mathbf{e}_3$.

After two turns the lower half is no longer empty, and after four turns the cloud looks the same everywhere (@fig:pewe-opening). So the walk forgets where it began. How fast?

::: example ex:pewe-two-turns (Two turns)
Let $q_i = \cos 45^\circ + \sin 45^\circ \, \mathbf{n}_i$ be the unit quaternions of the two turns (@thm:lgp-su2-so3). The real part of $q_2q_1$ is $\frac12(1 - \langle \mathbf{n}_1, \mathbf{n}_2 \rangle)$. The axes are independent, so $s = \langle \mathbf{n}_1, \mathbf{n}_2 \rangle$ is uniform on $[-1, 1]$, by the theorem of Archimedes on the area of a zone of the sphere. Hence $\cos\frac\theta2 = \frac12(1 - s)$ is uniform on $[0, 1]$ for the angle $\theta \in [0, \pi]$ of the product. So
$$ \text{the density of } \theta \text{ after two turns is } \tfrac12\sin\tfrac\theta2 , \qquad 0 \le \theta \le \pi . $$ {#eq:pewe-two-turns}
Its mean is $\int_0^\pi \frac\theta2\sin\frac\theta2 \, d\theta = 2$ radians, about $114.59^\circ$. For Haar measure the density is $(1 - \cos\theta)/\pi$, with the mean $126.48^\circ$ (@eq:lhaa-angle). So two turns are not enough.
:::

For more turns the direct computation is hard. The law after $n$ turns is an $n$-fold convolution on the group $SO(3)$. On the circle we know what to do. Let $\mu$ be the law of a random angle $\varphi$, and let $c_m$ be the mean of $e^{im\varphi}$. For a sum of $n$ independent angles with this law the mean of $e^{im\varphi}$ is $c_m^n$. So a Fourier series turns the convolution into a product, and the numbers $c_m^n$ with $m \ne 0$ tell how far the law is from the uniform one.

For the circle the functions $e^{im\varphi}$ do two things. Each is a homomorphism, $e^{im(\varphi + \psi)} = e^{im\varphi}e^{im\psi}$, and together they are an orthonormal basis of $L^2$. But $SO(3)$ has only the constant homomorphism into the circle, because each rotation is a commutator: it is a product of two half turns $A$ and $PAP^{-1}$. The way out is to let the numbers $e^{im\varphi}$ become matrices. The homomorphisms $SO(3) \to U(d)$ for all $d$ do the same two things. This is the theorem of Peter and Weyl for $SO(3)$.

In Section 7.9 we return to the ball. There we show that no test of the final position after four turns can tell the walk from Haar measure with an advantage of more than $0.0190$ in probability.

::: check chk:pewe-opening
1. Where can the marked point be after one turn by $90^\circ$ if the axis is horizontal?
2. Find the mean height of the marked point after one turn by $90^\circ$ about a random axis.
3. After two turns, how likely is a total angle of at most $90^\circ$? Compare with Haar measure.
:::
