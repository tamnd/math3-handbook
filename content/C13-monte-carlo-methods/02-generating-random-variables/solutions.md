---
title: Solutions
---

## Check yourself

::: answer chk:rvgn-opening

1. $U = k \, 2^{-53}$ with an integer $0 \le k < 2^{53}$. It is $0$ when the 53 top bits of $B_1$ are zero, with the probability $2^{-53}$. It is never $1$, since its largest value is $1 - 2^{-53}$.
2. $U$ can be $0$, and then $-\log U$ is infinite. The number $1 - U$ lies in $[2^{-53}, 1]$, so $E = -\log(1 - U)$ is finite and at most $53 \log 2 = 36.7368$.
3. By @thm:rejection-correct a round accepts with the probability $1/M = 0.760173$.
4. Let $S$ be the sign. For a Borel set $B$, independence gives $\mathbb{P}(S \lvert Z \rvert \in B) = \frac12 \mathbb{P}(\lvert Z \rvert \in B) + \frac12 \mathbb{P}(-\lvert Z \rvert \in B)$. With the density $2\varphi$ of $\lvert Z \rvert$ and the evenness of $\varphi$, this is $\int_B \varphi$. A sign that depends on $\lvert Z \rvert$ can break this. With the rule "plus when $\lvert Z \rvert \ge 1$, a fair sign otherwise", $Z$ is never below $-1$, so its law is not even.
:::

::: answer chk:rvgn-uniform

1. Put $h = 2^{-53}$ and $K = 2^{53} = 1/h$. Then $\mathbb{E} U^2 = h^3 \sum_{k < K} k^2 = h^3 (K - 1) K (2K - 1)/6 = (1 - h)(2 - h)/6$. So $\mathbb{E} U^2 - \frac13 = -\frac{h}{2} + \frac{h^2}{6}$. The function $x^2$ has the Lipschitz constant $L = 2$ on $[0, 1]$, so part 2 allows an error up to $h$. The error $\frac{h}{2} - \frac{h^2}{6}$ is below $h$, so it agrees.
2. $c_1 + c_2 a = -5 + 5 = 0$. The points $(u_k, u_{k+1})$ lie on the lines $-5 x_1 + x_2 = j$. In the open square, $-5 < -5 x_1 + x_2 < 1$, so $j \in \{-4, \dots, 0\}$: five lines, as in part 1 of @thm:rvgn-lcg-lattice.
3. $A 0 = 0$, so the state $0$ is fixed and has the period $1$. Since $A$ is invertible, a nonzero state never reaches $0$. The theorem is about the $2^s - 1$ nonzero states.
:::

::: answer chk:rvgn-inverse

1. $F(x) = x^2$ on $[0, 1]$, so $F^{-1}(u) = \sqrt u$.
2. $J = j$ exactly when $j/m \le U < (j + 1)/m$. For a uniform $U$ this interval has the probability $1/m$, for each $j = 0, \dots, m - 1$.
3. We need $80 \cdot 2^{-s} \le 10^{-6}$, that is $2^s \ge 8 \cdot 10^7$. Since $2^{26} = 67\,108\,864$ and $2^{27} = 134\,217\,728$, we need $27$ steps.
:::

::: answer chk:rvgn-rejection

1. $M - \int 0 = M$: every round evaluates $f$, and the mean number of rounds is $M$.
2. No. With $\ell(x) = -\log(1 + x^2)$ we get $\ell''(x) = 2(x^2 - 1)/(1 + x^2)^2$, which is positive for $\lvert x \rvert > 1$. So $\log f$ is not concave.
3. The proof uses $\int_m^x f \le 1$. Without it the bound fails. The function $f = 1$ on $[0, 10]$ and $0$ elsewhere is log-concave with $c = 1$ and $m = 0$, but $f(5) = 1 > e^{1 - 5}$. Its integral is $10$.
:::

::: answer chk:rvgn-ratio

1. For $t > 0$, part 2 with $t h$ in place of $h$ gives the density $t h / \int t h = h / \int h$. Only the region changes, and the law of $V/U$ stays the same.
2. $a = \sup \sqrt{h} = 1$. The function $x e^{-x/2}$ has its largest value at $x = 2$, so $b_+ = 2/e$. For $x < 0$, $h(x) = 0$, and at $x = 0$ the product $x \sqrt{h(x)}$ is $0$, so $b_- = 0$.
3. $V/U = 0$ means $V = 0$. These are the points $(u, 0)$ with $0 < u \le \sqrt{h(0)}$, a segment. It has the area $0$, so the value $0$ has the probability $0$, as it must for a density.
:::

