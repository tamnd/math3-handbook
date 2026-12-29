---
title: Summary
---

- If $f$ is Boolean, then $D_i f$ has the values $-1$, $0$, $1$, and hypercontractivity gives $\sum_{S \ni i} 3^{1 - |S|} \hat{f}(S)^2 \le \operatorname{Inf}_i[f]^{3/2}$ (@lem:kkln-derivative). A summed form gives $\operatorname{MaxInf}[f] \ge 9 \, I'^{-2} \, 9^{-I'}$ with $I' = \mathbf{I}[f]/\operatorname{Var}(f)$ (@prop:kkln-edge).
- The theorem of Kahn, Kalai and Linial: each Boolean $f$ on $n$ bits has a coordinate with $\operatorname{Inf}_i[f] \ge \operatorname{Var}(f) \ln n / (n \ln 81)$ (@thm:kkln-kkl). The tribes functions show that the order $\ln n / n$ is right.
- A transitive $f$ has $\mathbf{I}[f] \ge \operatorname{Var}(f) \ln n / \ln 81$ (@cor:kkln-transitive). Each property of graphs that is closed under isomorphism is transitive on its edges.
- Talagrand's inequality holds for each real $f$: $\operatorname{Var}(f) \le \sum_i 2 \lVert D_i f \rVert_2^2 / (1 + \ln(\lVert D_i f \rVert_2 / \lVert D_i f \rVert_1))$ (@thm:kkln-talagrand). For Boolean $f$ the terms are $4 \operatorname{Inf}_i[f] / \ln(e^2/\operatorname{Inf}_i[f])$ (@eq:kkln-talagrand-boolean), and the theorem of Kahn, Kalai and Linial follows with the constant $\frac{1}{8}$.
- If $\sum_i \operatorname{Inf}_i[f_m]^2 \le n_m^{-a}$ for some $a > 0$, then the sequence $(f_m)$ is noise sensitive. For increasing functions, a sum that does not tend to $0$ excludes noise sensitivity (@prop:kkln-noise). The theorem of Benjamini, Kalai and Schramm needs only that the sum tends to $0$ (@thm:kkln-bks).
- The best Boolean function of the bits $J$ is $\operatorname{sgn} \mathbb{E}_{\bar{J}} f$, and its distance from $f$ lies between $\frac{1}{4} W$ and $\frac{1}{2} W$, where $W$ is the weight outside $J$ (@prop:kkln-best-junta).
- Friedgut's theorem: each Boolean $f$ is $\varepsilon$-close to a junta of at most $27^{\mathbf{I}[f]/\varepsilon}$ bits, the bits with $\operatorname{Inf}_i[f] \ge \varepsilon^2 \, 9^{1 - k}/\mathbf{I}[f]^2$ for $k = \lceil \mathbf{I}[f]/\varepsilon \rceil - 1$ (@thm:kkln-friedgut).
- Tribes is far from small juntas: each junta that is $\varepsilon$-close to $\mathrm{Tribes}_{w, s_w}$ has at least $(1 - 14 \varepsilon) w s_w$ bits, and more than $2^{\mathbf{I}[f] - 1}$ bits for $\varepsilon \le \frac{1}{28}$ (@prop:kkln-sharp). So the size must grow exponentially with $\mathbf{I}[f]$.
- A small tail $W^{> k}[f] \le \varepsilon$ gives a junta of at most $\mathbf{I}[f]^3 \, 9^{k - 1}/\varepsilon^2$ bits (@prop:kkln-tail). A much smaller tail gives a junta for real functions with values in $[-1, 1]$ as well (@thm:kkln-dfko).
- The best constant in @thm:kkln-kkl lies between $\frac{1}{2}$ and $1$ for large $n$, and its exact value is not known.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x \circ \pi$ | the point with the coordinates $(x \circ \pi)_k = x_{\pi(k)}$ | @sec:kkln-kkl |
| $W_{\not\subseteq J}[f]$ | the Fourier weight of the sets $S \not\subseteq J$ | @sec:kkln-juntas |
