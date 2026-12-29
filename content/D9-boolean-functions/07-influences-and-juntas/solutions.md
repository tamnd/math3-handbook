---
title: Solutions
---

## Check yourself

::: answer chk:kkln-opening

1. The influence is about $0.000978$. Divided by $1/n = 0.000141$ it gives about $6.9$, and divided by $\ln n / n \approx 0.00125$ it gives about $0.78$.
2. The bit $5$ changes $f$ exactly when the bits $4, 6, 7, \dots, n$ are all $-1$. These are $n - 4$ bits, so the probability is $2^{4 - n}$. The bit $5$ itself is not fixed, since both of its values occur in the pair $x$, $x^{\oplus 5}$.
3. A fair rule has $\operatorname{Var}(f) = 1$. The inequality of Poincaré gives $\operatorname{MaxInf}[f] \ge 1/100 = 0.01$. The other bound gives $\ln 100 / (100 \ln 81) \approx 0.0104795$. This is a little larger, since $\ln 100 > \ln 81$.
:::

::: answer chk:kkln-kkl

1. For $x_1 x_2$, $\operatorname{Var}(f) = 1$ and $\mathbf{I}[f] = 2$, so $I' = 2$ and the bound is $\frac{9}{4} \cdot 9^{-2} = \frac{1}{36} \approx 0.0278$. The true largest influence is $1$.
2. From case 2. There $1 \le I' < a \ln n$ with $a = 1/\ln 81$, so $\ln n > \ln 81$. For $n \le 81$ only case 1 can occur.
3. Here $D_1 f = \frac{1}{2}$ at each point, so $\operatorname{Inf}_1[f] = \frac{1}{4}$. The left side of @eq:kkln-derivative is $\hat{f}(\{1\})^2 = \frac{1}{4}$, and the right side is $(\frac{1}{4})^{3/2} = \frac{1}{8}$. The proof fails at the step $|g|^{4/3} = g^2$, since $g$ has the value $\frac{1}{2}$.
4. With $\operatorname{Var}(f) = 1$, $\mathbf{I}[f] \ge \ln(10^6)/\ln 81 \approx 3.1439$.
:::

::: answer chk:kkln-talagrand

1. Here $\hat{f}(\{1\}) = \hat{f}(\{2\}) = 1$, so $\operatorname{Var}(f) = 2$. Each $D_i f$ is the constant $1$, so $\lVert D_i f \rVert_2 = \lVert D_i f \rVert_1 = 1$ and the logarithm is $0$. The right side is $2 + 2 = 4$. The finer claim reads $1 \le 2$ for each coordinate.
2. At $\rho = 0$ we get $p = 1$ and $\theta = 1$, and at $\rho = 1$ we get $p = 2$ and $\theta = 0$. In both cases one of the exponents of Hölder's inequality is not finite. The integrand is bounded on $[0, 1]$, so two points do not change the integral.
3. The right side is $n \cdot 4 \delta / \ln(e^2/\delta) = 4 \mathbf{I}[f] / \ln(e^2/\delta)$. So $\mathbf{I}[f] \ge \frac{1}{4} \operatorname{Var}(f) \ln(e^2/\delta)$, which is large when $\delta$ is small.
:::

::: answer chk:kkln-noise

1. For $f = x_1$, $W^{[1, 1]}[f] = 1$, and $\operatorname{Inf}_1[f] = 1$. With $k = 1$ the factor $\rho^{2 - 2k}$ is $1$, and the right side is $1^{2/(1 + \rho^2)} = 1$. So the first line is an equality for each $\rho$.
2. The bound of the proof is $u^{1 - k} n_m^{(u - a)/(1 + u)}$, and it tends to $0$ only when $n_m \to \infty$. Without this the claim fails: the constant sequence $f_m = x_1$ on $n_m = 1$ bit has $\sum_i \operatorname{Inf}_i^2 = 1 = n_m^{-a}$ for each $a$, and it is not noise sensitive.
3. No. Each $\mathrm{Maj}_n$ is increasing, and all its $n$ influences are equal, so $\sum_i \operatorname{Inf}_i^2 = \mathbf{I}[\mathrm{Maj}_n]^2/n$. By part 3 of @thm:infl-majority, $\mathbf{I}[\mathrm{Maj}_n]^2 / (2n/\pi) \to 1$, so the sum tends to $2/\pi$ and not to $0$. Part 2 of @prop:kkln-noise applies.
:::

::: answer chk:kkln-juntas

