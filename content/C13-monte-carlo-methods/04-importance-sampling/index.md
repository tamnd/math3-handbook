---
title: Importance sampling
---

Crude Monte Carlo spends most of its draws where the integrand is small. Importance sampling draws from another law, which puts the points where they matter, and corrects the mean with a weight. The weight can make the estimate exact, or it can make the variance infinite. This chapter proves when it helps, how many samples it needs, and how to build proposals for rare events whose relative error stays bounded.

::: figure fig:imps-opening {fig=c13-imps-opening width=0.85}
The standard normal density $\varphi$ and the shifted density $\varphi(x - 5)$, on a log scale for the density. The tail $x > 5$ is shaded. The tail holds the mass $2.9 \cdot 10^{-7}$ under $\varphi$ and the mass $0.5$ under the shifted density. The weight $w = \varphi(x)/\varphi(x - 5)$ is the vertical gap between the two curves on the log scale.
:::

## Goals

After this chapter you can:

- write the importance sampling estimator and its variance, and find the proposal with zero variance for $f \ge 0$;
- use the self-normalized estimator when $\pi$ is known only up to a constant, and give its limit law and its bias;
- find the sample size $e^L$ of Chatterjee and Diaconis from the relative entropy, and compute the effective sample size and its limit;
- prove that exponential tilting is logarithmically efficient for the tail of a sum, and that Siegmund's estimator has bounded relative error;
- bound the weights with a defensive mixture, and combine several proposals by the balance heuristic.

## Prerequisites

From Chapter 1 you need the crude estimator (@prop:mcin-consistency), the interval of @thm:mcin-clt-interval and the cost of a rare event (@sec:mcin-cost). From P1 you need the [[monte-carlo-estimator|Monte Carlo estimator]] (@def:monte-carlo-estimator) and the [[normal-distribution|normal distribution]]. From N6 you need the [[radon-nikodym-derivative|Radon-Nikodym derivative]] (@thm:radn-radon-nikodym). From P3 you need the strong law (@prop:slaw-iid-truncation), the central limit theorem (@thm:chf-clt) and [[slutsky-lemma|Slutsky's lemma]] (@thm:wconv-slutsky). Sections 4.4 to 4.7 use the [[relative-entropy|relative entropy]] (@def:ldev-relative-entropy), [[exponential-tilting|exponential tilting]] (@def:ldev-tilted), [[cramer-theorem|Cramér's theorem]] (@thm:ldev-cramer) and the [[optional-stopping-theorem|optional stopping theorem]] (@thm:mart-optional-stopping).
