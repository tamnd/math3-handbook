---
title: Summary
---

- With two senders or two receivers the answer is a region of pairs of rates, not one number. The error is the average over all pairs of messages.
- *Two senders.* Each pair of independent input laws gives a pentagon with the bounds $I(X_1; Y \mid X_2)$, $I(X_2; Y \mid X_1)$ and $I(X_1, X_2; Y)$. The capacity region is the convex hull of all pentagons (@thm:mbch-mac-coding, @thm:mbch-mac-converse).
- A wrong pair of messages has a wrong $m_1$, a wrong $m_2$, or both. Each kind gives one side of a pentagon.
- *Two senders with normal noise.* One pentagon is the whole region, with $C(\frac{P_1}N)$, $C(\frac{P_2}N)$ and $C(\frac{P_1 + P_2}N)$ (@thm:mbch-gaussian-mac). The receiver reaches a corner by successive decoding.
- *Two receivers.* The region depends only on the two marginals of the channel (@prop:mbch-marginals).
- *Degraded channels.* The region is the closure of the pairs with $r_1 \le I(X; Y \mid U)$ and $r_2 \le I(U; Z)$ (@thm:mbch-degraded-coding, @thm:mbch-degraded-converse). Superposition codes reach it: a cloud for $m_2$, a word in the cloud for $m_1$.
- *Mrs. Gerber's lemma.* The entropy of a bit after noise is a convex function of the entropy before (@lem:mbch-gerber). It gives the exact region for two binary symmetric channels (@thm:mbch-bsc-broadcast).
- For two normal receivers a split of the power gives the pairs of @prop:mbch-gaussian-broadcast. The converse is only stated.
- Feedback can enlarge the region of two senders (@ex:mbch-feedback).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W(y \mid x_1, x_2)$ | a channel with two senders | @sec:mbch-mac |
| $R_1$, $R_2$ | the rates of the two messages | @sec:mbch-mac |
| $\mathcal{P}(a, b, c)$ | the pentagon $0 \le r_1 \le a$, $0 \le r_2 \le b$, $r_1 + r_2 \le c$ | @sec:mbch-mac |
| $\mathcal{R}$ | the convex hull of all pentagons of a channel | @sec:mbch-mac |
| $C(t)$ | $\frac12 \log(1 + t)$ | @sec:mbch-gaussian-mac |
| $W(y, z \mid x)$ | a broadcast channel | @sec:mbch-broadcast |
| $V(z \mid y)$ | the channel that makes the weak output from the strong one | @sec:mbch-broadcast |
| $\mathcal{D}$ | the pairs that superposition codes give for a degraded channel | @sec:mbch-superposition |
| $f_q(v)$ | the entropy after noise $q$ of a bit with the entropy $v$ | @sec:mbch-degraded-converse |
