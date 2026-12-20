---
title: Summary
---

- A set is computably enumerable when it is the domain $W_e$ of a partial computable function. Equivalently, it is the range of one, or empty or the range of a total one, or the projection of a decidable relation (@def:cenum-ce, @thm:cenum-equivalent-forms, @fig:cenum-forms). The c.e. sets are closed under union, intersection, preimages and projection (@prop:cenum-union, @prop:cenum-projection).
- A set is decidable exactly when it and its complement are c.e.; the decider waits for one of two listers (@thm:cenum-complement, @alg:cenum-decide, @fig:cenum-two-listers). $K$ and $K_0$ are c.e. and not decidable, so their complements are not c.e. (@prop:cenum-k-ce).
- The consequences of a theory with c.e. axioms form a c.e. set, and a complete such theory is decidable (@thm:cenum-theories, @prop:cenum-complete-decidable, @fig:cenum-theory).
- Rice-Shapiro: a function is in a c.e. class exactly when a finite part of it is. So $\mathrm{Tot}$, $\overline{\mathrm{Tot}}$, $E$ and $\mathrm{Fin}$ are not c.e. (@thm:cenum-rice-shapiro, @prop:cenum-tot, @fig:cenum-rice-shapiro, @fig:cenum-landscape).
- Kleene's recursion theorem: every total computable $f$ has an $e$ with $\varphi_{f(e)} = \varphi_e$, in fact infinitely many; a version with parameters holds too. It proves Rice's theorem again (@thm:cenum-recursion, @prop:cenum-parameters, @fig:cenum-recursion).
- Some program outputs its own number, and a Go program prints its own text by a template with a hole. The diagonal lemma of F2 is the same construction (@prop:cenum-quine, @fig:cenum-quine).
- $\{ e : \varphi_e(e) = 0 \}$ and $\{ e : \varphi_e(e) = 1 \}$ are c.e., disjoint and recursively inseparable (@def:cenum-inseparable, @thm:cenum-inseparable, @fig:cenum-inseparable).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{A}$ | the complement $\mathbb{N} \setminus A$ | @sec:cenum-complement |
| $\theta \subseteq \psi$ | $\psi$ extends the finite function $\theta$ | @sec:cenum-rice-shapiro |
| $E$ | the indices of the empty function | @sec:cenum-rice-shapiro |
| $\mathrm{Fin}$ | the indices with a finite domain | @sec:cenum-rice-shapiro |
