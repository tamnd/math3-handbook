---
title: Learning from losses and the Hedge algorithm
---

This section leaves games for a moment. A learner faces an unknown sequence of losses, one round at a time, and she wants to lose not much more than the best single action would have lost. The sequence may come from other players, from nature, or from an enemy who knows her algorithm. In this section the learner minimizes her loss.

## The model

The learner has $m$ actions, the numbers $1, \dots, m$. At each round $t = 1, \dots, T$ three things happen.

1. The learner chooses a mixed strategy $p_t \in \Delta_m$. Its entry $p_{t,j}$ is the probability of the action $j$.
2. The adversary chooses a loss vector $\ell_t \in [0, 1]^m$. Its entry $\ell_{t,j}$ is the loss of the action $j$ at the round $t$.
3. The learner suffers the loss $p_t \cdot \ell_t = \sum_j p_{t,j} \ell_{t,j}$, and she sees the whole vector $\ell_t$.

An algorithm is a rule that gives $p_t$ as a function of $\ell_1, \dots, \ell_{t-1}$. The adversary is adaptive: $\ell_t$ may be any function of $p_1, \dots, p_t$ and of the earlier losses. So the adversary may know the algorithm and the mixed strategy $p_t$ before he chooses $\ell_t$. The loss $p_t \cdot \ell_t$ is the mean loss of a learner who draws her action $J_t$ with the law $p_t$, as in the mixed strategies of Chapter 1. We come back to the drawn actions at the end of the section.

For $j \in [m]$ and $T \ge 1$ write
$$ L_{T,j} = \sum_{t = 1}^T \ell_{t,j} , \qquad L_T = \sum_{t = 1}^T p_t \cdot \ell_t $$
for the total loss of the action $j$ and the total loss of the learner.

