---
title: A set and its complement
---

A program for a c.e. set $A$ says "yes" in finite time on the members of $A$ and is silent on the others. If a second program says "yes" on the members of the complement $\overline{A} = \mathbb{N} \setminus A$, the two together decide $A$. Post made this observation the start of the theory of c.e. sets [@post1944].

A set whose complement is c.e. is a **co-c.e. set**.

::: theorem thm:cenum-complement (Complement theorem)
A set $A \subseteq \mathbb{N}$ is decidable if and only if $A$ and $\overline{A}$ are c.e. So the decidable sets are the sets that are both c.e. and co-c.e.
:::

::: lean thm:cenum-complement
:::

::: algorithm alg:cenum-decide (Decide from two listers)
1. input: $x$, and programs $P_a$ and $P_b$ with $W_a = A$ and $W_b = \overline{A}$
2. for $s = 0, 1, 2, \dots$:
3. if the run of $P_a$ on $x$ halts within $s$ steps, return $1$
4. if the run of $P_b$ on $x$ halts within $s$ steps, return $0$
:::

::: proof (of @thm:cenum-complement)
If $A$ is decidable, so is $\overline{A}$, and decidable sets are c.e. Conversely, let $W_a = A$ and $W_b = \overline{A}$. Each $x$ lies in exactly one of $A$ and $\overline{A}$, so exactly one of the two runs on $x$ halts, after some $t$ steps. @alg:cenum-decide returns at the stage $s = t$, with $1$ if $x \in A$ and $0$ if not. So it computes $\chi_A$.
:::

The Go function `Decide` takes two listers, each a function that gives the members found at a stage. It waits until $x$ appears in one of the two lists.

```go file=examples/F5/ce/ce.go region=decide
for s := 0; s <= maxStage; s++ {
    if slices.Contains(in(s), x) {
        return true, s, true
    }
    if slices.Contains(out(s), x) {
        return false, s, true
    }
}
return false, maxStage, false
```

@fig:cenum-two-listers runs it on the even numbers. The lister of HaltsIfEven of Chapter 1 lists $2i$ at the stage $5i + 1$. Its mirror HaltsIfOdd, defined in `examples/F5/ce`, lists $2i + 1$ at the stage $5i + 3$. These stages are not the step budgets $s$ of @alg:cenum-decide. A Go lister lists $x$ at the stage $x + t$ when the run on $x$ halts after $t$ steps, so that each stage has finitely many runs to try. The test `TestDecide` checks the answer and the stage for each $x < 30$.

::: figure fig:cenum-two-listers {fig=f5-cenum-two-listers width=1.0}
Deciding the even numbers from two listers. Top, the lister of HaltsIfEven; bottom, the lister of HaltsIfOdd; each mark is a number listed at its stage, from $0$ to $20$. The decider asked about $7$ waits until $7$ appears in one of the lists, at the stage $18$ in the bottom one, and answers "odd".
:::

The halting set is the first set that is c.e. and not decidable.

::: proposition prop:cenum-k-ce ($K$ is c.e. and not co-c.e.)
$K$ and $K_0$ are c.e. and not decidable. So $\overline{K}$ and $\overline{K_0}$ are not c.e.
:::

::: proof
$K$ is the domain of $e \mapsto \Phi(e, e)$, and $K_0$ of $z \mapsto \Phi(\pi_1(z), \pi_2(z))$. Both functions are computable by @thm:halt-universal. Neither set is decidable, by @thm:halt-halting and @prop:rice-k-k0. If $\overline{K}$ were c.e., @thm:cenum-complement would make $K$ decidable, and the same holds for $K_0$.
:::

::: lean prop:cenum-k-ce
:::

The fact that $\overline{K}$ is not c.e. has a one-line proof of its own. If $\overline{K} = W_a$, then $a \in W_a \iff a \in K \iff a \notin \overline{K} \iff a \notin W_a$. In Mathlib, `ComputablePred.halting_problem_re` says that halting is c.e., and `ComputablePred.halting_problem_not_re` that its negation is not.

So the c.e. sets are not closed under complement. No program lists the programs that never halt on their own number, as Chapter 6 announced. F2 asked for this fact in @sec:inc-road: a set is decidable when it and its complement are listable, and the programs that halt form a listable set that is not decidable.

$K$ sits at the top of the c.e. sets. Every c.e. set $A$ has $A \le_1 K$ (@exr:rice-k-complete). With @prop:cenum-union this gives a description by reductions: a set is c.e. exactly when it is many-one reducible to $K$.

::: check chk:cenum-complement
1. Is the complement of a decidable set c.e.?
2. On the input $x$, how many stages does @alg:cenum-decide take, in terms of the two runs on $x$?
3. Is $\{ e : \varphi_e(e) \text{ is undefined} \}$ c.e.?
:::
