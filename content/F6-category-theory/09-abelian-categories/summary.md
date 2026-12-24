---
title: Summary
---

- A zero object is initial and terminal, and it gives a zero morphism $X \to 0 \to Y$ between any two objects (@def:abc-zero). Pointed sets, groups and modules have zero objects, and sets do not.
- A preadditive category has abelian groups of morphisms with bilinear composition (@def:abc-preadditive). A biproduct $A \oplus B$ satisfies five equations, and it is a product and a coproduct (@thm:abc-biproduct).
- An additive category is preadditive with a zero object and biproducts (@def:abc-additive). Its morphisms between biproducts are matrices, and composition is matrix multiplication (@prop:abc-matrices).
- A kernel $\ker f$ is a universal morphism $k$ with $f k = 0$, and a cokernel $\operatorname{coker} f$ is the dual (@def:abc-kernel). In a preadditive category, $f$ is mono exactly when $f g = 0$ implies $g = 0$ (@prop:abc-mono-kernel).
- An abelian category is additive, has kernels and cokernels, and each mono is a kernel and each epi is a cokernel (@def:abc-abelian). An additive category with kernels and cokernels is abelian exactly when each map $\bar f \colon \operatorname{coim} f \to \operatorname{im} f$ is an isomorphism (@thm:abc-coimage-image).
- Modules, finite abelian groups and functor categories into an abelian category are abelian (@prop:abc-functor-category). The free abelian groups of finite rank are additive with kernels and cokernels, but not abelian (@prop:abc-free-not-abelian).
- An additive functor is left exact when it sends each short exact sequence to a sequence that is exact on the left, and right exact when the result is exact on the right (@def:abc-exact-functor). The functor $\operatorname{Hom}(A, -)$ is left exact (@thm:abc-hom-left-exact). A right adjoint is left exact and a left adjoint is right exact (@prop:abc-adjoint-exact).
- The five lemma (@thm:abc-five) and the snake lemma (@thm:abc-snake) follow by diagram chases with elements in modules. The snake lemma gives a connecting map $\delta \colon \ker c \to \operatorname{coker} a$ and a six-term exact sequence.
- The Freyd-Mitchell theorem embeds each small abelian category in a category of modules by a full, faithful and exact functor (@thm:abc-freyd-mitchell). So element chases prove the diagram lemmas in every abelian category.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A \oplus B$ | the biproduct of two objects of a preadditive category | @sec:abc-additive |
| $\ker f$ | the kernel of a morphism $f$, a universal morphism $k$ with $f k = 0$ | @sec:abc-kernels |
| $\operatorname{coker} f$ | the cokernel of a morphism $f$, a universal morphism $c$ with $c f = 0$ | @sec:abc-kernels |
| $\operatorname{coim} f$ | the coimage of a morphism $f$, the cokernel of its kernel | @sec:abc-abelian |
| $\operatorname{im} f$ | the image of a morphism $f$, the kernel of its cokernel | @sec:abc-abelian |
