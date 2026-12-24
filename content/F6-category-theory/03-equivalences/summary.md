---
title: Summary
---

- An isomorphism of categories is a functor $F$ with a functor $G$ such that $G \circ F = 1$ and $F \circ G = 1$ (@def:eqv-isomorphism). It is the same as a functor that is a bijection on objects and fully faithful (@prop:eqv-iso-bijective). The categories $\mathsf{Ab}$ and $\mathsf{Mod}_{\mathbb{Z}}$ are isomorphic (@prop:eqv-ab-zmod), and $\mathrm{Mat}_K$ and $\mathsf{FinVect}_K$ are not (@prop:eqv-mat-not-iso).
- An equivalence of categories asks for natural isomorphisms $\eta \colon 1 \Rightarrow G \circ F$ and $\varepsilon \colon F \circ G \Rightarrow 1$ in place of equations (@def:eqv-equivalence). The groupoid of the sets with $n$ elements is equivalent to $\mathsf{B}S_n$ (@ex:eqv-bijections), $\mathrm{Mat}_K \simeq \mathsf{FinVect}_K$ (@thm:eqv-mat-vect), and a preorder is equivalent to the poset of its classes (@ex:eqv-preorder). Equivalence of categories is reflexive, symmetric and transitive (@prop:eqv-inverse, @prop:eqv-compose).
- A functor is part of an equivalence exactly when it is fully faithful and each object of the target is isomorphic to an image (@thm:eqv-criterion). The inverse is built by a choice, and it is unique up to natural isomorphism.
- A skeletal category has no two different isomorphic objects, and a skeleton of a category is a skeletal full subcategory that meets every class of isomorphic objects (@def:eqv-skeleton). Every category is equivalent to a skeleton, and two skeletons of one category are isomorphic (@thm:eqv-skeleton).
- A dual equivalence is an equivalence $\mathcal{C}^{\mathrm{op}} \simeq \mathcal{D}$ (@def:eqv-dual). The dual space gives $\mathsf{FinVect}_K^{\mathrm{op}} \simeq \mathsf{FinVect}_K$ (@thm:eqv-dual-vect), the power set with the inverse image gives $\mathsf{FinSet}^{\mathrm{op}} \simeq \mathsf{FinBool}$ (@thm:eqv-boolean), and the character group makes the finite abelian groups dual to themselves (@prop:eqv-finite-abelian).
- An equivalence keeps and reflects isomorphisms, monomorphisms, epimorphisms, and initial and terminal objects (@prop:eqv-preserves). It does not keep the number of objects. A good notion of category theory is one that an equivalence keeps.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{C} \cong \mathcal{D}$ | two categories $\mathcal{C}$ and $\mathcal{D}$ are isomorphic | @sec:eqv-isomorphism |
| $\mathcal{C} \simeq \mathcal{D}$ | two categories $\mathcal{C}$ and $\mathcal{D}$ are equivalent | @sec:eqv-equivalence |
| $\mathsf{FinVect}_K$ | the category of the vector spaces of finite dimension over a field $K$ and linear maps | @sec:eqv-opening |
| $\mathsf{FinBool}$ | the category of finite Boolean algebras and their homomorphisms | @sec:eqv-duality |
