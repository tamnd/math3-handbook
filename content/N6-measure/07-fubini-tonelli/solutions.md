---
title: Solutions
---

## Check yourself

::: answer chk:fub-rectangles
1. For $0 \le x \le 1$, $E_x = [0, x]$, and $E_x = \emptyset$ for other $x$. For $0 \le y \le 1$, $E^y = [y, 1]$, and $E^y = \emptyset$ for other $y$.
2. The diagonal is the zero set of the continuous map $(x, y) \mapsto x - y$, so it is closed. By @prop:fub-borel-plane it is in $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R})$.
3. Yes. The map $(x, y) \mapsto x - y$ is continuous and $\mathbb{Q}$ is a Borel set, so $\{f = 1\}$ is a Borel set. The section $f_x$ is the indicator of $x + \mathbb{Q}$, a countable set. So $\int f_x \, dm = 0$ for every $x$.
:::

::: answer chk:fub-product-measure
1. Each point has the mass $\frac12 \cdot \frac12 = \frac14$, so the answer is $\frac34$.
2. In the step for $F \setminus E$. The difference $\nu(F_x) - \nu(E_x)$ needs finite values, and the integrals can be subtracted only when they are finite. So both $\nu$ and $\mu$ must be finite there.
3. $\int_0^1 m(E_x) \, dx = \int_0^1 x \, dx = \frac12$, and $\int_0^1 m(E^y) \, dy = \int_0^1 (1 - y) \, dy = \frac12$.
:::

::: answer chk:fub-tonelli
1. $\int_0^1 (x + y)^2 \, dx = \frac{(1 + y)^3 - y^3}{3} = \frac13 + y + y^2$, and its integral over $y$ is $\frac13 + \frac12 + \frac13 = \frac76$. The function is symmetric in $x$ and $y$, so the other order gives the same steps and $\frac76$.
2. The integrand is positive and continuous, so Tonelli's theorem applies. The inner integral is $\int_0^1 (x + y)^{-3/2} \, dx = 2 y^{-1/2} - 2 (1 + y)^{-1/2}$, and its integral over $y$ is $\big[ 4 \sqrt y - 4 \sqrt{1 + y} \big]_0^1 = 8 - 4 \sqrt 2 \approx 2.34$.
3. The proof uses simple functions $\varphi_n \ge 0$ that increase to $f$, and the monotone convergence theorem. Both need $f \ge 0$. For a function with both signs, the integrals can also be $\infty - \infty$.
:::

::: answer chk:fub-fubini
1. $|f| \le (x + y) e^{-x - y}$, and by Tonelli's theorem $\int (x + y) e^{-x - y} = 2 \int_0^\infty x e^{-x} \, dx \int_0^\infty e^{-y} \, dy = 2$. So $f$ is integrable. Then $\int f = \int\!\!\int x e^{-x - y} - \int\!\!\int y e^{-x - y} = 1 - 1 = 0$.
2. For $x$ in a $\mu$-null set, $f_x$ need not be integrable. Then $\int f_x^+ \, d\nu$ and $\int f_x^- \, d\nu$ can both be $\infty$, and their difference has no meaning.
3. The function $h$ is the product of $f \circ \pi_1$ and $g \circ \pi_2$, so it is measurable. Tonelli's theorem gives $\int |h| = \int |f| \int |g| < \infty$. Then @eq:fub-fubini gives $\int h = \int f(x) \big( \int g \big) dx = \int f \int g$.
:::

::: answer chk:fub-counterexamples
1. Row $m$ holds $b_{mm} = 1$ and $b_{m, m+1} = -1$, with the sum $0$. Column $1$ holds only $b_{11} = 1$, and column $n \ge 2$ holds $b_{n-1, n} = -1$ and $b_{nn} = 1$. So the sum by rows is $0$, and the sum by columns is $1$. The array is the transpose of $a_{mn}$, and the results change places.
2. By the rule for quotients, $\frac{\partial}{\partial y} \frac{y}{x^2 + y^2} = \frac{(x^2 + y^2) - 2 y^2}{(x^2 + y^2)^2} = \frac{x^2 - y^2}{(x^2 + y^2)^2}$.
3. Neither. Each one is a fair answer for one order, and no measure on the plane gives both. The product measure of @thm:fub-product-measure needs both measures σ-finite, and counting measure on $[0, 1]$ is not.
:::