::: answer chk:rvgn-ziggurat

1. The round needs the tail sampler when $I = 0$ and $X \ge r$. This has the probability $\frac18 \int_r^\infty f / v = \frac18 (1 - r f(r)/v)$. With the table, $r f(r) = 2.338372 \cdot 0.064960 = 0.151901$, so the probability is $\frac18 (1 - 0.862215) = 0.137785/8 = 0.017223$.
2. For $X < x_{I-1}$, a decreasing $f$ gives $f(X) > f(x_{I-1}) \ge Y$. So the point $(X, Y)$ lies under the graph, and step 2 of the proof holds. For an $f$ that is not decreasing, the shortcut can accept points above the graph.
3. The density $e^{-x} / \int_r^\infty e^{-x} \, dx = e^{-(x - r)}$ on $(r, \infty)$ is the law of $r + E$ with $E \sim \operatorname{Exp}(1)$. This is the memoryless property of the exponential law.
:::

::: answer chk:rvgn-gamma-vectors

1. For $W \le 0$ the value $X = d W^3$ is not positive, and the gamma density is $0$ there. In the rejection sampler of the proof, the target density of $Z$ is $0$ on $\{ w \le 0 \}$. So such a round always rejects. Also $\log W$ is not defined.
2. $A = \begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$ has $A A^\top = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$. Then $A Z = (Z_1, Z_1)$: a normal value on the diagonal, the law $\mathcal{N}(0, \Sigma)$ with the singular $\Sigma$.
3. Take $X = \Theta \, U^{1/d}$ with $U$ independent of $\Theta$. For a Borel $B \subseteq S^{d-1}$ and $0 < s \le 1$, $\mathbb{P}(\Theta \in B, \, U^{1/d} \le s) = \sigma(B) s^d = \lambda(s \, C(B)) / \lambda(\mathbb{B})$ by @prop:omeas-dilation. These are the values of the uniform law on $\mathbb{B}$ on the sets $s \, C(B)$. As in the proof of @prop:rvgn-sphere, such sets fix the law.
:::

::: answer chk:rvgn-combinatorial

1. $2^{64} = 4^{32} \equiv 1 \pmod 3$, so $t = 1$. A word is kept with the probability $(2^{64} - 1)/2^{64}$. The number of words is geometric with the mean $2^{64}/(2^{64} - 1) = 1 + 5.4 \cdot 10^{-20}$.
2. $1/n$. By @prop:rvgn-reservoir with $t = n - 1$, the slot holds each of the $n$ items with the same probability.
3. The first point is the smaller of two independent uniform points of $[0, 1]$. Its distribution function is $1 - (1 - t)^2$, so its density is $2(1 - t)$ on $[0, 1]$.
:::

::: answer chk:rvgn-next

1. Overlapping triples share coordinates, so they are not independent. The counts are then not multinomial, and the mean and law of $X^2$ from P1 do not apply. Disjoint triples of an ideal generator are independent.
2. The class $\ge 20$ holds the gaps $j \ge 20$, with the probability $\sum_{j \ge 20} p (1 - p)^j = (1 - p)^{20} = 0.9^{20} = 0.121577$.
:::

## Exercises

::: solution exr:rvgn-weibull
Solve $u = 1 - e^{-x^k}$: $F^{-1}(u) = (-\log(1 - u))^{1/k}$. For $u = 0.5$ and $k = 2$ the sample is $\sqrt{\log 2} = 0.832555$.
:::

::: solution exr:rvgn-geometric
Put $X = \lfloor \log U / \log(1 - p) \rfloor$. Both logarithms are at most $0$, and $\log(1 - p) < 0$, so the ratio is at least $0$. Now $X = j$ exactly when $j \le \log U / \log(1 - p) < j + 1$. Multiply by $\log(1 - p) < 0$: this is $(j + 1) \log(1 - p) < \log U \le j \log(1 - p)$, that is $(1 - p)^{j+1} < U \le (1 - p)^j$. For $U$ uniform on $(0, 1]$ this event has the probability $(1 - p)^j - (1 - p)^{j+1} = p (1 - p)^j$.
:::

