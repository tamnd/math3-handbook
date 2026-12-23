---
title: Incompleteness from the halting problem
---

Every $e \in K$ gives a true $\Sigma_1$ sentence $\kappa(\bar{e})$, which $\mathsf{Q}$ proves. If a consistent theory $T \supseteq \mathsf{Q}$ with c.e. axioms also proved $\neg \kappa(\bar{e})$ for every $e \notin K$, a search through its theorems would decide $K$. @fig:ginc-halting-to-theory draws this argument. It gives incompleteness at once, but only for theories whose theorems are true. Kleene's proof below needs only consistency, and it uses the inseparable sets of Chapter 8.

::: figure fig:ginc-halting-to-theory {fig=f5-ginc-halting-to-theory width=1.0}
The sentences $\kappa(\bar{e})$ for $e \in K$ are theorems of $\mathsf{Q}$. A consistent theory $T$ that also proved $\neg \kappa(\bar{e})$ for each $e \notin K$ would decide $K$: list the theorems and wait for $\kappa(\bar{e})$ or $\neg \kappa(\bar{e})$. So $T$ leaves some $\neg \kappa(\bar{e})$ unproved.
:::

## A race between witnesses

The sentence $\kappa(\bar{e})$ is provable when true, but $\mathsf{Q}$ need not refute it when false. Rosser's device repairs this for two disjoint c.e. sets: compare the witness for one with the witnesses for the other, and let the smaller win.