1. No. A $2$-junta has a coordinate with influence $0$, and all three influences of $\mathrm{Maj}_3$ are $\frac{1}{2}$. For $J = \{1\}$, $h = \frac{1}{2} x_1$ and $g = x_1$. It differs from $f$ when $x_2 = x_3 = -x_1$, so the distance is $\frac{1}{4}$. By symmetry each $x_i$ gives $\frac{1}{4}$, and each constant gives $\frac{1}{2}$.
2. Fix the coordinates in $J$. Then $g'$ is a constant, and the mean of $f g'$ over the coordinates in $\bar{J}$ is $g'$ times the mean of $f$, which is $g' h$. Take the mean over $J$ as well, by @prop:wcub-averaging.
3. For $J = \emptyset$, $h$ is the constant $\mathbb{E}[f]$, $g$ is the constant $\operatorname{sgn} \mathbb{E}[f]$, and the distance is $\frac{1}{2} - \frac{1}{2} |\mathbb{E}[f]|$. Here $W = \operatorname{Var}(f) = 1 - \mathbb{E}[f]^2$, so $\frac{1}{2}(1 - \sqrt{1 - W}) = \frac{1}{2}(1 - |\mathbb{E}[f]|)$. The middle inequality of @eq:kkln-best-junta is an equality.
:::

::: answer chk:kkln-friedgut

1. Such a set appears in the sums of both coordinates outside $J$. It is counted twice, and that only makes the upper bound larger. Each set $S \not\subseteq J$ appears at least once, and that is all the proof needs.
2. Here $I/\varepsilon = 2$, so $k = 1$, $\tau = \frac{1}{4} \cdot 9^0 / 1 = \frac{1}{4}$, and $|J| \le 1 \cdot 9^0 / \frac{1}{4} = 4$. So $f$ is $\frac{1}{2}$-close to a function of at most $4$ bits.
3. Steps 1 and 2 bound the weight outside $J$ by $2 \varepsilon$. The upper bound of @eq:kkln-best-junta turns a weight $W$ into a distance at most $\frac{1}{2} W$, so the distance is at most $\varepsilon$. A bound $\operatorname{dist} \le W$ would give only $2 \varepsilon$.
:::

::: answer chk:kkln-sharp

1. It drops the bits $13$, $14$ and $15$, which form the last tribe. It is wrong when this tribe is all $-1$ and no other tribe is, with the probability $\frac{1}{8} (\frac{7}{8})^4 = 2401/32768$. If it also sees $x_{13}$, or $x_{13}$ and $x_{14}$, then in the worst case it knows that the seen bits of the tribe are $-1$. If both $x_{13}$ and $x_{14}$ are $-1$, the value of $f$ is $-1$ or $1$ with probability $\frac{1}{2}$ each, a tie. If fewer bits are $-1$, the value $1$ is more likely. So the best choice and the distance stay the same until all $15$ bits are seen.
2. If some other tribe is all $-1$, then $f = -1$ for both values of $x_{b_T}$. Then the flip of $x_{b_T}$ does not change $f$, and the pairing gives no error.
3. With $k = 1$, $\tau = \varepsilon^2 / I^2$, and $f$ is $\varepsilon$-close to a junta of at most $I^3 / \varepsilon^2$ bits. @thm:hypc-fkn needs $W^1[f] \ge 1 - \varepsilon$, which also makes $\hat{f}(\emptyset)^2 \le \varepsilon$. It gives one bit and the distance $14 \varepsilon$. @prop:kkln-tail allows weight at level $0$, as for a function that is near a constant, and it gives more bits but the distance $\varepsilon$.
:::

::: answer chk:kkln-known