::: answer chk:fub-uses
1. For $0 \le t < 1$, $\{x \in [0, 1] : x^2 > t\} = (\sqrt t, 1]$, with the measure $1 - \sqrt t$. For $t \ge 1$ the set is empty. So $\int_0^1 x^2 \, dx = \int_0^1 (1 - \sqrt t) \, dt = 1 - \frac23 = \frac13$.
2. $(\mathbf{1}_{[0, 1]} * \mathbf{1}_{[0, 2]})(x) = m\big([0, 1] \cap [x - 2, x]\big)$. This is $x$ on $[0, 1]$, $1$ on $[1, 2]$, $3 - x$ on $[2, 3]$ and $0$ elsewhere. Its integral is $\frac12 + 1 + \frac12 = 2 = 1 \cdot 2$, as @eq:fub-convolution says.
3. In the change of the order of $x$ and $s$. Tonelli's theorem allows it with no test of integrability, since the integrand is positive.
:::

::: answer chk:fub-link-p1
1. $U_3$ takes the digits $d_r$ with $r = 8 (2j + 1)$, that is $d_8, d_{24}, d_{40}, \dots$.
2. The digits are $d_1 = 1$, $d_2 = 0$, $d_3 = 1$, $d_4 = 1$, $d_5 = 0$, $d_6 = 1$. $U_0$ starts with $d_1, d_3 = 1, 1$, and $U_1$ starts with $d_2, d_6 = 0, 1$.
3. $\mathbb{E}[X] = 2$. Also $\mathbb{P}(X > t) = 1$ on $[0, 1)$, $\frac23$ on $[1, 2)$, $\frac13$ on $[2, 3)$ and $0$ after. The integral is $1 + \frac23 + \frac13 = 2$.
:::

::: answer chk:fub-strong-law
1. The $X_i$ all have the same law, so $\mathbb{P}(X_i > i) = \mathbb{P}(X_1 > i)$.
2. $1.5^n$ is $1.5$, $2.25$, $3.375$, $5.06$, $7.59$, so $k_1, \dots, k_5 = 1, 2, 3, 5, 7$. The $k_n$ grow like $\alpha^n$, so only about $\log_\alpha N$ of them are $\le N$. This makes $\sum_n 1/k_n^2$ over $k_n \ge i$ as small as $c / i^2$.
3. In Step 1, @prop:fub-tail-formula needs $X_1 \ge 0$. In Step 2, $X_1 \mathbf{1}_{\{X_1 \le i\}}$ increases with $i$ only when $X_1 \ge 0$. In Step 3, the bound $X_1^2 \cdot \frac{2}{\max(X_1, 1)} \le 2 X_1$ uses $X_1 \ge 0$. In Step 4, $T_m$ increases with $m$ since $Y_i \ge 0$.
:::

## Exercises

::: solution exr:fub-disc
For $|x| \le 1$, $E_x = \big[-\sqrt{1 - x^2}, \sqrt{1 - x^2}\big]$, and $E_x = \emptyset$ for $|x| > 1$. In the same way $E^y = \big[-\sqrt{1 - y^2}, \sqrt{1 - y^2}\big]$ for $|y| \le 1$. So
$$ m_2(E) = \int_{-1}^{1} 2 \sqrt{1 - x^2} \, dx = \pi , $$
since $\int_{-1}^1 \sqrt{1 - x^2} \, dx$ is the area $\frac{\pi}{2}$ of a half disc. With $x = \sin \theta$ it is $\int_{-\pi/2}^{\pi/2} \cos^2 \theta \, d\theta = \frac{\pi}{2}$.
:::

::: solution exr:fub-xy-triangle
On the square, both orders give $\int_0^1 x \, dx \int_0^1 y \, dy = \frac14$. On the triangle,
$$ \int_0^1 x \Big( \int_0^x y \, dy \Big) dx = \int_0^1 \frac{x^3}{2} \, dx = \frac18, \qquad \int_0^1 y \Big( \int_y^1 x \, dx \Big) dy = \int_0^1 \frac{y - y^3}{2} \, dy = \frac12 \Big( \frac12 - \frac14 \Big) = \frac18 . $$
:::

::: solution exr:fub-dirac-product
For a rectangle, $(\delta_a \otimes \delta_b)(A \times B) = \delta_a(A) \delta_b(B)$, which is $1$ when $a \in A$ and $b \in B$, and $0$ otherwise. This is $\delta_{(a, b)}(A \times B)$. The two finite measures agree on the π-system of rectangles, which contains $X \times Y$ and generates $\mathcal{A} \otimes \mathcal{B}$. So they are equal by @thm:salg-uniqueness.

