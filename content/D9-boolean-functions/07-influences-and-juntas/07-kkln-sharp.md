---
title: How sharp is it?
---

Friedgut's theorem puts a bound $27^{I/\varepsilon}$ on the number of bits. Is an exponential in $\mathbf{I}[f]$ necessary, or does a better proof give a polynomial? The tribes function answers the question. Its total influence is less than its width $w$, but each function near it must read almost all of its $m \ge 2^w$ bits.

## Tribes needs almost all its bits

::: proposition prop:kkln-sharp (Tribes is far from small juntas) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $w \ge 2$, let $s = s_w$ be as in @prop:infl-tribes, let $m = ws$, and let $f = \operatorname{Tribes}_{w,s}$ on $m$ bits. Let $\varepsilon > 0$, and let $g \colon \{-1, 1\}^m \to \{-1, 1\}$ depend only on the bits in $J$, with $\Pr[f \ne g] \le \varepsilon$. Then:

1. $|J| \ge (1 - 14 \varepsilon) \, m$;
2. $\mathbf{I}[f] < w$ and $m \ge 2^w$, so for $\varepsilon \le \frac{1}{28}$ we have $|J| \ge \frac{1}{2} m > 2^{\mathbf{I}[f] - 1}$.
:::

::: proof
Put $q = 1 - 2^{-w}$. Call a tribe *cut* if it has a bit outside $J$, let $t$ be the number of cut tribes, and choose in each cut tribe $T$ one bit $b_T \notin J$. Let $P_T$ be the event that the other $w - 1$ bits of $T$ are $-1$ and that no tribe other than $T$ is all $-1$. Then $\Pr[P_T] = 2^{1 - w} q^{s - 1}$, since the tribes are independent.

The event $P_T$ does not depend on $x_{b_T}$, and on $P_T$ the value $f(x)$ is $x_{b_T}$. The function $g$ does not depend on $x_{b_T}$. So the map that flips $x_{b_T}$ pairs the points of $P_T$, and in each pair $f$ differs from $g$ at exactly one point. Let $E = \{f \ne g\}$. Then $\Pr[E \cap P_T] = \frac{1}{2} \Pr[P_T] = 2^{-w} q^{s - 1}$.

For two cut tribes $T \ne T'$, the event $P_T \cap P_{T'}$ fixes $w - 1$ bits of each of them, forces $x_{b_T} = x_{b_{T'}} = 1$, and asks that the other $s - 2$ tribes are not all $-1$. So $\Pr[P_T \cap P_{T'}] = 4^{-w} q^{s - 2}$. For $t \ge 2$, @thm:bonferroni, stopped after the pairs, says that $\Pr[\bigcup_T E \cap P_T]$ is at least the sum of the probabilities minus the sum over the pairs. For $t = 1$ this is an equality. Hence

