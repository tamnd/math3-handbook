---
title: From the chain to the differential equation
---

Chapter 4 describes an epidemic by the differential equation @eq:sirm-sir. The Markov chain at the end of @sec:epst-sellke describes it by random jumps. In which sense is the equation the limit of the chain, and how far apart are the two in a town of $n$ persons?

@fig:epst-kurtz shows four runs of the chain with $\lambda = 2$ and the exponential law of mean 1, next to the solution of the equation. The run with $n = 10\,000$ stays close to the solution. Two of the three runs with $n = 100$ die out at once, and the third one takes off late. This section proves that the first picture is the rule for large $n$, if the epidemic starts from a positive fraction of infected persons.

::: figure fig:epst-kurtz {fig=c23-epst-kurtz width=0.8}
The fraction $I(t)/n$ in runs of the Markov SIR chain with $\lambda = 2$ and the removal rate 1, next to the solution $i(t)$ of @eq:sirm-sir with $\beta = 2$, $\gamma = 1$, $s(0) = 1$ and $i(0) = 0.01$. One run has $n = 10\,000$ and $I(0) = 100$. Three runs have $n = 100$ and $I(0) = 1$: two die out before $t = 2$, and one takes off late and has its peak at $0.17$. The runs come from the fixed seed 20270105 of the figure program.
:::

## Density-dependent chains

In the SIR chain the state is the pair $(S, I)$ of counts. An infection moves it by $(-1, 1)$ at the rate $\lambda S I/n = n \cdot \lambda (S/n)(I/n)$. A removal moves it by $(0, -1)$ at the rate $I = n \cdot (I/n)$. So each rate is $n$ times a function of the fractions. We study chains of this form.

::: definition def:epst-density-dependent (Density-dependent chain) {lean="none: a definition of a model, with no statement to check"}
Let $d \ge 1$, and let $L \subset \mathbb{Z}^d \setminus \{0\}$ be a finite set of jumps. For each $n \ge 1$ let $E_n \subset \mathbb{Z}^d$, and write $E_n/n$ for the set of the points $X/n$ with $X \in E_n$. For $\ell \in L$ let $\beta^{(n)}_\ell \ge 0$ be functions on $E_n/n$, with $\beta^{(n)}_\ell(X/n) = 0$ whenever $X + \ell \notin E_n$. The **density-dependent chain** $X_n$ is the minimal chain on $E_n$ (@def:ctq-minimal-chain) with the rates
$$ q(X, X + \ell) = n \, \beta^{(n)}_\ell(X/n) , \qquad \ell \in L . $$
We write $x_n(t) = X_n(t)/n$, and
$$ b^{(n)}(x) = \sum_{\ell \in L} \ell \, \beta^{(n)}_\ell(x) , \qquad c_L = \max_{\ell \in L} |\ell|^2 . $$
:::

Some letters get new meanings here. In @sec:epst-sellke, $L$ was the law of the infectious time. From here on $L$ is a set of jumps, and in part 2 of @thm:epst-kurtz and its proof it also names a Lipschitz constant. $b^{(n)}$ and its limit $b$ are functions, while in the proof of @thm:epst-threshold $b$ was a number below $z$. $E_n$ is a set of states, $Q$ is a Q-matrix, $F$ is a finite set of states, and $D$ is a set of points. $\Delta_n(t)$ is a distance at the time $t$, not the supremum $\Delta_n$ of @sec:epst-final-size-clt.

The rates are defined only on the states of the chain. The condition on $E_n$ says what happens at its border: no jump leads out of $E_n$. The rates may depend on $n$. For the SIR chain, $d = 2$, $L = \{(-1, 1), (0, -1)\}$, and
$$ E_n = \{ (S, I) \in \mathbb{Z}^2 : S, I \ge 0, \ S + I \le n + m \} , \qquad \beta_{(-1, 1)}(s, i) = \lambda s i , \quad \beta_{(0, -1)}(s, i) = i . $$
At $S = 0$ no infection occurs, and at $I = 0$ nothing occurs. The drift is $b(s, i) = (-\lambda s i, \lambda s i - i)$, the right side of @eq:sirm-sir with $\beta = \lambda$ and $\gamma = 1$.

Why should $x_n$ follow the equation $x' = b(x)$? In a short time $h$ the chain makes the jump $\ell$ with a probability of about $n \beta_\ell h$, and this jump moves $x_n$ by $\ell/n$. So the mean change of $x_n$ is about $b^{(n)}(x_n) h$. The variance of the change is about $\sum_\ell n \beta_\ell |\ell|^2 h/n^2$, which is of the order $h/n$. So the noise vanishes as $n \to \infty$. The next lemma makes this exact.

