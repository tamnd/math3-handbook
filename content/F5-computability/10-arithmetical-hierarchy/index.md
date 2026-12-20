---
title: "The arithmetical hierarchy"
---

Chapter 9 showed that the c.e. sets are defined by one block of $\exists$ in front of a bounded formula. The totality set $\mathrm{Tot}$ needs $\forall \exists$. This chapter counts the alternations and sorts sets into levels $\Sigma_n$ and $\Pi_n$. A second scale counts the jumps an oracle machine needs, and Post's theorem shows that the two scales agree.

::: figure fig:ahier-opening {fig=f5-ahier-opening width=1.0}
The arithmetical hierarchy. Level $n$ holds $\Sigma_n$ on the left and $\Pi_n$ on the right, and $\Delta_n$, the sets in both, sits below them. A line goes up from each class to the classes that contain it. $K$ sits at $\Sigma_1$, $\mathrm{Tot}$ at $\Pi_2$, $\mathrm{Fin}$ at $\Sigma_2$ and $\mathrm{Cof}$ at $\Sigma_3$.
:::

The limit lemma describes the $\Delta_2$ sets by guesses, and truth in $\mathfrak{N}$ lies above every level. The Go package is `examples/F5/hier`.

## Goals

After this chapter you can:

- define the $\Sigma_n$, $\Pi_n$ and $\Delta_n$ relations and prove their closure properties;
- place $\mathrm{Tot}$, $\mathrm{Fin}$ and $\mathrm{Cof}$ in the hierarchy and prove that $\mathrm{Tot}$ and $\mathrm{Fin}$ are complete;
- define oracle machines, Turing reducibility and the jump;
- prove Post's theorem and derive that the hierarchy is proper;
- prove the limit lemma;
- show that truth is not arithmetical.

## Prerequisites

From F2: bounded formulas (@def:pa-delta-zero), prenex form (@thm:fol-prenex), definable sets (@def:dfn-definable) and Tarski's theorem (@thm:inc-tarski). From Chapters 1 to 6: pairing (@alg:rgm-pair), Kleene's predicate $T$ (@def:murec-t-predicate) and the s-m-n theorem (@thm:halt-smn). From Chapters 7 to 9: reductions (@def:rice-many-one), c.e. sets (@thm:cenum-equivalent-forms) and the $\Sigma_1$ sets (@thm:ginc-ce-sigma-one).
