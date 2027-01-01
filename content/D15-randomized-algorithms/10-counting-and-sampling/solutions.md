---
title: Solutions
---

## Check yourself

::: answer chk:cntg-opening

1. Seven: the empty matching, the $4$ edges, and the $2$ pairs of opposite edges $\{12, 34\}$ and $\{14, 23\}$.
2. The matchings $\{23\}$ and $\{14, 23\}$. The other $4$ matchings of this graph, $\emptyset$, $\{12\}$, $\{13\}$ and $\{14\}$, miss the edge $23$, which gives the share $\frac46$.
:::

::: answer chk:cntg-schemes

1. We need $9 \ge (1 - \varepsilon) \cdot 10$, so $\varepsilon \ge \frac{1}{10}$. The upper bound $9 \le (1 + \varepsilon) \cdot 10$ always holds.
2. The child $C_4 - 1$ is the path $2, 3, 4$, with the $3$ matchings $\emptyset$, $\{23\}$ and $\{34\}$. Its share is $\frac37$.
:::

::: answer chk:cntg-product

1. The theorem asks for $s \ge 16 \cdot 1 \cdot 7/(\frac14)^2 = 1792$.
2. The proof computes $\mathbb{E} Y$ and $\mathbb{E} Y^2$ as products of the means of the factors. This needs independent factors. If the same samples served for two ratios, the factors could be correlated, and the variance of the product could be larger than the bound.
:::

::: answer chk:cntg-jvv-counting

1. The tolerance is $\varepsilon/(6\ell) = \frac{1}{120}$, and $s = \lceil 1152 \cdot 10 \cdot 4 \rceil = 46080$.
2. In the bound of the variance. From $\mu_i \ge \frac13$ we get $1/\mu_i - 1 \le 2$, so $\operatorname{Var} X_i \le 2\mu_i^2/s$, and @thm:cntg-product-estimator applies with $c = 2$.
:::

::: answer chk:cntg-karp-luby

1. A pair is not first when its assignment lies in an earlier set. The sets $S_1$ and $S_2$ are disjoint, so all such pairs have $j = 3$. They are $(3, 1111)$, which lies in $S_1$, and $(3, 0011)$ and $(3, 1011)$, which lie in $S_2$. Here an assignment is written as $x_1 x_2 x_3 x_4$.
2. The solutions of a formula in conjunctive normal form are the intersection of the solution sets of its clauses, not their union. So the method has no sets with known sizes whose union is the set of solutions. Each clause of such a formula has many solutions, but their common part can be empty, and @exr:cntg-cnf shows that an approximation scheme would decide whether it is empty.
:::

::: answer chk:cntg-jvv-sampling

1. The envelope $\beta$ depends on $\hat C(x)$. With one value of $\hat C(x)$ for all trials, the trials are independent with the same law given $\hat C$, and Step 4 of the proof can sum a geometric series. Also only one call at the root can be bad, so it adds only $\delta'$ to the error. A new call in each trial would change $\beta$ from trial to trial and would add $R\delta'$.
2. By the telescoping product of @sec:cntg-jvv-sampling, $\tilde p = 1/N$ for each solution, where $N = f(x)$. Also $\hat C = N$, so $\beta = 1/N$. So $\min(1, \beta/\tilde p) = 1$: each trial that reaches a solution accepts it.
:::

::: answer chk:cntg-colourings

1. The sizes are $3^3 = 27$, $3 \cdot 2 \cdot 3 = 18$ and $3 \cdot 2 \cdot 2 = 12$, and the ratios are $\frac{18}{27} = \frac23$ and $\frac{12}{18} = \frac23$. For the first edge the graph $G_1$ has the largest degree $1$, and the bound $\frac{3 - 1}{3 - 1 + 1} = \frac23$ is attained. For the second edge the largest degree is $2$, and the bound is $\frac12$.
2. Only in the samplers. @thm:mcmc-colourings needs $q > 2\Delta'$ for the graph $G_{i-1}$ with the largest degree $\Delta'$, and its bound on the mixing time has the factor $(q - \Delta)/(q - 2\Delta)$.
:::

::: answer chk:cntg-known

