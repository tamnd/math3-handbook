---
title: Summary
---

- In characteristic $p$ the differential is linear over $p$th powers. So $F_\ast\Omega^\bullet_X$ is a complex of $\mathcal{O}_{X'}$-modules for the relative Frobenius morphism $F : X \to X'$ (@def:dgen-frobenius, @lem:dgen-twist).
- For smooth $X$ over any field of characteristic $p$ its cohomology sheaves are the sheaves $\Omega^i_{X'}$. The isomorphism sends $dy'$ to the class of $y^{p-1}\,dy$ (@thm:dgen-cartier).
- For $y^2 = f(x)$ the coefficient $c$ of $x^{p-1}$ in $f^{(p-1)/2}$ describes the Frobenius map on $H^1(E, \mathcal{O}_E)$ and the map $C$ on $dx/y$. Over $\mathbb{F}_p$ the number of points is $1 - c$ modulo $p$ (@prop:dgen-hasse).
- The ring $W_2(k)$ is to a perfect field $k$ as $\mathbb{Z}/p^2$ is to $\mathbb{F}_p$ (@lem:dgen-witt). A lift of the Frobenius morphism modulo $p^2$ has a differential that is divisible by $p$. Two lifts give maps that differ by an exact term (@lem:dgen-frobenius-lift).
- Let $X$ be smooth of dimension less than $p$ with a lift to $W_2(k)$. Then $F_\ast\Omega^\bullet_X$ is isomorphic to $\bigoplus_i \Omega^i_{X'}[-i]$ in the derived category (@thm:dgen-deligne-illusie). For proper $X$ the spectral sequence degenerates (@cor:dgen-degeneration-p).
- In characteristic $0$ it degenerates for all smooth proper schemes (@thm:dgen-degeneration). The proof uses a model over a ring of finite type over $\mathbb{Z}$ and one closed fibre (@lem:dgen-model, @lem:dgen-generic).
- For ample $\mathcal{L}$ on a smooth projective $X$ of dimension $n$ we have $H^j(X, \Omega^i_X \otimes \mathcal{L}) = 0$ for $i + j > n$. This holds in characteristic $0$, and in characteristic $p > n$ if $X$ has a lift (@thm:dgen-vanishing).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X'$ | the twist of $X$ | @sec:dgen-cartier |
| $F$, $W$ | the relative Frobenius morphism $X \to X'$, and the projection $X' \to X$ | @sec:dgen-cartier |
| $C^{-1}$, $C$ | the Cartier isomorphism and its inverse | @sec:dgen-cartier |
| $P$ | the polynomial $\frac{1}{p}\bigl((x + y)^p - x^p - y^p\bigr)$ | @sec:dgen-cartier |
| $c$ | the coefficient of $x^{p-1}$ in $f(x)^{(p-1)/2}$ | @sec:dgen-cartier |
| $W_2(k)$, $\sigma$ | the Witt vectors of length two, and their Frobenius automorphism | @sec:dgen-deligne-illusie |
| $\tilde{X}$ | a lift of $X$ to $W_2(k)$ | @sec:dgen-deligne-illusie |
| $G$, $u$ | a lift of Frobenius, and the function with $G(\tilde{y}) = \tilde{y}^p + p\,u(\tilde{y})$ | @sec:dgen-deligne-illusie |
| $f_\lambda$, $h_{\lambda\mu}$ | the divided differential of $G_\lambda$, and the map with $f_\mu - f_\lambda = d \circ h_{\lambda\mu}$ | @sec:dgen-deligne-illusie |
| $\varphi$, $\Phi^i$ | the cocycle of the $f_\lambda$ and $h_{\lambda\mu}$, and its powers divided by $i!$ | @sec:dgen-deligne-illusie |
| $X_R$, $\mathcal{L}_R$ | a model of $X$ and of $\mathcal{L}$ over a ring $R$ of finite type over $\mathbb{Z}$ | @sec:dgen-degeneration |