## The martingale of a chain

::: lemma lem:epst-chain-martingale (The martingale of a chain on a finite set) {lean="none: Mathlib has no continuous-time Markov chains"}
Let $X$ be a minimal chain on a finite set $F$ with the Q-matrix $Q$, from a point $x_0 \in F$, and let $(\mathcal{F}_t)$ be the filtration of $X$. Let $f : F \to \mathbb{R}^d$, and let
$$ g(x) = \sum_{y \ne x} Q(x, y) (f(y) - f(x)) , \qquad a(x) = \sum_{y \ne x} Q(x, y) |f(y) - f(x)|^2 . $$
Then $M_t = f(X_t) - f(X_0) - \int_0^t g(X_s) \, ds$ is a martingale, and for $t \ge 0$
$$ E |M_t|^2 \le t \max_F a , \qquad E \sup_{s \le t} |M_s|^2 \le 4 t \max_F a . $$
:::

::: proof
Let $r = \max |f(y) - f(x)|$ over $x, y \in F$, let $q$ be the largest total rate $-Q(x, x)$, and let $G = \max_F |g|$. By @prop:ctq-nonexplosion the chain does not explode. So on each interval $[0, t]$ it makes finitely many jumps, and its paths are right-continuous step functions with values in $F$. By @thm:mkv-matrix-exponential, $P_x(X_t = y) = e^{tQ}(x, y)$.

1\. The mean of one step. As the rows of $Q$ have the sum 0, $(Q f)(y) = g(y)$. By @prop:mkv-forward-backward, the derivative of $u \mapsto E_x f(X_u) = (e^{uQ} f)(x)$ is $(e^{uQ} Q f)(x) = E_x g(X_u)$. Integrate over $[0, h]$ and use Fubini's theorem:
$$ E_x \Big[ f(X_h) - f(x) - \int_0^h g(X_u) \, du \Big] = 0 . $$

2\. A martingale. We have $|M_t| \le r + t G$, so $M_t$ is integrable. Let $s, h \ge 0$. By @lem:ctq-markov, given $\mathcal{F}_s$ and $X_s = x$, the process $(X_{s+u})_{u \ge 0}$ is a minimal chain with the Q-matrix $Q$ from $x$. So by step 1, $E[M_{s+h} - M_s \mid \mathcal{F}_s] = 0$.

3\. The square of one step. Fix $x \in F$ and let $w(y) = |f(y) - f(x)|^2$. Then $w(x) = 0$ and $(Q w)(x) = a(x)$. Let $\|Q\|$ be the largest row sum of $|Q(y, z)|$. The exponential series gives $|e^{hQ} w(x) - h (Q w)(x)| \le C h^2$ for $0 \le h \le 1$, with $C = r^2 \|Q\|^2 e^{\|Q\|}$. So $|E_x |f(X_h) - f(x)|^2 - h a(x)| \le C h^2$. Also $|\int_0^h g(X_u) \, du| \le h G$, and by @eq:ctq-continuity
$$ E_x |f(X_h) - f(x)| \le r \, P_x(X_h \ne x) \le r \big( 1 - e^{-q h} \big) \le r q h . $$
Write $M_h = (f(X_h) - f(x)) - \int_0^h g(X_u) \, du$ and expand the square. Then $E_x |M_h|^2 \le h a(x) + C' h^2$, with $C' = C + 2 r q G + G^2$.

4\. Sum over a grid. Fix $t > 0$ and $N \ge t$, and let $h = t/N$ and $t_k = k h$. For $j < k$ the increments $M_{t_{j+1}} - M_{t_j}$ and $M_{t_{k+1}} - M_{t_k}$ are orthogonal, by step 2 and conditioning on $\mathcal{F}_{t_k}$. So $E |M_t|^2$ is the sum of the terms $E |M_{t_{k+1}} - M_{t_k}|^2$. By step 3 and @lem:ctq-markov, each term is at most $h \max_F a + C' h^2$. Hence $E |M_t|^2 \le t \max_F a + C' t^2/N$ for all $N$, which gives the first bound.

5\. Doob's inequality. Each coordinate $M^{(j)}$ is a martingale with right-continuous paths. By @prop:ctm-doob with $p = 2$, $E \sup_{s \le t} |M^{(j)}_s|^2 \le 4 E |M^{(j)}_t|^2$. Add over $j$. The supremum of a sum is at most the sum of the suprema, which gives the second bound.
:::