::: solution exr:rvgn-half-normal-rate
The ratio is $2 \varphi(x) / (\theta e^{-\theta x}) = (2\varphi(0)/\theta) \, e^{\theta x - x^2/2}$. The exponent $\theta x - x^2/2 = \frac{\theta^2}{2} - \frac12 (x - \theta)^2$ is largest at $x = \theta$. So $M(\theta) = 2 \varphi(0) e^{\theta^2/2} / \theta$. The derivative of $\log M(\theta) = \log(2\varphi(0)) + \theta^2/2 - \log \theta$ is $\theta - 1/\theta$. It is negative on $(0, 1)$ and positive on $(1, \infty)$, so $\theta = 1$ gives the least value $M(1) = 2 \varphi(0) \sqrt e = 1.3154892$. The acceptance is $1/M(1) = 0.760173$.
:::

::: solution exr:rvgn-exp-region
By part 1 of @thm:rvgn-ratio-of-uniforms the area is $\frac12 \int_0^\infty e^{-x} \, dx = \frac12$. By part 3 and the answer to @chk:rvgn-ratio, $a = 1$, $b_+ = 2/e$ and $b_- = 0$, so $C_h$ lies in $[0, 1] \times [0, 2/e]$. The acceptance is $\frac12 / (2/e) = e/4 = 0.679570$.
:::

::: solution exr:rvgn-box-muller
Let $Z = (Z_1, Z_2)$, $R = |Z|$ and $\Theta = Z/R$. By @prop:rvgn-sphere, $\Theta$ has the law $\sigma$ on $S^1$ and is independent of $R$. Put $R' = \sqrt{-2 \log U}$ and $\Theta' = (\cos 2\psi V, \sin 2\psi V)$. They are independent. If $R'$ has the law of $R$ and $\Theta'$ has the law $\sigma$, then $(R', \Theta')$ and $(R, \Theta)$ have the same law, and $R' \Theta'$ has the law of $R \Theta = Z$.