$$ \begin{aligned} \Pr[f \ne g] &\ge t \, 2^{-w} q^{s - 1} - \tbinom{t}{2} 4^{-w} q^{s - 2} \\ &= t \, 2^{-w} q^{s - 2} \bigl( q - (t - 1) \, 2^{-w - 1} \bigr) . \end{aligned} $$ {#eq:kkln-sharp}

Part 1. If $t = 0$, all $m$ bits are in $J$. Let $t \ge 1$. By @prop:infl-tribes, $t \le s \le 2^w \ln 2$, so $(t - 1) 2^{-w - 1} < \frac{1}{2} \ln 2 < 0.3466$. Also $q \ge \frac{3}{4}$, and $q^{s - 2} \ge q^s = \Pr[f = 1] \ge \frac{1}{2}$ by the same proposition. So @eq:kkln-sharp gives $\Pr[f \ne g] > \frac{1}{2} \cdot 0.4034 \cdot t \, 2^{-w} > 0.2017 \, t \, 2^{-w}$. The lower bound for $s$ in @prop:infl-tribes gives $2^w < (s + 1 + \ln 2)/\ln 2$, and $s \ge 2$ since $s > 3 \ln 2 - 1$. So $2^{-w} > \ln 2/(1.8466 \, s) > 0.3753/s$, and

$$ \varepsilon \ge \Pr[f \ne g] > 0.075 \, t/s . $$

So $t < 13.4 \, \varepsilon s$. The $s - t$ tribes that are not cut lie inside $J$, so $|J| \ge w (s - t) > (1 - 13.4 \, \varepsilon) \, m$.

Part 2. By @prop:infl-tribes, $\operatorname{Inf}_i[f] < 2^{-w}/q^2$, so $\mathbf{I}[f] < m \, 2^{-w}/q^2 \le w \ln 2/q^2$. For $w \ge 3$ we have $q \ge \frac{7}{8}$ and $\ln 2/q^2 < 0.906$. For $w = 2$ we have $s = 2$ and $\mathbf{I}[f] = 4 \cdot \frac{3}{8} = 1.5$. In both cases $\mathbf{I}[f] < w$. For $w = 2$, $m = 4 = 2^w$. For $w \ge 3$, $m \ge 3s > 3 \ln 2 \, (2^w - 1) - 3 > 2^w$. Then $\varepsilon \le \frac{1}{28}$ and part 1 give $|J| \ge \frac{1}{2} m \ge 2^{w - 1} > 2^{\mathbf{I}[f] - 1}$.
:::

So for a fixed $\varepsilon \le \frac{1}{28}$, every junta that is $\varepsilon$-close to $\operatorname{Tribes}_{w,s}$ has more than $2^{\mathbf{I}[f] - 1}$ bits, while @thm:kkln-friedgut gives at most $27^{\mathbf{I}[f]/\varepsilon}$. For a fixed $\varepsilon$ the exponent must be linear in $\mathbf{I}[f]$, and a better proof can change only its constant factor. The constant $14$ of part 1 is not the truth. For $t = 1$ the bound @eq:kkln-sharp is reached: the best function of $J$ differs from $f$ only on $P_T$, and $2^{-w} q^{s - 1}$ is near $(\ln 2)/(2s)$.

## A worked example

Take $w = 4$. Then $s = 10$, $m = 40$, $q = \frac{15}{16}$, $\Pr[f = 1] = q^{10} \approx 0.5245$, and $\mathbf{I}[f] = 40 \cdot 2^{-3} q^9 \approx 2.7972$. Remove bits in three ways, $10$ bits in the first two, and take the best function of the other bits, as in @prop:kkln-best-junta. The Go function `TribesCut` computes its distance exactly.

| bits removed | $t$ | distance of the best $g$ | bound @eq:kkln-sharp |
| --- | --- | --- | --- |
| one bit of each tribe | $10$ | $0.261385$ | $0.244748$ |
| $4$, $4$ and $2$ bits of three tribes | $3$ | $0.112040$ | $0.097899$ |
| one whole tribe | $1$ | $0.034964$ | $0.034964$ |

The last row removes only $4$ bits. A quarter of the bits cost a distance above $0.26$ when they are spread over all tribes. The bound is near the truth in all three rows.

@fig:kkln-close shows the best distance for each size of $J$ on $15$ bits. The three functions are $\operatorname{Tribes}_{3,5}$, $\operatorname{Maj}_{15}$ and a read-once formula $\varphi$ that a program drew at random. With $\wedge$ for AND and $\vee$ for OR, and $-1$ for true, it is

$$ \begin{aligned} \varphi = x_{12} \wedge \bigl( & (x_2 \wedge (x_1 \vee (x_8 \wedge x_{10}))) \\ & \vee (x_3 \wedge x_6 \wedge x_{13} \wedge x_{15}) \vee (x_5 \wedge x_{14}) \\ & \vee (x_4 \wedge x_7) \vee (x_9 \wedge x_{11}) \bigr) . \end{aligned} $$

Here $\operatorname{Inf}_{12}[\varphi] \approx 0.7281$ and $\mathbf{I}[\varphi] \approx 1.5916$. The best constant has distance $0.364$, and the best function of one bit uses $x_{12}$ and has distance $0.136$. The tribes curve is flat at $2401/32768 = 2^{-3} (7/8)^4$ from $k = 12$ to $k = 14$: this is the case $t = 1$ of the proof. The Go function `BestBySize` tries all $2^{15}$ sets $J$.

::: figure fig:kkln-close {fig=d9-kkln-close width=0.85}
The distance from $f$ to the best function of $k$ of its bits, for $k = 0, \dots, 15$. The majority falls only at odd $k$. Tribes stays at $0.073$ from $k = 12$ to $14$, while one tribe is cut. The formula $\varphi$ is within $0.136$ of a function of one bit.
:::

## A bound from the tail

The proof of @thm:kkln-friedgut used the total influence only to make the weight above degree $k$ small. If you know the tail, you can skip that step.

::: proposition prop:kkln-tail (Juntas from a small tail) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \{-1, 1\}$ be not constant, let $k \ge 1$ and $0 < \varepsilon \le 1$, and let $W^{> k}[f] \le \varepsilon$. Put $I = \mathbf{I}[f]$, $\tau = \varepsilon^2 \, 9^{1 - k}/I^2$ and $J = \{i : \operatorname{Inf}_i[f] \ge \tau\}$. Then $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$ is $\varepsilon$-close to $f$, and $|J| \le I^3 \, 9^{k - 1}/\varepsilon^2$.
:::

::: proof
The function $f$ is not constant, so $I > 0$ and $\tau$ is defined. By @lem:kkln-outside-weight, the sets $S \not\subseteq J$ with $|S| \le k$ carry at most $3^{k - 1} \tau^{1/2} I = \varepsilon$, and $|J| \le I/\tau = I^3 \, 9^{k - 1}/\varepsilon^2$. The sets with $|S| > k$ carry at most $\varepsilon$ by hypothesis. So $\sum_{S \not\subseteq J} \hat{f}(S)^2 \le 2 \varepsilon$, and @eq:kkln-best-junta gives the distance $\varepsilon$.
:::

By Step 1 of the proof of @thm:kkln-friedgut, the hypothesis holds with $k = \lceil I/\varepsilon \rceil - 1$ when $I > \varepsilon$. So the proposition contains that theorem. It says more when the tail falls faster than $I/(k + 1)$, for example for a function of low degree.

## Weaker hypotheses

Bourgain proved that the tail of a Boolean function cannot be much smaller than $k^{-1/2}$ unless $f$ is near a junta [@bourgain2002]. We give only the informal form that Dinur, Friedgut, Kindler and O'Donnell report: a Boolean $f$ must satisfy $W^{> k}[f] > k^{-1/2 - o(1)}$ unless it is close to a junta [@dinurfriedgutkindlerodonnell2007, Section 1.1]. That paper also points to work of Kindler and Safra on the same question, and it names the majority as close to the extreme case. We do not prove these results here.

For functions with values in $[-1, 1]$ the tail can be much smaller. The following theorem is not proved here. In it, $f$ is an $(\varepsilon, j)$-junta if some real $g$ that depends on at most $j$ coordinates has $\mathbb{E}(f - g)^2 \le \varepsilon$.

::: theorem thm:kkln-dfko (Dinur, Friedgut, Kindler and O'Donnell) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
There is an absolute constant $C$ with the following property. Let $f \colon \{-1, 1\}^n \to [-1, 1]$, $k \ge 2$ and $\varepsilon > 0$, and let $\sum_{|S| > k} \hat{f}(S)^2 \le \exp(-C k^2 \ln k/\varepsilon)$. Then $f$ is an $(\varepsilon, 2^{C k}/\varepsilon^2)$-junta.
:::

This is Theorem 1 of [@dinurfriedgutkindlerodonnell2007]. The paper writes $O(\cdot)$ in place of $C$ and allows $k \ge 1$. We take $k \ge 2$, so that $\ln k > 0$ and one constant serves both places. By their Theorem 2 the result is tight, except perhaps for the factor $\ln k$, as the paper says. Compare the tail $k^{-1/2}$ for Boolean functions with $\exp(-C k^2 \ln k/\varepsilon)$ here.

::: check chk:kkln-sharp

1. For $\operatorname{Tribes}_{3,5}$ the best function of $12$ bits has distance $2401/32768$. Which $3$ bits does it drop, and why is the distance the same for $13$ and $14$ bits?
2. In the proof of @prop:kkln-sharp, why does $P_T$ ask that no other tribe is all $-1$?
3. Take $k = 1$ in @prop:kkln-tail. What does it give, and how does it compare with @thm:hypc-fkn?
:::