## Kurtz's theorem

::: theorem thm:epst-kurtz (Kurtz's theorem) {lean="none: the proof uses continuous-time Markov chains and martingales, which have no Lean form in this handbook"}
Let $X_n$ be density-dependent chains, let $t_1 > 0$, and let $x : [0, t_1] \to \mathbb{R}^d$ solve $x' = b(x)$ with $x(0) = x_0$. Let $\Delta_n(t) = |x_n(t) - x(t)|$.

1. Let $b$ be defined on an open set $U$ that holds the path $x([0, t_1])$, and Lipschitz on each compact subset of $U$. For each compact set $K \subset U$, let the total rate $\sum_\ell \beta^{(n)}_\ell$ be bounded on $K \cap E_n/n$ by a constant $B_K$ that does not depend on $n$, and let
$$ \Lambda^K_n = \sup \big\{ |b^{(n)}(x) - b(x)| : x \in K \cap E_n/n \big\} \to 0 . $$
If $x_n(0) \to x_0$ in probability, then $\sup_{t \le t_1} \Delta_n(t) \to 0$ in probability. With a probability that tends to 1, the chain does not explode before $t_1$.
2. Let $b$ be defined on a set $D$ that holds the path and all the sets $E_n/n$, and let $b$ have the Lipschitz constant $L$ on $D$. On $E_n/n$, let $\sum_\ell \beta^{(n)}_\ell \le B$ and $|b^{(n)} - b| \le \Lambda_n$. Then
$$ E \sup_{t \le t_1} \Delta_n(t)^2 \le 3 e^{2 L t_1} \Big( E \Delta_n(0)^2 + \frac{4 t_1 c_L B}{n} + t_1^2 \Lambda_n^2 \Big) . $$ {#eq:epst-kurtz-bound}
In particular, if $\Lambda_n = O(n^{-1/2})$ and $\Delta_n(0) \le c_0 n^{-1/2}$ for a constant $c_0$, then $E \sup_{t \le t_1} \Delta_n(t) = O(n^{-1/2})$.
:::

The proof follows Darling and Norris [@darlingnorris2008, Section 4.1, pages 43 to 45], who combine Doob's $L^2$ inequality with Grönwall's lemma. The chain satisfies $x_n(t) = x_n(0) + \int_0^t b^{(n)}(x_n(s)) \, ds + M_n(t)$, where $M_n$ is a martingale of the size $n^{-1/2}$ by @lem:epst-chain-martingale. The difference from the solution then satisfies an integral inequality, and Grönwall's argument bounds it by the size of $M_n$. The lemma needs a finite set, so we stop the chain when it leaves a bounded set $K$. In part 1, $K$ is a tube around the path, and on a good event the chain does not leave it. As in @sec:epst-sellke, the letter $\tau$ with an index is a random time; here $\tau_K$ is the time of exit from $K$.

::: proof
1\. Grönwall's inequality. Let $e \ge 0$ be a bounded measurable function on $[0, t_2]$, with $e(t) \le c + L \int_0^t e(s) \, ds$ for $t \le t_2$. Put the inequality into itself $N$ times. Then
$$ e(t) \le c \sum_{k < N} \frac{(L t)^k}{k!} + \sup e \cdot \frac{(L t)^N}{N!} , $$
and $N \to \infty$ gives $e(t) \le c e^{L t}$. We prove this here because @thm:dep-gronwall asks for a continuous function, and our $e$ has jumps.

2\. The stopped chain. We condition on $X_n(0)$, so that the chain starts from a point. Let $K \subset \mathbb{R}^d$ be bounded, and let $\tau_K = \inf\{ t : x_n(t) \notin K \}$. As $E_n \subset \mathbb{Z}^d$, only finitely many states $X \in E_n$ have $X/n \in K$. Let $F_n$ be the set of these states and of the states $X + \ell$ with $\ell \in L$. If $x_n(0) \notin K$, then $\tau_K = 0$, and the identity below holds with $M_n = 0$. So let $x_n(0) \in K$. Up to the time $\tau_K$ the chain moves in $F_n$ with bounded rates, so it cannot explode before $\tau_K$. Let $\tilde X_n$ make the same jumps at the same times as $X_n$ up to $\tau_K$, and stay at $X_n(\tau_K)$ after it. Then $\tilde X_n$ is a minimal chain on $F_n$, with the rates of $X_n$ at the states in $nK$ and the rate 0 at the others. Let $B$ bound the total rate $\sum_\ell \beta^{(n)}_\ell$ on $K \cap E_n/n$. Apply @lem:epst-chain-martingale to $\tilde X_n$ and the function $f(X) = X$. Here $g(X) = n b^{(n)}(X/n)$ for $X/n \in K$ and $g(X) = 0$ otherwise, and $a \le n c_L B$. Divide by $n$. For $t \ge 0$,
$$ x_n(t \wedge \tau_K) = x_n(0) + \int_0^{t \wedge \tau_K} b^{(n)}(x_n(s)) \, ds + M_n(t) , $$
where $M_n$ is a martingale with $E \sup_{t \le t_1} |M_n(t)|^2 \le 4 t_1 c_L B/n$.

3\. The comparison. Let $b$ have the Lipschitz constant $L$ at all the points $x_n(s)$ with $s < \tau_K$ and $x(s)$ with $s \le t_1$, and let $|b^{(n)} - b| \le \Lambda$ on $K \cap E_n/n$. For $s < t_1 \wedge \tau_K$,
$$ |b^{(n)}(x_n(s)) - b(x(s))| \le \Lambda + L \Delta_n(s) . $$
Subtract $x(t) = x_0 + \int_0^t b(x(s)) \, ds$ from the identity of step 2. For $t \le t_1 \wedge \tau_K$ this gives
$$ \Delta_n(t) \le \Delta_n(0) + t_1 \Lambda + \sup_{s \le t_1} |M_n(s)| + L \int_0^t \Delta_n(s) \, ds . $$
By step 1, applied to each path on $[0, t_1 \wedge \tau_K]$,
$$ \sup_{t \le t_1 \wedge \tau_K} \Delta_n(t) \le G_n = e^{L t_1} \Big( \Delta_n(0) + t_1 \Lambda + \sup_{s \le t_1} |M_n(s)| \Big) . $$

4\. Part 1. The path is a compact subset of $U$. So there is $\varepsilon_0 > 0$ such that the tube $K$ of the points at a distance at most $\varepsilon_0$ from the path is a compact subset of $U$. Step 3 holds with $B = B_K$, $\Lambda = \Lambda^K_n$ and the Lipschitz constant $L$ of $b$ on $K$. Now $\Delta_n(0) \to 0$ in probability, $\Lambda^K_n \to 0$, and $\sup_{s \le t_1} |M_n(s)| \to 0$ in probability by Chebyshev's inequality. So $G_n \to 0$ in probability. Suppose that $G_n < \varepsilon_0$ and $\tau_K \le t_1$. The point $x_n(\tau_K)$ is not in $K$, so it is at a distance more than $\varepsilon_0$ from $x(\tau_K)$. Then $\Delta_n(\tau_K) > \varepsilon_0 > G_n$, which step 3 excludes. So on the event $G_n < \varepsilon_0$ we have $\tau_K > t_1$: the chain stays in $K$ and does not explode before $t_1$, and $\sup_{t \le t_1} \Delta_n(t) \le G_n$. This proves part 1.

5\. Part 2. Let $K$ be the ball of radius $R$ about 0. Step 3 holds with the constants $B$, $\Lambda_n$ and $L$ of part 2, for every $R$. As $(u + v + w)^2 \le 3(u^2 + v^2 + w^2)$,
$$ E \sup_{t \le t_1 \wedge \tau_K} \Delta_n(t)^2 \le 3 e^{2 L t_1} \Big( E \Delta_n(0)^2 + t_1^2 \Lambda_n^2 + \frac{4 t_1 c_L B}{n} \Big) . $$
The rates are at most $n B$ on all of $E_n$, so by @prop:ctq-nonexplosion the chain does not explode. It makes finitely many jumps before $t_1$, so its path is bounded on $[0, t_1]$, and $\tau_K > t_1$ for all large $R$. As $R \to \infty$, the supremum on the left increases to $\sup_{t \le t_1} \Delta_n(t)^2$. Monotone convergence gives @eq:epst-kurtz-bound. The last claim follows, as $E \sup \Delta_n \le (E \sup \Delta_n^2)^{1/2}$.
:::

::: example ex:epst-sir-kurtz (The SIR chain)
Take the SIR chain with $m \le n$, and let $D = \{ (s, i) : s, i \ge 0, \ s + i \le 2 \}$. Then $E_n/n \subset D$. On $D$ we have $s i \le 1$, so the total rate $\lambda s i + i$ is at most $B = \lambda + 2$. The jumps give $c_L = 2$. The Jacobian matrix of $b$ has the entries $-\lambda i$, $-\lambda s$, $\lambda i$ and $\lambda s - 1$. On $D$ the root of the sum of their squares is at most $\sqrt{12 \lambda^2 + (2 \lambda + 1)^2} \le 4 \lambda + 1$. As $D$ is convex, $b$ has the Lipschitz constant $L = 4 \lambda + 1$ on $D$. The solution of @eq:sirm-sir stays in $D$, since $s + i$ decreases. The rates do not depend on $n$, so $\Lambda_n = 0$. If $m = i_0 n$, then $\Delta_n(0) = 0$, and part 2 gives
$$ E \sup_{t \le t_1} \Delta_n(t) \le \sqrt{3} \, e^{(4 \lambda + 1) t_1} \sqrt{\frac{8 t_1 (\lambda + 2)}{n}} . $$
For $\lambda = 2$ and $t_1 = 15$ the factor $e^{135}$ makes this bound useless as a number. It gives the right rate in $n$, but not the size. We tested the rate with the function below and $\lambda = 2$, $i_0 = 0.01$. Over 200 runs, from the generator PCG with the seeds $(n, 3)$, the mean of $\sup_{t \le 15} |I(t)/n - i(t)|$, taken on a grid of step $0.001$, was $0.0534$ for $n = 1000$ and $0.0159$ for $n = 10\,000$. The ratio $3.4$ is close to $\sqrt{10} = 3.2$. For $n = 100$ the mean was $0.1508$, but this number says little about the rate. There the chain starts with one infected person, and about half of the runs die out early. For such a run the supremum is near the peak $0.163$ of $i$.
:::

```go file=examples/C23/stochastic/chains.go region=sirchain
// SIRChain runs the Markov SIR chain from (n, m) up to the time tmax or to the end, with the
// rate lambda S I / n of an infection and the rate I of a recovery. It returns the jump states.
func SIRChain(n, m int, lambda, tmax float64, r *rand.Rand) []Point {
    t, s, i, path := 0.0, n, m, []Point{{0, n, m}}
    for i > 0 {
        up := lambda * float64(s) * float64(i) / float64(n)
        total := up + float64(i)
        t += r.ExpFloat64() / total
        if t > tmax {
            break
        }
        if r.Float64()*total < up {
            s, i = s-1, i+1
        } else {
            i--
        }
        path = append(path, Point{t, s, i})
    }
    return path
}
```

Britton and Pardoux [@brittonpardoux2018, Theorem 2.2.7, page 31] prove the law of large numbers for these chains with almost sure convergence. They also give the next term [@brittonpardoux2018, Theorem 2.3.2, pages 34 and 35]. Let the rates $\beta_\ell$ not depend on $n$, let $b$ be continuously differentiable, and let $x_n(0) = \lfloor n x_0 \rfloor/n$. Then the process $\sqrt n (x_n(t) - x(t))$ converges in law to the Gaussian process $V$ that solves
$$ V(t) = \int_0^t \nabla b(x(s)) \, V(s) \, ds + \sum_{\ell \in L} \ell \int_0^t \sqrt{\beta_\ell(x(s))} \, dB_\ell(s) , $$
where the $B_\ell$ are independent standard Brownian motions. We state this result without proof. It says that the deviations of @fig:epst-kurtz have the size $n^{-1/2}$, as in the test above.

::: pitfall pit:epst-kurtz-one-case (The equation from one case)
With $m = 1$ we have $x_n(0) = (1, 1/n) \to (1, 0)$, and the solution from $(1, 0)$ stays at $(1, 0)$. Part 1 still holds, but it says only that nothing happens on $[0, t_1]$ for a fixed $t_1$. Britton and Pardoux note the same: "if the initial fraction of infected is zero, then the fraction of infected is zero for all" times [@brittonpardoux2018, page 31]. A major outbreak from one case does occur, but later. At the start the mean of $I$ grows with the rate $\lambda - 1$, so the outbreak needs a time of about $\ln n/(\lambda - 1)$ to reach a fraction of the town. This time is random, as the run with $n = 100$ in @fig:epst-kurtz shows.
:::

::: check chk:epst-kurtz
1. Write the set $L$, the rates $\beta_\ell$ and the drift $b$ for the SIS chain with the rates $\lambda I (n - I)/n$ of an infection and $I$ of a recovery.
2. In the proof of @thm:epst-kurtz, why is the chain stopped at its exit from $K$ before @lem:epst-chain-martingale is used?
3. If $n$ grows by the factor 100, by which factor does the bound @eq:epst-kurtz-bound on $E \sup_{t \le t_1} \Delta_n(t)$ fall, when $\Delta_n(0) = 0$ and $\Lambda_n = 0$?
:::