::: proposition prop:ginc-rosser (Rosser's comparison) {lean="none: Mathlib has no proof system for first order logic"}
Let $A, B \subseteq \mathbb{N}$ be disjoint c.e. sets. There is a formula $\alpha(x)$ such that $\mathsf{Q} \vdash \alpha(\bar{e})$ for each $e \in A$ and $\mathsf{Q} \vdash \neg \alpha(\bar{e})$ for each $e \in B$.
:::

::: proof
By @thm:ginc-ce-sigma-one, and by bounding the block of quantifiers as in the proof of @thm:ginc-representability, $A$ and $B$ are defined by $\exists w \, \theta_A(x, w)$ and $\exists w \, \theta_B(x, w)$ with $\theta_A$ and $\theta_B$ bounded. Let
$$ \alpha(x) = \exists w \, \bigl( \theta_A(x, w) \wedge \forall z \, (z \preceq w \to \neg \theta_B(x, z)) \bigr) . $$
Let $e \in A$ with the witness $n$. Since $e \notin B$, each $\theta_B(\bar{e}, \bar{j})$ is false, and $\mathsf{Q}$ refutes it. With @lem:ginc-order this gives $\mathsf{Q} \vdash \alpha(\bar{e})$, by the witness $\bar{n}$. Let $e \in B$ with the witness $n$, and suppose that $\alpha(\bar{e})$ holds in a model of $\mathsf{Q}$ with the witness $a$. If $\bar{n} \preceq a$, then $\neg \theta_B(\bar{e}, \bar{n})$, but $\mathsf{Q}$ proves $\theta_B(\bar{e}, \bar{n})$. If $a \preceq \bar{n}$, then $a = \bar{j}$ by @lem:ginc-order, and $\theta_A(\bar{e}, \bar{j})$ is false since $e \notin A$. So $\mathsf{Q} \vdash \neg \alpha(\bar{e})$.
:::

## Kleene's theorem

::: theorem thm:ginc-undecidable (Kleene) {lean="none: Mathlib has no proof system for first order logic"}
No decidable set of sentences of $\mathcal{L}_A$ contains every theorem of $\mathsf{Q}$ and no sentence that $\mathsf{Q}$ refutes. Hence:

1. no program decides the theorems of a consistent theory $T \supseteq \mathsf{Q}$ in $\mathcal{L}_A$;
2. every consistent theory $T \supseteq \mathsf{Q}$ with a c.e. set of axioms is incomplete.
:::

::: proof
Let $A = \{ e : \varphi_e(e) = 0 \}$ and $B = \{ e : \varphi_e(e) = 1 \}$, which are c.e., disjoint and recursively inseparable (@thm:cenum-inseparable). Take $\alpha$ from @prop:ginc-rosser. Suppose that a decidable set $C$ of sentences contains the theorems of $\mathsf{Q}$ and no sentence that $\mathsf{Q}$ refutes. Then $\{ e : \alpha(\bar{e}) \in C \}$ is decidable. It contains $A$, and it is disjoint from $B$, since $\mathsf{Q}$ refutes $\alpha(\bar{e})$ for $e \in B$. This contradicts the inseparability.

For part 1, the theorems of $T$ form such a set $C$: if $\mathsf{Q} \vdash \neg \sigma$ and $T \vdash \sigma$, then $T$ is inconsistent. For part 2, a complete theory with c.e. axioms is decidable (@prop:cenum-complete-decidable), and part 1 forbids it.
:::

Part 2 is the first incompleteness theorem in the form of Rosser (@cor:inc-rosser): consistency is enough, with no $\omega$-consistency as in @thm:inc-first. Part 1 is part 1 of @cor:inc-church.

The proof shows that undecided sentences exist, and a race turns it into one sentence. Let $T$ be as in part 2, and write $\sigma_e$ for $\alpha(\bar{e})$.

::: algorithm alg:ginc-rosser (Rosser's race)
Input: a number $e$. Output: $1$ or $0$, or no output.

1. For $s = 0, 1, 2, \dots$: list the theorems of $T$ for $s$ stages (@thm:cenum-theories).
2. If $\sigma_e$ is listed, output $1$. If $\neg \sigma_e$ is listed, output $0$. If both appear at stage $s$, output $1$.
:::

Let $g$ be the partial function of @alg:ginc-rosser, and $r$ an index of it. If $T \vdash \sigma_r$, the race outputs $1$, since $T$ never proves $\neg \sigma_r$. Then $\varphi_r(r) = 1$, so $r \in B$, and $\mathsf{Q} \vdash \neg \sigma_r$, which is impossible. If $T \vdash \neg \sigma_r$, then $\varphi_r(r) = 0$, so $r \in A$, and $\mathsf{Q} \vdash \sigma_r$. So $T$ decides neither, and $\sigma_r$ is false in $\mathfrak{N}$, since $r \notin A$. @fig:ginc-rosser runs the race on a toy theory.

::: figure fig:ginc-rosser {fig=f5-ginc-rosser width=1.0}
The race of @alg:ginc-rosser on a toy theory whose proofs of "$\varphi_e(e) = 0$" are halting runs with output $0$, and whose refutations are halting runs with another output. For $e = 0$ a proof wins at stage $0$; for $e = 2$ a refutation wins at stage $1$; for $e = 22$, whose program never halts, nothing arrives in $50$ stages.
:::

The function `Race` of `examples/F5/arith` is the loop of the algorithm. The proof checks are passed in as functions.

```go file=examples/F5/arith/search.go region=race
for s := 0; s < limit; s++ {
    if proof(s) {
        return 1, s
    }
    if refute(s) {
        return 0, s
    }
}
return -1, limit
```

## The truths of arithmetic

::: proposition prop:ginc-th-n-not-ce (Truth is not c.e.) {lean="none: the proof needs the representability theorem, which this library has not stated yet"}
The theory $\operatorname{Th}(\mathfrak{N})$ is not c.e. Every consistent theory $T \supseteq \mathsf{Q}$ with c.e. axioms leaves some true sentence $\neg \kappa(\bar{e})$ unproved, the negation of a $\Sigma_1$ sentence.
:::

::: proof
$\operatorname{Th}(\mathfrak{N})$ is complete, consistent and contains $\mathsf{Q}$. If it were c.e., it would be decidable by @prop:cenum-complete-decidable, against part 1 of @thm:ginc-undecidable. For the second claim, $T$ proves $\kappa(\bar{e})$ for $e \in K$ by @thm:ginc-sigma-one-complete, so it does not prove $\neg \kappa(\bar{e})$ then. Hence $\{ e : T \vdash \neg \kappa(\bar{e}) \}$ is a c.e. subset of $\overline{K}$, and $\overline{K}$ is not c.e. (@prop:cenum-k-ce).
:::

So truth is not c.e. Tarski's theorem (@thm:inc-tarski) says more, that truth is not even definable. The proposition also answers @exr:inc-th-not-listable of F2.

::: check chk:ginc-halting
1. Which hypothesis of @thm:inc-first does part 2 of @thm:ginc-undecidable drop?
2. In @alg:ginc-rosser, can both $\sigma_e$ and $\neg \sigma_e$ appear?
3. Is $\neg \kappa(\bar{e})$ true when $e = 22$?
:::