1. If the graph has no Hamilton cycle, the count is $0$, and the scheme outputs $0$ with probability at least $\frac34$. If it has one, the count is at least $1$, and the output is at least $(1 - \varepsilon) \ge \frac{1}{2}$ for $\varepsilon \le \frac12$, with probability at least $\frac34$. So "the output is positive" answers the question with an error of at most $\frac14$ on both sides.
2. The share is $\pi/4 \approx 0.785$. For $n = 20$ it is about $2.46 \cdot 10^{-8}$, more than $3 \cdot 10^7$ times smaller.
:::

## Exercises

::: solution exr:cntg-kmn
In $K_{2,2}$ there is $1$ empty matching, $4$ matchings with one edge, and $2$ perfect matchings, so $7$ in all. In $K_{3,3}$ the numbers are $1$, $9$, $\binom32^2 \cdot 2! = 18$ and $3! = 6$, so $34$ in all. In general, a matching with $k$ edges in $K_{m,n}$ is given by $k$ vertices on the side with $m$ vertices, $k$ vertices on the other side, and a bijection between them. This gives $\binom{m}{k} \binom{n}{k} k!$ matchings of size $k$.
:::

::: solution exr:cntg-fibonacci
Write $a_n = |\mathcal{M}(P_n)|$. Then $a_1 = 1$ and $a_2 = 2$. For $n \ge 3$, a matching that misses the last edge $\{n - 1, n\}$ is a matching of $P_{n-1}$. A matching that contains it is a matching of $P_{n-2}$ with this edge added. So $a_n = a_{n-1} + a_{n-2}$. Since $a_1 = F_2$ and $a_2 = F_3$, induction gives $a_n = F_{n+1}$. The values for $P_2, \dots, P_8$ are $2, 3, 5, 8, 13, 21, 34$. The program `TestNumbersFibonacci` checks the values up to $P_{30}$, which has $F_{31} = 1346269$ matchings.
:::

::: solution exr:cntg-p4-ratio

1. The counts are $|\mathcal{M}(G_0)| = 1$, $|\mathcal{M}(G_1)| = 2$, $|\mathcal{M}(G_2)| = 3$ and $|\mathcal{M}(G_3)| = 5$. So the ratios are $\frac12$, $\frac23$ and $\frac35$.
2. With exact samples, $sX_i$ has the binomial law with the parameters $s$ and $\rho_i$, so $\operatorname{Var} X_i/\rho_i^2 = (1 - \rho_i)/(s\rho_i)$. For $s = 10$ this is $\frac{1}{10}$, $\frac{1}{20}$ and $\frac{1}{15}$. By the identity of @thm:cntg-product-estimator,
$$
\frac{\operatorname{Var} Y}{(\mathbb{E} Y)^2} = \frac{11}{10} \cdot \frac{21}{20} \cdot \frac{16}{15} - 1
    = \frac{154}{125} - 1 = \frac{29}{125} = 0.232 .
$$
The bound with $c = 1$ is $(1 + \frac{1}{10})^3 - 1 = \frac{331}{1000} = 0.331$.
:::

::: solution exr:cntg-log-estimate
We may assume $f(x) > 0$, since the logarithm must exist. On the event $|L - \ln f(x)| \le \varepsilon/2$ we have $e^{-\varepsilon/2} f(x) \le e^L \le e^{\varepsilon/2} f(x)$. Here $e^{-\varepsilon/2} \ge 1 - \varepsilon/2 \ge 1 - \varepsilon$. For $0 \le t \le 1$, @exr:cntg-variance-bound gives $e^t \le 1 + t + (e - 2)t^2 \le 1 + 2t$, so $e^{\varepsilon/2} \le 1 + \varepsilon$. So $e^L$ lies in $[(1 - \varepsilon) f(x), (1 + \varepsilon) f(x)]$ with probability at least $1 - \delta$.
:::

