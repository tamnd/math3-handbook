---
title: "Sharp thresholds: Russo-Margulis and Friedgut-Kalai"
---

Let a property of a random set grow more likely as each element becomes more likely to be present. This chapter asks how fast the property appears. The formula of Margulis and Russo says that the slope of $\mu_p(A)$ is the total influence of $A$ at $p$. The theorem of Kahn, Kalai and Linial, proved again for biased bits, makes this influence large when all coordinates play the same part. Together they give the theorem of Friedgut and Kalai: an increasing property with enough symmetry has a sharp threshold, if its critical probability is not too small. We apply it to random graphs, where it shows that each increasing property with $\ln(1/p_c) = o(\ln n)$ appears in a short interval of $p$. The triangle shows that the condition on $p_c$ cannot be dropped, and connectivity shows that it is not necessary. @fig:shth-curves shows both in samples of $G(n, p)$. The last two sections state what is known about the cause of a coarse threshold.

::: figure fig:shth-curves {fig=d9-shth-curves width=0.85}
The fraction of $1000$ samples of $G(n, p)$ that have the property, against $p/p_c$, where $p_c$ is the median of the samples. The solid, dashed and dotted curves are $n = 20$, $100$ and $500$. (a) The graph contains a triangle. The curves stay close to one limit curve, the dash-dot curve $1 - 2^{-x^3}$ in ink, which hides behind them. (b) The graph is connected. The curves grow steeper as $n$ grows.
:::

## Goals

After this chapter you can:

- find the points $p_t$, the critical probability and the window of an up-set on biased bits, and compare the window with $\lambda_c = \min(p_c, 1 - p_c)$;
- expand a function in the $p$-biased Fourier basis, and write the biased influences with its coefficients;
- prove the formula of Margulis and Russo, and use it to show that no up-set climbs more slowly than a dictator on the scale of $\operatorname{logit}(p)$;
- prove the theorem of Kahn, Kalai and Linial for biased bits and the theorem of Friedgut and Kalai, and apply them to graph properties;
- show that the triangle has a coarse threshold and that connectivity has a sharp one, and state the theorems of Friedgut and Bourgain on coarse thresholds.

## Prerequisites

From D4 you need the random graph $G(n, p)$ (@def:gnp-model) and its monotone coupling (@prop:gnp-monotone-coupling). You need the Poisson law of short cycles (@prop:gnp-cycles-poisson), the threshold of connectivity (@thm:gnp-connectivity) and Harris's inequality (@thm:corr-harris). You need the critical probability with the theorem of Park and Pham (@def:kkc-critical, @thm:kkc-park-pham). From this volume you need the influences of Chapter 2 (@def:infl-influence, @prop:infl-product, @def:infl-tribes) and the hypercontractive bound of Chapter 6 for biased bits (@prop:hypc-biased-noise). Chapter 7 is needed only for one comparison. From analysis you need the mean value theorem (@thm:mean-value).
