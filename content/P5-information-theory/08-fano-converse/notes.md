---
title: Notes
---

## History

Robert Fano himself tells where his inequality comes from [@fano2008]. It first appeared in 1953 in the notes for his graduate course at MIT, and later in his textbook of 1961. In the first edition of their book, of 1991, Thomas Cover and Joy Thomas write that Fano proved the converse of Shannon's theorem with it.

Jacob Wolfowitz proved the strong converse in a paper of 1957 [@wolfowitz1957]. Suguru Arimoto gave a bound with an exponent in 1973 [@arimoto1973].

Shannon showed in 1956 that feedback does not raise the capacity of a memoryless channel [@shannon1956]. The survey of Sergio Verdú tells what followed [@verdu1998]. Peter Elias and Shannon saw that the zero-error capacity can grow with feedback. Shannon also expected that feedback helps channels with memory, and this was studied in the late 1960s.

In statistics, Yuhong Yang and Andrew Barron used Fano's inequality to find rates of convergence from the metric entropy of a set of densities [@yangbarron1999]. An article of Bin Yu from 1997 has the title "Assouad, Fano, and Le Cam", after three methods for lower bounds [@yu1997].

## Where it goes

Chapter 9 proves the other half: each rate below capacity is achievable. Chapter 10 uses the converse for real inputs with a bound for the power. Fano's inequality returns in Chapter 9, where a source is sent through a channel, and in Chapter 12 for several senders and receivers. P7 (Mathematical Statistics) develops the lower bounds of @sec:cnvs-minimax further.

## Other books

Cover and Thomas have Fano's inequality in Section 2.10 and the converse, with feedback, in Sections 7.9, 7.10 and 7.12 [@coverthomas2006]. Yury Polyanskiy and Yihong Wu treat Fano's inequality in Section 3.6, the weak converse in Chapter 17, the strong converse in Chapter 22, feedback in Chapter 23, and Fano's method in Chapter 31 [@polyanskiywu2025]. Imre Csiszár and János Körner treat channels with the method of types [@csiszarkorner2011].

## Lean

Mathlib has the function $\varphi_k$ with the natural logarithm as `Real.qaryEntropy` [@mathlib2026]. The theorem `Real.strictConcaveOn_qaryEntropy` says that it is strictly concave, and `Real.qaryEntropy_strictMonoOn` says that it increases up to $1 - \frac1k$. Fano's inequality, codes for channels and the converse were not found there. @exr:cnvs-lean-converse proves the last step of the weak converse.