::: solution exr:cntg-two-clauses
Write an assignment as $x_1 x_2 x_3$. Then $S_1 = \{110, 111\}$ and $S_2 = \{011, 111\}$, so $W = 4$. The union is $\{110, 111, 011\}$, with $3$ solutions, and $p = \frac34$. For $\varepsilon = \frac12$ and $m = 2$ the theorem takes $N = \lceil 4 \cdot 2 \cdot 4 \rceil = 32$. By the proof of @thm:cntg-karp-luby,
$$
\frac{\operatorname{Var} Z}{|S|^2} = \frac{1 - p}{Np} = \frac{1/4}{32 \cdot 3/4} = \frac{1}{96} ,
$$
well below the bound $m/N = \frac{1}{16}$.
:::

::: solution exr:cntg-variance-bound

1. For $0 \le t \le 1$ and $r \ge 2$ we have $t^r \le t^2$. So
$$
e^t = 1 + t + \sum_{r \ge 2} \frac{t^r}{r!} \le 1 + t + t^2 \sum_{r \ge 2} \frac{1}{r!} = 1 + t + (e - 2) t^2 .
$$
2. By the identity of @thm:cntg-product-estimator, $\operatorname{Var} Y/(\mathbb{E} Y)^2 = (1 + c/s)^\ell - 1$. Bernoulli's inequality gives $(1 + c/s)^\ell \ge 1 + c\ell/s = 1 + \varepsilon^2/16$.
:::

::: solution exr:cntg-plain-monte-carlo

1. The formula has one solution, so each draw satisfies it with probability $2^{-n}$. The estimate is $0$ when no draw does. By Bernoulli's inequality this has the probability $(1 - 2^{-n})^N \ge 1 - N 2^{-n}$.
2. For $\varepsilon < 1$ the output $0$ lies outside $[1 - \varepsilon, 1 + \varepsilon]$. So the output lies in this interval with probability at most $N 2^{-n}$. The guarantee asks for $\frac34$, so $N 2^{-n} \ge \frac34$, that is $N \ge 3 \cdot 2^{n-2}$.
3. The estimator of Karp and Luby draws only from the solutions of the clauses, so a trial is a hit with probability at least $1/m$, however few the solutions are. Its relative error depends on $m$, not on $2^n$.
:::

::: solution exr:cntg-independent-sets

1. A node is a graph $H$. If $H$ has no vertices, it is a leaf with one independent set, $\emptyset$. Otherwise let $v$ be the least vertex of $H$. Its children are $H - v$ and $H - v - N(v)$, where $N(v)$ is the set of the neighbours of $v$. An independent set of $H - v$ goes to itself, and an independent set $J$ of $H - v - N(v)$ goes to $J \cup \{v\}$. Each independent set of $H$ comes from exactly one of these, by whether it contains $v$. The depth is at most $n$, and each node has at most $2$ children.
2. Let $B$ be the set of independent sets of $H - e$ that contain both $u$ and $v$. These are exactly the independent sets of $H - e$ that are not independent in $H$, so $|\mathcal{I}(H - e)| = |\mathcal{I}(H)| + |B|$. For $J \in B$, the set $J \setminus \{v\}$ is independent in $H - e$ and does not contain $v$, so it is independent in $H$. The map $J \mapsto J \setminus \{v\}$ is one-to-one on $B$, since $J$ is its image with $v$ added. So $|B| \le |\mathcal{I}(H)|$, and $|\mathcal{I}(H - e)| \le 2 |\mathcal{I}(H)|$.
3. For $P_3$: $8$, $6$ and $5$. The edge $12$ removes the $2$ sets that contain $1$ and $2$, and the edge $23$ removes $\{2, 3\}$. For $C_4$ the sizes are $16$, $12$, $10$, $8$ and $7$: the graph with the edges $12, 23$ has $5 \cdot 2 = 10$ sets, the path $P_4$ has $8$, and the last edge removes $\{1, 4\}$. The program `TestNumbersExercises` checks the counts of $P_3$ and $C_4$.
4. Take $A_j = \mathcal{I}(G_{m-j})$ for $0 \le j \le m$. These sets are nested, $|A_m| = 2^n$, and the ratios are at least $\frac12$ by part 2. A sample of $\mathcal{I}(G_{i-1})$ lies in $\mathcal{I}(G_i)$ if it does not contain both ends of $e_i$. The first form of @thm:cntg-jvv-counting, with the tolerance $\varepsilon/(6m)$ and $s = \lceil 1152m/\varepsilon^2 \rceil$, gives $2^n X_1 \cdots X_m$ within the factor $1 \pm \varepsilon$ of $|\mathcal{I}(G)|$ with probability at least $\frac78$. The sampler is used on the graphs $G_{i-1}$, which are instances of the same problem.
:::