1. By @eq:dsen-mean-sensitivity, $\mathbb{E}[s(f, x)] = \mathbf{I}[f]$. By @thm:cauchy-schwarz-expectation for $\sqrt{s}$ and $1$, $\mathbb{E}\sqrt{s} \le \sqrt{\mathbb{E}[s]} = \sqrt{\mathbf{I}[f]}$. So the inequality gives $\sqrt{\mathbf{I}[f]} \ge C \operatorname{Var}(f) (\ln(1 + 1/\sum_i \operatorname{Inf}_i^2))^{1/2}$, and the square of this is the bound.
2. For the smallest $p$, that is $p = \frac{1}{2} + \varepsilon$. The values of $s(f, x)$ are integers $\ge 0$. For $p \le p'$, $s^p \le s^{p'}$ when $s \ge 1$, and both are $0$ when $s = 0$. So $\mathbb{E}[s^{p'}] \le K$ implies $\mathbb{E}[s^p] \le K$.
3. The statement that three preprints on arXiv address the conjecture of Aaronson and Ambainis. New papers or reviews can change it.
:::

## Exercises

::: solution exr:kkln-thousand
A balanced $f$ has $\operatorname{Var}(f) = 1$. By @thm:infl-poincare, $1 \le \mathbf{I}[f] \le n \operatorname{MaxInf}[f]$, so $\operatorname{MaxInf}[f] \ge 0.001$. @thm:kkln-kkl gives $\ln 1000 / (1000 \ln 81) \approx 0.0015719$, about $1.57$ times as large. The value $\frac{1}{2} \ln 1000 / 1000 \approx 0.0034539$ is about $3.5$ times the bound of Poincaré. But the bound of @sec:kkln-kkl has the factor $1 - o(1)$, so it gives no exact number for $n = 1000$.
:::

::: solution exr:kkln-transitive-check
Let $e = \{1, j\}$. A flip of $x_e$ changes $f$ exactly when the other $N - 2$ edges at the vertex $1$ are absent. So $\operatorname{Inf}_e[f] = 2^{2 - N}$. An edge $e$ that does not contain $1$ never changes $f$, so $\operatorname{Inf}_e[f] = 0$. Since $N \ge 3$, both kinds of edges exist, for example $\{1, 2\}$ and $\{2, 3\}$. By @sec:kkln-kkl all influences of a transitive function are equal, so $f$ is not transitive.

For $\mathrm{Maj}_n$, every permutation $\pi$ has $\mathrm{Maj}_n(x \circ \pi) = \mathrm{Maj}_n(x)$, since the number of $-1$ coordinates does not change. Take for $\pi$ the transposition of $i$ and $j$, or the identity if $i = j$.

For $\mathrm{Tribes}_{w, s}$, let $i$ be at the place $p$ of the tribe $A$ and $j$ at the place $r$ of the tribe $B$. Let $\pi$ map the tribe $B$ onto the tribe $A$ place by place, and $A$ onto $B$ in the same way. Then let it exchange the places $r$ and $p$ inside $A$. Then $\pi(j) = i$, and $\pi$ maps each tribe onto a tribe. So the tribe $T$ is all $-1$ in $x \circ \pi$ exactly when the tribe $\pi(T)$ is all $-1$ in $x$, and $f(x \circ \pi) = f(x)$.

The function of @sec:kkln-juntas has the influences $\frac{1}{4}$, $\frac{3}{4}$, $\frac{1}{4}$, $\frac{1}{4}$. They are not equal, so it is not transitive.
:::

::: solution exr:kkln-edge-dictator
Here $I' = 1$, so @prop:kkln-edge gives $\operatorname{MaxInf}[f] \ge 9 \cdot 9^{-1} = 1$. So some $\operatorname{Inf}_i[f] = 1$, and $\mathbf{I}[f] \ge 1$. But $\mathbf{I}[f] = \operatorname{Var}(f) \le 1$, so $\mathbf{I}[f] = 1$ and the other influences are $0$. By the first test of @sec:kkln-juntas, $f$ depends only on $x_i$, so $f(x) = u(x_i)$ for a function $u$ of one bit. Since $\operatorname{Inf}_i[f] = 1$, $u(1) \ne u(-1)$, and so $f = x_i$ or $f = -x_i$. For $I' = 2$ the bound is $\frac{9}{4} \cdot 9^{-2} = \frac{1}{36} \approx 0.0278$.
:::

::: solution exr:kkln-maj3-junta
Here $f = \frac{1}{2}(x_1 + x_2 + x_3 - x_1 x_2 x_3)$. By @eq:kkln-mean, $h$ keeps the terms with $S \subseteq J$.

For $J = \{1\}$, $h = \frac{1}{2} x_1$ and $g = x_1$. Then $\mathbb{E}|h| = \frac{1}{2}$ and $\operatorname{dist}(f, g) = \frac{1}{2} - \frac{1}{4} = \frac{1}{4}$. The weight outside $J$ is $W = 1 - \frac{1}{4} = \frac{3}{4}$. The bounds read $0.1875 \le \frac{1}{2}(1 - \frac{1}{2}) = 0.25 \le 0.25 \le 0.375$. The second inequality is an equality, since $|h| = \frac{1}{2}$ is constant and so $\mathbb{E}|h| = \sqrt{\mathbb{E}[h^2]}$.

For $J = \{1, 2\}$, $h = \frac{1}{2}(x_1 + x_2)$. It is $x_1$ when $x_1 = x_2$ and $0$ otherwise. So $g = x_1$ when $x_1 = x_2$, and $g = 1$ when $x_1 \ne x_2$, by the rule $\operatorname{sgn} 0 = 1$. Then $\mathbb{E}|h| = \frac{1}{2}$ and $\operatorname{dist}(f, g) = \frac{1}{4}$ again. The weight outside $J$ is $W = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$, from $\{3\}$ and $\{1, 2, 3\}$. The bounds read $0.125 \le \frac{1}{2}(1 - \sqrt{1/2}) \approx 0.1464 \le 0.25 \le 0.25$. The last inequality is an equality, since $h$ has only the values $-1$, $0$, $1$, and then $|h| = h^2$.
:::

::: solution exr:kkln-junta-influence
Let $f$ depend only on $J$ with $|J| \le k$. A flip of a bit $i \notin J$ does not change $f$, so $\operatorname{Inf}_i[f] = 0$. Each influence is a probability, so $\operatorname{Inf}_i[f] \le 1$. Hence $\mathbf{I}[f] = \sum_{i \in J} \operatorname{Inf}_i[f] \le |J| \le k$.

If $f = \pm \chi_J$ with $|J| = k$, each flip of a bit in $J$ changes the sign of $f$, so $\mathbf{I}[f] = k$. Conversely, let $\mathbf{I}[f] = k$. Then $|J| = k$ and $\operatorname{Inf}_i[f] = 1$ for each $i \in J$, so each flip of a bit $i \in J$ changes $f$ at every point. Let $c = f(1, \dots, 1)$. Go from $(1, \dots, 1)$ to $x$ by flips of the bits where $x_i = -1$, one at a time. The flips of bits in $J$ change the sign of $f$, and the other flips do not change $f$. So $f(x) = c \, (-1)^{|\{i \in J : x_i = -1\}|} = c \, \chi_J(x)$. For $k = 0$ this says that $f$ is a constant $\pm 1$.
:::

::: solution exr:kkln-friedgut-numbers
Here $I/\varepsilon = 6$, so $k = 6 - 1 = 5$. Then $\tau = \frac{1}{4} \cdot 9^{-4} / 9 = 1/236196 \approx 4.23 \cdot 10^{-6}$, and $|J| \le 3 \cdot 236196 = 708588$. The bound $27^6 = 387420489$ is about $3.87 \cdot 10^8$. The ratio is $546.75$. So the simple form $27^{I/\varepsilon}$ loses a large factor, but both bounds do not depend on $n$.
:::

::: solution exr:kkln-bounded
Here $\hat{f}(\{i\}) = 1/n$ for each $i$, and the other coefficients are $0$. So $\operatorname{Var}(f) = n \cdot n^{-2} = 1/n$. Also $D_i f = 1/n$ at each point, so $\operatorname{Inf}_i[f] = \mathbb{E}[(D_i f)^2] = 1/n^2$. The bound of @eq:kkln-kkl is $\ln n / (n^2 \ln 81)$. It is larger than $1/n^2$ exactly when $\ln n > \ln 81$, that is, when $n \ge 82$.

The proof of @thm:kkln-kkl uses @prop:kkln-edge, which rests on @lem:kkln-derivative. The lemma needs $|g|^{4/3} = g^2$ for $g = D_i f$, which holds only for the values $-1$, $0$ and $1$. For this $f$ the lemma fails for $n \ge 2$: its left side is $1/n^2$ and its right side is $1/n^3$.

@thm:kkln-talagrand holds for real functions. Here $\lVert D_i f \rVert_2 = \lVert D_i f \rVert_1 = 1/n$, so each logarithm is $0$, and the right side is $n \cdot 2/n^2 = 2/n$. The bound $1/n \le 2/n$ is true, but it is weaker than the inequality of Poincaré, which here is the equality $\operatorname{Var}(f) = \mathbf{I}[f] = 1/n$. Talagrand's inequality gains only when $D_i f$ is small in $L^1$ compared with $L^2$.
:::

::: solution exr:kkln-graph-property
By @sec:kkln-kkl, $f$ is transitive on its $n = \binom{N}{2}$ bits. It is balanced, so $\operatorname{Var}(f) = 1$, and @cor:kkln-transitive gives $\mathbf{I}[f] \ge \ln \binom{N}{2} / \ln 81$. For $N \ge 3$, $\binom{N}{2} = N (N - 1)/2 \ge N$, since $N - 1 \ge 2$. So the second bound follows.

The edges of a graph are the bits with $x_e = -1$. The number of edges is even exactly when $\chi_{[n]}(x) = 1$, so this property is $f = -\chi_{[n]}$. Isomorphic graphs have the same number of edges, so the property is closed under isomorphism. It holds with probability $\frac{1}{2}$, since $n \ge 1$. Each flip changes $f$, so $\mathbf{I}[f] = n = \binom{N}{2}$. For $N = 6$ this is $15$, while the bound is $\ln 15 / \ln 81 \approx 0.616$. The bound is far from this example, but the property "no vertex is isolated" in @sec:kkln-kkl is much closer to it.
:::

::: solution exr:kkln-no-isolated
The function `NoIsolated` of the code builds the property. For $N = 5$ there are $n = 10$ edges, and $768$ of the $1024$ graphs have no isolated vertex. So $\Pr[f = -1] = \frac{3}{4}$ and $\operatorname{Var}(f) = 4 \cdot \frac{3}{4} \cdot \frac{1}{4} = \frac{3}{4}$. Each edge has the influence $43/256 \approx 0.1680$, so $\mathbf{I}[f] = 430/256 \approx 1.6797$. @cor:kkln-transitive gives $\operatorname{Inf}_e[f] \ge \frac{3}{4} \ln 10 / (10 \ln 81) \approx 0.0393$, and the true value is about $4.3$ times this. For $N = 6$, @sec:kkln-kkl gives $\operatorname{Inf}_e[f] \approx 0.0963$, and the bound is $0.5439 \ln 15 / (15 \ln 81) \approx 0.0223$. The ratio is about $4.3$ again.
:::

::: solution exr:kkln-talagrand-four
The function `Increasing` of the code lists the $168$ functions, and the test `TestTalagrand` computes the ratios. The largest ratio is $0.504965$ to six places, and the AND of two bits reaches it. For this function $\operatorname{Var}(f) = \frac{3}{4}$, and the two relevant bits have the influence $\frac{1}{2}$. Each term of @eq:kkln-talagrand-boolean is $2/\ln(2 e^2) = 2/(2 + \ln 2)$, so the right side is $4/(2 + \ln 2) \approx 1.485251$, and the ratio is $0.75/1.485251 \approx 0.504965$. The OR of two bits has the same variance and influences, so it gives the same ratio. On these $168$ functions the inequality holds with room of a factor of about $2$.
:::

::: solution exr:kkln-tribes-noise
By part 3 of @prop:infl-tribes, each of the $m$ bits has $\operatorname{Inf}_i[f_w] < 2^{-w}/q^2$, and by part 1, $s_w \le 2^w \ln 2$, so $m \le w \, 2^w \ln 2$. Hence

$$ \sum_i \operatorname{Inf}_i[f_w]^2 < m \, \frac{4^{-w}}{q^4} \le \frac{w \ln 2 \cdot 2^{-w}}{q^4} . $$

Since $q \ge \frac{3}{4}$ for $w \ge 2$ and $w \, 2^{-w} \to 0$, the sum tends to $0$.

Since $m \le w \, 2^w \ln 2$, $m^{-1/2} \ge (w \, 2^w \ln 2)^{-1/2}$. So it is enough that $w \ln 2 \cdot 2^{-w} / q^4 \le (w \, 2^w \ln 2)^{-1/2}$, that is, $(w \ln 2)^{3/2} \, 2^{-w/2} \le q^4$. The logarithm of the left side, $\frac{3}{2} \ln(w \ln 2) - \frac{1}{2} w \ln 2$, has the derivative $\frac{3}{2w} - \frac{1}{2} \ln 2$, which is negative for $w > 3/\ln 2 \approx 4.33$. So the left side decreases for $w \ge 5$, and $q^4$ increases with $w$. At $w = 7$ the left side is about $0.9447$ and $q^4 = (127/128)^4 \approx 0.9691$. So the bound holds for all $w \ge 7$. At $w = 6$ a program finds $\sum_i \operatorname{Inf}_i^2 \approx 0.0665 > m^{-1/2} \approx 0.0615$, so the bound fails there.

The numbers $m = w s_w$ tend to $\infty$. Part 1 of @prop:kkln-noise with $a = \frac{1}{2}$ shows that $(f_w)_{w \ge 7}$ is noise sensitive.
:::

::: solution exr:kkln-parity
Pair each point $x$ with $x^{\oplus j}$. The pairs cover the cube. In each pair $g$ has the same value, and $\chi_{[n]}$ has opposite values, so $g$ differs from $\chi_{[n]}$ at exactly one of the two points. So $\operatorname{dist}(\chi_{[n]}, g) = \frac{1}{2}$.

For the second proof, let $J = [n] \setminus \{j\}$. The only coefficient of $\chi_{[n]}$ is at $[n] \not\subseteq J$, so $h = \mathbb{E}_{\bar{J}} \chi_{[n]} = 0$ by @eq:kkln-mean. The proof of @prop:kkln-best-junta shows that $\mathbb{E}[\chi_{[n]} g] = \mathbb{E}[h g] = 0$ for each Boolean $g$ that depends only on $J$. With @prop:wcub-distance, $\operatorname{dist}(\chi_{[n]}, g) = \frac{1}{2} - 0 = \frac{1}{2}$. For $n = 1$, $J = \emptyset$ and $g$ is a constant.
:::

::: solution exr:kkln-sensitivity-junta
Let $d = \deg f$. Since $f$ is not constant, $d \ge 1$. By @thm:dsen-sensitivity, $s(f) \ge \sqrt{d}$, so $d \le s(f)^2 \le s^2$. By @thm:dsen-nisan-szegedy, $f$ has at most $d \, 2^{d - 1}$ coordinates with a nonzero influence. The number $d \, 2^{d - 1}$ increases with $d$, so it is at most $s^2 \, 2^{s^2 - 1}$. By the first test of @sec:kkln-juntas, $f$ depends only on these coordinates.

By @eq:dsen-mean-sensitivity, $\mathbf{I}[f] = \mathbb{E}[s(f, x)] \le s$. So @thm:kkln-friedgut gives, for each $\varepsilon \in (0, 1]$, a junta of at most $27^{s/\varepsilon}$ bits that is $\varepsilon$-close to $f$.

The first result is exact and its bound depends only on $s$. It needs the largest sensitivity. Friedgut's theorem needs only the mean sensitivity, but it gives closeness and not equality, and its bound grows as $\varepsilon \to 0$. The mean by itself cannot give an exact result. The function of @sec:kkln-opening has $\mathbf{I}[f]$ a little above $3$, and it depends on all $n$ bits.
:::

::: solution exr:kkln-lean-junta
Since $S \not\subseteq J$, there is a $j \in S$ with $j \notin J$. Let $\sigma(x)$ be `Function.update x j (!x j)`, the point $x$ with the bit $j$ flipped. Then $\sigma(\sigma(x)) = x$, so $\sigma$ is a bijection of the cube.

The points $x$ and $\sigma(x)$ agree on $J$, since $j \notin J$, so $f(\sigma(x)) = f(x)$ by `hf`. In the product `chi S (σ x)` the factor at $j$ changes its sign and the other factors stay the same, so `chi S (σ x) = - chi S x`. Write $\Sigma$ for the sum. A change of the variable by the bijection $\sigma$ gives $\Sigma = \sum_x f(\sigma(x)) \, \chi_S(\sigma(x)) = -\Sigma$, so $\Sigma = 0$.

In Lean, `Finset.not_subset` gives $j$. The lemma `Fintype.sum_equiv`, with the involution as an `Equiv`, does the change of variable, and `Finset.prod_erase_mul` splits off the factor at $j$.

```lean
theorem coeff_outside {n : ℕ} (J S : Finset (Fin n)) (f : (Fin n → Bool) → ℝ)
    (hf : ∀ x y : Fin n → Bool, (∀ i ∈ J, x i = y i) → f x = f y)
    (hS : ¬ S ⊆ J) :
    ∑ x : Fin n → Bool, f x * chi S x = 0 := by
  obtain ⟨j, hjS, hjJ⟩ := Finset.not_subset.mp hS
  let σ : (Fin n → Bool) → (Fin n → Bool) := fun x => Function.update x j (!x j)
  have hσ : Function.Involutive σ := by
    intro x
    funext i
    by_cases h : i = j
    · subst h; simp [σ]
    · simp [σ, Function.update_of_ne h]
  have hfσ : ∀ x, f (σ x) = f x := by
    intro x
    apply hf
    intro i hi
    have h : i ≠ j := fun h => hjJ (h ▸ hi)
    simp [σ, Function.update_of_ne h]
  have hchi : ∀ x, chi S (σ x) = -chi S x := by
    intro x
    unfold chi
    rw [← Finset.prod_erase_mul S _ hjS, ← Finset.prod_erase_mul S _ hjS]
    have h1 : ∏ i ∈ S.erase j, (if σ x i then (-1 : ℝ) else 1) =
        ∏ i ∈ S.erase j, if x i then (-1 : ℝ) else 1 := by
      apply Finset.prod_congr rfl
      intro i hi
      simp [σ, Function.update_of_ne (Finset.ne_of_mem_erase hi)]
    rw [h1]
    cases h : x j <;> simp [σ, h]
  have key : ∑ x, f x * chi S x = ∑ x, -(f x * chi S x) := by
    refine Fintype.sum_equiv hσ.toPerm _ _ ?_
    intro x
    simp [Function.Involutive.coe_toPerm, hfσ, hchi]
  rw [Finset.sum_neg_distrib] at key
  linarith
```
:::

::: solution exr:kkln-from-talagrand
Let $M = \operatorname{MaxInf}[f]$. If $\operatorname{Var}(f) = 0$, the bound is $0$. If $n = 1$, then $\ln n = 0$ and the bound is $0$. So let $\operatorname{Var}(f) > 0$ and $n \ge 2$. Then $f$ is not constant, the set $P$ is not empty and $M > 0$.

For $i \in P$, $0 < \operatorname{Inf}_i[f] \le M \le 1$. The function $t \mapsto \ln(e^2/t)$ decreases on $(0, 1]$, and its values are at least $2$. So each term of @eq:kkln-talagrand-boolean is at most $4 \operatorname{Inf}_i[f] / \ln(e^2/M)$, and

$$ \operatorname{Var}(f) \le \frac{4 \, \mathbf{I}[f]}{\ln(e^2/M)} \le \frac{4 n M}{\ln(e^2/M)} . $$

Case $M \le 1/\sqrt{n}$. Then $\ln(e^2/M) \ge 2 + \frac{1}{2} \ln n > \frac{1}{2} \ln n > 0$. So $\operatorname{Var}(f) < 8 n M / \ln n$, and $M > \operatorname{Var}(f) \ln n / (8n)$.

Case $M > 1/\sqrt{n}$. Let $\varphi(x) = \ln x / \sqrt{x}$ for $x \ge 1$. Its derivative is $(1 - \frac{1}{2} \ln x) / x^{3/2}$, so $\varphi$ has its largest value at $x = e^2$, and this value is $2/e \approx 0.736 < 1$. So $\ln n \le \sqrt{n}$, and $\ln n / n \le 1/\sqrt{n} < M$. Since $\operatorname{Var}(f) \le 1$, $M > \operatorname{Var}(f) \ln n / n \ge \operatorname{Var}(f) \ln n / (8n)$.

In both cases $\operatorname{MaxInf}[f] \ge \frac{1}{8} \operatorname{Var}(f) \ln n / n$.
:::

::: solution exr:kkln-talagrand-junta
Put $d = I/\varepsilon > 1$. As in Step 1 of the proof of @thm:kkln-friedgut, $k \ge 1$, $k < d$ and $W^{> k}[f] \le \varepsilon$.

Let $S \not\subseteq J$ with $|S| \le k$. Then $S$ contains some $i \notin J$, and $1 \le k/|S|$. So

$$ \sum_{S \not\subseteq J, \, |S| \le k} \hat{f}(S)^2 \le k \sum_{i \notin J} \, \sum_{S \ni i} \frac{\hat{f}(S)^2}{|S|} . $$

If $\operatorname{Inf}_i[f] = 0$, then $\hat{f}(S) = 0$ for each $S \ni i$ by @prop:infl-fourier, and the inner sum is $0$. Otherwise $i \in P$, and the second claim of @thm:kkln-talagrand, in the Boolean form of @sec:kkln-talagrand, bounds the inner sum by $4 \operatorname{Inf}_i[f] / \ln(e^2 / \operatorname{Inf}_i[f])$. For $i \notin J$, $\operatorname{Inf}_i[f] < \tau$, so $\ln(e^2/\operatorname{Inf}_i[f]) > \ln(e^2/\tau) = 4 k I/\varepsilon$. The sum over $i \notin J$ is thus at most $k \cdot 4 I \cdot \varepsilon / (4 k I) = \varepsilon$.

So the weight outside $J$ is at most $2 \varepsilon$, and by @eq:kkln-best-junta, $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ is $\varepsilon$-close to $f$. Each $i \in J$ adds at least $\tau$ to $I$, so $|J| \le I/\tau = I e^{4 k d - 2} < I e^{4 d^2 - 2}$, since $k < d$.

The bound $27^d = e^{d \ln 27}$ has an exponent linear in $d$, with $\ln 27 \approx 3.30$. The exponent $4 d^2 - 2$ grows as the square of $d$. So for large $I/\varepsilon$ this bound is much worse. The reason is that Talagrand's inequality gains only a factor of order $\ln(1/\operatorname{Inf}_i)$, while @lem:kkln-derivative gains the power $\operatorname{Inf}_i^{1/2}$.
:::

::: solution exr:kkln-increasing-junta
By @prop:infl-monotone, $\hat{f}(\{i\}) = \operatorname{Inf}_i[f]$. If $i \in J$, then $\operatorname{Inf}_i[f] \ge \tau$ and $a_i \ge \frac{3}{4} \tau \ge \frac{1}{2} \tau$, so $i \in J'$. If $i \in J'$, then $\operatorname{Inf}_i[f] \ge a_i - \frac{1}{4} \tau \ge \frac{1}{4} \tau$. The influences add up to $\mathbf{I}[f]$, so $\frac{1}{4} \tau \, |J'| \le \mathbf{I}[f]$.

Each $S \not\subseteq J'$ has $S \not\subseteq J$, since $J \subseteq J'$. So the weight outside $J'$ is at most the weight outside $J$, which is at most $2 \varepsilon$ by @thm:kkln-friedgut. By @eq:kkln-best-junta, $\operatorname{sgn} \mathbb{E}_{\bar{J'}} f$ is $\varepsilon$-close to $f$.

