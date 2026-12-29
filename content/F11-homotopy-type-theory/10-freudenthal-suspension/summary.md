---
title: Summary
---

- For a pointed type $(X, x_0)$ the suspension unit map $\sigma : X \to \Omega(\Sigma X, \mathrm{N})$ sends $x$ to $m_x \bullet m_{x_0}^{-1}$. The path $\sigma_0 : \sigma(x_0) = \mathrm{refl}$ is the inverse law, and not a judgement (@def:freu-unit).
- Wedge connectivity: let $A$ be $n$-connected and $B$ $m$-connected, with $n, m \ge 0$. Take a family of $(n + m)$-types over $A \times B$, and a section of it on the two axes with a path at the corner. This section extends to the whole product (@thm:freu-wedge-connectivity). The bound $n + m$ cannot be raised by one (@exr:freu-false-bound).
- The codes $\mathrm{Code}_{\mathrm{N}}(u) := \lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ and $\mathrm{Code}_{\mathrm{S}}(q) := \lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$ fit into one family over $\Sigma X$. Its value over each meridian is a family of equivalences, built from the wedge connectivity lemma, and univalence turns them into paths (@lem:freu-codes).
- Freudenthal suspension theorem: if $X$ is $n$-connected with $n \ge 0$, then $\sigma$ and $\mathrm{merid}$ are $2n$-connected (@thm:freu-freudenthal). The proof finds a center in each type of codes by transport, and contracts it by truncation induction and path induction.
- So $\pi_k(X) \to \pi_{k+1}(\Sigma X)$ is a bijection for $0 \le k \le 2n$, an isomorphism of groups for $1 \le k \le 2n$, and surjective for $k = 2n + 1$ (@cor:freu-suspension-groups).
- For the spheres, $\pi_k(S^n) \cong \pi_{k+1}(S^{n+1})$ for $1 \le k \le 2n - 2$, and $\pi_n(S^n) \cong \mathbb{Z}$ for all $n \ge 1$ (@thm:freu-spheres). Also $\pi_3(S^2) \cong \mathbb{Z}$, the sphere $S^n$ is not $n$-connected, and $S^m \simeq S^n$ only for $m = n$ (@cor:freu-dimension).
- The places with $k \le 2n - 2$ form the stable range, and the stem $s$ is stable from $n = s + 2$ on. The other groups in the table are cited facts about spaces. Brunerie computed $\pi_4(S^3) \cong \mathbb{Z}/2$ in type theory, and Blakers and Massey give a more general theorem (@sec:freu-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\iota_p$, $\iota'_p$ | the inverse laws $p \bullet p^{-1} = \mathrm{refl}$ and $p^{-1} \bullet p = \mathrm{refl}$ | @sec:freu-statement |
| $m_x$ | the meridian $\mathrm{merid}(x) : \mathrm{N} = \mathrm{S}$ | @sec:freu-statement |
| $\sigma$ | the suspension unit map $X \to \Omega(\Sigma X, \mathrm{N})$, $x \mapsto m_x \bullet m_{x_0}^{-1}$ | @sec:freu-statement |
| $\sigma_0$ | the path $\iota_{m_{x_0}} : \sigma(x_0) = \mathrm{refl}$ | @sec:freu-statement |
| $\mathrm{Code}_{\mathrm{N}}(u)$ | the type $\lVert \mathrm{fib}_\sigma(u) \rVert_{2n}$ for $u : \mathrm{N} = \mathrm{N}$ | @sec:freu-codes |
| $\mathrm{Code}_{\mathrm{S}}(q)$ | the type $\lVert \mathrm{fib}_{\mathrm{merid}}(q) \rVert_{2n}$ for $q : \mathrm{N} = \mathrm{S}$ | @sec:freu-codes |
| $\mathrm{Code}$ | the family over $\Sigma X$ with the values $\mathrm{Code}_{\mathrm{N}}$ and $\mathrm{Code}_{\mathrm{S}}$ | @sec:freu-codes |
| $E_{x_1, u}$ | the equivalence $\mathrm{Code}_{\mathrm{N}}(u) \simeq \mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1})$ | @sec:freu-codes |
| $\pi^{\mathrm{s}}_s$ | the stable stem $s$, the group $\pi_{n+s}(S^n)$ for $n \ge s + 2$ | @sec:freu-known |