::: solution exr:cntg-exact-sampler

1. A child with $f(y_i) = 0$ has the probability $0$, so the walk never reaches a leaf without a solution. Let $\omega \in \Omega(x)$, and let $x = y_0, \dots, y_t$ be the path to the leaf that gives $\omega$. The walk follows it with the probability
$$
\frac{f(y_1)}{f(y_0)} \cdots \frac{f(y_t)}{f(y_{t-1})} = \frac{f(y_t)}{f(x)} = \frac{1}{f(x)} .
$$
Different solutions have different leaves, so each solution has the probability $1/f(x)$.
2. The root $P_3$ has the children $P_3 - 1$, the path $2, 3$ with the matchings $\emptyset$ and $\{23\}$, and $P_3 - 1 - 2$, the graph with the one vertex $3$, whose one matching gives $\{12\}$. The node $P_3 - 1$ has two children with one matching each. With the counts $2e^{-\eta}$ and $1$ at the root,
$$
\tilde p(\emptyset) = \tilde p(\{23\}) = \frac{e^{-\eta}}{2e^{-\eta} + 1} \approx 0.319168 , \qquad
    \tilde p(\{12\}) = \frac{1}{2e^{-\eta} + 1} \approx 0.361664 .
$$
If every trial accepts, this is the law of the output, and its distance from uniform is $0.361664 - \frac13 \approx 0.02833$.
3. With $\beta = \frac13$, the trial keeps $\emptyset$ and $\{23\}$ always, since $\beta > \tilde p$ there, and keeps $\{12\}$ with probability $\beta/\tilde p(\{12\})$. So $q_\omega$ is $0.319168$, $0.319168$ and $\frac13$, and a trial succeeds with probability $a \approx 0.971669$. The law of the output is $q_\omega/a$, about $0.32847$, $0.32847$ and $0.34305$, at the distance $0.34305 - \frac13 \approx 0.00972$ from uniform. Step 2 of @alg:cntg-jvv-sampler takes $\beta = e^{-7\eta}/3 = e^{-7/8}/3 \approx 0.13896$. This is below every $\tilde p$, so $q_\omega = \beta$ for all three matchings, and the law of the output is exactly uniform. A trial now succeeds with probability $3\beta = e^{-7/8} \approx 0.4169$. The price of the exact law is a lower rate of acceptance.
:::

::: solution exr:cntg-colouring-sharp

1. Let $e = uv$ and let $W$ be the set of the other $\Delta - 1$ vertices. In $K_{\Delta + 1} - e$, colour $W$ first, with different colours, in $q(q - 1) \cdots (q - \Delta + 2)$ ways. Then $u$ and $v$ each take one of the $q - \Delta + 1$ other colours, in $(q - \Delta + 1)^2$ ways. In $K_{\Delta + 1}$ they must also differ, in $(q - \Delta + 1)(q - \Delta)$ ways. So the ratio is $(q - \Delta)/(q - \Delta + 1)$. For $\Delta = 1$ the set $W$ is empty, and the first factor is $1$.
2. The sizes are $27$, $18$, $12$ and $6$, and the ratios are $\frac23$, $\frac23$ and $\frac12$. The last ratio is the bound for $\Delta = 2$ and $q = 3$, as part 1 says.
3. For $q = \Delta$, the graph $K_{\Delta + 1}$ has no proper colouring with $\Delta$ colours, but $K_{\Delta + 1} - e$ has $\Delta! > 0$ of them: give $u$ and $v$ the same colour, and the $\Delta - 1$ other vertices the other colours. The ratio is $0$.
:::

::: solution exr:cntg-grid

