---
title: The weak bound
---

## The operator

Fix $i$ and $j$. Let $T$ be the map that takes $f$ to $\partial_{ij} u$, where $-\Delta u = f$. The Fourier transform makes this precise. By @prop:fpde-laplacian-multiplier the equation is $4\pi^2 |\xi|^2 \hat u = \hat f$, and $\partial_{ij} u$ has the transform $-4\pi^2 \xi_i \xi_j \hat u$. So let $T$ be the operator on $L^2(\mathbb{R}^n)$ with the [[fourier-multiplier|multiplier]]
$$ m(\xi) = -\frac{\xi_i \xi_j}{|\xi|^2} , \qquad \widehat{Tf} = m \hat f . $$ {#eq:ecz-multiplier}
In space, at points away from the support of $f$, the same operator is an integral with the kernel $K = \partial_{ij} \Phi$. For $x \ne 0$
$$ K(x) = \frac{1}{n \omega_n} \Big( \frac{n x_i x_j}{|x|^{n+2}} - \frac{\delta_{ij}}{|x|^n} \Big) , \qquad |\nabla K(x)| \le \frac{C}{|x|^{n+1}} , $$ {#eq:ecz-kernel}
where $\omega_n = |B_1|$. The kernel has the size $|x|^{-n}$ and is not integrable, neither at $0$ nor at infinity. Its signs balance on each sphere, as @fig:ecz-kernel shows.

::: figure fig:ecz-kernel {fig=n11-ecz-kernel width=0.62}
The kernel $\partial_{12} \Phi = \frac{xy}{\pi r^4}$ in the plane, positive in two quadrants (solid level lines) and negative in the other two (dashed). The integral over each circle is $0$. The integral of the absolute value over each ring $\rho < r < 2\rho$ is $\frac{2}{\pi} \log 2$ for every $\rho$.
:::

::: proposition prop:ecz-operator (The operator on $L^2$)
1. $\lVert Tf \rVert_2 \le \lVert f \rVert_2$ and $\int (Tf) g \, dx = \int f \, (Tg) \, dx$ for real $f, g \in L^2(\mathbb{R}^n)$, and $Tf$ is real.
2. $\partial_{ij} u = -T(\Delta u)$ for $u \in C_c^\infty(\mathbb{R}^n)$. If $f$ is of class $C^1$ with compact support and $u$ is its Newtonian potential, then $Tf = \partial_{ij} u$.
3. Let $f \in L^2(\mathbb{R}^n)$ be $0$ on an open set $W$. Then for almost every $x \in W$
$$ Tf(x) = \int_{\mathbb{R}^n} K(x - y) \, f(y) \, dy . $$ {#eq:ecz-off-support}
:::

::: proof
*Part 1.* We have $|m| \le 1$, and $m$ is real and even. Now use Plancherel's theorem (@thm:plch-plancherel).

*Part 2.* For $u \in C_c^\infty$ take the transform of both sides. Now let $f$ be of class $C^1$ with compact support. By @thm:pgn-newtonian $u$ is of class $C^2$ with $-\Delta u = f$. Outside the support of $f$ we can differentiate under the integral, so $V = \partial_{ij} u$ is continuous with $|V(x)| \le C|x|^{-n}$ for large $|x|$. So $V \in L^2$. For $\varphi \in C_c^\infty$
$$ \int V \, \Delta \varphi \, dx = \int \Delta u \, \partial_{ij} \varphi \, dx = -\int f \, \partial_{ij} \varphi \, dx = \int (Tf) \, \Delta \varphi \, dx . $$
The last step is Plancherel's theorem: $m \hat f$ times $-4\pi^2|\xi|^2 \, \overline{\hat\varphi}$ is $\hat f$ times $4\pi^2 \xi_i \xi_j \, \overline{\hat\varphi}$. So $h = V - Tf$ is in $L^2$ and is harmonic by Weyl's lemma (@thm:plp-weyl). By the mean value property and Hölder's inequality $|h(x)| \le |B_r|^{-1/2} \lVert h \rVert_2$ for every $r$. Hence $h = 0$.

*Part 3.* It is enough to treat a ball $B_\rho(x_0)$ with $B_{3\rho}(x_0) \subset W$. Let $f_k$ be of class $C^1$ with compact support, $f_k = 0$ on $B_{2\rho}(x_0)$ and $f_k \to f$ in $L^2$. For $f_k$ the formula holds by Part 2, with the derivatives under the integral. Since $K$ is in $L^2$ outside $B_\rho$, the integrals converge uniformly on $B_\rho(x_0)$. The left sides converge in $L^2$.
:::

## A function with mean zero

Let $b$ be a function on a cube $Q$ with the center $y_Q$ and the side $s$, and let $\int_Q b \, dx = 0$. Far from $Q$ the integral $Tb(x)$ sums $b$ against $K(x - y)$, which is nearly constant for $y \in Q$. A constant gives nothing. So only the change of $K$ counts, and it is smaller than $K$ by the factor $\frac{s}{|x - y_Q|}$ (@fig:ecz-cancellation). This is enough to make $Tb$ integrable at infinity.

::: lemma lem:ecz-cancellation (Decay by cancellation)
Let $b \in L^2(\mathbb{R}^n)$ be $0$ outside the cube $Q$ with center $y_Q$ and side $s$, and let $\int b \, dx = 0$. Let $B$ be the ball around $y_Q$ with the radius $s\sqrt n$. Then
$$ \int_{\mathbb{R}^n \setminus B} |Tb| \, dx \le C \, \lVert b \rVert_1 , $$ {#eq:ecz-cancellation}
where $C$ depends only on $n$.
:::

::: proof
For $y \in Q$ we have $|y - y_Q| \le \frac12 s \sqrt n$. Let $x \notin B$. Then each point of the segment from $x - y$ to $x - y_Q$ has at least the norm $\frac12 |x - y_Q|$. With @eq:ecz-kernel
$$ |K(x - y) - K(x - y_Q)| \le \frac{C \, |y - y_Q|}{|x - y_Q|^{n+1}} \le \frac{C s}{|x - y_Q|^{n+1}} . $$ {#eq:ecz-kernel-difference}
By @eq:ecz-off-support and $\int b \, dx = 0$ we have $Tb(x) = \int_Q \big( K(x - y) - K(x - y_Q) \big) b(y) \, dy$ for almost every $x \notin B$. So
$$ \int_{\mathbb{R}^n \setminus B} |Tb| \, dx \le \lVert b \rVert_1 \int_{|z| > s\sqrt n} \frac{Cs}{|z|^{n+1}} \, dz = C \, n \omega_n \, \frac{s}{s \sqrt n} \, \lVert b \rVert_1 . $$
:::

::: figure fig:ecz-cancellation {fig=n11-ecz-cancellation width=0.9}
$T b$ for $T = T_{12}$ in the plane and two functions on the unit square, along the ray in the direction $(1, 1)$, on log scales. For the indicator function (dashed) $|Tb|$ falls like $r^{-2}$, which is not integrable. For a function with the mean $0$ (solid) it falls like $r^{-3}$ or faster.
:::

## The theorem

::: theorem thm:ecz-weak-bound (Weak bound)
There is a constant $C$ that depends only on $n$ with
$$ \big| \{ x : |Tf(x)| > t \} \big| \le \frac{C}{t} \, \lVert f \rVert_1 \qquad \text{for all } f \in L^1(\mathbb{R}^n) \cap L^2(\mathbb{R}^n) , \ t > 0 . $$ {#eq:ecz-weak-bound}
:::

::: proof
Let $Q_k$ be the stopping cubes of $f$ at the height $t$, and let $f = g + b$ as in @lem:ecz-stopping-cubes. Where $|Tf| > t$, one of $|Tg|$ and $|Tb|$ is above $\frac t2$.

*The good part.* By Markov's inequality, Part 1 of @prop:ecz-operator and @eq:ecz-good-l2
$$ \big| \{ |Tg| > \tfrac t2 \} \big| \le \frac{4}{t^2} \lVert Tg \rVert_2^2 \le \frac{4}{t^2} \lVert g \rVert_2^2 \le \frac{2^{n+2}}{t} \lVert f \rVert_1 . $$

*The bad part.* Let $b_k = b$ on $Q_k$ and $b_k = 0$ elsewhere. Let $B_k$ be the ball that @lem:ecz-cancellation gives for $Q_k$, and let $E = \bigcup_k B_k$. By @eq:ecz-stop-volume
$$ |E| \le \sum_k |B_k| = \omega_n n^{n/2} \sum_k |Q_k| \le \frac Ct \lVert f \rVert_1 . $$
Outside $E$ we integrate. Since $b \in L^2$ and the $b_k$ live on disjoint sets, $\sum_k b_k = b$ in $L^2$. So $\sum_k T b_k = Tb$ in $L^2$, and $|Tb| \le \sum_k |T b_k|$ almost everywhere. By @eq:ecz-cancellation
$$ \int_{\mathbb{R}^n \setminus E} |Tb| \, dx \le \sum_k \int_{\mathbb{R}^n \setminus B_k} |T b_k| \, dx \le C \sum_k \lVert b_k \rVert_1 = C \lVert b \rVert_1 \le 2C \lVert f \rVert_1 . $$
By Markov's inequality the set outside $E$ where $|Tb| > \frac t2$ has at most the measure $\frac{4C}{t} \lVert f \rVert_1$.
:::

The proof uses three facts about $T$: the bound in $L^2$, the formula @eq:ecz-off-support away from the support, and the estimate @eq:ecz-kernel-difference. It does not use the formula for $K$. So it works for every operator with these three properties.

::: check chk:ecz-weak-bound
1. Verify @eq:ecz-kernel for $n = 2$, $i = 1$, $j = 2$.
2. Compute $\{ x : |K(x)| > t \}$ for $K = \frac{xy}{\pi r^4}$ up to a constant factor, and compare its measure with @eq:ecz-weak-bound.
3. Where does the proof use that $b$ has the mean $0$ on each cube, and not only on $\mathbb{R}^n$?
4. Why is $\sum_i T_{ii} f = -f$, where $T_{ii}$ is the operator with $i = j$?
:::
