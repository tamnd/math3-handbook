---
title: Summary
---

- A program computes a rising sequence of fractions below 1 with a limit that no program computes (@prop:soar-specker).
- $\mathsf{RCA}_0$ has induction for $\Sigma^0_1$ formulas and comprehension for $\Delta^0_1$ ones, with set parameters (@def:soar-rca). Its ω-models are the Turing ideals (@thm:soar-turing-ideals).
- Over $\mathsf{RCA}_0$ these are equivalent: $\mathsf{ACA}_0$, ranges of one-to-one functions, limits of bounded rising sequences, and the lemma of König (@thm:soar-aca).
- Some computable infinite 0-1 tree has no computable path (@thm:soar-kleene-tree). Weak König's lemma is equivalent to the theorem of Heine and Borel (@thm:soar-heine-borel).
- If $X$ is low, then each infinite 0-1 tree that is computable from $X$ has a path $P$ with $X \oplus P$ low (@thm:soar-low-basis). So $\mathsf{WKL}_0$ does not prove $\mathsf{ACA}_0$ (@cor:soar-wkl-not-aca).
- About sentences without set variables $\mathsf{RCA}_0$ proves the same as $\mathsf{I}\Sigma_1$, and $\mathsf{ACA}_0$ the same as $\mathsf{PA}$ (@thm:soar-rca-conservative, @thm:soar-aca-conservative). The ordinal of $\mathsf{ACA}_0$ is $\varepsilon_0$ (@cor:soar-aca-ordinal).
- $\mathsf{WKL}_0$ proves no $\Pi_2$ sentence of arithmetic that $\mathsf{PRA}$ does not prove (@cor:soar-friedman). This rests on the theorem of Harrington, which we only stated.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{L}_2$, $\mathsf{PA}_2$ | language and theory of numbers and sets | @sec:soar-language |
| $\mathsf{RCA}_0$ | the base theory | @sec:soar-language |
| $\Sigma^0_n$, $\Pi^0_n$ | classes of formulas with set parameters, without quantifiers over sets | @sec:soar-language |
| $\mathrm{REC}$ | the family of the computable sets | @sec:soar-omega-models |
| $\mathsf{ACA}_0$ | $\mathsf{RCA}_0$ with arithmetical comprehension | @sec:soar-aca |
| $\mathsf{WKL}_0$ | $\mathsf{RCA}_0$ with weak König's lemma | @sec:soar-wkl |
| $I_\sigma$, $J_\sigma$ | intervals of $\sigma$, by halves and by thirds | @sec:soar-wkl |
| $X \oplus \sigma$ | an oracle that knows $X$ and the first digits of a path | @sec:soar-low-basis |
| $\mathsf{ATR}_0$, $\Pi^1_1\text{-}\mathsf{CA}_0$ | the two strongest of the five systems | @sec:soar-five |