For the second part, Tonelli's theorem with $\mu = \delta_a$ gives $\int f \, d(\delta_a \otimes \nu) = \int_X g \, d\delta_a$ with $g(x) = \int f(x, y) \, d\nu(y)$. For a measurable $g \ge 0$, $\int g \, d\delta_a = g(a)$. This is clear for simple $g$, and it follows for all $g \ge 0$ by @thm:mct-monotone. So the integral is $g(a) = \int f(a, y) \, d\nu(y)$.
:::

::: solution exr:fub-rectangle-algebra
Let $\mathcal{E}$ be the family of finite disjoint unions of measurable rectangles. It contains $X \times Y$.

- Two rectangles meet in a rectangle: $(A \times B) \cap (A' \times B') = (A \cap A') \times (B \cap B')$. So if $E = \bigcup_i R_i$ and $F = \bigcup_j S_j$ are in $\mathcal{E}$, then $E \cap F = \bigcup_{i, j} (R_i \cap S_j)$ is a finite disjoint union of rectangles, and is in $\mathcal{E}$.
- The complement of a rectangle is $(A \times B)^c = (A^c \times Y) \cup (A \times B^c)$, a disjoint union of two rectangles. So for $E = \bigcup_i R_i$ in $\mathcal{E}$, $E^c = \bigcap_i R_i^c$ is a finite intersection of sets of $\mathcal{E}$. By the first point it is in $\mathcal{E}$.

A family that contains $X \times Y$ and is closed under complements and finite intersections is closed under finite unions too, since $E \cup F = (E^c \cap F^c)^c$. So $\mathcal{E}$ is an algebra.
:::

::: solution exr:fub-bad-cube
For fixed $x > 0$,
$$ \frac{\partial}{\partial y} \frac{y}{(x + y)^2} = \frac{(x + y) - 2y}{(x + y)^3} = \frac{x - y}{(x + y)^3} = f(x, y) . $$
So $\int_0^1 f(x, y) \, dy = \frac{1}{(1 + x)^2}$, and $\int_0^1 \frac{dx}{(1 + x)^2} = 1 - \frac12 = \frac12$. Since $f(y, x) = -f(x, y)$, the other order gives $-\frac12$. The function is continuous and Lebesgue measure is σ-finite. So the condition that fails is integrability: $\int |f| \, dm_2 = \infty$. If $f$ were integrable, @thm:fub-fubini would give equal answers.
:::

::: solution exr:fub-power-log
For $0 < x < 1$, $\frac{\partial}{\partial y} x^y = x^y \ln x$, so
$$ \frac{x^b - x^a}{\ln x} = \int_a^b x^y \, dy . $$
The function $x^y$ is continuous and positive on $(0, 1) \times [a, b]$. By Tonelli's theorem,
$$ \int_0^1 \frac{x^b - x^a}{\ln x} \, dx = \int_a^b \Big( \int_0^1 x^y \, dx \Big) dy = \int_a^b \frac{dy}{1 + y} = \ln \frac{1 + b}{1 + a} . $$
:::

::: solution exr:fub-sinc
For $x > 0$, $\int_0^\infty e^{-xy} \, dy = \frac1x$. The function $e^{-xy} \sin x$ is continuous, and by Tonelli's theorem
$$ \int_0^R \int_0^\infty e^{-xy} |\sin x| \, dy \, dx = \int_0^R \frac{|\sin x|}{x} \, dx \le R . $$
So it is integrable on $(0, R) \times (0, \infty)$, and Fubini's theorem allows the other order. By the derivative of $-e^{-yx} \frac{y \sin x + \cos x}{1 + y^2}$ in $x$, which is $e^{-yx} \sin x$,
$$ \int_0^R e^{-xy} \sin x \, dx = \frac{1 - e^{-Ry} (y \sin R + \cos R)}{1 + y^2} . $$
Integrate over $y$, with $\int_0^\infty \frac{dy}{1 + y^2} = \frac{\pi}{2}$, and get the formula. For the limit, $|y \sin R + \cos R| \le 1 + y$ and $\frac{1 + y}{1 + y^2} \le 1 + y$, so the last integral is at most $\int_0^\infty e^{-Ry} (1 + y) \, dy = \frac1R + \frac{1}{R^2}$. This tends to $0$.
:::

::: solution exr:fub-layer-exp
The left side is $\int_0^\infty e^{-x} \, dx = 1$. For $0 < t < 1$, $\{e^{-x} > t\} = [0, -\ln t)$, with the measure $-\ln t$. For $t \ge 1$ the set is empty. The right side is $\int_0^1 (-\ln t) \, dt = \big[ t - t \ln t \big]_0^1 = 1$.
:::

