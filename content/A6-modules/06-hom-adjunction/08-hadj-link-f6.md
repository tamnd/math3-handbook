---
title: Categories and functors
---

## Adjoint functors {#sec:hadj-f6-link link=F6}

This optional section links to F6. In its language, $\operatorname{Hom}_R(M, -)$ and $\operatorname{Hom}_R(-, N)$ are the [[hom-functor|hom-functors]] of the category of left $R$-modules (@def:fnt-hom-functors). The rules for $u^*$ and $v_*$ in @sec:hadj-hom say that they are functors, and @thm:hadj-left-exact says that they are left exact. The rule of part 1 of @prop:hadj-double-dual says that $\mathrm{ev}$ is a natural transformation (@def:fnt-natural), as @thm:fnt-double-dual says for vector spaces.

An adjunction between two functors $F$ and $G$ is a family of bijections $\operatorname{Hom}(FX, Y) \cong \operatorname{Hom}(X, GY)$, natural in $X$ and in $Y$. Then $F$ is the left adjoint and $G$ the right adjoint. @thm:hadj-adjunction says that $M \otimes_R -$ is a left adjoint of $\operatorname{Hom}_S(M, -)$, and part 3 of it is the naturality. @thm:hadj-scalars says that extension of scalars is a left adjoint of restriction, and @prop:hadj-frobenius-reciprocity says the same for induction.

The proof of @prop:hadj-left-adjoint used only the bijections and their naturality. So it shows that every left adjoint keeps cokernels and direct sums. F6 says that left adjoints keep colimits and right adjoints keep limits, and kernels and products are limits. Part 2 of @prop:hadj-left-adjoint is the form of @cor:yon-iso with the arrows reversed. The same argument shows that a left adjoint of a functor is unique up to isomorphism (@exr:hadj-kan1958).