Take $m$ independent uniform samples $x^{(1)}, \dots, x^{(m)}$, and let $a_i$ be the mean of $f(x^{(t)}) \, x_i^{(t)}$ over $t$. These terms have values in $[-1, 1]$ and the mean $\hat{f}(\{i\})$. By @thm:hoeffding with $b - a = 2$,

$$ \Pr\big[ |a_i - \hat{f}(\{i\})| \ge \tfrac{1}{4} \tau \big] \le 2 \exp(-m \tau^2 / 32) . $$

The union bound over the $n$ coordinates gives the failure probability at most $2 n \exp(-m \tau^2/32)$. This is at most $\delta$ when $m \ge 32 \ln(2n/\delta) / \tau^2$.
:::

::: solution exr:kkln-coalition
Fix $t$ and let $i$ be the chosen coordinate. The function $f_{t + 1}$ ignores $x_i$, so $\mathbb{E}[f_{t + 1}]$ is the mean of $f_t$ on the half cube $x_i = -1$. The mean of $f_t$ is the average of its means on the two halves, and $\hat{f}_t(\{i\}) = \mathbb{E}[f_t x_i]$ is half their difference. So $\mathbb{E}[f_{t + 1}] = \mathbb{E}[f_t] - \hat{f}_t(\{i\})$. An increasing function stays increasing when one bit is fixed, so each $f_t$ is increasing and Boolean, and $\hat{f}_t(\{i\}) = \operatorname{Inf}_i[f_t] = \operatorname{MaxInf}[f_t]$ by @prop:infl-monotone.

