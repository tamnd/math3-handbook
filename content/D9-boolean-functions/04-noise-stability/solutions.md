---
title: Solutions
---

## Check yourself

::: answer chk:nstb-opening

1. The dictator changes its winner exactly when the machine reads the first vote wrongly. This has the probability $\frac{1}{4}$.
2. The parity changes exactly when an odd number of the three votes are read wrongly. With $p = \frac{1}{10}$, the binomial theorem gives $(1 - p + p)^3 - (1 - p - p)^3 = 2 \sum_{j \text{ odd}} \binom{3}{j} p^j (1 - p)^{3 - j}$. So the probability is $\frac{1}{2}(1 - 0.8^3) = 0.244$.
3. A constant has the same value at the true votes and at the read votes. So the probability is $0$.
:::

::: answer chk:nstb-operator

1. By @prop:nstb-noise-operator, $T_\rho (x_1 x_2) = \rho^2 x_1 x_2$. At $\rho = 0$ it is the zero function, the mean of $x_1 x_2$.
2. For $\rho = -1$, @eq:nstb-correlated gives $\Pr[x_i = a, y_i = b] = 0$ for $b = a$. So $y = -x$, and $\operatorname{Stab}_{-1}[f] = \mathbb{E}[f(x) f(-x)]$. If $f(-x) = -f(x)$, this is $-\mathbb{E}[f^2] = -1$.
3. No. Its value at $(1, 1, 1)$ is $0.944$, by @ex:nstb-majority-three. A mean of the values $\pm 1$ lies in $[-1, 1]$, but in general it is not $\pm 1$.
:::

::: answer chk:nstb-majority

1. For $\delta = \frac{1}{2}$ the copy $y$ is a new election, independent of $x$. A balanced rule then gives two independent fair results, and they differ with probability $\frac{1}{2}$. So the limit is $\frac{1}{2}$, as $\frac{1}{\pi} \arccos 0 = \frac{1}{2}$ confirms.
2. $\frac{2}{\pi} \arcsin(-\frac{1}{2}) = \frac{2}{\pi} \cdot (-\frac{\pi}{6}) = -\frac{1}{3}$.
3. For odd $n$, $\mathrm{Maj}_n(-x) = -\mathrm{Maj}_n(x)$. If $|S|$ is even, $\chi_S(-x) = \chi_S(x)$. The substitution $x \mapsto -x$ keeps the uniform law, so $\hat{f}(S) = \mathbb{E}[f(-x) \chi_S(-x)] = -\hat{f}(S)$, and $\hat{f}(S) = 0$.
:::

::: answer chk:nstb-condorcet

1. $x_i = 1$ puts $b$ above $a$, $y_i = -1$ puts $b$ above $c$, and $z_i = 1$ puts $a$ above $c$. So the ranking is $b > a > c$.
2. $\operatorname{Stab}_{-1/3}[\chi_{[3]}] = (-\frac{1}{3})^3 = -\frac{1}{27}$, so @eq:nstb-kalai gives $\frac{3}{4} + \frac{1}{36} = \frac{7}{9}$.
3. Of the three rankings with $a$ above $b$, only $a > b > c$ also has $b$ above $c$. So if a voter puts $a$ above $b$, the statement "$b$ beats $c$" is true for this voter with probability $\frac{1}{3}$ only. The two pair votes agree less often than they differ.
:::

::: answer chk:nstb-arrow

1. They respect unanimous votes, but the profile of @ex:nstb-three-voters gives a circle. So the condition that every profile gives a rational result fails.
2. A rule on one bit that respects unanimous votes has $f(-1) = -1$ and $f(1) = 1$, so $f = x_1$. The only triple is $f = g = h = x_1$, and it gives a rational result.
3. Each triple $(x_i, -x_i, 1)$ is not all equal, so it is the triple of one ranking. Each voter can choose any ranking, so these $n$ rankings make a profile.
:::