::: solution exr:fub-layer-powers
For each $x$,
$$ |f(x)|^p = \int_0^{|f(x)|} p t^{p - 1} \, dt = \int_0^\infty p t^{p - 1} \mathbf{1}_{\{|f(x)| > t\}} \, dt . $$
The set $\{(x, t) : |f(x)| - t > 0\}$ is in $\mathcal{A} \otimes \mathcal{B}(\mathbb{R})$, since $|f(x)| - t$ is a difference of two measurable functions of $(x, t)$. So the integrand is measurable and $\ge 0$, and Tonelli's theorem gives
$$ \int |f|^p \, d\mu = \int_0^\infty p t^{p - 1} \mu\{|f| > t\} \, dt = \int_0^\infty p t^{p - 1} \lambda_f(t) \, dt . $$
For $p = 1$ this is @eq:fub-layer-cake for $|f|$.
:::

::: solution exr:fub-uniform-pair
The joint law of $(X, Y)$ is $m \otimes m$ on $[0, 1]^2$, by @sec:fub-probability. The function $|x - y|$ is symmetric, so
$$ \mathbb{E}[|X - Y|] = 2 \int_0^1 \int_0^x (x - y) \, dy \, dx = 2 \int_0^1 \frac{x^2}{2} \, dx = \frac13 . $$
The density of $X + Y$ is $(\mathbf{1}_{[0, 1]} * \mathbf{1}_{[0, 1]})(s) = m\big([0, 1] \cap [s - 1, s]\big)$. It is $s$ on $[0, 1]$, $2 - s$ on $[1, 2]$ and $0$ elsewhere: the tent of @sec:fub-uses.
:::

::: solution exr:fub-graph-null
The map $(x, y) \mapsto y - f(x)$ is the difference of $\pi_2$ and $f \circ \pi_1$. Both are measurable for $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R})$, which is $\mathcal{B}(\mathbb{R}^2)$ by @prop:fub-borel-plane. The graph $G$ is the zero set of this map, so it is a Borel set. Each section $G_x = \{f(x)\}$ is one point, with $m(G_x) = 0$. Since $m_2 = m \otimes m$ on the Borel sets, @eq:fub-cavalieri gives $m_2(G) = \int m(G_x) \, dx = 0$.
:::

::: solution exr:fub-complete-proof
1. A $\lambda$-null set $E$ lies in some $N \in \mathcal{A} \otimes \mathcal{B}$ with $(\mu \otimes \nu)(N) = 0$. By @eq:fub-cavalieri, $\int \nu(N_x) \, d\mu = 0$, so $\nu(N_x) = 0$ for almost every $x$. For such $x$, $E_x \subseteq N_x$. Since $\nu$ is complete, $E_x$ is $\nu$-measurable with $\nu(E_x) = 0$.
2. First we find $g$. For $f = \mathbf{1}_F$ with $F = G \cup M$, $G \in \mathcal{A} \otimes \mathcal{B}$ and $M$ inside a null set, take $g = \mathbf{1}_G$. By linearity this works for simple $f$. A general $f$ is a limit of simple $\varphi_n$ (@thm:mfn-simple-approx). Take $g_n$ for $\varphi_n$, with $\varphi_n = g_n$ outside the null set $N_n$, and let $g = \limsup_n g_n$. Then $f = g$ outside $\bigcup_n N_n$, a null set.

   Let $E$ be the null set where $f \ne g$. By part 1, for almost every $x$ the set $E_x$ is $\nu$-null. For such $x$, $f_x = g_x$ outside $E_x$. The section $g_x$ is measurable by @prop:fub-sections. Since $\nu$ is complete, @prop:mfn-ae-change shows that $f_x$ is $\nu$-measurable, and $\int f_x \, d\nu = \int g_x \, d\nu$.

   Now use @thm:fub-tonelli or @thm:fub-fubini for $g$. The function $x \mapsto \int g_x \, d\nu$ is $\mathcal{A}$-measurable, and it equals $\int f_x \, d\nu$ for almost every $x$. Since $\mu$ is complete, $x \mapsto \int f_x \, d\nu$ is measurable where it is defined. Last, $\int f \, d\lambda = \int g \, d(\mu \otimes \nu)$, since $f = g$ outside a $\lambda$-null set. This gives @eq:fub-tonelli or @eq:fub-fubini for $f$. The other order is the same.