::: definition def:creq-external-regret (External regret) {lean="none: the regret of an online algorithm is not formalized"}
The **external regret** of the learner after $T$ rounds is
$$ R_T = L_T - \min_{j \in [m]} L_{T,j} = \sum_{t = 1}^T p_t \cdot \ell_t - \min_{j \in [m]} \sum_{t = 1}^T \ell_{t,j} . $$ {#eq:creq-regret}
:::

So $R_T$ compares the learner with the best fixed action in hindsight. It can be negative. Where no other kind of regret is in view, we say simply "the regret". The word "external" separates this comparison from the swap regret of @sec:creq-swap-regret, which compares the learner with her own play changed by a map $\phi : [m] \to [m]$.

::: definition def:creq-no-regret-algorithm (No-regret algorithm) {lean="none: the regret of an online algorithm is not formalized"}
Let there be one algorithm $\mathcal{A}_T$ for each horizon $T \ge 1$, which knows $T$ in advance. The family $(\mathcal{A}_T)$ is a **no-regret algorithm** if
$$ \frac1T \sup R_T(\mathcal{A}_T) \to 0 \qquad (T \to \infty) , $$
where the supremum runs over all adaptive adversaries with losses in $[0, 1]^m$.
:::

An algorithm that does not know $T$ can restart a known-horizon algorithm on the rounds $1$, $2$ to $3$, $4$ to $7$, and so on, with doubled horizons; @exr:creq-doubling shows that this costs a constant factor $2 + \sqrt2$ in the bound of Hedge.

## Why the learner must mix

A deterministic learner chooses a point mass $p_t = e_{j_t}$ at each round. Against her the adversary puts the loss $1$ on the action $j_t$ and the loss $0$ on the others. Then $L_T = T$, and $\sum_j L_{T,j} = T$, so the best action has $\min_j L_{T,j} \le T/m$. So
$$ R_T \ge T \Bigl( 1 - \frac1m \Bigr) , $$
and no deterministic learner is a no-regret algorithm. The adversary here uses his knowledge of $p_t$. A learner who mixes denies him this: he knows $p_t$, but not the action that she will draw.

::: example ex:creq-follow-leader (Follow the leader)
The most natural deterministic rule plays at each round an action with the least total loss so far, with ties broken toward the action $1$. This is fictitious play (@def:zsum-fictitious-play) for a single learner. Let $m = 2$, and let the losses be $\ell_1 = (\frac12, 0)$, then $(0, 1)$ at the even rounds and $(1, 0)$ at the odd rounds after the first. The rule plays the action $1$ at round $1$, then the action $2$, then $1$, and so on, and each time it plays the action that is about to lose $1$. The program finds the exact values for $T = 1000$: the learner loses $\frac{1999}{2}$, the best action loses $\frac{999}{2}$, and $R_T = 500 = T/2$. The sequence does not even depend on the learner.
:::

## The Hedge algorithm

The Hedge algorithm keeps one weight for each action. It lowers the weight of an action by a factor that is exponential in its loss, and it plays the normalized weights. So an action with a large total loss gets a small probability, but no action gets the probability $0$.

::: algorithm alg:creq-hedge (Hedge) {lean="none: the algorithm is not formalized"}
Input: the number $m$ of actions, a rate $\eta > 0$ and the horizon $T$.
1. set $w_{1,j} = 1$ for $j = 1, \dots, m$
2. for $t = 1, \dots, T$:
3. | let $W_t = \sum_j w_{t,j}$, and play $p_{t,j} = w_{t,j} / W_t$ for each $j$
4. | see $\ell_t$, and set $w_{t+1,j} = w_{t,j} \, e^{-\eta \ell_{t,j}}$ for each $j$
:::

By induction, $w_{t,j} = e^{-\eta L_{t-1,j}}$, with $L_{0,j} = 0$. So the learner plays $p_{t,j} \propto e^{-\eta L_{t-1,j}}$, a smooth form of "follow the leader". For $\eta \to \infty$ it puts all its weight on the leaders, and for $\eta \to 0$ it plays the uniform strategy. We call it **Hedge**, the name of Freund and Schapire, who adapted the weighted majority algorithm of Littlestone and Warmuth [@freundschapire1997, Section 2]; their parameter is $\beta = e^{-\eta}$. Karlin and Peres call it the multiplicative weights algorithm [@karlinperes2017, Section 18.3.2], and the survey of Arora, Hazan and Kale shows its uses in many fields [@arorahazankale2012].

::: theorem thm:creq-hedge (Regret of Hedge) {lean="none: the regret of an online algorithm is not formalized; @exr:creq-lean-hedge-sum checks the sum of the per-round bounds"}
Let $m \ge 1$, $\eta > 0$ and $T \ge 1$. A learner who minimizes her loss with the Hedge algorithm at the rate $\eta$ has, against every adaptive adversary with losses in $[0, 1]^m$,
$$ R_T \le \frac{\ln m}{\eta} + \frac{\eta T}{8} . $$ {#eq:creq-hedge-bound}
For $m \ge 2$ and $\eta = \sqrt{8 \ln m / T}$ this gives
$$ R_T \le \sqrt{\frac{T}{2} \ln m} . $$ {#eq:creq-hedge-tuned}
So Hedge with this rate is a no-regret algorithm.
:::

::: proof
Fix a round $t$. On the finite probability space $[m]$ with the law $p_t$, let $X(j) = \ell_{t,j}$. Then $X$ takes values in $[0, 1]$, and $\mathbb{E}[X] = p_t \cdot \ell_t$. Since $w_{t+1,j} = w_{t,j} e^{-\eta \ell_{t,j}}$,
$$ \frac{W_{t+1}}{W_t} = \sum_j \frac{w_{t,j}}{W_t} e^{-\eta \ell_{t,j}} = \sum_j p_{t,j} e^{-\eta \ell_{t,j}} = \mathbb{E}\bigl[ e^{-\eta X} \bigr] . $$
Let $Y = X - \mathbb{E}[X]$. Then $\mathbb{E}[Y] = 0$, and $Y$ lies in the interval $[-\mathbb{E}[X], 1 - \mathbb{E}[X]]$, of length $1$. By Hoeffding's lemma (@lem:lln-hoeffding-lemma) with the parameter $-\eta$, $\mathbb{E}[e^{-\eta Y}] \le e^{\eta^2 / 8}$. So
$$ \frac{W_{t+1}}{W_t} = e^{-\eta \mathbb{E}[X]} \, \mathbb{E}\bigl[ e^{-\eta Y} \bigr] \le \exp\Bigl( -\eta \, p_t \cdot \ell_t + \frac{\eta^2}{8} \Bigr) . $$ {#eq:creq-hedge-step}
This holds for every vector $\ell_t$, so it holds whatever the adversary does. Multiply @eq:creq-hedge-step over $t = 1, \dots, T$. Since $W_1 = m$,
$$ W_{T+1} \le m \exp\Bigl( -\eta L_T + \frac{\eta^2 T}{8} \Bigr) . $$
On the other side, the weights are positive, so for every action $j$,
$$ W_{T+1} \ge w_{T+1,j} = e^{-\eta L_{T,j}} . $$
Take logarithms of the two bounds: $-\eta L_{T,j} \le \ln m - \eta L_T + \eta^2 T / 8$. Divide by $\eta$. This gives $L_T - L_{T,j} \le \ln m / \eta + \eta T / 8$ for every $j$, which is @eq:creq-hedge-bound.

The right side of @eq:creq-hedge-bound is smallest where its derivative $-\ln m / \eta^2 + T / 8$ is $0$, at $\eta = \sqrt{8 \ln m / T}$. There both terms equal $\sqrt{T \ln m / 8}$, and their sum is $2 \sqrt{T \ln m / 8} = \sqrt{(T/2) \ln m}$. Divided by $T$, this tends to $0$.
:::

The proof follows the total weight $W_t$, a potential. The weight of the best action bounds it from below, and the losses of the learner push it down. The two terms of @eq:creq-hedge-bound have two sources. The term $\ln m / \eta$ is the price of the start: all actions start with the same weight, and the best action has only the share $\frac1m$. The term $\eta T / 8$ is the price of speed: at each round Hoeffding's lemma loses $\eta^2 / 8$.

For $m = 10$ actions and $T = 1000$ rounds the program gives $\eta = \sqrt{8 \ln 10 / 1000} \approx 0.13572$ and the bound $\sqrt{500 \ln 10} \approx 33.931$. This is about $3.4$ percent of the largest possible loss $T$. @fig:creq-hedge compares the bound with the regret of Hedge against random losses.

::: figure fig:creq-hedge {fig=c21-creq-hedge width=0.8}
The regret $R_T$ of Hedge with $m = 10$ actions and the rate $\eta = \sqrt{8 \ln m / T}$, against losses that are independent fair bits, for horizons $T$ from $10$ to $1000$. The dots are the means over $100$ seeds, with bars of two standard errors. The line is the bound $\sqrt{(T/2) \ln m}$ of @thm:creq-hedge.
:::

::: example ex:creq-hedge-alternating (An adversary who alternates)
Let $m = 2$, and let the losses alternate: $\ell_t = (1, 0)$ for odd $t$ and $\ell_t = (0, 1)$ for even $t$. Hedge starts with $p_1 = (\frac12, \frac12)$ and loses $\frac12$. Then the action $1$ has the total loss $1$, so $p_2 = \frac{1}{1 + e^{-\eta}} (e^{-\eta}, 1)$, and at the round $2$ the learner loses $p_{2,2} = \frac{1}{1 + e^{-\eta}}$. After the round $2$ both actions have the total loss $1$, and $p_3 = (\frac12, \frac12)$ again. So each pair of rounds costs the learner $\frac12 + \frac{1}{1 + e^{-\eta}}$, and each action loses exactly $1$ in each pair. After $T = 2k$ rounds,
$$ R_T = k \Bigl( \frac{1}{1 + e^{-\eta}} - \frac12 \Bigr) = \frac{k (1 - e^{-\eta})}{2 (1 + e^{-\eta})} = \frac{k}{2} \tanh \frac{\eta}{2} . $$
Since $\tanh x \le x$ for $x \ge 0$, this is at most $k \eta / 4 = \eta T / 8$, and for small $\eta$ it is close to $\eta T / 8$. So the second term of @eq:creq-hedge-bound cannot be made smaller. For $T = 1000$ and the rate $\eta = \sqrt{8 \ln 2 / 1000} \approx 0.074466$ of @eq:creq-hedge-tuned, the program gives $R_T \approx 9.3039$. The bound is $\sqrt{500 \ln 2} \approx 18.616$, so the regret is $0.4998$ times the bound. With a fixed $\eta$ the regret grows linearly in $T$. This is why the rate must fall with the horizon.
:::

## Lower bounds

The order $\sqrt{T}$ in @thm:creq-hedge is the right order. Random losses show this, since no algorithm can predict a fair coin.

::: proposition prop:creq-lower-two (A lower bound with two actions) {lean="none: the regret of an online algorithm is not formalized"}
Let $m = 2$ and $T \ge 1$. For every algorithm there is a sequence of losses $\ell_t \in \{(1, 0), (0, 1)\}$ with $R_T \ge \sqrt{T / 12}$.
:::

::: proof
Let $b_1, \dots, b_T$ be independent fair bits in $\{0, 1\}$, and let $\ell_t = (b_t, 1 - b_t)$. The algorithm chooses $p_t$ as a function of $b_1, \dots, b_{t-1}$, so $p_t$ is independent of $b_t$. Thus
$$ \mathbb{E}[p_t \cdot \ell_t] = \mathbb{E}[p_{t,1}] \, \mathbb{E}[b_t] + \mathbb{E}[p_{t,2}] \, \mathbb{E}[1 - b_t] = \tfrac12 , $$
and $\mathbb{E}[L_T] = T/2$. Let $B = b_1 + \dots + b_T$. Then $L_{T,1} = B$ and $L_{T,2} = T - B$, so $\min_j L_{T,j} = \frac T2 - \lvert B - \frac T2 \rvert$, and
$$ \mathbb{E}[R_T] = \mathbb{E} \, \Bigl\lvert B - \frac T2 \Bigr\rvert = \frac12 \mathbb{E} \lvert X \rvert , \qquad X = \sum_{t = 1}^T x_t , \quad x_t = 2 b_t - 1 \in \{-1, 1\} . $$
The $x_t$ are independent with mean $0$ and $x_t^2 = 1$. Expand $X^2$ and $X^4$. A product of the $x_t$ in which some $x_t$ has an odd power has mean $0$. So $\mathbb{E}[X^2] = T$, and the terms of $X^4$ with nonzero mean are the $T$ terms $x_t^4$ and the $3 T (T - 1)$ terms $x_t^2 x_{t'}^2$ with $t \ne t'$. So $\mathbb{E}[X^4] = 3 T^2 - 2 T \le 3 T^2$. By Hölder's inequality (@thm:lsp-holder) with the exponents $\frac32$ and $3$, for the functions $\lvert X \rvert^{2/3}$ and $\lvert X \rvert^{4/3}$,
$$ T = \mathbb{E}\bigl[ \lvert X \rvert^{2/3} \lvert X \rvert^{4/3} \bigr] \le \bigl( \mathbb{E} \lvert X \rvert \bigr)^{2/3} \bigl( \mathbb{E}[X^4] \bigr)^{1/3} \le \bigl( \mathbb{E} \lvert X \rvert \bigr)^{2/3} (3 T^2)^{1/3} . $$
So $\mathbb{E} \lvert X \rvert \ge T^{3/2} / (3 T^2)^{1/2} = \sqrt{T/3}$, and $\mathbb{E}[R_T] \ge \sqrt{T/12}$. The mean over the $2^T$ sequences of bits is at least $\sqrt{T/12}$, so at least one sequence gives $R_T \ge \sqrt{T/12}$.
:::

The proof gives more than the proposition: on these random losses every algorithm has the same mean regret $\mathbb{E} \lvert B - T/2 \rvert$. For $T = 1000$ the program computes it exactly from the binomial law: it is $12.6125$, while $\sqrt{T / 12} \approx 9.1287$. For two actions the best possible bound is known. Cover proved in 1965 that the least regret that an algorithm can guarantee against all sequences in $\{0, 1\}^2$ is $\sqrt{T / (2 \pi)} \, (1 + o(1))$, and that the random losses of the proof are the worst case [@karlinperes2017, Theorem 18.5.5]. For $T = 1000$ the program gives $\sqrt{T / (2 \pi)} \approx 12.616$. For comparison, Hedge guarantees $\sqrt{(T/2) \ln 2} \approx 0.5887 \sqrt{T}$, and $\sqrt{1 / (2 \pi)} \approx 0.3989$.

With many actions the constant of Hedge is sharp. We state the result and prove it in @exr:creq-lower-bound.

::: proposition prop:creq-lower-bound (The constant of Hedge is sharp) {lean="none: the regret of an online algorithm is not formalized"}
Let the losses $\ell_{t,j}$, for $t \le T$ and $j \le m$, be independent fair bits in $\{0, 1\}$. For every algorithm, as $T \to \infty$ with $m$ fixed,
$$ \mathbb{E}[R_T] = \frac{\gamma_m}{2} \sqrt{T} \, \bigl( 1 + o(1) \bigr) , $$
where $\gamma_m$ is the mean of the largest of $m$ independent standard normal variables. Moreover $\gamma_m = \sqrt{2 \ln m} \, (1 + o(1))$ as $m \to \infty$.
:::

This is [@karlinperes2017, Proposition 18.3.8]. So for large $T$ some sequence of losses gives every algorithm a regret of at least $\frac{\gamma_m}{2} \sqrt{T} (1 + o(1))$. For large $m$ this is $\sqrt{(T/2) \ln m} \, (1 + o(1))$, the bound @eq:creq-hedge-tuned. Arora, Hazan and Kale give a similar lower bound of order $\sqrt{T \ln m}$ with losses in $\{0, 1\}$ for which the best action also loses a fixed fraction of the rounds [@arorahazankale2012, Theorem 4.1].

## Drawn actions

A learner who plays in a game draws a real action $J_t$ with the law $p_t$, and her real loss is $\ell_{t, J_t}$. If the adversary chooses $\ell_t$ before $J_t$ is drawn, the real loss differs from $p_t \cdot \ell_t$ by a term with the mean $0$. These terms are the increments of a [[martingale]], and their sum is small. We need only their second moment.

::: lemma lem:creq-orthogonal (Sums of martingale differences) {lean="none: no Lean tie is planned"}
Let $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \dots \subseteq \mathcal{F}_T$ be σ-algebras of a probability space. Let $\xi_1, \dots, \xi_T$ be random vectors in $\mathbb{R}^d$ such that $\xi_t$ is $\mathcal{F}_t$-measurable, $\lVert \xi_t \rVert \le c$, and $\mathbb{E}[\xi_t \mid \mathcal{F}_{t-1}] = 0$ in each coordinate. Then
$$ \mathbb{E} \Bigl\lVert \sum_{t = 1}^T \xi_t \Bigr\rVert^2 = \sum_{t = 1}^T \mathbb{E} \lVert \xi_t \rVert^2 \le c^2 T , \qquad \mathbb{E} \Bigl\lVert \sum_{t = 1}^T \xi_t \Bigr\rVert \le c \sqrt{T} . $$
:::

::: proof
Expand the square: $\lVert \sum_t \xi_t \rVert^2 = \sum_t \lVert \xi_t \rVert^2 + 2 \sum_{s < t} \xi_s \cdot \xi_t$. Let $s < t$ and let $k$ be a coordinate. The variable $\xi_{s,k}$ is $\mathcal{F}_{t-1}$-measurable and bounded. By @thm:cexp-properties, parts 3 and 4,
$$ \mathbb{E}[\xi_{s,k} \xi_{t,k}] = \mathbb{E}\bigl[ \mathbb{E}[\xi_{s,k} \xi_{t,k} \mid \mathcal{F}_{t-1}] \bigr] = \mathbb{E}\bigl[ \xi_{s,k} \, \mathbb{E}[\xi_{t,k} \mid \mathcal{F}_{t-1}] \bigr] = 0 . $$
Summing over $k$ gives $\mathbb{E}[\xi_s \cdot \xi_t] = 0$, which proves the equality, and $\lVert \xi_t \rVert \le c$ gives the first bound. The second follows from the first, since $\mathbb{E}[Z] \le \sqrt{\mathbb{E}[Z^2]}$ for every random variable $Z$ (the variance of $Z$ is at least $0$).
:::

::: remark rem:creq-drawn-actions (The regret of drawn actions)
Let the learner draw $J_t$ with the law $p_t$, and let the adversary see $J_1, \dots, J_{t-1}$ but not $J_t$ when he chooses $\ell_t$. Let $\mathcal{F}_t$ be generated by $J_1, \dots, J_t$. Then $p_t$ and $\ell_t$ are functions of $J_1, \dots, J_{t-1}$, and by @prop:cexp-partition the conditional mean of $\ell_{t, J_t}$ given $\mathcal{F}_{t-1}$ is $p_t \cdot \ell_t$. So $\xi_t = \ell_{t, J_t} - p_t \cdot \ell_t$ satisfies @lem:creq-orthogonal with $c = 1$ and $d = 1$. The real regret is $\sum_t \ell_{t, J_t} - \min_j L_{T,j} = R_T + \sum_t \xi_t$. The bound of @thm:creq-hedge holds for each sequence of losses, and each $\xi_t$ has the mean $0$, so the real regret of Hedge has the mean at most $\sqrt{(T/2) \ln m}$. By @lem:creq-orthogonal it differs from $R_T$ by at most $\sqrt{T}$ in the mean of the absolute value. The Azuma-Hoeffding inequality of P3 (@prop:mart-azuma) gives more: with the probability at least $1 - \varepsilon$, the sum of the $\xi_t$ is at most $\sqrt{2 T \ln (1/\varepsilon)}$.
:::

::: check chk:creq-hedge
1. Run Hedge by hand for $m = 2$, $\eta = \ln 2$ and the losses $\ell_1 = (1, 0)$, $\ell_2 = (1, 0)$. What are $p_2$ and $p_3$?
2. Against a deterministic learner with $m = 3$ actions, the adversary of this section puts the loss $1$ on the chosen action. What is the least regret that the learner can have after $T = 30$ rounds?
3. Why does the proof of @thm:creq-hedge work against an adaptive adversary, with no change?
:::