1. The recursion gives $10012$ matchings.
2. The theorem takes $s = 6144$. The program `TestNumbersGridEstimate` runs the estimator $20$ times with the generator `rand.NewPCG(2026, 70)`. All $20$ estimates lie within $25\%$ of $10012$. The smallest is $9440$, the median is $9894$ and the largest is $11169$. The theorem promises only that each estimate lies within $50\%$ with probability at least $\frac78$. The variance bound of @thm:cntg-product-estimator is not tight here. With the edges in the order of the function `Grid` of the package, $21$ of the $24$ ratios are at least $0.6$, and the exact relative variance of the product, about $0.0019$, is less than half of the bound $(1 + \frac{1}{6144})^{24} - 1 \approx 0.0039$.
:::

::: solution exr:cntg-boxes
Let $W = \mathrm{area}(R_1) + \dots + \mathrm{area}(R_n)$, and let $A$ be the area of the union, with $W > 0$. A trial draws $j$ with probability $\mathrm{area}(R_j)/W$ and a uniform point $a$ of $R_j$, and it records a hit if $a \notin R_i$ for all $i < j$. The output is $Z = WH/N$.

The pair $(j, a)$ has the density $1/W$ on the disjoint union of the $R_j$. Call $(j, a)$ first if $j$ is the least index with $a \in R_j$. For each point $a$ of the union there is exactly one first pair, so the first pairs have the total area $A$, and a hit has the probability $p = A/W$. The number of rectangles that contain a point is at most $n$, and its integral over the union is $W$, so $W \le nA$ and $p \ge 1/n$. The number $H$ of hits has the binomial law with the parameters $N$ and $p$. So $\mathbb{E} Z = Wp = A$ and
$$
\frac{\operatorname{Var} Z}{A^2} = \frac{1 - p}{Np} \le \frac{n}{N} \le \frac{\varepsilon^2}{4} .
$$
Chebyshev's inequality (@thm:chebyshev-inequality) gives $\mathbb{P}(|Z - A| \ge \varepsilon A) \le \frac14$. A trial finds $j$ from the running sums of the areas in $O(\log n)$ time, draws two uniform coordinates, and tests at most $n - 1$ rectangles, so it takes $O(n)$ time.
:::

::: solution exr:cntg-bias-constants

1. By @lem:cntg-biased-ratios, $|\mu_i - \rho_i| \le \eta = \varepsilon/(3k\ell)$. As $\rho_i \ge 1/k$, this is at most $\frac{\varepsilon}{3\ell} \rho_i$. Also $\mu_i \ge \frac1k - \frac{\varepsilon}{3k\ell} \ge \frac1k - \frac{1}{3k} = \frac{2}{3k}$.
2. $\operatorname{Var} X_i = \mu_i(1 - \mu_i)/s = \frac{\mu_i^2}{s}(\frac{1}{\mu_i} - 1) \le \frac{\mu_i^2}{s}(\frac{3k}{2} - 1)$.
3. @thm:cntg-product-estimator with this $c$ and the accuracy $\varepsilon/6$ needs $s \ge 16c\ell \cdot 36/\varepsilon^2 = 576(\frac{3k}{2} - 1)\ell/\varepsilon^2 = 288(3k - 2)\ell/\varepsilon^2$. Then @eq:cntg-good-event holds with probability at least $\frac78$. The rest of the proof of @thm:cntg-jvv-counting uses only this event and the window of part 1, so it holds without change. For $k = 2$ we get $\eta = \varepsilon/(6\ell)$, $\mu_i \ge \frac13$, $c = 2$ and $s = \lceil 1152\ell/\varepsilon^2 \rceil$, the constants of the theorem.
:::

::: solution exr:cntg-bootstrap

