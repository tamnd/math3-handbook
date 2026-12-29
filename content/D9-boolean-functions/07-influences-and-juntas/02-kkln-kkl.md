---
title: The theorem of Kahn, Kalai and Linial
---

In this section $f$ is Boolean, with values in $\{-1, 1\}$. We prove that some coordinate of $f$ has an influence of order at least $\operatorname{Var}(f) \ln n / n$. The proof has three parts. A lemma shows that the derivative $D_i f$ has little Fourier weight at low degrees when $\operatorname{Inf}_i[f]$ is small. A sum of this lemma over $i$ gives a lower bound on $\operatorname{MaxInf}[f]$ in terms of $\mathbf{I}[f]$. A comparison with the mean influence $\mathbf{I}[f]/n$ then gives the theorem.

## A derivative that is often zero

By @def:infl-derivative, the value $D_i f(x) = \frac{1}{2}(f(x^{i \to 1}) - f(x^{i \to -1}))$ is $0$, $1$ or $-1$ for a Boolean $f$. It is not $0$ exactly when $i$ is a pivotal coordinate for $f$ at $x$. So $D_i f$ is $0$ outside a set of probability $\operatorname{Inf}_i[f]$, and $(D_i f)^2$ is the indicator of this set. @fig:kkln-derivative shows two examples on $9$ bits.

::: figure fig:kkln-derivative {fig=d9-kkln-derivative width=0.85}
The values of $D_1 f$ for $f = \mathrm{Maj}_9$ (left) and for $f = \mathrm{Tribes}_{3, 3}$ (right), at the $256$ choices of $x_2, \dots, x_9$. Each small square is one choice; a filled square has $D_1 f = 1$, and an empty square has $D_1 f = 0$. Both functions are increasing, so the value $-1$ does not occur. The filled squares are $70$ and $49$ of the $256$, so $\operatorname{Inf}_1[\mathrm{Maj}_9] = 70/256$ and $\operatorname{Inf}_1[\mathrm{Tribes}_{3, 3}] = 49/256$.
:::

Chapter 6 showed that small sets expand under noise (@prop:hypc-small-set). In the language of coefficients, a function that is $0$ outside a small set loses most of its weight under the noise operator $T_\rho$. Since $T_\rho$ multiplies the coefficient at $S$ by $\rho^{|S|}$ (@prop:nstb-noise-operator), most of the weight of such a function must be at high degrees. The next lemma makes this exact for $D_i f$.

::: lemma lem:kkln-derivative (Low degrees of a derivative) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ and $i \in [n]$. Then