:::

::: solution exr:fub-lebesgue-completion
Write $\mathcal{L}_2$ for the Lebesgue sets of $\mathbb{R}^2$.

1. $\mathcal{L} \otimes \mathcal{L} \subseteq \mathcal{L}_2$. Let $A \in \mathcal{L}$. By parts 3 and 5 of @thm:omeas-regularity, $A = B \cup M$ with $B$ a Borel set and $M \subseteq Z$, $Z$ a Borel set with $m(Z) = 0$. Then $A \times \mathbb{R} = (B \times \mathbb{R}) \cup (M \times \mathbb{R})$. The first set is Borel. The second lies in $Z \times \mathbb{R}$, the union of the Borel sets $Z \times [-n, n]$, each with the measure $(m \otimes m)(Z \times [-n, n]) = 0$. So $m_2(Z \times \mathbb{R}) = 0$. Since $m_2$ is complete, $A \times \mathbb{R} \in \mathcal{L}_2$. In the same way $\mathbb{R} \times A' \in \mathcal{L}_2$, so each rectangle $A \times A' \in \mathcal{L}_2$.
2. $m_2 = m \otimes m$ on $\mathcal{L} \otimes \mathcal{L}$. Both give $A \times A'$ the measure $m(A) m(A')$: for $m_2$, the set differs from the Borel rectangle $B \times B'$ inside a null set. The rectangles form a π-system, and the squares $(-n, n]^2$ have finite measure. So @prop:salg-sigma-finite-uniqueness applies.
3. The completion. Every Lebesgue set of the plane is a Borel set and a part of a Borel null set, again by @thm:omeas-regularity. Borel sets are in $\mathcal{L} \otimes \mathcal{L}$. So every set of $\mathcal{L}_2$ is in the completion of $\mathcal{L} \otimes \mathcal{L}$. Conversely, a set of the completion is a set of $\mathcal{L} \otimes \mathcal{L} \subseteq \mathcal{L}_2$ together with a part of a null set, and is in $\mathcal{L}_2$ since $m_2$ is complete. The measures agree by part 2.
:::

::: solution exr:fub-parts
Write $\mu = \mu_F$, $\nu = \mu_G$ and $S = (a, b]^2$. Cut $S$ into $S_1 = \{(x, y) \in S : y \le x\}$ and $S_2 = \{(x, y) \in S : x < y\}$, both Borel sets. Since $G(x) = G(a) + \nu((a, x])$ for $x > a$, Tonelli's theorem gives
$$ \int_{(a, b]} G \, d\mu = G(a) \big( F(b) - F(a) \big) + \int_{(a, b]} \nu\big((S_1)_x\big) \, d\mu(x) = G(a) \big( F(b) - F(a) \big) + (\mu \otimes \nu)(S_1) . $$
The sets $(a, y - \frac1n]$ increase to $(a, y)$, so $\mu((a, y)) = F(y-) - F(a)$, and in the same way
$$ \int_{(a, b]} F(y-) \, d\nu(y) = F(a) \big( G(b) - G(a) \big) + (\mu \otimes \nu)(S_2) . $$
Add the two lines. Since $(\mu \otimes \nu)(S_1) + (\mu \otimes \nu)(S_2) = (\mu \otimes \nu)(S) = \big(F(b) - F(a)\big) \big(G(b) - G(a)\big)$, the sum is $F(b) G(b) - F(a) G(a)$.

For $F = G = \mathbf{1}_{[0, \infty)}$, $\mu = \nu = \delta_0$. The left side is $G(0) + F(0-) = 1 + 0 = 1$, and the right side is $1 \cdot 1 - 0 \cdot 0 = 1$. With $F(y)$ in place of $F(y-)$ the left side would be $2$: the point $(0, 0)$ of the diagonal would be counted twice.
:::

::: solution exr:fub-normal
Let $d_k(x) = \lfloor b^k x \rfloor - b \lfloor b^{k-1} x \rfloor$. As in @thm:fub-binary-digits, the set $\{d_1 = a_1, \dots, d_n = a_n\}$ is an interval of length $b^{-n}$. So the digits are independent and each is uniform on $\{0, \dots, b - 1\}$.

