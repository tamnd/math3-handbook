---
title: Talagrand's inequality
---

The inequality of Poincaré says $\operatorname{Var}(f) \le \sum_i \lVert D_i f \rVert_2^2$. In this section $f$ has real values. We improve each term of the sum by a factor that is large when $D_i f$ is $0$ on most of the cube. The measure of this is the ratio $\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1$. It is at least $1$ by @prop:lsp-inclusions, and it is large when the mass of $|D_i f|$ sits on a small set.

## The inequality

::: theorem thm:kkln-talagrand (Talagrand's inequality) {lean="none: planned for Math3/D9/Ch07KKL.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$. Let $P$ be the set of coordinates $i$ with $D_i f \ne 0$. Then

$$ \operatorname{Var}(f) \le \sum_{i \in P} \frac{2 \, \lVert D_i f \rVert_2^2}{1 + \ln\big( \lVert D_i f \rVert_2 / \lVert D_i f \rVert_1 \big)} . $$ {#eq:kkln-talagrand}

More exactly, for each $i \in P$, $\sum_{S \ni i} \hat{f}(S)^2 / |S| \le 2 \lVert D_i f \rVert_2^2 / (1 + \ln(\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1))$.
:::

This is **Talagrand's influence inequality**, or Talagrand's inequality. Theorem 1.5 of Talagrand's paper of 1994 is this inequality for functions of mean $0$ on bits with bias $p$ [@talagrand1994]. It has an unnamed numerical constant times $\ln(2/(p(1 - p)))$ in place of our $2$. For $p = \frac{1}{2}$ his differences have the same absolute values as $D_i f$, and $1 + \ln(a/b) = \ln(e a/b)$, so the two forms agree up to the constant. By Falik and Samorodnitsky [@faliksamorodnitsky2007], a special case of it says $\sum_i \operatorname{Inf}_i / \ln(e / \operatorname{Inf}_i) \ge c \, \mu (1 - \mu)$ for a function with values $0$ and $1$ and mean $\mu$.

For $i \in P$ the norm $\lVert D_i f \rVert_1$ is positive, so the logarithm is defined, and it is at least $0$. A coordinate with $D_i f = 0$ has $\hat{f}(S) = 0$ for all $S \ni i$, by @prop:infl-fourier, so it adds nothing to the variance.

The plan of the proof has four steps.

1. Write the variance as a sum over $i$ of $\sum_{S \ni i} \hat{f}(S)^2 / |S|$, and $1/|S|$ as an integral over $\rho$.
2. The integrand is $2 \rho \lVert T_\rho D_i f \rVert_2^2$.
3. Hypercontractivity bounds this by a $(1 + \rho^2)$-norm, and Hölder's inequality bounds that norm by the $1$-norm and the $2$-norm.
4. The integral of the bound is at most $2 \lVert D_i f \rVert_2^2 / (1 + \ln(\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1))$.

::: proof
Step 1. By @prop:wcub-mean-variance, $\operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2$. A nonempty set $S$ has $|S|$ elements, so $\hat{f}(S)^2 = \sum_{i \in S} \hat{f}(S)^2 / |S|$, and

$$ \operatorname{Var}(f) = \sum_{i=1}^n \, \sum_{S \ni i} \frac{\hat{f}(S)^2}{|S|} . $$

The terms of $i \notin P$ are $0$. For an integer $m \ge 1$, $\int_0^1 2 \rho \cdot \rho^{2m - 2} \, d\rho = \int_0^1 2 \rho^{2m - 1} \, d\rho = 1/m$. Fix $i \in P$ and let $g = D_i f$. The sum over $S \ni i$ is finite, so the sum and the integral change places:

$$ \sum_{S \ni i} \frac{\hat{f}(S)^2}{|S|} = \int_0^1 2 \rho \, \sum_{S \ni i} \rho^{2|S| - 2} \hat{f}(S)^2 \, d\rho . $$

Step 2. As in the proof of @lem:kkln-derivative, @eq:infl-derivative, @eq:nstb-noise-operator and Parseval's identity give $\lVert T_\rho g \rVert_2^2 = \sum_{S \ni i} \rho^{2|S| - 2} \hat{f}(S)^2$, with $0^0 = 1$ at $\rho = 0$. So the integrand is $2 \rho \lVert T_\rho g \rVert_2^2$.

Step 3. Let $0 < \rho < 1$ and $p = 1 + \rho^2$, so $1 < p < 2$. Part 1 of @thm:hypc-main with $q = 2$ applies, since $\sqrt{(p - 1)/(q - 1)} = \rho$. It gives $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_p$. Next put $\theta = (2 - p)/p$, so $0 < \theta < 1$ and $1/p = \theta + (1 - \theta)/2$. Write $|g|^p = |g|^{\theta p} \, |g|^{(1 - \theta) p}$. Apply Hölder's inequality (@thm:lsp-holder) with the conjugate exponents $1/(\theta p)$ and $2/((1 - \theta) p)$; their reciprocals add up to $p (\theta + (1 - \theta)/2) = 1$. It gives

$$ \mathbb{E}|g|^p \le \big(\mathbb{E}|g|\big)^{\theta p} \, \big(\mathbb{E}[g^2]\big)^{(1 - \theta) p / 2} , \qquad \lVert g \rVert_p \le \lVert g \rVert_1^{\theta} \, \lVert g \rVert_2^{1 - \theta} . $$

Put $a = \lVert g \rVert_2$, $r = \lVert g \rVert_1 / a$ and $u = \rho^2$. Then $0 < r \le 1$, $\theta = (1 - u)/(1 + u)$, and

$$ \lVert T_\rho g \rVert_2^2 \le a^2 \, r^{2 \theta} = a^2 \, r^{2(1 - u)/(1 + u)} \le a^2 \, r^{1 - u} . $$

The last step holds since $2/(1 + u) \ge 1$ and $r \le 1$.

Step 4. Put $L = \ln(1/r) = \ln(a / \lVert g \rVert_1) \ge 0$. The bound of Step 3 holds for $0 < \rho < 1$, which is all of $[0, 1]$ except two points. With $u = \rho^2$ and $du = 2 \rho \, d\rho$,

$$ \int_0^1 2 \rho \lVert T_\rho g \rVert_2^2 \, d\rho \le a^2 \int_0^1 r^{1 - u} \, du = a^2 \, \frac{1 - e^{-L}}{L} , $$

where the fraction means $1$ for $L = 0$. Since $1 - e^{-L} \le L$ and $1 - e^{-L} \le 1$, the fraction is at most $\min(1, 1/L)$. If $L \le 1$, then $1 \le 2/(1 + L)$. If $L \ge 1$, then $1/L \le 2/(1 + L)$. So the integral is at most $2 a^2 / (1 + L)$. With Step 1 this is the bound for each $i \in P$, and the sum over $i$ gives @eq:kkln-talagrand.
:::

The constant $2$ comes from the last two steps, and the proof gives a better one. The ratio $(1 + L)(1 - e^{-L})/L$ has the largest value $1.29843$ to five places, at $L \approx 1.79$. So the constant $2$ can be $1.2985$. If we keep $r^{2(1 - u)/(1 + u)}$ in Step 3, a program finds that $(1 + L) \int_0^1 r^{2(1 - u)/(1 + u)} \, du$ is at most $1.0634$ for all $L \ge 0$. @fig:kkln-integral shows the three integrands for one coordinate of tribes.

::: figure fig:kkln-integral {fig=d9-kkln-integral width=0.85}
The integrands of the proof of @thm:kkln-talagrand for $f = \mathrm{Tribes}_{3, 5}$ and $i = 1$, as functions of $u = \rho^2$ and divided by $a^2 = \operatorname{Inf}_1[f]$. Here $r = 49/128$. The solid curve is $\lVert T_\rho D_1 f \rVert_2^2 / a^2$, with the area $0.4546$ below it. The dashed curve is $r^{2(1 - u)/(1 + u)}$, with the area $0.5421$, and the dotted curve is $r^{1 - u}$, with the area $0.6428$. The final bound $2/(1 + L)$ is $1.0203$.
:::

## Boolean functions

For a Boolean $f$, $D_i f$ has the values $-1$, $0$ and $1$. So $\lVert D_i f \rVert_2^2 = \lVert D_i f \rVert_1 = \operatorname{Inf}_i[f]$, and $\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1 = \operatorname{Inf}_i[f]^{-1/2}$. Then $1 + \frac{1}{2} \ln(1/\operatorname{Inf}_i[f]) = \frac{1}{2} \ln(e^2 / \operatorname{Inf}_i[f])$, and @eq:kkln-talagrand becomes

$$ \operatorname{Var}(f) \le \sum_{i \in P} \frac{4 \operatorname{Inf}_i[f]}{\ln(e^2 / \operatorname{Inf}_i[f])} , $$ {#eq:kkln-talagrand-boolean}

where $P$ is the set of $i$ with $\operatorname{Inf}_i[f] > 0$. Since $\ln(e^2/t) \ge \ln(e/t) \ge 1$ for $0 < t \le 1$, this also gives $\operatorname{Var}(f) \le 4 \sum_{i \in P} \operatorname{Inf}_i[f] / \ln(e / \operatorname{Inf}_i[f])$.

The inequality of Poincaré has $\operatorname{Inf}_i[f]$ in place of each term. For the tribes functions this is a large difference. By part 4 of @prop:infl-tribes, the tribes with $s = s_w$ have $\mathbf{I}[f] = (\ln n)(1 + o(1))$, so the bound of Poincaré is about $\ln n$ times the variance. In @eq:kkln-talagrand-boolean each term has $\ln(e^2 / \operatorname{Inf}_i[f]) = (\ln n)(1 + o(1))$, so the right side is $4 + o(1)$, and both sides have the same order. A program gives the numbers.

| $w$ | $n$ | $\operatorname{Var}(f)$ | $\mathbf{I}[f]$ | right side of @eq:kkln-talagrand-boolean |
| --- | --- | --- | --- | --- |
| $3$ | $15$ | $0.9993$ | $2.1982$ | $2.2428$ |
| $10$ | $7090$ | $1.0000$ | $6.9335$ | $3.1057$ |

At $w = 3$ the right side is larger than $\mathbf{I}[f]$, since $4 / \ln(e^2 / \operatorname{Inf}_i[f]) > 1$ when $\operatorname{Inf}_i[f] > e^{-2} \approx 0.135$. The gain comes only when the influences are small. At $w = 10$ the right side is less than half of $\mathbf{I}[f]$.

## The theorem of Kahn, Kalai and Linial again

Talagrand's inequality gives @thm:kkln-kkl again, with another constant. Let $f$ be Boolean and $M = \operatorname{MaxInf}[f]$. The function $t \mapsto \ln(e^2/t)$ decreases, so each term of @eq:kkln-talagrand-boolean is at most $4 \operatorname{Inf}_i[f] / \ln(e^2/M)$. Hence $\operatorname{Var}(f) \le 4 n M / \ln(e^2/M)$. If $M \le 1/\sqrt{n}$, then $\ln(e^2/M) \ge 2 + \frac{1}{2} \ln n$, and $M \ge \operatorname{Var}(f) \ln n / (8 n)$. If $M > 1/\sqrt{n}$, the same bound holds, since $\ln n \le \sqrt{n}$ for all $n \ge 1$. So $\operatorname{MaxInf}[f] \ge \frac{1}{8} \operatorname{Var}(f) \ln n / n$. The constant $\frac{1}{8}$ is smaller than $1/\ln 81 \approx 0.2276$, and @exr:kkln-from-talagrand asks for the steps in full.

::: check chk:kkln-talagrand

1. Compute both sides of @eq:kkln-talagrand for $f = x_1 + x_2$.
2. Why is the bound of Step 3 not used at $\rho = 0$ and $\rho = 1$, and why does this not matter?
3. For a Boolean $f$ with all influences equal to $\delta$, what does @eq:kkln-talagrand-boolean say about $\mathbf{I}[f]$?
:::