$$ \sum_{S \ni i} 3^{1 - |S|} \, \hat{f}(S)^2 \le \operatorname{Inf}_i[f]^{3/2} . $$ {#eq:kkln-derivative}

So for each $k \ge 1$, $\sum_{S \ni i, \, |S| \le k} \hat{f}(S)^2 \le 3^{k-1} \operatorname{Inf}_i[f]^{3/2}$.
:::

::: proof
Let $g = D_i f$ and $\rho = 1/\sqrt{3}$. By @eq:infl-derivative, $g = \sum_{S \ni i} \hat{f}(S) \, \chi_{S \setminus \{i\}}$, and the sets $S \setminus \{i\}$ are distinct. By @eq:nstb-noise-operator, $T_\rho g = \sum_{S \ni i} \rho^{|S| - 1} \hat{f}(S) \, \chi_{S \setminus \{i\}}$. Parseval's identity (@thm:wcub-parseval) gives

$$ \lVert T_\rho g \rVert_2^2 = \sum_{S \ni i} 3^{1 - |S|} \, \hat{f}(S)^2 . $$

Part 2 of @thm:hypc-two-four applies, since $\rho = 1/\sqrt{3}$, and gives $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_{4/3}$. The values of $g$ are $-1$, $0$ and $1$, so $|g(x)|^{4/3} = g(x)^2$ at each point. Then $\mathbb{E}|g|^{4/3} = \mathbb{E}[g^2] = \operatorname{Inf}_i[f]$ by @def:infl-derivative, and $\lVert g \rVert_{4/3}^2 = \operatorname{Inf}_i[f]^{3/2}$. This is @eq:kkln-derivative. For the second claim, each $S$ with $|S| \le k$ has $3^{1 - |S|} \ge 3^{1 - k}$.
:::

The lemma needs the values $-1$, $0$, $1$ of $D_i f$. For the real function $f = \varepsilon x_1$ with $0 < \varepsilon < 1$, the left side of @eq:kkln-derivative is $\varepsilon^2$ and the right side is $\varepsilon^3$. The proof also needs $D_i f$ and not the Laplacian $L_i f = x_i D_i f$. The same steps with $L_i f$ give the weight $3^{-|S|}$ in place of $3^{1 - |S|}$, so the bound is weaker by a factor $3$. Both functions have $\operatorname{Inf}_i[f]$ as their mean square, but $D_i f$ has one degree less.

The meaning of the lemma is this. If $\operatorname{Inf}_i[f] = \delta$, then the weight of the sets $S \ni i$ with $|S| \le k$ is at most $3^{k-1} \sqrt{\delta}$ times $\delta$, the total weight of the sets $S \ni i$. For small $\delta$ and small $k$ this is a small part of the total. @fig:kkln-weights shows the weights of the lemma for one coordinate of tribes.

::: figure fig:kkln-weights {fig=d9-kkln-weights width=0.85}
The light bars show the weight $\sum_{S \ni 1, \, |S| = k} \hat{f}(S)^2$ at each degree $k$ for $f = \mathrm{Tribes}_{3, 5}$ on $15$ bits. The dark bars show this weight times $3^{1 - k}$, the weight of $T_\rho D_1 f$ at degree $k - 1$ with $\rho = 1/\sqrt{3}$. The light bars add up to $\operatorname{Inf}_1[f] \approx 0.1465$. The dark bars add up to $0.0426$, below the bound $\operatorname{Inf}_1[f]^{3/2} \approx 0.0561$ of @lem:kkln-derivative.
:::

## A lower bound from the total influence

We sum the lemma over all coordinates. This gives a lower bound on the largest influence in terms of $\mathbf{I}[f]$. Recall that $\operatorname{Var}(f) = 0$ exactly when $f$ is constant, since the uniform measure gives each point a positive weight.

::: proposition prop:kkln-edge (Influences and total influence) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ be not constant, and let $I' = \mathbf{I}[f] / \operatorname{Var}(f)$. Then $I' \ge 1$, and

$$ \operatorname{MaxInf}[f] \ge \frac{9}{I'^2} \, 9^{-I'} . $$ {#eq:kkln-edge}
:::

::: proof
Since $f$ is not constant, $\operatorname{Var}(f) > 0$, and $I' \ge 1$ by the inequality of Poincaré (@thm:infl-poincare). Let $M = \operatorname{MaxInf}[f]$. Sum @eq:kkln-derivative over $i \in [n]$. A set $S$ contains $|S|$ coordinates, so its term comes $|S|$ times:

$$ \sum_{S \ne \emptyset} |S| \, 3^{1 - |S|} \, \hat{f}(S)^2 \le \sum_{i=1}^n \operatorname{Inf}_i[f]^{3/2} \le M^{1/2} \sum_{i=1}^n \operatorname{Inf}_i[f] = M^{1/2} \, \mathbf{I}[f] . $$

On the left, $|S| \ge 1$. By @prop:wcub-mean-variance, the numbers $p_S = \hat{f}(S)^2 / \operatorname{Var}(f)$ with $S \ne \emptyset$ are the law of a random nonempty set $\boldsymbol{S}$. By @prop:infl-fourier, $\mathbb{E}|\boldsymbol{S}| = \mathbf{I}[f] / \operatorname{Var}(f) = I'$, since the empty set adds $0$ to $\mathbf{I}[f]$. The function $t \mapsto 3^{-t}$ is convex, so Jensen's inequality (@thm:jensen) gives $\mathbb{E}[3^{-|\boldsymbol{S}|}] \ge 3^{-I'}$. Hence

$$ \sum_{S \ne \emptyset} |S| \, 3^{1 - |S|} \, \hat{f}(S)^2 \ge 3 \operatorname{Var}(f) \, \mathbb{E}\big[3^{-|\boldsymbol{S}|}\big] \ge 3 \operatorname{Var}(f) \, 3^{-I'} . $$

The two bounds give $3 \operatorname{Var}(f) \, 3^{-I'} \le M^{1/2} \, \mathbf{I}[f]$, that is, $M^{1/2} \ge 3 \cdot 3^{-I'} / I'$. Square both sides.
:::

The bound is exact for a dictator $f = x_1$. There $I' = 1$, and @eq:kkln-edge gives $\operatorname{MaxInf}[f] \ge 9 \cdot 9^{-1} = 1$. For larger $I'$ the bound falls fast. The table gives it for the majority of $9$ bits and for three tribes functions, with $s = s_w$. The numbers are from `examples/D9/kkl`.

| $f$ | $n$ | $\operatorname{MaxInf}[f]$ | $\operatorname{Var}(f)$ | $I'$ | bound @eq:kkln-edge |
| --- | --- | --- | --- | --- | --- |
| $x_1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\mathrm{Maj}_9$ | $9$ | $0.2734$ | $1$ | $2.4609$ | $0.00666$ |
| $\mathrm{Tribes}_{3, 5}$ | $15$ | $0.1465$ | $0.9993$ | $2.1996$ | $0.0148$ |
| $\mathrm{Tribes}_{4, 10}$ | $40$ | $0.0699$ | $0.9976$ | $2.8038$ | $0.00242$ |
| $\mathrm{Tribes}_{5, 21}$ | $105$ | $0.0331$ | $0.9993$ | $3.4803$ | $0.000355$ |

For these small functions the bound is far below the truth. Its strength is that it does not depend on $n$. If $\mathbf{I}[f] \le K$ and $f$ is balanced, some coordinate has influence at least $9 K^{-2} 9^{-K}$, even if $n$ is a million. The edge isoperimetric inequality of Chapter 2 (@thm:infl-edge-isoperimetry) bounds $\mathbf{I}[f]$ below in terms of the measure of a set. @prop:kkln-edge bounds it below in terms of the largest influence: if all influences are at most $\delta$, then $9^{I'} I'^2 \ge 9 / \delta$.

## The theorem

The proof of the theorem compares two lower bounds on $\operatorname{MaxInf}[f]$: the mean influence $\mathbf{I}[f]/n$, and the bound of @prop:kkln-edge. The first is good when $\mathbf{I}[f]$ is large, and the second is good when it is small.

::: theorem thm:kkln-kkl (Kahn, Kalai and Linial) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Then some coordinate $i$ has

$$ \operatorname{Inf}_i[f] \ge \frac{\operatorname{Var}(f) \, \ln n}{n \ln 81} . $$ {#eq:kkln-kkl}
:::

This is the **theorem of Kahn, Kalai and Linial** [@kahnkalailinial1988]. The constant is $1/\ln 81 \approx 0.2276$.

The plan of the proof has four steps.

1. Put $a = 1/\ln 81$ and $I' = \mathbf{I}[f]/\operatorname{Var}(f)$.
2. If $I' \ge a \ln n$, the mean influence is large enough.
3. If $I' < a \ln n$, then $n > 81$, and @prop:kkln-edge gives an influence of at least $9/(a^2 (\ln n)^2 \sqrt{n})$.
4. The inequality $9 \sqrt{n} \ge a^3 (\ln n)^3$ shows that this is at least $a \ln n/n$.

::: proof
If $f$ is constant, then $\operatorname{Var}(f) = 0$ and @eq:kkln-kkl says $\operatorname{Inf}_i[f] \ge 0$. Let $f$ be not constant, so $\operatorname{Var}(f) > 0$ and $I' \ge 1$ by @prop:kkln-edge. Put $a = 1/\ln 81$ and $M = \operatorname{MaxInf}[f]$.

Case 1: $I' \ge a \ln n$. The largest influence is at least the mean, so $M \ge \mathbf{I}[f]/n = I' \operatorname{Var}(f)/n \ge a \operatorname{Var}(f) \ln n / n$.

Case 2: $I' < a \ln n$. Since $I' \ge 1$, we have $\ln n > 1/a = \ln 81$, so $n > 81$. The function $t \mapsto 9 \, t^{-2} \, 9^{-t}$ decreases on $t > 0$. So @prop:kkln-edge gives $M \ge 9 \, (a \ln n)^{-2} \, 9^{-a \ln n}$. Here $a \ln 9 = \ln 9 / \ln 81 = \frac{1}{2}$, so $9^{-a \ln n} = e^{-(\ln n)/2} = n^{-1/2}$, and

$$ M \ge \frac{9}{a^2 (\ln n)^2 \sqrt{n}} . $$

Since $\operatorname{Var}(f) \le 1$, it is enough to show that this is at least $a \ln n / n$, that is, $9 \sqrt{n} \ge a^3 (\ln n)^3$. Put $L = \ln n$. The function $L^3 e^{-L/2}$ has the derivative $(3 L^2 - \frac{1}{2} L^3) e^{-L/2}$, so on $L > 0$ its largest value is at $L = 6$, and this value is $216 e^{-3} \approx 10.754$. With $a^3 \approx 0.011784$, we get $a^3 L^3 / \sqrt{n} = a^3 L^3 e^{-L/2} \le 0.127 < 9$.
:::

The proof has room in case 2. There it is enough that $9^{a \ln n} = n^{a \ln 9}$ is at most $n / (a \ln n)^3$ times a constant. If $a \ln 9 < 1$, this holds for all large $n$. So for large $n$ the proof gives each constant below $1 / \ln 9 \approx 0.455$ in place of $1/\ln 81$. A finer proof gives more. By [@odonnell2014, Exercise 9.30 (c)], each Boolean $f$ has $\operatorname{MaxInf}[f] \ge \frac{1}{2} \operatorname{Var}(f) \ln n / n \cdot (1 - o(1))$ as $n \to \infty$. The notes of that chapter say that this constant $\frac{1}{2}$ is the best known, and that it first appeared in the paper of Falik and Samorodnitsky [@faliksamorodnitsky2007].

The order $\ln n / n$ cannot be improved. By parts 2 and 4 of @prop:infl-tribes, the tribes functions with $s = s_w$ have $\operatorname{Var}(f) \to 1$ and $\operatorname{Inf}_i[f] = \frac{\ln n}{n} (1 + o(1))$ as $w \to \infty$. So no bound $c \operatorname{Var}(f) \ln n / n$ with $c > 1$ holds for all $n$. For large $n$ the best constant is thus between $\frac{1}{2}$ and $1$. For small $n$ the theorem is weak. For $n < 81$ the factor $\ln n / \ln 81$ is less than $1$, and the bound $\operatorname{Var}(f)/n$ of Poincaré is better. For $n = 7090$ and a balanced $f$, @eq:kkln-kkl gives $0.000285$, twice the bound $1/n$ of Poincaré.

## Transitive functions

In some functions all coordinates play the same part. Let $\pi$ be a permutation of $[n]$, and write $x \circ \pi$ for the point with the coordinates $(x \circ \pi)_k = x_{\pi(k)}$. A function $f$ on $\{-1, 1\}^n$ is a **transitive function** if for all $i, j \in [n]$ there is a permutation $\pi$ with $\pi(j) = i$ and $f(x \circ \pi) = f(x)$ for all $x$. The group of permutations acts on the coordinates, and each such $\pi$ leaves $f$ unchanged.

All influences of a transitive $f$ are equal. Let $\pi$ be as above and $y = x \circ \pi$. The point $x^{\oplus i} \circ \pi$ is $y$ with the coordinate $\pi^{-1}(i) = j$ changed, so $f(x^{\oplus i}) = f(x^{\oplus i} \circ \pi) = f(y^{\oplus j})$. If $x$ is uniform, then $y$ is uniform, so $\operatorname{Inf}_i[f] = \Pr[f(y) \ne f(y^{\oplus j})] = \operatorname{Inf}_j[f]$.

::: corollary cor:kkln-transitive (Transitive functions) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ be transitive. Then each coordinate has $\operatorname{Inf}_i[f] \ge \operatorname{Var}(f) \ln n / (n \ln 81)$, and

$$ \mathbf{I}[f] \ge \frac{\operatorname{Var}(f) \, \ln n}{\ln 81} . $$
:::

::: proof
All influences are equal, so each one is $\operatorname{MaxInf}[f]$, and @thm:kkln-kkl gives the first claim. Then $\mathbf{I}[f] = n \operatorname{MaxInf}[f]$.
:::

The main examples are graph properties. Let the $n = \binom{N}{2}$ bits be the pairs of vertices of $[N]$, with $x_e = -1$ when the edge $e$ is in the graph. A property of graphs that is closed under isomorphism, as in @def:gnp-monotone, gives a Boolean function $f$, with $f = -1$ on the graphs that have the property. For two edges $\{a, b\}$ and $\{c, d\}$, a permutation $\sigma$ of the vertices with $\sigma(c) = a$ and $\sigma(d) = b$ maps $\{c, d\}$ to $\{a, b\}$, and it maps graphs to isomorphic graphs. So $f$ is transitive, and its total influence is at least $\operatorname{Var}(f) \ln n / \ln 81$. Chapter 8 proves a form of this bound for biased bits, and gets the sharp thresholds of graph properties from it.

Take the property "no vertex is isolated" with $N = 6$, so $n = 15$. Of the $2^{15} = 32768$ graphs, $27449$ have no isolated vertex. A program finds $\operatorname{Inf}_e[f] = 1577/16384 \approx 0.0963$ for each edge $e$, $\operatorname{Var}(f) \approx 0.5439$ and $\mathbf{I}[f] \approx 1.4438$. The corollary gives $\mathbf{I}[f] \ge 0.5439 \cdot \ln 15 / \ln 81 \approx 0.3352$. Here $n < 81$, and the bound $\mathbf{I}[f] \ge \operatorname{Var}(f)$ of Poincaré is better. For $N = 1000$ there are $n = 499500$ bits, and the factor $\ln n / \ln 81 \approx 2.99$ is larger than $1$.

::: check chk:kkln-kkl

1. What does @prop:kkln-edge give for the parity $x_1 x_2$, and what is the true largest influence?
2. In the proof of @thm:kkln-kkl, where does the condition $n > 81$ come from?
3. Why does @lem:kkln-derivative fail for the function $\frac{1}{2} x_1$?
4. A transitive balanced $f$ has $n = 10^6$ bits. What lower bound on $\mathbf{I}[f]$ does @cor:kkln-transitive give?
:::
