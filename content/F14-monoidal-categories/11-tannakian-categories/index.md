---
title: Tannakian categories and the reconstruction of affine group schemes
---

A finite group can be found again from its representations and their tensor products. Many categories look like the representations of a group and do not come from a finite one: the graded vector spaces, the spaces with a nilpotent map, the representations of $\operatorname{SL}_2$. Is there always a group behind them, and what kind of group is it?

::: figure fig:tnag-functor {fig=f14-tnag-functor width=0.95}
The group $\operatorname{SL}_2$ is one rule that gives a group for each algebra. Here it is evaluated at three algebras over the field $\mathbb{F}_2$: at $\mathbb{F}_2$, at the field $\mathbb{F}_4$, and at $\mathbb{F}_2[e]$ with $e^2 = 0$. A homomorphism of algebras gives a homomorphism of groups.
:::

The answer is yes for a large class of categories. The group is then not one set of elements. It is a rule that gives a group of matrices over each commutative algebra, as in @fig:tnag-functor. Such a rule is stored in one commutative Hopf algebra, the algebra of functions on the group.

The main theorem of this chapter says: take an abelian category with a tensor product, a symmetry and duals, and a functor to finite-dimensional spaces that respects all of this. Then the category is the category of representations of such a group, and the group is the group of symmetries of the functor. In the last section we see what happens if there is no functor to spaces over the base field.

## Goals

After this chapter you can:

- pass from an affine group scheme to its Hopf algebra and back;
- write a representation as a comodule, and decide if it is faithful;
- compute the coalgebra that belongs to a category with an exact faithful functor to spaces;
- prove the reconstruction theorem of Tannaka, Saavedra Rivano, Deligne and Milne, and say which hypothesis gives which part of the group;
- read from the category if the group is finite or algebraic, and find the group of the graded spaces and of the representations of $\mathbb{Z}$;
- give a category over $\mathbb{R}$ that has a fibre functor over $\mathbb{C}$ and none over $\mathbb{R}$.

## Prerequisites

From this volume you need coalgebras and Hopf algebras (@def:hpfm-hopf-algebra, @thm:hpfm-antipode), duals and rigid categories (@thm:rgpv-transformation-iso, @lem:rgpv-generator), and comodules (@def:rphf-comodule, @thm:rphf-finiteness). Chapter 10 has the case of finite groups. It helps as a picture, and no proof here uses it. From F6 you need the Yoneda lemma (@thm:yon-lemma) and abelian categories, and from A2 the Jordan-Chevalley decomposition (@thm:minp-jordan-chevalley). We use no algebraic geometry.
