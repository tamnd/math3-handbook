---
title: "What the rules do not decide"
---

@thm:cic-decidable needs normalization and confluence. This section shows three places where they cost too much or fail: the time of a conversion test, the transitivity of definitional equality in Lean, and normalization in Lean.

First, the time. A conversion test computes, so it can take as long as the computation. System T defines the functions that Peano arithmetic proves total (@thm:indt-system-t-pa), the Ackermann function among them, and a proof by `rfl` of $f\,k = m$ for such a function $f$ must compute $f\,k$. The kernel of Lean computes `Nat.add`, `Nat.mul` and a few other functions on numerals in binary, which removes the cost for numerals but not in general.

Second, transitivity. Lean makes two proofs of one proposition equal by definition, and lets the proposition `Acc r x` of @prop:indt-acc eliminate into every sort. Together these make the definitional equality of Lean fail to be transitive, while $\equiv$ of @def:cic-judgement is a congruence and so transitive. Take $F : (x : \alpha) \to ((y : \alpha) \to r\,y\,x \to \mathrm{Acc}\,r\,y) \to ((y : \alpha) \to r\,y\,x \to \mathrm{Nat}) \to \mathrm{Nat}$, a point $x$ and a variable $h : \mathrm{Acc}\,r\,x$, and let $f\,F\,x\,p$ be $\mathrm{Acc.rec}\,F\,p$ with the motive $\lambda \_\,\_.\,\mathrm{Nat}$. Let
$$ a = f\,F\,x\,h, \qquad b = f\,F\,x\,(\mathrm{Acc.intro}\,x\,h'), \qquad c = F\,x\,h'\,(\lambda y\,q.\,f\,F\,y\,(h'\,y\,q)), $$
where $h' = \lambda y\,q.\,\mathrm{Acc.inv}\,h\,q$ gives the proofs of accessibility of the points below $x$.

::: proposition prop:cic-transitivity (Definitional equality in Lean is not transitive, after Carneiro) {lean="none: the statement is about the checks that Lean accepts, which a statement in Lean cannot express"}
In the theory of Lean, $a \equiv b$ by proof irrelevance and $b \equiv c$ by a δ-step and an ι-step, but Lean does not accept $a \equiv c$. Definitional equality with proof irrelevance, a rule outside @def:cic-judgement, is undecidable as Lean defines it [@carneiro2019].
:::

Lean 4.36.0 shows the first part. With `f` as above, `f F x h = f F x (Acc.intro x fun _ hy => Acc.inv h hy)` is accepted by `rfl`, and so is the equation of `b` and `c`. For `f F x h = c` the reply is

```text
error: Not a definitional equality: the left-hand side
  f F x h
is not definitionally equal to the right-hand side
  F x ⋯ fun y hy => f F y ⋯
```

and `Eq.trans` of the two proofs proves the equation, as a theorem and not by definition. The check compares $a$ with $b$ by their arguments, both applications of `f`, and $h$ and $\mathrm{Acc.intro}\,x\,h'$ are proofs of one proposition. To compare $a$ with $c$, it must reduce $a$, and the recursor in it is stuck on the variable $h$. A kernel that turned $h$ into $\mathrm{Acc.intro}\,x\,h'$ to make the step would do the same to $h'\,y\,q$, and to the proofs inside it, with no end. @fig:cic-transitivity draws the three terms. Carneiro proved the undecidability for Lean 3 [@carneiro2019], and Lean 4 keeps the two rules of the example.

::: figure fig:cic-transitivity {fig=f7-cic-transitivity width=1.0}
Three terms where the definitional equality of Lean is not transitive. The term $a$ and the term $b$ are equal by proof irrelevance, since $h$ and $\mathrm{Acc.intro}\,x\,h'$ prove the same proposition. The term $b$ and the term $c$ are equal by a δ-step and an ι-step. Lean refuses $a \equiv c$, since the recursor in $a$ is stuck on the variable $h$.
:::

Third, normalization. In @thm:cic-sn the sort $*$ has no proof irrelevance by definition. Lean has it, and it has an equality in `Prop` whose recursor computes on any proof $h : a = b$ as soon as $a \equiv b$.

::: proposition prop:cic-abel-coquand (Failure of normalization, after Abel and Coquand) {lean="none: the term with no normal form needs a calculus with an impredicative Prop and a proof-irrelevant equality, which is not defined in Lean"}
In a type theory with an impredicative sort `Prop` of propositions and a proof-irrelevant equality, as in Lean, there is a typed term with no normal form [@abel2020].
:::

The term adapts Girard's term with no normal form for System F with a decider of the equality of types. So the kernel of Lean is not complete: there are judgements that hold on which the test of conversion does not end. These terms do not touch consistency: Carneiro proved Lean 3 consistent relative to set theory with inaccessible cardinals, by a model [@carneiro2019]. But no theorem says that the test of conversion in Lean always stops.
