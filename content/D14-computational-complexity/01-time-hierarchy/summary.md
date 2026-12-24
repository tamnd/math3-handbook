---
title: Summary
---

- $\mathrm{DTIME}(T)$ contains the sets that a machine with a read-only input tape and any number of work tapes decides in time $O(T(n))$. For $T(n) \geq n + 1$ we have $\mathrm{TIME}(T) \subseteq \mathrm{DTIME}(T) \subseteq \mathrm{TIME}(T^2)$ (@prop:tihi-one-tape).
- A machine that runs in time $T$ can be replaced by one with at most $(1 + \varepsilon) n + \varepsilon \, T(n) + c$ steps, for each $\varepsilon > 0$ (@thm:tihi-speedup).
- A time-constructible bound can be used as a clock (@lem:tihi-clock). $\mathrm{P}$ has a list of machines with clocks (@prop:tihi-clocked-list).
- If $T$ is time-constructible, an oblivious machine with two work tapes does the work of any machine with time $O(T)$ in time $O(T \log T)$ (@thm:tihi-hennie-stearns). A universal machine needs $c \, |\alpha| + c_u (1 + t \log t)$ steps for $t$ steps of $M_\alpha$ (@cor:tihi-universal).
- If $f(n) \geq n + 1$, if $g$ is time-constructible and if $f(n) \log f(n) = o(g(n))$, then $\mathrm{DTIME}(f) \subsetneq \mathrm{DTIME}(g)$ (@thm:tihi-time-hierarchy). So $\mathrm{P} \subsetneq \mathrm{EXP}$ (@cor:tihi-p-exp).
- The set $K_{\mathrm{EXP}}$ is EXP-complete and is not in $\mathrm{P}$ (@prop:tihi-exp-complete).
- If $f$ and $g$ are time-constructible, if $f$ is nondecreasing and if $f(n + 1) = o(g(n))$, then $\mathrm{NTIME}(f) \subsetneq \mathrm{NTIME}(g)$ (@thm:tihi-ntime-hierarchy). So $\mathrm{NP} \subsetneq \mathrm{NEXP}$ (@cor:tihi-np-nexp).
- For each computable $r$ with $r(m) \geq m$ there is a computable $t$ such that time $r(t(n))$ decides no more sets than time $t(n)$ (@thm:tihi-gap). So a hierarchy theorem needs constructible bounds.
- If $\mathrm{P} = \mathrm{NP}$, then $\mathrm{EXP} = \mathrm{NEXP}$ (@prop:tihi-padding).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{DTIME}(T)$ | the sets that a machine with several tapes decides in time $O(T(n))$ | @sec:tihi-machines |
| $M_\alpha$, $M_i$ | the machine with the code $\alpha$, and the machine whose code is the $i$-th word | @sec:tihi-machines |
| $\langle x, y \rangle$ | the pair of two words, written as one word | @sec:tihi-machines |
| $\operatorname{bin}(m)$, $\ell(m)$ | the binary numeral of $m$, and the number of its digits | @sec:tihi-clocks |
| $N_j$, $p_j$ | the $j$-th machine with a clock in the list for $\mathrm{P}$, and its time bound | @sec:tihi-clocks |
| $\nu(t)$ | the largest $\nu$ such that $2^\nu$ divides $t$ | @sec:tihi-universal |
| $e_i$ | the excess of the zone $i$ | @sec:tihi-universal |
| $U$ | the universal machine with four work tapes | @sec:tihi-universal |
| $\mathrm{E}$, $\mathrm{EXP}$ | the sets decided in time $2^{O(n)}$, and in time $2^{p(n)}$ for a polynomial $p$ | @sec:tihi-hierarchy |
| $K_{\mathrm{EXP}}$ | the bounded halting problem with the time in binary | @sec:tihi-hierarchy |
| $\mathrm{NTIME}(T)$ | the sets that a nondeterministic machine decides in time $O(T(n))$ | @sec:tihi-ntime |
| $\mathrm{NE}$, $\mathrm{NEXP}$ | the classes $\mathrm{E}$ and $\mathrm{EXP}$ for nondeterministic machines | @sec:tihi-ntime |
