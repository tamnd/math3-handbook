---
title: Summary
---

- An end is an equalizer of products (@prop:cody-existence). A hom functor turns a coend in the first place into an end (@prop:cody-hom), and two ends or two coends can be exchanged (@thm:cody-fubini).
- A hom functor under a coend can be removed: $\int^x \mathcal{C}(x, a) \times F(x) \cong F(a)$ (@thm:cody-co-yoneda). With this rule the left Kan extension is a coend (@prop:cody-kan).
- The tensor product of a presheaf and a functor obeys $w f \otimes x = w \otimes f x$ (@def:cody-tensor). It is left adjoint to a hom functor (@prop:cody-tensor-hom). The coend of $\operatorname{Hom}_K(V, V)$ is $K$, with the trace as universal map (@prop:cody-trace).
- Profunctors compose by a coend over the middle category (@def:cody-profunctor, @prop:cody-composition). A functor gives an adjoint pair of profunctors (@prop:cody-representable).
- The Karoubi envelope adds an image for each idempotent, and it is universal with this property (@thm:cody-karoubi). All idempotents of a small category split exactly if each presheaf that has a right adjoint, as a profunctor from $\mathsf{1}$, is representable (@prop:cody-cauchy).
- The Day convolution makes functors on a small monoidal category into a closed monoidal category (@thm:cody-day). Its monoids are the lax monoidal functors (@thm:cody-day-monoids). For species it splits a set into two parts (@prop:cody-species).
- A monoidal functor $\mathcal{A} \to \mathcal{E}$ extends to presheaves on $\mathcal{A}$, in one way up to isomorphism, if the extension keeps colimits (@thm:cody-day-universal).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\int_c T(c, c)$, $\int^c T(c, c)$ | the end and the coend of $T$ | @sec:cody-ends |
| $S \cdot E$ | the coproduct of copies of $E$, one for each element of the set $S$ | @sec:cody-co-yoneda |
| $W \otimes_{\mathcal{C}} F$ | the tensor product of a presheaf $W$ and a functor $F$ | @sec:cody-tensor |
| $Q \circ P$ | the composite of two profunctors | @sec:cody-profunctors |
| $H_{\mathcal{A}}$ | the unit profunctor of $\mathcal{A}$, its hom functor | @sec:cody-profunctors |
| $F_*$ | the profunctor $(b, a) \mapsto \mathcal{B}(b, F(a))$ of a functor $F$ | @sec:cody-profunctors |
| $F^*$ | the profunctor $(a, b) \mapsto \mathcal{B}(F(a), b)$ of a functor $F$ | @sec:cody-profunctors |
| $\operatorname{Kar}(\mathcal{C})$ | the Karoubi envelope of $\mathcal{C}$ | @sec:cody-karoubi |
| $\mathcal{C}^{\oplus}$ | the category of finite sequences of objects of $\mathcal{C}$, with matrices as morphisms | @sec:cody-karoubi |
| $F * G$ | the Day convolution of $F$ and $G$ | @sec:cody-day |
| $x * y$ | the generator of $F * G$ that belongs to $x \in F(a)$ and $y \in G(b)$ | @sec:cody-day |
| $J$ | the unit $\mathcal{A}(I, -)$ of the Day convolution | @sec:cody-day |
| $\widehat{F}$ | the extension of a monoidal functor $F$ to presheaves | @sec:cody-universal |
