---
title: Summary
---

- A locally integrable function $g$ is the weak derivative $\partial^\alpha u$ if $\int_U u \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U g \varphi \, dx$ for all test functions (@def:esb-weak-derivative). It is unique. On a connected set the gradient is $0$ only for constants (@prop:esb-constant).
- $W^{k,p}(U)$ is complete. It is separable for $p < \infty$ and reflexive for $1 < p < \infty$ (@thm:esb-complete).
- The function $|x|^{-a}$, $a \ne 0$, is in $W^{1,p}(B_1)$ if and only if $(a + 1)p < n$ (@prop:esb-powers). In the plane $\log \log \frac{e}{|x|}$ has finite energy and no bound (@ex:esb-loglog).
- For $p < \infty$ smooth functions are dense in $W^{k,p}(U)$ for every open set $U$ (@thm:esb-meyers-serrin). On a Lipschitz domain the functions that are smooth up to the boundary are dense (@thm:esb-density-boundary).
- If $u \in W^{1,p}(U)$, then $u_+ \in W^{1,p}(U)$ with $\nabla u_+ = \mathbf{1}_{\{u > 0\}} \nabla u$, and $\nabla u = 0$ almost everywhere on each level set (@lem:esb-truncation).
- The divergence theorem holds on Lipschitz domains (@thm:esb-divergence).
- A Lipschitz domain has a bounded extension operator from $W^{1,p}(U)$ to $W^{1,p}(\mathbb{R}^n)$ (@thm:esb-extension). A cusp need not have one (@ex:esb-cusp).
- On a Lipschitz domain functions in $W^{1,p}(U)$ have boundary values in $L^p(\partial U)$ (@thm:esb-trace), integration by parts holds with them (@cor:esb-green), and $W_0^{1,p}(U)$ is the kernel of the trace (@thm:esb-trace-kernel).
- The traces of $H^1(\mathbb{R}^n_+)$ are the functions in $H^{1/2}(\mathbb{R}^{n-1})$ (@prop:esb-half-trace). On the circle they are the functions with $\sum_k k (a_k^2 + b_k^2) < \infty$ (@prop:esb-disc-energy).
- The energy space $V(U)$ of N9 is $H_0^1(U)$ (@prop:esb-energy-space). For bounded $U$ it contains each function in $H^1(U)$ that is continuous on $\bar U$ and $0$ on $\partial U$ (@prop:esb-zero-boundary).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V \Subset U$ | the closure of $V$ is compact and lies in $U$ | @sec:esb-weak |
| $W^{k,p}(U)$ | the Sobolev space of the functions in $L^p(U)$ with weak derivatives up to the order $k$ in $L^p(U)$ | @sec:esb-spaces |
| $H^k(U)$ | the Sobolev space $W^{k,2}(U)$ of an open set $U$ | @sec:esb-spaces |
| $W_0^{k,p}(U)$ | the closure of the test functions on $U$ in the Sobolev space $W^{k,p}(U)$ | @sec:esb-spaces |
| $H_0^k(U)$ | the closure of the test functions on $U$ in the Sobolev space $H^k(U)$ | @sec:esb-spaces |
| $u_+$ | the positive part $\max(u, 0)$ of a function $u$ | @sec:esb-calculus |
| $u_-$ | the negative part $\max(-u, 0)$ of a function $u$ | @sec:esb-calculus |
| $T$ | the trace operator, which gives the boundary values of a Sobolev function | @sec:esb-traces |