So the means decrease, and $\mathbb{E}[f_t] \le \mathbb{E}[f_0] = 0$. While $\mathbb{E}[f_t] > -0.98$, we have $\operatorname{Var}(f_t) = 1 - \mathbb{E}[f_t]^2 > 1 - 0.98^2 = 0.0396$. The function $f_t$ lives on $n \ge 2$ bits, so @thm:kkln-kkl gives

$$ \operatorname{MaxInf}[f_t] \ge c = \frac{0.0396 \ln n}{n \ln 81} . $$

Let the process make $T \ge 1$ steps. Before the last step, $\mathbb{E}[f_{T - 1}] > -0.98$, and the $T - 1$ earlier steps each moved the mean down by at least $c$. So $-(T - 1) c \ge \mathbb{E}[f_{T - 1}] > -0.98$, and

$$ T < 1 + \frac{0.98}{c} = 1 + \frac{0.98 \ln 81}{0.0396} \cdot \frac{n}{\ln n} . $$

Here $0.98 \ln 81 / 0.0396 \approx 108.7515 < 108.76$. So the process stops after at most $108.76 \, n/\ln n + 1$ steps. The bound is less than $n$ only when $\ln n > 108.76$, so it says nothing for real elections. Its content is the order $n/\ln n$.

Let $B$ be the set of the chosen coordinates, so $|B| \le T$. Then $f_T$ is $f$ with the bits in $B$ fixed to $-1$, and $\mathbb{E}[f_T] \le -0.98$. So $\Pr[f_T = -1] = \frac{1}{2}(1 - \mathbb{E}[f_T]) \ge 0.99$. The test `TestCoalition` of the code runs the process on $\mathrm{Maj}_{15}$ and on $\mathrm{Tribes}_{3, 5}$ and checks the bound.
:::
