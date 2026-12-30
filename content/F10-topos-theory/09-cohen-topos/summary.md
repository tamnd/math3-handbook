---
title: Summary
---

- A condition is a finite partial function, and a condition forces a statement when each extension keeps it. The deciding conditions of a statement form a dense set (@fig:cotp-opening).
- The continuum hypothesis in a topos, $\mathsf{ICH}$, says that each $X \colon PPN$ is countable or that $X \times N$ maps onto $PN$ (@def:cotp-ch). In $\mathsf{Set}$ with choice it is the usual hypothesis (@prop:cotp-ch-sets).
- The Cohen topos is the topos of sheaves for the dense topology on the finite partial functions from $B \times \mathbb{N}$ to $2$ (@def:cotp-cohen-topos). It is Boolean, and forcing is computed with extensions and density (@prop:cotp-truth).
- Constant sheaves are classes of locally constant functions on dense sieves (@prop:cotp-constant). Sentences about old sets keep their truth in $\mathsf{Set}$ (@cor:cotp-constants).
- The generic subobject gives a mono $g \colon \hat{B} \to P\hat{\mathbb{N}}$ whose values differ from each old subset of $\mathbb{N}$ (@thm:cotp-generic).
- Antichains of conditions are countable (@lem:cotp-ccc). So a condition forces at most $\lvert S \rvert \cdot \aleph_0$ values of a partial map from $\hat{S}$ (@thm:cotp-no-epi).
- For $\lvert B \rvert > 2^{\aleph_0}$ the Cohen topos makes $\neg \mathsf{ICH}$ valid (@thm:cotp-ch-fails). In the sheaves on any poset for the dense topology, each epi has a section (@thm:cotp-choice).
- The collapse topos uses countable partial functions from $\omega_1$ to $\mathcal{P}(\mathbb{N})$ (@def:cotp-collapse). It has no new subsets of $\mathbb{N}$ (@lem:cotp-closed), and $\mathsf{ICH}$ holds in it (@thm:cotp-ch-holds).
- The filterquotient of a topos by a filter of $\operatorname{Sub}(1)$ is a topos, and the quotient functor is logical (@thm:cotp-filterquotient). For an ultrafilter and a topos with choice and a natural numbers object, it is a model of ETCS (@thm:cotp-well-pointed).
- Small logical parts and filterquotients give two models of ETCS, one with $\mathsf{ICH}$ and one with its negation (@cor:cotp-independence). This is independence from ETCS, not from ZFC.
- The package `examples/F10/conditions` stores conditions as bit masks. It tests compatibility and density, and it counts antichains and their extensions.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{Sv}(R)$ | the formula that says that $R$ is single-valued | @sec:cotp-statement |
| $\mathrm{C}(X)$ | the formula "$X$ is countable"; $\mathrm{D}(X)$ says that $X \times N$ maps onto $PN$ | @sec:cotp-statement |
| $\mathsf{ICH}$ | the continuum hypothesis in a topos | @sec:cotp-statement |
| $\mathsf{Sh}_{\neg\neg}(P)$ | the sheaves on a poset $P$ for the dense topology | @sec:cotp-topos |
| $\operatorname{Fn}(B \times \mathbb{N}, 2)$ | the functions with fewer than $\omega$ elements from a part of $B \times \mathbb{N}$ to $2$ | @sec:cotp-topos |
| $\hat{S}$, $\hat{s}$ | the constant sheaf $L(S)$ and its global element at $s \in S$ | @sec:cotp-topos |
| $\operatorname{Fn}(\omega_1, \mathcal{P}(\mathbb{N}), \omega_1)$ | the functions with fewer than $\omega_1$ elements from a part of $\omega_1$ to $\mathcal{P}(\mathbb{N})$ | @sec:cotp-collapse |
| $\mathcal{E}_{\mathcal{F}}$ | the filterquotient of $\mathcal{E}$ by a filter $\mathcal{F}$ | @sec:cotp-filterquotient |
| $[U, f]$ | the class of a map $f \colon U \times X \to Y$ in $\mathcal{E}_{\mathcal{F}}$ | @sec:cotp-filterquotient |
| $\sigma_{\mathsf{ICH}}$ | the first-order sentence about a model of ETCS that reads $\mathsf{ICH}$ | @sec:cotp-independence |
