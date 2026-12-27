---
title: Summary
---

- In a Goodstein sequence the numbers rise for a long time. The ordinals $o_b(m)$, in which $\omega$ stands for the base, fall in each step (@thm:oar-goodstein).
- One step of the sequence is a walk of limit steps and one successor step (@lem:indp-step). So the last base of the sequence from $m$ in base $b$ is $H_{o_b(m)}(b)$ (@thm:indp-cichon).
- From the starts $2_{n + 2} + 2_{n + 1}$ the last base is larger than $F_{\varepsilon_0}(n)$. So $\mathsf{PA}$ does not prove that each Goodstein sequence ends (@thm:indp-goodstein). It proves this for each single start (@prop:indp-each-start).
- A cut in the hydra game makes the ordinal of the hydra smaller, for each strategy and each number of new copies. So Hercules always wins (@thm:indp-hydra-ends).
- If he always cuts the head on the right, the battle is at least as long as a walk of Hardy. $\mathsf{PA}$ does not prove that he always wins (@thm:indp-hydra-unprovable).
- The infinite theorem of Ramsey (@thm:indp-ramsey) and the lemma of Kőnig give the Paris-Harrington principle (@thm:indp-paris-harrington-true). It asks for a homogeneous set that has at least as many members as its smallest member says.
- The first differences of the ordinals of a Goodstein sequence give a colouring whose homogeneous sets are short (@lem:indp-colouring). So the numbers $N$ of the principle grow too fast, and $\mathsf{PA}$ does not prove it (@thm:indp-paris-harrington).
- All these proofs use one pattern. The sentence says "for each $x$ there is a $y$", a program can check the condition, and for suitable $x$ the smallest $y$ grows faster than each function that $\mathsf{PA}$ proves total.
- There are finite statements that much stronger theories do not prove (@thm:indp-friedman), and there are sharp borders between provable and unprovable (@thm:indp-weiermann).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B_b(m)$ | the bump: $b + 1$ in the place of $b$ in the hereditary form of $m$ | @sec:indp-opening |
| $o_b(m)$ | the ordinal with $\omega$ in the place of $b$ | @sec:indp-opening |
| $v_c(\alpha)$ | the number with $c$ in the place of $\omega$ | @sec:indp-cichon |
| $K(\alpha)$ | the largest coefficient in $\alpha$, at any depth | @sec:indp-cichon |
| $g(m, k)$, $G(b, m, j)$ | terms of Goodstein sequences as function signs | @sec:indp-goodstein |
| $t(n)$ | the start $2_{n + 2} + 2_{n + 1}$ | @sec:indp-goodstein |
| $B_\alpha(n)$ | the stage at which the battle from $\alpha$ and stage $n$ ends | @sec:indp-hydra-unprovable |
| $[X]^k$ | the set of subsets of $X$ with $k$ members | @sec:indp-ramsey |
| $[n, N] \to_* (m)^k_c$ | each colouring of the $k$-subsets of $\{n, \dots, N\}$ with $c$ colours has a relatively large homogeneous set with at least $m$ members | @sec:indp-ramsey |
| $\delta(\alpha, \beta)$ | the largest exponent with different coefficients | @sec:indp-paris-harrington |
| $c^r_j$ | entry $j$ in row $r$ of the differences | @sec:indp-paris-harrington |
| $\lvert i \rvert_h$, $\operatorname{inv}(i)$ | binary length taken $h$ times, and the first $h$ at which it is at most 2 | @sec:indp-outlook |
