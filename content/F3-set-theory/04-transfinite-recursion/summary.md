---
title: Summary
---

- Transfinite induction proves a statement for each point of a well-order, and for each ordinal, from a single step: if it holds below $\alpha$, then it holds at $\alpha$ (@thm:tfr-induction). The step splits into the cases $0$, successor and limit (@prop:tfr-induction-three). The limit case is needed to pass $\omega$.
- A relation is well-founded when each nonempty subset has a minimal element (@def:tfr-well-founded). Induction works on each well-founded relation (@prop:tfr-well-founded-induction). Membership is well-founded on each set by foundation, and each nonempty class has an $\in$-minimal element (@prop:tfr-epsilon-well-founded).
- The rank of a point of a finite well-founded relation is the length of the longest descending chain from it. @alg:tfr-rank computes it by recursion and finds cycles.
- A class function is given by a formula (@def:tfr-class-function). For each class function $G$ there is exactly one class function $F$ on the ordinals with $F(\alpha) = G(F \restriction \alpha)$ (@thm:tfr-recursion, @prop:tfr-recursion-unique). The proof glues approximations, and it uses replacement to collect them at a limit. The same holds on a well-founded relation (@thm:tfr-recursion-wf).
- Recursion with three cases gives $F(0)$, $F(\alpha + 1)$ from $F(\alpha)$, and $F(\lambda)$ from the earlier values (@prop:tfr-three-cases). Examples are the iterates of a function, the sum $\alpha + \beta$ with $1 + \omega = \omega \ne \omega + 1$, and the stages $V_\alpha$.
- A normal function is strictly increasing and continuous at limits (@def:tfr-normal). It has $f(\alpha) \ge \alpha$, and $\sup_n f^n(\alpha)$ is its least fixed point at or above $\alpha$ (@thm:tfr-fixed-point). The least fixed point of $\alpha \mapsto \omega + \alpha$ is $\omega^2$.
- A well-founded extensional relation on a set is isomorphic to $\in$ on exactly one transitive set, by the collapse $\pi(x) = \{\pi(y) : y \mathrel{R} x\}$ (@def:tfr-extensional, @thm:tfr-mostowski). The collapse of a well-order is its order type. @alg:tfr-collapse computes the collapse of a finite relation as Ackermann codes.
- In Mathlib, `WellFounded.fix` is recursion on a well-founded relation, `Ordinal.limitRecOn` is recursion with three cases, `Order.IsNormal` is a normal function and `Ordinal.nfp` is the next fixed point. Mathlib has no Mostowski collapse.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{pred}_{R}(x)$ | the set of the predecessors of $x$ under a relation $R$ | @sec:tfr-well-founded |
| $\operatorname{rk}_{R}(x)$ | the rank of $x$ in a well-founded relation $R$ | @sec:tfr-well-founded |
| $\pi$ | the Mostowski collapse of a well-founded extensional relation | @sec:tfr-mostowski |
