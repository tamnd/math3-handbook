---
title: Summary
---

- An index of a computable $f$ is a number $e$ with $\varphi^{(k)}_e = f$, and $W_e$ is the domain of $\varphi_e$ (@def:halt-index, @fig:halt-numbering). The padding lemma gives a primitive recursive $\operatorname{pad}$ with $\varphi_{\operatorname{pad}(e)} = \varphi_e$ and $\operatorname{pad}(e) > e$, so every computable function has infinitely many indices (@prop:halt-padding).
- The universal function $\Phi_k(e, x) \simeq \varphi^{(k)}_e(x)$ is computable (@def:halt-universal, @thm:halt-universal). The interpreter keeps the registers in $G = 2^{R_0} 3^{R_1} 5^{R_2} \cdots$ and makes one round for each step of the run (@alg:halt-universal, @fig:halt-universal, @fig:halt-universal-trace).
- The s-m-n theorem: a primitive recursive $s^m_n$ fixes the first $m$ inputs of a program, $\varphi^{(n)}_{s^m_n(e, a)}(y) \simeq \varphi^{(m + n)}_e(a, y)$ (@thm:halt-smn, @alg:halt-smn, @fig:halt-smn).
- The halting set $K = \{ e : \varphi_e(e) \downarrow \}$ is not decidable, by the diagonal argument, and neither is $K_0 = \{ \pi(e, x) : \varphi_e(x) \downarrow \}$, by the first reduction of the volume (@def:halt-halting-set, @thm:halt-halting, @prop:halt-pairs, @fig:halt-opening, @fig:halt-diagonal).
- No total computable function bounds the running times on $K$ (@prop:halt-time-bound). The busy beaver function $\Sigma$ eventually exceeds every total computable function (@thm:halt-busy-beaver, @fig:halt-busy-beaver). Some partial computable functions have no total computable extension (@thm:halt-no-extension).
- Dovetailing runs all computations in turns, so a program lists $W_e$ and $K$, although no program decides $K$ (@alg:halt-dovetail, @prop:halt-dovetail, @fig:halt-dovetail).
- Compilers and proof assistants accept some programs and reject or leave open the rest; the Collatz problem is one open halting question (@fig:halt-collatz).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W_e$ | the domain of $\varphi_e$, the set of inputs on which $P_e$ halts | @sec:halt-indices |
| $\operatorname{pad}(e)$ | the number of $P_e$ followed by one $\mathrm{halt}$, an index of the same function | @sec:halt-indices |
| $\Phi_k(e, x)$ | the universal function of $k$ arguments, $\varphi^{(k)}_e(x)$ | @sec:halt-universal |
| $\Phi(e, x)$ | the universal function of one argument, $\Phi_1(e, x)$ | @sec:halt-universal |
| $s^m_n(e, a)$ | the number of $P_e$ with its first $m$ inputs fixed to $a$ | @sec:halt-smn |
| $K$ | the halting set, the numbers $e$ with $\varphi_e(e)$ defined | @sec:halt-halting |
| $K_0$ | the halting set for pairs, the numbers $\pi(e, x)$ with $\varphi_e(x)$ defined | @sec:halt-halting |