The law of $R$. The polar map $(r, \theta) \mapsto (r \cos \theta, r \sin \theta)$ is a $C^1$ diffeomorphism of $(0, \infty) \times (0, 2\psi)$ onto the plane without the ray $[0, \infty) \times \{0\}$, a null set. Its determinant is $r$. By @thm:cvar-change-of-variables and Tonelli,
$$ \mathbb{P}(R \le s) = \int_0^{2\psi} \int_0^s \frac{e^{-r^2/2}}{2\psi} \, r \, dr \, d\theta = 1 - e^{-s^2/2} . $$
Also $\mathbb{P}(R' \le s) = \mathbb{P}(U \ge e^{-s^2/2}) = 1 - e^{-s^2/2}$.

The law of $\Theta'$. For an arc $B = \{ (\cos \theta, \sin \theta) : \alpha < \theta < \beta \}$ with $0 \le \alpha < \beta \le 2\psi$, the cone $C(B)$ is a sector. The same change of variables gives $\lambda(C(B)) = \int_\alpha^\beta \int_0^1 r \, dr \, d\theta = (\beta - \alpha)/2$, and $\lambda(\mathbb{B}) = \psi$. So $\sigma(B) = (\beta - \alpha)/(2\psi) = \mathbb{P}(2\psi V \in (\alpha, \beta))$. The arcs and the empty set are closed under intersection and generate the Borel sets of $S^1$ without the point $(1, 0)$, which has the probability $0$ under both laws. By @prop:salg-sigma-finite-uniqueness the law of $\Theta'$ is $\sigma$.
:::

::: solution exr:rvgn-randu-recurrence
We have $x_{k+1} \equiv a x_k$ and $x_{k+2} \equiv a^2 x_k \pmod{2^{31}}$. By @ex:rvgn-randu, $a^2 \equiv 6a - 9$. So $x_{k+2} \equiv 6 a x_k - 9 x_k \equiv 6 x_{k+1} - 9 x_k$. This says $9 x_k - 6 x_{k+1} + x_{k+2} \equiv 0$, so $c = (9, -6, 1)$, the vector of @ex:rvgn-randu.
:::

::: solution exr:rvgn-taylor-squeeze
Since $e^{-t} \ge 1 - t$, we get $f(x) = 2\varphi(0) e^{-x^2/2} \ge 2\varphi(0)(1 - x^2/2)$. Also $f \ge 0$, so $0 \le s \le f$, and $s$ is continuous, so it is a squeeze. It vanishes for $x \ge \sqrt 2$, and
$$ \int s = 2\varphi(0) \int_0^{\sqrt 2} \Big( 1 - \frac{x^2}{2} \Big) dx = 2\varphi(0) \Big( \sqrt 2 - \frac{\sqrt 2}{3} \Big) = \frac{4 \sqrt 2 \, \varphi(0)}{3} = 0.752253 . $$
By @prop:rvgn-squeeze the mean number of evaluations is $M - \int s = 1.315489 - 0.752253 = 0.563236$. The squeeze of @ex:rvgn-half-normal-squeeze needs $0.3737$. It holds more area, because it follows the envelope $M e^{-y}$ and not the shape of $f$ at $0$.
:::

::: solution exr:rvgn-cauchy-ratio
For $u > 0$, the condition $u \le \sqrt{h(v/u)}$ reads $u^2 \le u^2 / (u^2 + v^2)$, that is $u^2 + v^2 \le 1$. So $C_h$ is the half disc. In polar coordinates, as in @exr:rvgn-box-muller, its area is $\int_{-\psi/2}^{\psi/2} \int_0^1 r \, dr \, d\theta = \psi/2$. Part 1 gives $\frac12 \int (1 + x^2)^{-1} \, dx = \psi/2$, the same value.
:::

::: solution exr:rvgn-beta
The pair $(X, Y)$ has the density $x^{a-1} y^{b-1} e^{-x-y} / (\Gamma(a) \Gamma(b))$ on $(0, \infty)^2$. The map $(s, t) \mapsto (s t, s (1 - t))$ is a $C^1$ diffeomorphism of $(0, \infty) \times (0, 1)$ onto $(0, \infty)^2$, with the inverse $(x, y) \mapsto (x + y, x/(x + y))$. Its determinant is $\det \begin{pmatrix} t & s \\ 1 - t & -s \end{pmatrix} = -s$. By P1, @thm:jd-change-of-variables, the pair $(S, T) = (X + Y, X/(X + Y))$ has the density
$$ \frac{(st)^{a-1} (s(1 - t))^{b-1} e^{-s} s}{\Gamma(a) \Gamma(b)} = \frac{s^{a+b-1} e^{-s}}{\Gamma(a) \Gamma(b)} \cdot t^{a-1} (1 - t)^{b-1} . $$
The density is a product of a function of $s$ and a function of $t$. So $S$ and $T$ are independent, and each has a density proportional to its factor. Thus $S \sim \operatorname{Gamma}(a + b)$ and $T$ has the beta law of @def:beta-law with the parameters $a$ and $b$.
:::

::: solution exr:rvgn-sphere-angles
By @prop:rvgn-sphere, $\Theta = Z/|Z|$, so $\Theta_3^2 = Z_3^2 / (Z_1^2 + Z_2^2 + Z_3^2)$. For $x > 0$, $\mathbb{P}(Z_i^2/2 \le x) = 2 \int_0^{\sqrt{2x}} \varphi$. Its derivative is $2 \varphi(\sqrt{2x}) (2x)^{-1/2} = x^{-1/2} e^{-x} / \sqrt{\psi}$. So $Z_i^2 / 2 \sim \operatorname{Gamma}(\frac12)$, and $\Gamma(\frac12) = \sqrt\psi$. By @exr:rvgn-beta, $(Z_1^2 + Z_2^2)/2 \sim \operatorname{Gamma}(1)$, and then $\Theta_3^2 \sim \operatorname{Beta}(\frac12, 1)$. Its density is $\frac12 t^{-1/2}$ on $(0, 1)$. So for $0 \le y \le 1$,
$$ \mathbb{P}(\lvert \Theta_3 \rvert \le y) = \mathbb{P}(\Theta_3^2 \le y^2) = \int_0^{y^2} \tfrac12 t^{-1/2} \, dt = y . $$
The sign change $Z_3 \mapsto -Z_3$ keeps the law of $Z$, so $\Theta_3$ and $-\Theta_3$ have the same law. Hence $\mathbb{P}(0 < \Theta_3 \le y) = y/2$, and $\Theta_3$ is uniform on $[-1, 1]$.

With a uniform polar angle $\Phi$ on $[0, \psi]$, $\Theta_3 = \cos \Phi$. Then $\lvert \cos \Phi \rvert > 0.9$ exactly when $\Phi < \arccos 0.9$ or $\Phi > \psi - \arccos 0.9$. This has the probability $2 \arccos(0.9)/\psi = 0.287133$, not $0.1$.
:::

::: solution exr:rvgn-reservoir-count
By @prop:rvgn-reservoir with $t = n - 1$, the slots hold a uniform subset of size $k$ of the $n$ items. Of the $\binom{n}{k}$ subsets, $\binom{n-1}{k-1}$ contain $x_t$. So the probability is $\binom{n-1}{k-1} / \binom{n}{k} = k/n$.

For the bounds, $1/s \le \int_{s-1}^{s} dx/x$ and $1/s \ge \int_s^{s+1} dx/x$, since $1/x$ decreases. Sum over $s = k + 1, \dots, n$:
$$ \log \frac{n + 1}{k + 1} \le H_n - H_k \le \log \frac{n}{k} . $$
Multiply by $k$. For $n = 10^6$ and $k = 10$ the bounds are $114.18$ and $115.13$, around the exact value $114.6376$.
:::

::: solution exr:rvgn-three-samplers
Use the functions BoxMuller, NormalRatio and Zig128.Normal of examples/C13/rng, each with its own seed, and count the rounds. Time a loop of $10^6$ values and take the best of five runs. Our times are in the table of @sec:rvgn-opening, and yours depend on the machine.

The method of Box and Muller has no rejection: one pair of uniforms gives two values. For a method with the acceptance $p$, the rounds per value are geometric with the mean $1/p$ and the variance $(1 - p)/p^2$. So the mean of $n$ values has the standard error $\sqrt{1 - p} / (p \sqrt n)$. For the ratio of uniforms, $p = 0.7306$ and $n = 10^6$ give the standard error $0.00071$, and @ex:rvgn-normal-ratio measured $1.36923 \pm 0.00071$ rounds with the seed $51$. For the ziggurat, $p = 1/M = 0.987789$ gives the standard error $0.00011$ for the mean $1.012362$. A measured mean more than three standard errors away points to a fault in the code.
:::

::: solution exr:rvgn-planes-2d
For $d = 2$, part 2 of @thm:rvgn-lcg-lattice gives fewer than $(2m)^{1/2}$ lines. Since $2m = 2^{32} - 2 < 2^{32}$, this is below $2^{16} = 65536$.

For $a = 16807$ the vector $c = (-16807, 1)$ has $c_1 + c_2 a = 0$ and $\lvert c_1 \rvert + \lvert c_2 \rvert = 16808$. Let $c \ne 0$ satisfy the congruence. If $c_2 = 0$, then $m$ divides $c_1 \ne 0$, so $\lvert c_1 \rvert \ge m$. If $\lvert c_2 \rvert \ge 16808$, the sum is at least $16808$. Otherwise $1 \le \lvert c_2 \rvert \le 16807$, and $c_1 = -16807 c_2 + j m$ for an integer $j$. Here $16807 \lvert c_2 \rvert \le 16807^2 = 282\,475\,249 < m/2$. If $j \ne 0$, then $\lvert c_1 \rvert > m/2$. If $j = 0$, then $\lvert c_1 \rvert = 16807 \lvert c_2 \rvert \ge 16807$, and the sum is at least $16808$. So the least value is $16808$.
:::

::: solution exr:rvgn-ppp-disc
Let $N$ have the intensity $\Lambda = \rho \lambda$ on the plane, and take $B = D$, so $\Lambda(D) = \rho \psi$. The count $N(D)$ is $\operatorname{Poisson}(\rho \psi)$. By @prop:ppp-conditional, given $N(D) = n$, the points in $D$ are $n$ independent uniform points of $D$. So the sampler draws $n$ from $\operatorname{Poisson}(\rho \psi)$, for example by the guide table of @sec:rvgn-inverse, and then $n$ independent uniform points of $D$.

For the uniform points, put $R = \sqrt U$ and $\Phi = 2\psi V$. Then $\mathbb{P}(R \le r) = r^2$, so $R$ has the density $2r$ on $(0, 1)$, and $\Phi$ has the density $1/(2\psi)$ on $(0, 2\psi)$. The pair has the density $r/\psi$. The polar map of @exr:rvgn-box-muller has the determinant $r$. By part 2 of @thm:cvar-change-of-variables, the point $(R \cos \Phi, R \sin \Phi)$ has the density $(r/\psi)/r = 1/\psi$ on $D$, off a null set. This is the uniform law on $D$.
:::

::: solution exr:rvgn-ziggurat-unique
Plan: $v$ decreases in $r$; every $x_i$ then increases in $r$; so the function $G(r) = f(x_1) + v/x_1$ decreases; it runs from $+\infty$ to $0$.

Step 1. Let $r < r'$. Since $f > f(r')$ on $[r, r')$,
$$ v(r') - v(r) = r' f(r') - r f(r) - \int_r^{r'} f < r (f(r') - f(r)) < 0 . $$
So $v$ is continuous and strictly decreasing. As $r \to 0$, $v(r) \to \int_0^\infty f > 0$. As $r \to \infty$, $v(r) \to 0$, since $\frac{r}{2} f(r) \le \int_{r/2}^r f \to 0$.

Step 2. Put $x_{N-1} = r$ and $y_{i-1} = f(x_i) + v/x_i$. When $y_{i-1} < 1$, put $x_{i-1} = f^{-1}(y_{i-1})$, a point of $(0, x_i)$. Let $R$ be the set of $r$ where $y_{N-2}, \dots, y_1$ are all below $1$, and put $G(r) = y_0$ on $R$. By induction downward, each $x_i$ is continuous and strictly increasing in $r$: if $x_i$ increases and $v$ decreases, then $y_{i-1}$ decreases, and $f^{-1}$ is decreasing. So each $y_i$ is strictly decreasing, and $G$ is continuous and strictly decreasing on $R$. In particular, $r \in R$ and $r' > r$ give $r' \in R$.

Step 3. As $r \to \infty$, $x_{N-1} \to \infty$, so $y_{N-2} \to 0$ and $x_{N-2} \to \infty$. By induction every $y_i \to 0$. So $r \in R$ for large $r$, and $G(r) \to 0$.

Step 4. For $N = 2$, $R = (0, \infty)$ and $G(r) = f(r) + v(r)/r \to \infty$ as $r \to 0$. For $N \ge 3$, $y_{N-2} = f(r) + v/r \to \infty$ as $r \to 0$, so $R = (r_*, \infty)$ or $[r_*, \infty)$ with $r_* > 0$. At $r_*$ some $y_j \ge 1$: otherwise, by continuity, $R$ would contain points below $r_*$. Let $j$ be the largest such index. From the right, $y_j(r) < 1$ tends to $y_j(r_*)$, so $y_j(r_*) = 1$ and $x_j(r) \to 0$. Then $y_{j-1} = f(x_j) + v/x_j \to \infty$. If $j \ge 2$, this contradicts $y_{j-1} < 1$ on $R$. So $j = 1$, and $G(r) \to \infty$ as $r \downarrow r_*$.

So $G$ is continuous and strictly decreasing on an open half line, from $+\infty$ to $0$. Exactly one $r$ gives $G(r) = 1$, and then $x_0 = f^{-1}(1) = 0$.
:::

::: solution exr:rvgn-lean-uniform
On paper: $\sum_{k=0}^{n-1} k \cdot \frac1n = \frac1n \cdot \frac{(n - 1) n}{2} = \frac{n - 1}{2}$.

In Lean, rewrite with the value of the uniform law at a point of the set, and then with the size of `Finset.range n`. The code was compiled with Lean 4 and Mathlib.

```lean
import Mathlib

open MeasureTheory

example (n : ℕ) {k : ℕ} (hk : k ∈ Finset.range n) :
    Measure.uniformOfFinset (Finset.range n) {k} = (n : ENNReal)⁻¹ := by
  rw [Measure.uniformOfFinset_apply_singleton_of_mem hk, Finset.card_range]
```
:::