Fix a block $w$ of $j$ digits and a remainder $r \in \{0, \dots, j - 1\}$. Let $Z_q = 1$ when the $j$ digits from place $qj + r + 1$ on spell $w$, and $Z_q = 0$ otherwise, for $q = 0, 1, \dots$. The $Z_q$ use disjoint sets of digits, so they are independent, with $\mathbb{P}(Z_q = 1) = b^{-j}$. By @thm:fub-strong-law, $\frac1Q \sum_{q < Q} Z_q \to b^{-j}$ for almost every $x$. The places $p \le n$ with remainder $r$ number $\frac{n}{j} + O(1)$. Add over the $j$ remainders: the number of places $p \le n$ where $w$ starts is $j \cdot \frac{n}{j} b^{-j} + o(n) = n b^{-j} + o(n)$, for almost every $x$. There are countably many bases and blocks, and a countable union of null sets is null.
:::

::: solution exr:fub-fubini-1907
1. Lebesgue measure on $[0, 1]$ is complete and finite. By @exr:fub-lebesgue-completion, the completion of $m \otimes m$ is $m_2$. So @thm:fub-complete applies to $f$, and gives the formula. The inner integral exists for almost every $x$.
2. The set $\{\frac12\} \times V$ lies in $\{\frac12\} \times [0, 1]$, which has $m_2$-measure $0 \cdot 1 = 0$. Since $m_2$ is complete, $f$ is Lebesgue measurable with $\int f \, dm_2 = 0$. But $f_{1/2} = \mathbf{1}_V$, which is not Lebesgue measurable. At every other $x$, $f_x = 0$. So the formula holds, but only for almost every $x$.
:::

::: solution exr:fub-tonelli-1909
Let $\mu$ and $\nu$ be σ-finite. Tonelli's theorem for $|f| \ge 0$ gives $\int |f| \, d(\mu \otimes \nu) = \int_X \big( \int_Y |f| \, d\nu \big) d\mu < \infty$. So $f$ is integrable, and @thm:fub-fubini gives @eq:fub-fubini. The test needs only one iterated integral of $|f|$, in either order.

For the example, $|f| \le \frac{e^{-y}}{1 + x^2}$, and $\int_0^\infty \int_0^\infty \frac{e^{-y}}{1 + x^2} \, dy \, dx = \frac{\pi}{2}$. So $f$ is integrable. Integrate first in $y$: $\int_0^\infty e^{-y} \sin(xy) \, dy = \frac{x}{1 + x^2}$. Then
$$ \int f = \int_0^\infty \frac{x}{(1 + x^2)^2} \, dx = \Big[ -\frac{1}{2 (1 + x^2)} \Big]_0^\infty = \frac12 . $$
:::

::: solution exr:fub-compute
Each $X_i$ has the exponential law with mean $1$, by @prop:omeas-quantile. Since $X_0$ and $X_1$ are independent, $\mathbb{E}[X_0 X_1] = 1$ by @thm:expectation-product-independent. Their standard deviations are $1$ and $\sqrt 3$, so with $10\,000$ samples the means should be within about $0.03$ and $0.05$ of $1$. This program uses the seeds $1, \dots, 10\,000$:

```go
need := (1 << (k - 1)) * (2*b - 1)
for s := 0; s < runs; s++ {
	u := fubini.Split(fubini.Digits(need, uint64(s+1)), k, b)
	for i := range u {
		x[i] = -math.Log(1 - u[i])
		mean[i] += x[i] / runs
	}
	prod += x[0] * x[1] / runs
	x0[s] = x[0]
}
```

It gave the means $1.004$, $1.018$, $1.020$ and $0.985$, and $1.020$ for $X_0 X_1$. The running means of $X_0$ after $10$, $100$, $1000$ and $10\,000$ samples were $2.12$, $1.14$, $1.000$ and $1.004$. With $b = 30$ digits, $U_i \le 1 - 2^{-30}$, so $X_i \le 30 \ln 2 \approx 20.8$ is always finite.
:::

::: solution exr:fub-lean
Mathlib states Tonelli's theorem for s-finite measures, a class that contains the σ-finite ones. The theorem `lintegral_lintegral_swap` needs only that the function of the pair is almost everywhere measurable.

```lean
import Mathlib

open MeasureTheory

theorem swap_order {α β : Type*} [MeasurableSpace α] [MeasurableSpace β]
    {μ : Measure α} {ν : Measure β} [SFinite μ] [SFinite ν]
    (f : α → β → ENNReal) (hf : Measurable (Function.uncurry f)) :
    ∫⁻ x, ∫⁻ y, f x y ∂ν ∂μ = ∫⁻ y, ∫⁻ x, f x y ∂μ ∂ν :=
  lintegral_lintegral_swap hf.aemeasurable
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
