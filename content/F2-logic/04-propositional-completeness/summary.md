---
title: Summary
---

- Soundness: if $\Gamma \vdash \varphi$, then $\Gamma \models \varphi$ (@thm:psc-soundness). The proof is an induction on derivations with a claim about the open assumptions. A countermodel, an assignment that satisfies $\Gamma$ and not $\varphi$, proves $\Gamma \nvdash \varphi$, and @alg:psc-countermodel searches for one with DPLL.
- A table of three values, with $a \to b = 1$ for $a \leq b$, keeps the value $1$ through each rule except RAA. So $p \vee \neg p$, $\neg \neg p \to p$ and Peirce's law are not derivable in intuitionistic logic (@prop:psc-peirce-not-intuitionistic).
- $\Gamma$ is consistent when $\Gamma \nvdash \bot$ (@def:psc-consistent). $\Gamma \nvdash \varphi$ if and only if $\Gamma \cup \{\neg \varphi\}$ is consistent, and a set is consistent when each finite subset is (@prop:psc-consistent-iff). Completeness is equivalent to: each consistent set is satisfiable (@prop:psc-completeness-form).
- A maximal consistent set contains $\varphi$ or $\neg \varphi$ for each $\varphi$, and it follows the truth tables of $\neg$, $\wedge$, $\vee$ and $\to$ (@prop:psc-maximal-properties). Lindenbaum's lemma enlarges each consistent set to a maximal consistent one, through a list of all formulas (@thm:psc-lindenbaum).
- The assignment $v(p) = 1$ for $p \in \Gamma^*$ makes exactly the formulas of $\Gamma^*$ true (@lem:psc-truth-lemma). So each consistent set is satisfiable, and $\Gamma \models \varphi$ implies $\Gamma \vdash \varphi$ (@thm:psc-completeness, @cor:psc-strong-completeness).
- For a finite $\Gamma$, a truth table decides whether $\Gamma \vdash \varphi$ (@cor:psc-decidable).
- Compactness: a set of formulas is satisfiable when each finite subset is (@thm:psc-compactness). It follows from completeness and the finiteness of derivations. A problem with infinitely many conditions, such as the extension of an order, becomes a set of formulas with finite parts that can be solved.
- König's lemma: an infinite tree of binary strings has an infinite path (@thm:psc-konig). The tree of partial assignments gives a second proof of compactness (@thm:psc-compactness-konig). With it, an infinite map has a coloring with four colors, and a set of tiles tiles the plane when it tiles each finite square (@prop:psc-tiling).
- With Zorn's lemma, Lindenbaum's lemma and completeness hold for any set of variables (@sec:psc-zorn).