::: answer chk:nstb-robust

1. $W^1[\mathrm{Maj}_3] = \frac{3}{4}$, so the bound is $\frac{7}{9} + \frac{1}{6} = \frac{17}{18}$. This is the exact value. The weight of $\mathrm{Maj}_3$ outside level 1 is at level 3, where $(-\frac{1}{3})^3 = -\frac{1}{27}$ makes the inequality of the proof an equality.
2. With $\varepsilon = \frac{1}{100}$, $W^1[f] \ge 1 - \frac{9}{200} = 0.955$.
3. Part 3 compares $f$ with $\operatorname{sgn} \ell$. The halfspace $\operatorname{sgn} \ell$ can have its weights spread over many voters, as in the majority. The fact that a Boolean function with $W^1$ near $1$ is close to a dictator needs the theorem of Friedgut, Kalai and Naor of Chapter 6.
:::

::: answer chk:nstb-peres

1. No. Suppose $x_1 x_2 = \operatorname{sgn}(a_0 + a_1 x_1 + a_2 x_2)$ with a sum that is never $0$. The points $(1, 1)$ and $(-1, -1)$ give $a_0 + a_1 + a_2 > 0$ and $a_0 - a_1 - a_2 > 0$, so $a_0 > 0$. The points $(1, -1)$ and $(-1, 1)$ give $a_0 + a_1 - a_2 < 0$ and $a_0 - a_1 + a_2 < 0$, so $a_0 < 0$.
2. $m = 4$, so $\operatorname{NS}_{1/4}[f] \le \frac{1}{2}$ for every halfspace. The second bound gives only $\sqrt{3/8} \approx 0.612$.
3. Without the signs, $x_i = w_{\pi(i)}$, and all bits of one group are equal. Then $x$ is not uniform, and $(x, x')$ is not a correlated pair.
:::

::: answer chk:nstb-sequences

1. Yes. $\operatorname{NS}_\delta[-x_1] = \delta$ for every $m$, by @exr:nstb-dictator, and $\delta \to 0$.
2. Each term $\rho^k W^k[f_m]$ is a product of two numbers that are at least $0$.
3. $\operatorname{Var}[f_m] = W^{[1, k]}[f_m] + W^{> k}[f_m]$ for each $k$. Let $\varepsilon > 0$, and take $k$ from part 2 of @prop:nstb-sensitive. By part 1, $W^{[1, k]}[f_m] \to 0$. So $\limsup_m \operatorname{Var}[f_m] \le \varepsilon$ for each $\varepsilon$.
:::

## Exercises

::: solution exr:nstb-and-two
By @ex:wcub-and-two, $\mathrm{AND}_2 = \frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 - \frac{1}{2} x_1 x_2$. By @eq:nstb-noise-operator and @eq:nstb-stability,
$$ \begin{aligned} T_\rho \mathrm{AND}_2 &= \frac{1}{2} + \frac{\rho}{2}(x_1 + x_2) - \frac{\rho^2}{2} x_1 x_2 , \\ \operatorname{Stab}_\rho[\mathrm{AND}_2] &= \frac{(1 + \rho)^2}{4} . \end{aligned} $$
At $x = (-1, -1)$ the formula gives $\frac{1}{2} - \rho - \frac{\rho^2}{2}$. Directly: the copy $y$ is $(-1, -1)$ with probability $(\frac{1 + \rho}{2})^2$, and then $\mathrm{AND}_2(y) = -1$. Otherwise $\mathrm{AND}_2(y) = 1$. So $T_\rho \mathrm{AND}_2(x) = 1 - 2 (\frac{1 + \rho}{2})^2 = \frac{1}{2} - \rho - \frac{\rho^2}{2}$. At $\rho = \frac{1}{2}$, $\operatorname{Stab}_{1/2}[\mathrm{AND}_2] = \frac{9}{16}$ and $T_{1/2} \mathrm{AND}_2(-1, -1) = -\frac{1}{8}$.

With $\rho = 1 - 2\delta$, $\frac{1 + \rho}{2} = 1 - \delta$. So @eq:nstb-sensitivity gives $\operatorname{NS}_\delta[\mathrm{AND}_2] = \frac{1}{2} - \frac{1}{2}(1 - \delta)^2 = \delta - \frac{\delta^2}{2}$. At $\delta = \frac{1}{10}$ this is $\frac{19}{200} = 0.095$.
:::

::: solution exr:nstb-parity
The only coefficient of $\chi_S$ is $1$ at $S$, so @eq:nstb-stability gives $\rho^k$. Directly, $\chi_S(x) \chi_S(y) = \prod_{i \in S} x_i y_i$. The factors are independent, and each has the mean $\rho$, by the remark after @def:nstb-correlated. So the mean is $\rho^k$. By @eq:nstb-sensitivity, $\operatorname{NS}_\delta[\chi_S] = \frac{1}{2}(1 - (1 - 2\delta)^k)$. For $k = 0$ this is $0$. For $k \ge 1$ it is $\frac{1}{2}$ exactly when $(1 - 2\delta)^k = 0$, that is, when $\delta = \frac{1}{2}$.
:::

::: solution exr:nstb-dictator
$x_i \ne y_i$ exactly when the noise changes the coordinate $i$, so $\operatorname{NS}_\delta[x_i] = \delta$. By @eq:nstb-sensitivity, the dictator has all its weight at level 1, and $\frac{1}{2}(1 - (1 - 2\delta)) = \delta$. For every Boolean $f$, $-f(x) \ne -f(y)$ exactly when $f(x) \ne f(y)$, so the two probabilities are equal.
:::

::: solution exr:nstb-mean
By @eq:nstb-noise-operator the coefficient of $T_\rho f$ at $\emptyset$ is $\rho^0 \hat{f}(\emptyset) = \hat{f}(\emptyset)$, and this coefficient is the mean. Without Fourier coefficients: $\mathbb{E}[T_\rho f(x)] = \mathbb{E}[\mathbb{E}[f(y) \mid x]] = \mathbb{E}[f(y)]$, and $y$ is uniform, so this is $\mathbb{E}[f]$. If $f = c$ is constant, then $T_\rho f(x) = \mathbb{E}[c] = c$ for each $x$.
:::

::: solution exr:nstb-rankings
Voter $i$ has $x_i = -1$ when $a$ is above $b$, which holds for voters 1 and 4. So $x = (-1, 1, 1, -1, 1)$. In the same way $y = (-1, -1, 1, 1, -1)$, since voters 1, 2 and 5 put $b$ above $c$, and $z = (1, 1, -1, 1, -1)$, since voters 3 and 5 put $c$ above $a$. The majority gives $\mathrm{Maj}_5(x) = 1$, $\mathrm{Maj}_5(y) = -1$ and $\mathrm{Maj}_5(z) = 1$. So society puts $b$ above $a$, $b$ above $c$, and $a$ above $c$. The result is rational: it is the ranking $b > a > c$ of voter 2. A program confirms the three vectors and the three results.
:::

::: solution exr:nstb-increasing
By @eq:nstb-stability, $\operatorname{Stab}_\rho[f] = \sum_k \rho^k W^k[f]$ with $W^k[f] \ge 0$. Each map $\rho \mapsto \rho^k$ is increasing on $[0, 1]$, so the sum is increasing there. On $[-1, 1]$ the parity $x_1 x_2$ has $\operatorname{Stab}_\rho = \rho^2$, which decreases on $[-1, 0]$. For Boolean $f$, $\operatorname{NS}_\delta[f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_{1 - 2\delta}[f]$. As $\delta$ grows in $[0, \frac{1}{2}]$, $1 - 2\delta$ falls in $[0, 1]$, so the stability does not grow, and $\operatorname{NS}_\delta[f]$ does not fall.
:::

::: solution exr:nstb-tribes
Let $p = \frac{1}{8}$ and $s = 5$. Then $P = (\frac{7}{8})^5 = \frac{16807}{32768}$ and $\mathbb{E}[f] = 2P - 1 = \frac{423}{16384} \approx 0.02582$. At $\rho = \frac{1}{2}$, $q = (\frac{3}{8})^3 = \frac{27}{512}$ and $A = (1 - 2p + q)^5 = (\frac{411}{512})^5$. Count by the cases of the two values: $\Pr[f(x) \ne f(y)] = 2(P - A)$, so $\operatorname{Stab}_{1/2}[f] = 1 - 4P + 4A$. Both methods give
$$ \operatorname{Stab}_{1/2}[\mathrm{Tribes}_{3, 5}] = \frac{2477313229291}{8796093022208} \approx 0.28164 , $$
where the denominator is $2^{43}$. The covariance is $\operatorname{Stab}_{1/2}[f] - \mathbb{E}[f]^2 \approx 0.28097$. The bound is $4 s (q - p^2) = 20 \cdot \frac{19}{512} = \frac{95}{128} \approx 0.74219$, so it holds with a large margin. The test `TestExercises` in `examples/D9/noise` checks these numbers.
:::

::: solution exr:nstb-influence-bound
Since $0 \le \delta \le 1$, the number $t = -2\delta$ has $t \ge -2$ and $1 + t \ge -1$. Bernoulli's inequality $(1 + t)^k \ge 1 + k t$ for $1 + t \ge -1$ and $k \ge 0$ gives $1 - (1 - 2\delta)^k \le 2 k \delta$. By @eq:nstb-sensitivity and @prop:infl-fourier,
$$ \operatorname{NS}_\delta[f] \le \frac{1}{2} \sum_k 2 k \delta \, W^k[f] = \delta \, \mathbf{I}[f] . $$
For $k \ge 2$ and $\delta > 0$ the inequality $(1 - 2\delta)^k > 1 - 2k\delta$ is strict. For $k = 0$ and $k = 1$ it is an equality. So equality holds exactly when $W^k[f] = 0$ for all $k \ge 2$, that is, when $f = a_0 + \sum_i a_i x_i$. As in the proof of @lem:nstb-degree-one, $f(x) - f(x^{\oplus i}) = 2 a_i x_i$ gives $a_i \in \{-1, 0, 1\}$ for $i \ge 1$, and $\sum_{j \ge 0} a_j^2 = 1$ by Parseval's identity. If some $a_i$ with $i \ge 1$ is $\pm 1$, all other $a_j$ are $0$, and $f = \pm x_i$. Otherwise $a_0^2 = 1$, and $f$ is the constant $1$ or $-1$.

For $\mathrm{Maj}_9$ a program gives $\mathbf{I}[\mathrm{Maj}_9] = \frac{315}{128}$, so the bound is $0.24609$. The true value is $0.17590$, from @sec:nstb-opening.
:::

::: solution exr:nstb-contraction
Fix $x$, and let $y$ be a $\rho$-correlated copy of $x$. The function $t \mapsto |t|^p$ is convex for $p \ge 1$. By @thm:jensen, applied to the finite law of $y$,
$$ |T_\rho f(x)|^p = \big| \mathbb{E}[f(y)] \big|^p \le \mathbb{E}\big[ |f(y)|^p \big] . $$
Now take the mean over a uniform $x$. The right side becomes $\mathbb{E}[|f(y)|^p]$ for a $\rho$-correlated pair, and $y$ is uniform, so it is $\lVert f \rVert_p^p$. So $\lVert T_\rho f \rVert_p^p \le \lVert f \rVert_p^p$. For $p = \infty$, $|T_\rho f(x)| \le \mathbb{E}[|f(y)|] \le \max |f|$.
:::

::: solution exr:nstb-dictator-rational

1. The result is $(x_1, y_1, z_1)$, the triple of voter 1. A ranking is never a circle, so the result is always the ranking of voter 1.
2. Every profile gives the result $(1, 1, 1)$: society puts $b$ above $a$, $c$ above $b$ and $a$ above $c$. This is a circle, so $\Pr[\text{rational}] = 0$. The formula agrees: $\operatorname{Stab}_{-1/3}[1] = 1$, and $\frac{3}{4} - \frac{3}{4} = 0$.
3. By @exr:nstb-and-two, $\operatorname{Stab}_{-1/3}[\mathrm{AND}_2] = \frac{1}{4} (\frac{2}{3})^2 = \frac{1}{9}$. So $\Pr[\text{rational}] = \frac{3}{4} - \frac{1}{12} = \frac{2}{3}$. A program counts $24$ rational results among the $36$ profiles.
4. In part 2 both conditions fail. The constant $1$ does not respect unanimous votes, since its value at $-\mathbf{1}$ is $1$, and every profile gives a circle. The function $\mathrm{AND}_2$ respects them, since $\mathrm{AND}_2(-1, -1) = -1$ and $\mathrm{AND}_2(1, 1) = 1$. So in part 3 only the condition that every profile gives a rational result fails.
:::

::: solution exr:nstb-culture

1. The ranking $a > b > c$ gives the triple $(-1, -1, 1)$, and $c > b > a$ gives $(1, 1, -1)$. So every profile of this kind has $y = x$ and $z = -x$. For an odd $f$ the result is $(f(x), f(x), -f(x))$, which is not all equal.
2. The three rankings give the triples $(-1, -1, 1)$, $(1, -1, -1)$ and $(-1, 1, -1)$. So $x_i = -1$ with probability $\frac{2}{3}$, and $x_i$ is not uniform. The products $x_i y_i$ are $1$, $-1$ and $-1$, so $\mathbb{E}[x_i y_i] = -\frac{1}{3}$.
3. Each triple has exactly one entry $1$, so the three pair votes of three voters have three entries $1$ in total. Three results $1$ need two entries $1$ in each of $x$, $y$ and $z$, which is six. So the only circle is $\mathrm{Maj}_3 = -1$ for all three pairs. Then each of $x$, $y$, $z$ has at most one entry $1$, so exactly one. The map that sends each voter to the vector with its entry $1$ is then a bijection. This happens for $3! = 6$ of the $27$ profiles, with probability $\frac{2}{9}$. A program confirms the count. Under impartial culture the probability is $\frac{1}{18}$. @thm:nstb-kalai does not apply: here $x$ is not uniform, so $(x, y)$ is not a correlated pair in the sense of @def:nstb-correlated, and @eq:nstb-stability does not give $\mathbb{E}[f(x) f(y)]$.
:::

::: solution exr:nstb-recursive

1. By @ex:nstb-recursive, $t_h = \varphi(t_{h-1})$ with $t_0 = \rho$, and $0 < t_h \le \rho$. For $0 < t \le \rho$, $\varphi(t) = t \cdot \frac{3 + t^2}{4} \le t \cdot \frac{3 + \rho^2}{4}$. By induction, $t_h \le \rho (\frac{3 + \rho^2}{4})^h$. The factor $\frac{3 + \rho^2}{4}$ is less than $1$, so $t_h \to 0$ and $\operatorname{NS}_\delta[R_h] = \frac{1}{2}(1 - t_h) \to \frac{1}{2}$, with $\rho = 1 - 2\delta$.
2. A program iterates $\varphi$ from $0.8$. It gives $\operatorname{NS}_{0.1}[R_7] \approx 0.39078$ and $\operatorname{NS}_{0.1}[R_8] \approx 0.41678$. So $h = 8$, with $3^8 = 6561$ bits.
3. For $\delta = \frac{1}{2}$, $\rho = 0$ and $\operatorname{NS}_\delta[R_h] = \frac{1}{2}$ for all $h$. For $\frac{1}{2} < \delta < 1$, $\rho \in (-1, 0)$. Since $\varphi$ is odd, $t_h = -\varphi^h(|\rho|)$, which tends to $0$ by part 1. So $\operatorname{NS}_\delta[R_h] \to \frac{1}{2}$ again, from above.
:::

::: solution exr:nstb-polynomial
By @eq:nstb-noise-operator, $T_\rho f(x) = \sum_k \rho^k \sum_{|S| = k} \hat{f}(S) \chi_S(x) = \sum_{k=0}^{n} \rho^k f^{=k}(x)$, a polynomial of degree at most $n$.

Without the proposition: given $x$, the coordinates of the copy are independent, and $y_i = x_i$ with probability $\frac{1 + \rho}{2}$. In both cases the probability of $y_i$ is $\frac{1 + \rho x_i y_i}{2}$. So $\Pr[y \mid x] = \prod_i \frac{1 + \rho x_i y_i}{2}$, which gives the formula. Expand the product:
$$ \prod_{i=1}^{n} \frac{1 + \rho x_i y_i}{2} = 2^{-n} \sum_{S \subseteq [n]} \rho^{|S|} \chi_S(x) \chi_S(y) . $$
So $T_\rho f(x) = \sum_S \rho^{|S|} \chi_S(x) \, 2^{-n} \sum_y f(y) \chi_S(y) = \sum_S \rho^{|S|} \hat{f}(S) \chi_S(x)$. This is a second proof of @eq:nstb-noise-operator. Last, $\operatorname{Stab}_\rho[f] = \sum_k W^k[f] \rho^k$ is a polynomial, and a polynomial on $[-1, 1]$ determines its coefficients, so it determines each $W^k[f]$.
:::

::: solution exr:nstb-derivative

1. The derivative of $\sum_k \rho^k W^k[f]$ at $\rho = 1$ is $\sum_k k \, W^k[f]$, and this is $\mathbf{I}[f]$ by @prop:infl-fourier. For $\mathrm{Maj}_3$, $\operatorname{Stab}_\rho = \frac{3}{4} \rho + \frac{1}{4} \rho^3$ has the derivative $\frac{3}{4} + \frac{3}{4} = \frac{3}{2}$ at $1$, and $\mathbf{I}[\mathrm{Maj}_3] = \frac{3}{2}$.
2. $\operatorname{NS}_\delta[f] = \frac{1}{2}(1 - S(1 - 2\delta))$ with the polynomial $S(\rho) = \operatorname{Stab}_\rho[f]$ and $S(1) = 1$. By Taylor's formula, $S(1 - 2\delta) = 1 - 2\delta S'(1) + O(\delta^2)$. So $\operatorname{NS}_\delta[f] = \delta \, \mathbf{I}[f] + O(\delta^2)$.
3. Let $N$ be the number of coordinates that the noise changes. Given $N = 1$ and the changed coordinate $i$, $y = x^{\oplus i}$ with a uniform $x$. So $\Pr[N = 1, \text{only } i \text{ changes}, f(x) \ne f(y)] = \delta (1 - \delta)^{n-1} \operatorname{Inf}_i[f]$ by @def:infl-influence. Sum over $i$: this part of $\operatorname{NS}_\delta[f]$ is $\delta (1 - \delta)^{n-1} \mathbf{I}[f]$. The rest is at most $\Pr[N \ge 2] \le \binom{n}{2} \delta^2$, by a union bound over the pairs of coordinates. Since $1 \ge (1 - \delta)^{n-1} \ge 1 - (n - 1)\delta$ and $\mathbf{I}[f] \le n$, the difference between $\operatorname{NS}_\delta[f]$ and $\delta \, \mathbf{I}[f]$ is at most $n(n - 1)\delta^2 + \binom{n}{2}\delta^2$.
:::

::: solution exr:nstb-odd-negative

1. An odd $f$ has $\hat{f}(S) = 0$ for $|S|$ even, as in Step 2 of the proof of @thm:nstb-arrow. So only odd $k$ appear in @eq:nstb-stability, and $\rho^k = -(-\rho)^k$ for odd $k$.
2. An odd Boolean $f$ has the mean $0$. By part 3 of @prop:nstb-stability with $-\rho \in (0, 1)$, $\operatorname{Stab}_{-\rho}[f] \le -\rho$, with equality only for $\pm x_i$. Part 1 gives $\operatorname{Stab}_\rho[f] \ge \rho$, with the same case of equality.
3. For $k \ne 1$, $\rho^k > \rho$: for $k = 0$ the left side is $1$, for even $k \ge 2$ it is positive, and for odd $k \ge 3$ it is negative with $|\rho|^k < |\rho|$. So $\operatorname{Stab}_\rho[f] = \sum_k \rho^k W^k[f] \ge \rho \sum_k W^k[f] = \rho$, with equality only if $W^k[f] = 0$ for all $k \ne 1$. Then $W^1[f] = 1$, and @lem:nstb-degree-one gives $f = \pm x_i$.
4. At $\rho = -1$, $\operatorname{Stab}_{-1}[f] = \mathbb{E}[f(x) f(-x)] \ge -1$, and every odd Boolean $f$ gives $-1$, by @chk:nstb-operator. So the minimum no longer singles out the dictators: $\mathrm{Maj}_3$ attains it too.
5. If every profile gives a rational result and $f = g = h$, then @eq:nstb-kalai gives $\operatorname{Stab}_{-1/3}[f] = -\frac{1}{3}$. Part 3 with $\rho = -\frac{1}{3}$ gives $f = \pm x_i$, and unanimous votes exclude $-x_i$. Step 1 is still needed to show that $f = g = h$, since @thm:nstb-kalai is a statement about one rule for all three pairs.
:::

::: solution exr:nstb-three-rules

1. As in the proof of @thm:nstb-kalai, $\Pr[\text{rational}] = \frac{3}{4} - \frac{1}{4}(\mathbb{E}[f(x) g(y)] + \mathbb{E}[g(y) h(z)] + \mathbb{E}[h(z) f(x)])$. The pairs $(x, y)$, $(y, z)$ and $(z, x)$ are $(-\frac{1}{3})$-correlated pairs, by that proof. Part 1 of @prop:nstb-stability gives $\mathbb{E}[f(x) g(y)] = \sum_S (-\frac{1}{3})^{|S|} \hat{f}(S) \hat{g}(S)$, and the same for the two other means.
2. Only $S = \{1\}$ contributes, and only to $\hat{f}\hat{g}$, with $(-\frac{1}{3}) \cdot 1$. So $\Pr[\text{rational}] = \frac{3}{4} + \frac{1}{12} = \frac{5}{6}$. Count: the result $(x_1, y_1, z_2)$ is a circle when $x_1 = y_1$ and $z_2 = x_1$. Voter 1 has $x_1 = y_1$ for $2$ of the $6$ rankings, and voter 2 then needs $z_2 = x_1$, for $3$ of the $6$ rankings. So $6$ of the $36$ profiles give a circle and $30$ are rational. A program confirms the count.
3. The three functions have no common set $S$ with nonzero coefficients, so every product vanishes and $\Pr[\text{rational}] = \frac{3}{4}$. Without coefficients: the result $(x_1, y_2, z_3)$ comes from three different voters, so its entries are independent and uniform. They are all equal with probability $\frac{2}{8} = \frac{1}{4}$.
:::

::: solution exr:nstb-decisive-arrow
We use only that each rule $f_{uw}$ depends on the votes on $\{u, w\}$ only, that it respects unanimous votes, and that the result is always a ranking.

*Step 1.* Suppose that every voter puts $b$ at the top or at the bottom, but society has $a$ above $b$ and $b$ above $c$ for some $a$ and $c$. Change each ranking: move $c$ to the place directly above $a$, and leave $b$ where it is. Since $b$ is at an end of each ranking, no voter changes the order of $a$ and $b$ or of $b$ and $c$. So the votes on these two pairs do not change, and society still has $a$ above $b$ and $b$ above $c$. The result is a ranking, so society has $a$ above $c$. But now every voter puts $c$ above $a$, and unanimous votes give $c$ above $a$. This contradiction proves Step 1.

*Step 2.* Let $P_j$ be the profile in which voters $1, \dots, j$ have moved $b$ to the top, for $j = 0, 1, \dots, n$. In $P_0$ every voter puts $b$ at the bottom, so by unanimous votes society puts $b$ below every other candidate. In $P_n$ society puts $b$ at the top in the same way. By Step 1 society puts $b$ at the top or at the bottom in each $P_j$. Let $i$ be the least $j$ for which it is the top. Then $i \ge 1$, $b$ is at the bottom for society in $P_{i-1}$, and at the top in $P_i$.

*Step 3.* Let $a$ and $c$ differ from $b$, and take a profile $Q$ in which voter $i$ puts $a$ above $c$. Change $Q$ into $Q'$: voters $j < i$ move $b$ to the top, voters $j > i$ move $b$ to the bottom, and voter $i$ moves $b$ to the place directly below $a$, so that $a > b > c$ for voter $i$. The order of $a$ and $c$ does not change for any voter. In $Q'$ the votes on $\{a, b\}$ are those of $P_{i-1}$: voters before $i$ put $b$ above $a$, and voter $i$ and the voters after $i$ put $a$ above $b$. In $P_{i-1}$ society has $b$ at the bottom, so it puts $a$ above $b$, and so it does in $Q'$. The votes on $\{b, c\}$ in $Q'$ are those of $P_i$, and there society has $b$ at the top. So society has $b$ above $c$ in $Q'$. The result is a ranking, so society puts $a$ above $c$ in $Q'$, and hence in $Q$, since the votes on $\{a, c\}$ are the same. Exchange $a$ and $c$: if voter $i$ puts $c$ above $a$, so does society. So $f_{ac} = x_i$, in the convention of @cor:nstb-arrow-many.

*Step 4.* Let $a \ne b$, and take a third candidate $c$, which exists since $m \ge 3$. Steps 2 and 3 for $c$ in place of $b$ give a voter $j$ with $f_{uw} = x_j$ for every pair $\{u, w\}$ without $c$. The pair $\{a, b\}$ has no $c$, so $f_{ab} = x_j$. In $P_{i-1}$ and $P_i$ society puts $a$ above $b$ and $b$ above $a$, and the votes on $\{a, b\}$ differ only for voter $i$. A rule $x_j$ with $j \ne i$ would give the same result for both. So $j = i$, and $f_{ab} = x_i$. Together with Step 3, every pair is decided by voter $i$.
:::

::: solution exr:nstb-lean-one-bit
After the definition is unfolded, the left side is a sum of four terms in `f b`, `f (!b)` and `f (!!b)`. The lemma `Bool.not_not` turns `!!b` into `b`. Then both sides are linear in `f b` and `f (!b)`, with the coefficients $\frac{1 + \rho\sigma}{2}$ and $\frac{1 - \rho\sigma}{2}$, and `ring` closes the goal.

```lean
import Mathlib.Tactic

noncomputable def T (ρ : ℝ) (f : Bool → ℝ) (b : Bool) : ℝ := (1 + ρ) / 2 * f b + (1 - ρ) / 2 * f (!b)

theorem T_comp (ρ σ : ℝ) (f : Bool → ℝ) (b : Bool) : T ρ (T σ f) b = T (ρ * σ) f b := by
  simp only [T, Bool.not_not]
  ring
```
:::
