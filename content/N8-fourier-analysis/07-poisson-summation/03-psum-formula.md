---
title: The Poisson summation formula
---

The periodization $f_{\mathrm{per}}$ is a function on the circle with the coefficients $\hat f(k)$. If its Fourier series converges to it at every point, then we can evaluate both at $x = 0$. The left side is $\sum_n f(n)$ and the right side is $\sum_k \hat f(k)$.

::: theorem thm:psum-poisson (Poisson summation formula)
Let $f$ be continuous on $\mathbb{R}$, and let $C, \delta > 0$ be such that for all real $x$ and $\xi$
$$ |f(x)| \le \frac{C}{(1 + |x|)^{1 + \delta}} \quad \text{and} \quad |\hat f(\xi)| \le \frac{C}{(1 + |\xi|)^{1 + \delta}} . $$ {#eq:psum-decay}
Then for every $x \in \mathbb{R}$
$$ \sum_{n \in \mathbb{Z}} f(x + n) = \sum_{k \in \mathbb{Z}} \hat f(k) \, e^{2\pi i k x} , $$ {#eq:psum-poisson}
and both series converge absolutely. In particular,
$$ \sum_{n \in \mathbb{Z}} f(n) = \sum_{k \in \mathbb{Z}} \hat f(k) . $$ {#eq:psum-poisson-zero}
This holds for every $f \in \mathcal{S}(\mathbb{R})$.
:::

::: proof
The first bound makes $f$ integrable. By @prop:psum-periodization-coefficients the left side of @eq:psum-poisson converges absolutely to a continuous function $f_{\mathrm{per}}$, with the coefficients $\hat f(k)$. By the second bound $\sum_k |\hat f(k)| < \infty$. So @thm:fser-absolute-convergence applies to the continuous function $f_{\mathrm{per}}$: its Fourier series converges to it uniformly. This is @eq:psum-poisson, and $x = 0$ gives @eq:psum-poisson-zero.

If $f \in \mathcal{S}(\mathbb{R})$, then $\hat f \in \mathcal{S}(\mathbb{R})$ by @thm:ftr-schwartz-invariant, and both functions satisfy @eq:psum-decay with $\delta = 1$.
:::

The identity @eq:psum-poisson is the **Poisson summation formula**. The Gaussian case is the fact that N5 stated for its theta function, and Section 7.4 returns to it. The first example of Section 7.1 is now a theorem.

::: proposition prop:psum-coth (A sum of Section 3.4)
$$ \sum_{n \in \mathbb{Z}} \frac{1}{1 + n^2} = \pi \coth \pi = 3.1533481\ldots $$ {#eq:psum-coth}
So the constant $C_1$ of @thm:ltwo-sobolev-embedding for $s = 1$ is $(\pi \coth \pi)^{1/2} = 1.7757669\ldots$
:::

::: proof
The function $f(x) = \frac{1}{1 + x^2}$ is continuous with $f(x) \le \frac{2}{(1 + |x|)^2}$, and $\hat f(\xi) = \pi e^{-2\pi|\xi|}$ by @ex:ftr-four. So @eq:psum-poisson-zero applies, and the geometric series $\sum_k \pi e^{-2\pi|k|}$ was summed in Section 7.1. Section 3.4 has $C_1^2 = \sum_n \frac{1}{1 + n^2}$.
:::

## A function for which it fails

Without the decay @eq:psum-decay the formula can fail, even when $f$ is continuous and integrable and both series converge absolutely. The periodization is then equal to its Fourier series only almost everywhere, and $x = 0$ can be an exceptional point.

::: example ex:psum-failure (Both sums converge, and they differ)
Choose points $x_j \in (0, 1)$, $j \in \mathbb{Z}$, that increase from $0$ to $1$: let $x_j = 2^{j-1}$ for $j \le 0$ and $x_j = 1 - 2^{-j-1}$ for $j \ge 0$. Let $T_j$ be the tent on $[0, 1]$ with $T_j(x_j) = 1$ that vanishes outside $(x_{j-1}, x_{j+1})$ and is linear between neighboring points. On $(0, 1)$ the tents add up to $1$. Put the $j$-th tent on the interval $[j, j + 1]$:
$$ f(x) = T_j(x - j) \qquad (j \le x \le j + 1, \; j \in \mathbb{Z}) . $$
Each $T_j$ vanishes near $0$ and near $1$, so $f$ is continuous on $\mathbb{R}$, with $f(n) = 0$ for every integer $n$. Also $f \ge 0$ and $\int f = \sum_j \int_0^1 T_j = 1$. For $0 < x < 1$, $f_{\mathrm{per}}(x) = \sum_j T_j(x) = 1$. By @prop:psum-periodization-coefficients, $\hat f(0) = 1$ and $\hat f(k) = 0$ for $k \ne 0$. So
$$ \sum_{n \in \mathbb{Z}} f(n) = 0, \qquad \sum_{k \in \mathbb{Z}} \hat f(k) = 1 . $$
The bumps of $f$ have height $1$ however far out they are, so the first bound of @eq:psum-decay fails.
:::

@exr:psum-poisson-variation gives another sufficient condition, with a hypothesis on $f'$ in place of the bound on $\hat f$.

## The trapezoid rule

Let $f$ satisfy @eq:psum-decay and let $h > 0$. The function $g(x) = h f(hx)$ satisfies such bounds too, and $\hat g(\xi) = \hat f(\xi/h)$ by @prop:ftr-rules. So
$$ h \sum_{n \in \mathbb{Z}} f(nh) = \sum_{k \in \mathbb{Z}} \hat f\Big( \frac kh \Big) = \int_{-\infty}^{\infty} f(x) \, dx + \sum_{k \ne 0} \hat f\Big( \frac kh \Big) . $$ {#eq:psum-trapezoid}
The left side is the trapezoid sum with step $h$ over the whole line. Its error is a sum of values of $\hat f$ at $\pm\frac1h, \pm\frac2h, \dots$, and it is small when $\hat f$ decays fast. For $f(x) = e^{-\pi x^2}$ the error is $2 e^{-\pi/h^2} + 2 e^{-4\pi/h^2} + \cdots$: for $h = \frac12$ it is $7.0 \cdot 10^{-6}$, and for $h = \frac14$ it is $3 \cdot 10^{-22}$. This is the accuracy that Sections 5.4 and 5.7 observed. For the transform at $\xi$, apply @eq:psum-trapezoid to $f(x) e^{-2\pi i x\xi}$, whose error terms are $\hat f(\xi + \frac kh)$.

For $f(x) = e^{-|x|}$ the error is $\sum_{k \ne 0} \frac{2h^2}{h^2 + 4\pi^2 k^2}$, close to $\frac{4h^2}{4\pi^2} \cdot \frac{\pi^2}{6} = \frac{h^2}{6}$, as in @exr:ftr-trapezoid. The corner at $0$ makes $\hat f$ decay only like $\xi^{-2}$.

## Lattices in $\mathbb{R}^n$

In $\mathbb{R}^n$ the integers are replaced by a lattice, as in the plane in N5. For an invertible real $n \times n$ matrix $A$ the set $L = A\mathbb{Z}^n$ of the integer combinations of the columns of $A$ is a [[period-lattice|lattice]] in $\mathbb{R}^n$. Its cell $A[0, 1)^n$ has the volume
$$ \operatorname{vol}(L) = |\det A| . $$
If $A\mathbb{Z}^n = B\mathbb{Z}^n$, then $A^{-1}B$ and its inverse $B^{-1}A$ have integer entries. Their determinants are integers with product $1$, so $|\det A| = |\det B|$, and $\operatorname{vol}(L)$ depends only on $L$.

::: definition def:psum-lattice-dual (Dual lattice)
Let $L$ be a lattice in $\mathbb{R}^n$. The **dual lattice** of $L$ is
$$ L^* = \{ w \in \mathbb{R}^n : w \cdot v \in \mathbb{Z} \text{ for all } v \in L \} . $$ {#eq:psum-lattice-dual}
:::

For $L = A\mathbb{Z}^n$ the condition on $w$ is $w \cdot Am = (A^{\mathsf T} w) \cdot m \in \mathbb{Z}$ for all $m \in \mathbb{Z}^n$. This says that $A^{\mathsf T} w \in \mathbb{Z}^n$. So
$$ L^* = A^{-\mathsf T} \mathbb{Z}^n, \qquad \operatorname{vol}(L^*) = \frac{1}{\operatorname{vol}(L)}, \qquad (L^*)^* = L . $$ {#eq:psum-dual-matrix}
The vectors $w \in L^*$ are the frequencies for which the wave $e^{2\pi i w \cdot x}$ is unchanged by every shift in $L$.

::: example ex:psum-hexagonal (The hexagonal lattice)
Let $L$ be spanned by $(1, 0)$ and $(\frac12, \frac{\sqrt3}{2})$, so $\operatorname{vol}(L) = \frac{\sqrt3}{2} = 0.8660$. The columns of $A^{-\mathsf T}$ are $(1, -\frac{1}{\sqrt3})$ and $(0, \frac{2}{\sqrt3})$. Each has a dot product $1$ with its own column of $A$ and $0$ with the other one. Both have length $\frac{2}{\sqrt3} = 1.1547$, and the angle between them is $120^\circ$. So $L^*$ is again hexagonal, larger by the factor $\frac{2}{\sqrt3}$ and turned by $30^\circ$. @fig:psum-lattice draws both.
:::

::: figure fig:psum-lattice {fig=n8-psum-lattice width=0.9}
(a) The hexagonal lattice $L$ with one cell of area $0.8660$. (b) Its dual $L^*$ with one cell of area $1.1547$. The shortest vectors of $L^*$ are perpendicular to the rows of $L$, and their length $1.1547$ is one over the distance $0.8660$ between the rows.
:::

::: theorem thm:psum-lattice (Poisson summation for a lattice)
Let $L$ be a lattice in $\mathbb{R}^n$. Let $f$ be continuous on $\mathbb{R}^n$ with $|f(x)| \le C (1 + |x|)^{-n-\delta}$ and $|\hat f(\xi)| \le C (1 + |\xi|)^{-n-\delta}$ for some $C, \delta > 0$. Then for every $x \in \mathbb{R}^n$
$$ \sum_{v \in L} f(x + v) = \frac{1}{\operatorname{vol}(L)} \sum_{w \in L^*} \hat f(w) \, e^{2\pi i w \cdot x} , $$ {#eq:psum-lattice}
and both series converge absolutely. This holds for every $f \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: proof
First let $L = \mathbb{Z}^n$. The number of $m \in \mathbb{Z}^n$ with $\max_j |m_j| = r$ is at most a constant times $r^{n-1}$, so $\sum_m (1 + |m|)^{-n-\delta} < \infty$. As in @prop:psum-periodization-coefficients, $F(x) = \sum_{m \in \mathbb{Z}^n} f(x + m)$ converges uniformly on $[0, 1]^n$ to a continuous function with period $1$ in each variable, and
$$ \int_{[0, 1]^n} F(x) e^{-2\pi i k \cdot x} \, dx = \hat f(k) \qquad (k \in \mathbb{Z}^n) . $$
The series $G(x) = \sum_k \hat f(k) e^{2\pi i k \cdot x}$ also converges uniformly, by the bound on $\hat f$. Integrating term by term shows that $G$ has the same coefficients. So $D = F - G$ is continuous and periodic, and all its coefficients are $0$. We show that $D = 0$ by induction on $n$. For $n = 1$ this is @thm:fser-uniqueness. For $n > 1$ write $x = (x_1, x')$ and fix $k' \in \mathbb{Z}^{n-1}$. The function
$$ x_1 \mapsto \int_{[0, 1]^{n-1}} D(x_1, x') e^{-2\pi i k' \cdot x'} \, dx' $$
is continuous and periodic, and by Fubini's theorem its coefficients are coefficients of $D$, so they are $0$. By the case $n = 1$ it is $0$ for every $x_1$. So for each fixed $x_1$ all coefficients of $D(x_1, \cdot)$ are $0$, and $D(x_1, \cdot) = 0$ by the induction hypothesis.

Now let $L = A\mathbb{Z}^n$ and $g(y) = f(Ay)$. By @prop:ftr-rules, $\hat g(\eta) = |\det A|^{-1} \hat f(A^{-\mathsf T} \eta)$. Since $|y| \le \lVert A^{-1} \rVert \, |Ay|$, and in the same way for $A^{-\mathsf T}$, the functions $g$ and $\hat g$ satisfy bounds of the same form. The first case, at $y = A^{-1}x$, gives
$$ \sum_{m \in \mathbb{Z}^n} f(x + Am) = \frac{1}{|\det A|} \sum_{k \in \mathbb{Z}^n} \hat f(A^{-\mathsf T} k) \, e^{2\pi i k \cdot A^{-1} x} . $$
Here $k \cdot A^{-1}x = (A^{-\mathsf T} k) \cdot x$, and $w = A^{-\mathsf T} k$ runs through $L^*$.
:::

The factor $\frac{1}{\operatorname{vol}(L)}$ is on the side of the transform. To check it, let $f$ be wide and smooth. The left side is then close to $\int f$ divided by the volume of a cell, since each point of $L$ stands for one cell. On the right the term $w = 0$ is $\frac{1}{\operatorname{vol}(L)} \hat f(0)$, the same number.

::: check chk:psum-formula
1. Let $f(x) = e^{-\pi x^2}$ and $L = 2\mathbb{Z}$. Write both sides of @eq:psum-lattice at $x = 0$, and compute them to five decimals.
2. Take $x = \frac12$ in @eq:psum-poisson. Which sum of $f$ does $\sum_k (-1)^k \hat f(k)$ give?
3. In @ex:psum-failure the series $\sum_k \hat f(k) e^{2\pi i k x}$ converges for every $x$. For which $x$ does @eq:psum-poisson hold?
:::