1. Step 1 of the proof of @thm:cntg-jvv-sampling needs only that each call is good with probability at least $1 - \delta'$. It gets this from the median of runs that lie within the factor $1 \pm \eta/2$ with probability at least $\frac34$. No other property of the scheme is used. Each child in @ex:cntg-self-reducible has at least one vertex fewer than its parent, and the leaves have no vertices, so $d \le n$. Hence $\eta/2 = 1/(4d + 4) \ge 1/(4(n + 1))$.
2. Let $H$ be a node of the tree, with $m_H$ edges. If $m_H = 0$, then $|\mathcal{M}(H)| = 1$ exactly. Otherwise order the edges of $H$ and take $A_i = \mathcal{M}(H_i)$. The ratios are at least $\frac12$ by @prop:cntg-matching-ratios, and $|A_0| = 1$. Put $\varepsilon' = 1/(4(n + 1))$. @thm:cntg-jvv-counting with $\ell = m_H \le m$ asks for the tolerance $\varepsilon'/(6m_H) \ge 1/(24m(n + 1))$, which the sampler meets, since each $H_i$ has at most $n$ vertices and $m$ edges. Its second form gives $1/Y$ within the factor $1 \pm \varepsilon'$ of $|\mathcal{M}(H)|$ with probability at least $\frac78 \ge \frac34$. One run uses $m_H \lceil 1152 m_H/\varepsilon'^2 \rceil \le m \lceil 18432\, m (n + 1)^2 \rceil$ samples.
3. Use the counter of part 2 in @alg:cntg-jvv-sampler. By part 1, it is accurate enough, as $\varepsilon' \le \eta/2$. So the proof of @thm:cntg-jvv-sampling gives the distance at most $\delta$ from uniform. The algorithm makes at most $1 + Rdk$ calls, with $R = \lceil 2e\ln(3/\delta) \rceil$, $d \le n$ and $k \le n$. Each call is the median of $O(\ln(1/\delta'))$ runs, with $\ln(1/\delta') = \ln(3(dk + 1)) + \ln(1/\delta)$, and each run costs $O(m^2 n^2)$ samples. The total time is at most $t$ times a polynomial in $n$, $m$ and $\ln(1/\delta)$. So a sampler with the fixed tolerance $1/(24m(n + 1))$ gives one with every tolerance $\delta$.
:::

::: solution exr:cntg-cnf

1. If the formula has no solution, the interval is $\{0\}$. If it has at least one, the estimate is at least $\frac12$.
2. Let $\varphi$ have the variables $x_1, \dots, x_n$. The formula "$\varphi$ with $x_1 = 1$" is $\varphi \wedge x_1$, a formula in conjunctive normal form with one more clause. In the same way, after $x_1, \dots, x_{i-1}$ are fixed, the call for $x_i$ estimates the number of solutions of $\varphi$ with one more clause for each fixed variable and the clause $x_i$. Each call is the median of $2k + 1 \ge 8 \ln(4n)$ runs of the scheme with $\varepsilon = \frac12$, so by the median trick it is on the wrong side of $0$ with probability at most $\frac{1}{4n}$. By the union bound (@thm:union-bound), all $n$ calls are right with probability at least $\frac34$.
3. The algorithm says "satisfiable" only after it has checked the final assignment against $\varphi$. So on a formula without solutions it never says "satisfiable". Now let $\varphi$ have a solution, and suppose that all calls are right. We show by induction on $i$ that $\varphi$ has a solution that agrees with the first $i$ fixed values. If $\varphi$ has such a solution with $x_i = 1$, the call is positive and the algorithm puts $x_i = 1$. If not, the solution for $i - 1$ has $x_i = 0$, and the algorithm puts $x_i = 0$. After $n$ steps all variables are fixed, so the final assignment satisfies $\varphi$. Hence the answer is "satisfiable" with probability at least $\frac34$. The time is $n$ calls of polynomial time, so the satisfiability of these formulas is in RP. It is NP-complete, and RP is closed under reductions in polynomial time, so NP $\subseteq$ RP. Always RP $\subseteq$ NP, since the random bits that lead to "yes" are a certificate. So NP $=$ RP.
:::

::: solution exr:cntg-volume

1. As $B(0, 1) \subseteq K$, $K_0 = K \cap B(0, 1) = B(0, 1)$. As $2^{k/2} \ge r$, $B(0, 2^{k/2}) \supseteq K$, and $K_k = K$.
2. Let $x \in K_i$. The point $x/\sqrt2 = \frac{1}{\sqrt2} x + (1 - \frac{1}{\sqrt2}) \cdot 0$ lies on the segment from $0$ to $x$, so it lies in $K$, as $K$ is convex and $0 \in K$. Also $|x/\sqrt2| \le 2^{i/2}/\sqrt2 = 2^{(i-1)/2}$. So $x/\sqrt2 \in K_{i-1}$, that is $x \in \sqrt2 \, K_{i-1}$. Scaling by $\sqrt2$ multiplies areas by $2$, so $\mathrm{area}(K_i) \le 2 \, \mathrm{area}(K_{i-1})$.
3. The sets are nested, $K_0 \subseteq \dots \subseteq K_k$, so
$$
\mathrm{area}(K) = \pi \prod_{i=1}^{k} \frac{\mathrm{area}(K_i)}{\mathrm{area}(K_{i-1})} ,
$$
with each factor between $1$ and $2$ by part 2.
4. In @lem:cntg-biased-ratios, take for $u$ the uniform law on $K_i$, that is the area divided by $\mathrm{area}(K_i)$, and $B = K_{i-1}$. The proof uses only $|\nu(B) - u(B)| \le \eta$ and $\rho \ge \frac12$, and both hold. In @thm:cntg-jvv-counting, with $A_i = K_i$ and $\ell = k$, the share $X_i$ of $s$ independent samples of $K_i$ that lie in $K_{i-1}$ is again a binomial share, and the telescoping product is $\mathrm{area}(K_0)/\mathrm{area}(K_k) = \pi/\mathrm{area}(K)$. Finiteness is used nowhere. So the second form gives $\pi/Y$ within the factor $1 \pm \varepsilon$ of $\mathrm{area}(K)$ with probability at least $\frac78$.
5. The farthest points of the square are its corners, at the distance $5\sqrt2 \approx 7.071$, so $r = 5\sqrt2$. Then $k = \lceil 2\log_2(5\sqrt2) \rceil = \lceil 2\log_2 5 + 1 \rceil = \lceil 5.644 \rceil = 6$. For $\varepsilon = \frac12$ the tolerance is $\frac{1}{72}$, and each ratio needs $s = 1152 \cdot 6 \cdot 4 = 27648$ samples.
:::

::: solution exr:cntg-lean-median
Suppose $m < a$. A number $z_j \le m$ is below $a$, so it does not lie in $[a, b]$. The two sets of indices $\{j : z_j \le m\}$ and $\{j : a \le z_j \le b\}$ are disjoint, and each has at least $k + 1$ elements. So together they have at least $2k + 2$ elements, but there are only $2k + 1$ indices. This is a contradiction, so $a \le m$. In the same way, $m > b$ makes $\{j : m \le z_j\}$ and $\{j : a \le z_j \le b\}$ disjoint, so $m \le b$.

The Lean proof follows these lines. The code is written for Lean 4.36.0 and Mathlib at the commit of [@mathlib2026].

```lean
import Mathlib

theorem median_mem (k : ℕ) (z : Fin (2 * k + 1) → ℝ) (m a b : ℝ)
    (hle : k + 1 ≤ (Finset.univ.filter (fun j => z j ≤ m)).card)
    (hge : k + 1 ≤ (Finset.univ.filter (fun j => m ≤ z j)).card)
    (hin : k + 1 ≤ (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)).card) :
    a ≤ m ∧ m ≤ b := by
  constructor
  · by_contra h
    rw [not_le] at h
    have hd : Disjoint (Finset.univ.filter (fun j => z j ≤ m))
        (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)) := by
      rw [Finset.disjoint_filter]
      intro j _ h1 h2
      linarith [h2.1]
    have hu := Finset.card_union_of_disjoint hd
    have hc := Finset.card_le_univ (Finset.univ.filter (fun j => z j ≤ m) ∪
      Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b))
    simp only [Fintype.card_fin] at hc
    omega
  · by_contra h
    rw [not_le] at h
    have hd : Disjoint (Finset.univ.filter (fun j => m ≤ z j))
        (Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b)) := by
      rw [Finset.disjoint_filter]
      intro j _ h1 h2
      linarith [h2.2]
    have hu := Finset.card_union_of_disjoint hd
    have hc := Finset.card_le_univ (Finset.univ.filter (fun j => m ≤ z j) ∪
      Finset.univ.filter (fun j => a ≤ z j ∧ z j ≤ b))
    simp only [Fintype.card_fin] at hc
    omega
```
:::
