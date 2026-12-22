---
title: Notes
---

## History

The modules $V(m)$ are older than Lie algebras. In the 19th century the theory of invariants studied binary forms, the homogeneous polynomials of degree $m$ in $x$ and $y$, under linear changes of the variables. Sylvester proved the theorem of Section 2.9 in this language in 1878 [@sylvester1878b]. The proof with an action of $\mathfrak{sl}_2$ on partitions comes from Stanley [@stanley1980], and Proctor wrote a version with linear algebra only [@proctor1982].

In quantum mechanics the same modules describe spin and angular momentum. There $e$ and $f$ are the ladder operators, $\tfrac12 c$ is the total angular momentum, and @thm:sltw-clebsch-gordan is the rule for adding two angular momenta [@hall2015]. @exr:sltw-spin makes the translation.

## Where it goes

Chapter 4 studies the Killing form, and Chapter 5 defines the operator $c$ for every semisimple Lie algebra and proves that its modules of finite dimension are semisimple. Chapter 6 finds an sl2-triple for each root. The integers of Section 2.4 then become the entries of the Cartan matrix. Chapter 10 builds the algebra in which $c$ lives, and Chapter 11 classifies the irreducible modules of every semisimple Lie algebra by highest weights, with $V(m)$ as the first case.

In Mathlib [@mathlib2026] an sl2-triple is `IsSl2Triple`, and a primitive vector is `IsSl2Triple.HasPrimitiveVectorWith`. @prop:sltw-primitive-exists is `IsSl2Triple.exists_hasPrimitiveVectorWith`. The integer weight in @thm:sltw-classification is `IsSl2Triple.HasPrimitiveVectorWith.exists_nat`. The list of irreducible modules, @thm:sltw-clebsch-gordan and @prop:sltw-c-scalar are not yet in Mathlib.

## Other books

[@fultonharris1991] treats $\mathfrak{sl}_2(\mathbb{C})$ in Lecture 11, with many decompositions of tensor and symmetric powers, and uses it as the model for $\mathfrak{sl}_3$. [@humphreys1972, Section 7] gives the classification after the general theorem on semisimple modules. [@erdmannwildon2006] builds the modules from polynomials, as this chapter does. [@hall2015] treats the same theory with the groups $SU(2)$ and $SO(3)$.
