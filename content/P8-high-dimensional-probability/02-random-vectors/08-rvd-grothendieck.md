---
title: Signs of Gaussians
---

Let $A = (a_{ij})$ be a real $m \times n$ matrix. We look for signs $s_i, t_j \in \{-1, 1\}$ that make $\sum a_{ij} s_i t_j$ as large as possible. No fast method is known for this problem in general. A softer problem replaces each sign by a unit vector and each product by an inner product: maximize $\sum a_{ij} \langle u_i, v_j \rangle$ over unit vectors in a space of any dimension. The numbers $\langle u_i, v_j \rangle$ are entries of a positive semidefinite matrix, so this is a semidefinite program, and volume C4 solves such programs to any given precision in polynomial time. The second maximum is at least the first one, because signs are unit vectors in $\mathbb{R}^1$. How much larger can it be? Grothendieck proved that the answer is a constant factor, whatever the size of the matrix. A Gaussian vector gives the proof. It turns unit vectors into signs.

## The mean of a product of signs

We write $\operatorname{sgn}(x) = 1$ for $x \ge 0$ and $\operatorname{sgn}(x) = -1$ for $x < 0$.

::: lemma lem:rvd-sign-identity (The sign identity) {lean="none: a new tie, planned for this chapter"}
Let $u$ and $v$ be unit vectors in $\mathbb{R}^d$, with the angle $\alpha = \arccos \langle u, v \rangle \in [0, \pi]$. Then
$$ \mathbb{P}\big( \operatorname{sgn} \langle g, u \rangle \ne \operatorname{sgn} \langle g, v \rangle \big) = \frac{\alpha}{\pi} , \qquad \mathbb{E}\big[ \operatorname{sgn} \langle g, u \rangle \, \operatorname{sgn} \langle g, v \rangle \big] = \frac2\pi \arcsin \langle u, v \rangle . $$ {#eq:rvd-sign-identity}
:::

::: proof
For $d = 1$ we have $v = \pm u$, and both formulas hold. Let $d \ge 2$. Only the projection of $g$ on a plane that contains $u$ and $v$ matters. In an orthonormal basis of that plane its two coordinates are independent with the law $N(0, 1)$ (@prop:lind-gaussian-linear), so its direction $\theta$ is uniform on the unit circle (@lem:rvd-direction). The sign of $\langle \theta, u \rangle$ is negative on an open half circle, and the half circle for $v$ is the same one, turned by $\alpha$. The signs differ on two arcs of the length $\alpha$, up to end points. So the probability is $\frac{2\alpha}{2\pi} = \frac\alpha\pi$. The mean of the product is $1 - \frac{2\alpha}{\pi} = \frac2\pi \big( \frac\pi2 - \alpha \big)$, and $\frac\pi2 - \arccos s = \arcsin s$.
:::

::: figure fig:rvd-signs {fig=p8-rvd-signs width=0.62}
The two lines orthogonal to $u$ and to $v$ cut the plane into four sectors. In the shaded sectors, each with the angle $\alpha$, the signs of $\langle g, u \rangle$ and $\langle g, v \rangle$ differ. Here $\alpha = 50$ degrees, so the signs differ with the probability $\frac{50}{180} = 0.278$.
:::

@fig:rvd-signs shows the sectors. If the identity had $\langle u, v \rangle$ in place of $\arcsin \langle u, v \rangle$, it would solve the problem at once: the random signs $\operatorname{sgn} \langle g, u_i \rangle$ and $\operatorname{sgn} \langle g, v_j \rangle$ would have a mean of $\frac2\pi$ times the value for the vectors. Krivine's proof removes the arcsine. It first replaces the vectors by others, $U_i$ and $V_j$, with $\langle U_i, V_j \rangle = \sin(c \langle u_i, v_j \rangle)$.

## Grothendieck's inequality

::: theorem thm:rvd-grothendieck (Grothendieck's inequality) {lean="none: not in Mathlib, and the proof needs infinite sums of tensor powers"}
Let $A = (a_{ij})$ be a real $m \times n$ matrix with $\big\lvert \sum_{i,j} a_{ij} s_i t_j \big\rvert \le 1$ for all signs $s_i, t_j \in \{-1, 1\}$. Then for all unit vectors $u_1, \ldots, u_m, v_1, \ldots, v_n$ in a real Hilbert space
$$ \Big\lvert \sum_{i,j} a_{ij} \langle u_i, v_j \rangle \Big\rvert \le K , \qquad K = \frac{\pi}{2 \log(1 + \sqrt2)} = 1.7822\ldots $$ {#eq:rvd-grothendieck}
:::

This is **Grothendieck's inequality**. The number of rows and columns and the dimension of the space do not appear in $K$.

::: proof
The proof has three steps: build the vectors $U_i$ and $V_j$, round them with one Gaussian vector, and take the mean.

*Step 1: new vectors.* The $m + n$ given vectors span a space of a finite dimension $d$, so we may assume that they are in $\mathbb{R}^d$. For $x \in \mathbb{R}^d$ and $q \ge 1$ let $x^{\otimes q}$ be the vector in $\mathbb{R}^{d^q}$ with the coordinates $x_{k_1} x_{k_2} \cdots x_{k_q}$ for $1 \le k_1, \ldots, k_q \le d$. It is the tensor $x \otimes \cdots \otimes x$ of A2 (@def:tp-tensor-product) in the basis of @thm:tp-basis. Multiplying out a power of a sum gives
$$ \langle x^{\otimes q}, y^{\otimes q} \rangle = \sum_{k_1, \ldots, k_q} x_{k_1} y_{k_1} \cdots x_{k_q} y_{k_q} = \langle x, y \rangle^q . $$ {#eq:rvd-tensor-power}
Let $c > 0$. The sine has the series $\sin(c s) = \sum_{q \text{ odd}} (-1)^{(q-1)/2} \frac{c^q}{q!} s^q$. Define two vectors with the parts, one for each odd $q$,
$$ \Phi(x) = \Big( \sqrt{\tfrac{c^q}{q!}} \; x^{\otimes q} \Big)_{q \text{ odd}} , \qquad \Psi(y) = \Big( (-1)^{(q-1)/2} \sqrt{\tfrac{c^q}{q!}} \; y^{\otimes q} \Big)_{q \text{ odd}} . $$
They are square summable sequences, so they are elements of the Hilbert space $\ell^2$, and by @eq:rvd-tensor-power
$$ \langle \Phi(x), \Psi(y) \rangle = \sin( c \langle x, y \rangle ) , \qquad \lvert \Phi(x) \rvert^2 = \lvert \Psi(x) \rvert^2 = \sum_{q \text{ odd}} \frac{c^q}{q!} \lvert x \rvert^{2q} = \sinh c \quad \text{for } \lvert x \rvert = 1 . $$
Choose $c$ with $\sinh c = 1$, that is, $c = \log(1 + \sqrt2)$. Then $U_i = \Phi(u_i)$ and $V_j = \Psi(v_j)$ are unit vectors with
$$ \langle U_i, V_j \rangle = \sin( c \langle u_i, v_j \rangle ) , \qquad \lvert c \langle u_i, v_j \rangle \rvert \le c < 1 < \tfrac\pi2 . $$ {#eq:rvd-krivine-vectors}

*Step 2: random signs.* The vectors $U_i$ and $V_j$ span a subspace of $\ell^2$ of dimension at most $m + n$. An orthonormal basis of it carries them to unit vectors in $\mathbb{R}^{m+n}$ with the same inner products. Let $g$ be a standard Gaussian vector there, and put $s_i = \operatorname{sgn} \langle g, U_i \rangle$ and $t_j = \operatorname{sgn} \langle g, V_j \rangle$. By @lem:rvd-sign-identity and @eq:rvd-krivine-vectors
$$ \mathbb{E}[s_i t_j] = \frac2\pi \arcsin \sin( c \langle u_i, v_j \rangle ) = \frac{2c}{\pi} \langle u_i, v_j \rangle . $$

*Step 3: the mean.* For every value of $g$ the numbers $s_i$ and $t_j$ are signs, so $\lvert \sum a_{ij} s_i t_j \rvert \le 1$. The mean satisfies the same bound:
$$ 1 \ge \Big\lvert \mathbb{E} \sum_{i,j} a_{ij} s_i t_j \Big\rvert = \frac{2c}{\pi} \Big\lvert \sum_{i,j} a_{ij} \langle u_i, v_j \rangle \Big\rvert . $$
This is @eq:rvd-grothendieck with $K = \frac{\pi}{2c}$.
:::

The new vectors exist only as infinite sequences, but an algorithm does not need them. It needs only the matrix of their inner products, with entries $\sin(c \langle u_i, v_j \rangle)$ between the two groups and $\sinh(c \langle u_i, u_k \rangle)$ inside a group.

::: example ex:rvd-two-by-two (A gap of the root of 2)
Let $A$ have the rows $(1, 1)$ and $(1, -1)$. For signs $\sum a_{ij} s_i t_j = s_1 (t_1 + t_2) + s_2 (t_1 - t_2)$. One of the two brackets is $0$ and the other is $\pm 2$, so the maximum is $2$. For unit vectors the best $u_1$ and $u_2$ point along $v_1 + v_2$ and $v_1 - v_2$, and the value is
$$ \lvert v_1 + v_2 \rvert + \lvert v_1 - v_2 \rvert \le \sqrt{2 \big( \lvert v_1 + v_2 \rvert^2 + \lvert v_1 - v_2 \rvert^2 \big)} = \sqrt{2 \cdot 4} = 2 \sqrt2 , $$
with equality for orthogonal $v_1$ and $v_2$. The ratio of the two maxima is $\sqrt2$. So the best constant in Grothendieck's inequality is at least $1.414$.
:::

The best constant is not known. It is smaller than Krivine's number [@braverman2013].

## The largest cut

Rounding by a random hyperplane also gives an algorithm for graphs. Let a graph have the vertices $1, \ldots, N$ and the weights $w_{ij} \ge 0$ on its edges. A cut divides the vertices into two parts, and its value is the weight of the edges between the parts. With signs for the two parts the largest cut is
$$ M = \max_{s \in \{-1, 1\}^N} \sum_{\text{edges } ij} w_{ij} \, \frac{1 - s_i s_j}{2} , \qquad M \le M_v = \max_{\lvert u_i \rvert = 1} \sum_{\text{edges } ij} w_{ij} \, \frac{1 - \langle u_i, u_j \rangle}{2} . $$ {#eq:rvd-cut}
The second maximum is over unit vectors $u_1, \ldots, u_N$ in $\mathbb{R}^N$, and it is again the value of a semidefinite program. Goemans and Williamson compute such vectors and put $s_i = \operatorname{sgn} \langle g, u_i \rangle$.

::: proposition prop:rvd-rounding (The rounding of Goemans and Williamson) {lean="none: needs the sign identity first"}
Let $u_1, \ldots, u_N$ be unit vectors with the value $M_v$ in @eq:rvd-cut. The random cut $s_i = \operatorname{sgn} \langle g, u_i \rangle$ has a mean value of at least $\beta M_v$, where
$$ \beta = \min_{0 < \alpha \le \pi} \frac{2 \alpha}{\pi (1 - \cos \alpha)} = 0.8785\ldots $$ {#eq:rvd-cut-factor}
So $\beta M_v \le M \le M_v$.
:::

::: proof
By @lem:rvd-sign-identity an edge $ij$ is cut with the probability $\alpha_{ij} / \pi$, where $\alpha_{ij}$ is the angle between $u_i$ and $u_j$. By the definition of $\beta$ this is at least $\beta \, \frac{1 - \cos \alpha_{ij}}{2}$, also for $\alpha_{ij} = 0$. The sum over the edges with the weights $w_{ij} \ge 0$ gives the mean value of the cut, and some cut is at least as large as the mean.

For the value of $\beta$ let $F(\alpha) = \alpha / (1 - \cos \alpha)$. The sign of $F'(\alpha)$ is the sign of $k(\alpha) = 1 - \cos \alpha - \alpha \sin \alpha$. Here $k(0) = 0$, $k(\pi) = 2$ and $k'(\alpha) = - \alpha \cos \alpha$. So $k$ decreases on $[0, \frac\pi2]$ and increases on $[\frac\pi2, \pi]$, and it has exactly one zero $\alpha_0$ in $(0, \pi)$. There $F$ has its minimum. Bisection gives $\alpha_0 = 2.3311$, which is $133.56$ degrees, and $\beta = \frac2\pi F(\alpha_0) = 0.87856$.
:::

::: figure fig:rvd-cut {fig=p8-rvd-cut width=0.85}
The factor $\frac{2 \alpha}{\pi (1 - \cos \alpha)}$ for angles from $40$ to $180$ degrees. It is the probability that an edge with the angle $\alpha$ is cut, divided by its share $\frac{1 - \cos \alpha}{2}$ in the vector value. The minimum $0.8786$ is at $133.6$ degrees.
:::

By @fig:rvd-cut the loss is largest for edges with an angle near $134$ degrees, and there is no loss for opposite vectors. For the cycle with $5$ vertices the best angle is $144$ degrees, and the factor is $0.8845$ (@exr:rvd-five-cycle).

The two applications differ in one point. In the largest cut all weights are nonnegative, so a bound for each edge is enough. In Grothendieck's inequality the $a_{ij}$ have both signs, and a bound for each term gives nothing. The mean of the rounded value must be exactly proportional to the vector value, and Step 1 arranges this.

::: check chk:rvd-grothendieck
1. What does @lem:rvd-sign-identity say for $u = v$ and for $u = -v$?
2. Let $A$ be the $n \times n$ identity matrix. Compare the maximum over signs with the maximum over unit vectors.
3. Where does the proof use that $c < \frac\pi2$?
:::
