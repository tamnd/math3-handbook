---
title: Summary
---

- A function is provably total in a theory $T$ if *some* program computes it and $T$ proves that this program stops for each input (@def:ptot-provably-total). Another program for the same function can be one that $T$ does not trust (@prop:ptot-other-program).
- If $T$ is c.e. and all sentences $\mathrm{Tot}(e)$ that it proves are true, then some total computable function is not provably total in $T$ (@thm:ptot-diagonal).
- The fast-growing hierarchy repeats at successors and takes a diagonal at limits (@def:ptot-fast-growing). Each function dominates the ones before it, from an argument that the norm gives (@thm:ptot-domination).
- The Hardy hierarchy counts single steps (@def:ptot-hardy). It has a sum law for normal sums, and $H_{\omega^\alpha} = F_\alpha$ at all arguments (@thm:ptot-hardy).
- For each $\alpha < \varepsilon_0$ the theory $\mathsf{PA}$ proves that a program for $F_\alpha$ is total (@thm:ptot-fast-total). There is one proof for each $\alpha$, and none for all of them together.
- A controlled sequence cannot take a new long code before its budget allows it (@def:ptot-controlled). Its length is below a function of the Hardy hierarchy, whose index depends only on the start and on the control (@thm:ptot-controlled).
- The names of Chapter 4 give a false path for each input: in its sequents all formulas except $\exists y \, \theta(n, y)$ are false. Its ordinals fall and are controlled, and at its end stands a witness (@lem:ptot-false-path).
- So a function is provably total in $\mathsf{PA}$ if and only if some program computes it within time $F_\alpha(n + 1)$ for some $\alpha < \varepsilon_0$ (@thm:ptot-classification). The function $F_{\varepsilon_0}$ is computable and total, and $\mathsf{PA}$ proves no program for it total (@cor:ptot-epsilon).
- The reflection principle $\mathrm{Rfn}_{\mathsf{PA}}$ says that $\mathsf{PA}$ proves only true sentences of the form "this program stops for this input". It is stronger than consistency (@prop:ptot-beyond-consistency) and has the strength of the totality of $F_{\varepsilon_0}$ (@thm:ptot-reflection-equivalent).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{Run}(e, x, s)$ | $s$ is the code of a complete run of the program $e$ on the input $x$ | @sec:ptot-definition |
| $U(s)$ | the output of the run $s$ | @sec:ptot-definition |
| $\mathrm{Tot}(e)$ | the program $e$ stops for each input | @sec:ptot-definition |
| $f^{(k)}$ | $f$ repeated $k$ times | @sec:ptot-fast |
| $F_\alpha$ | the function with the index $\alpha$ in the fast-growing hierarchy | @sec:ptot-fast |
| $\alpha \to_n \beta$ | a walk with the number $n$ leads from $\alpha$ to $\beta$ | @sec:ptot-fast |
| $H_\alpha$ | the function with the index $\alpha$ in the Hardy hierarchy | @sec:ptot-hardy |
| $\operatorname{cd}(a, n, i)$, $\operatorname{nb}(a, n, i)$ | the code and the number after $i$ steps of the walk of Hardy from $(a, n)$ | @sec:ptot-lower |
| $\hat{\omega}^a$ | the code of the power $\omega^\alpha$, if $a$ is the code of $\alpha$ | @sec:ptot-lower |
| $D(a)$ | the walk of Hardy from the code $a$ ends for each number | @sec:ptot-lower |
| $g^{(i)}(n)$ | the budget for the norm of member number $i$ of a controlled sequence | @sec:ptot-controlled |
| $\hat{\eta}$ | $\eta$ with each exponent raised by $k$ | @sec:ptot-controlled |
| $\operatorname{next}(h)$ | the premise of the name $h$ that the false path takes | @sec:ptot-classification |
| $F_{\varepsilon_0}$ | the diagonal function $n \mapsto F_{e_n}(n)$ | @sec:ptot-classification |
| $\mathrm{Rfn}_T$ | the reflection principle for $T$ | @sec:ptot-reflection |
