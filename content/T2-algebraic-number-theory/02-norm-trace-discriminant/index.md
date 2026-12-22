---
title: Norm, trace and discriminant
---

The numbers $1$, $\theta$ and $\theta^2$ with $\theta = \sqrt[3]{10}$ are integers of the field $\mathbb{Q}(\theta)$. Is every integer of this field a combination $r + s\theta + t\theta^2$ with $r, s, t$ in $\mathbb{Z}$? The answer is no. The number $(1 + \theta + \theta^2)/3$ is also an integer of the field, and it lies inside the box with the edges $1$, $\theta$ and $\theta^2$ (@fig:nrmd-opening). For $\sqrt[3]{2}$ the answer to the same question is yes. How can we find out that an integer is missing, and how can we prove that none is?

::: figure fig:nrmd-opening {fig=t2-nrmd-opening width=0.32}
The field $\mathbb{Q}(\theta)$ with $\theta = \sqrt[3]{10}$, drawn in space by its real and its complex embedding. The large box has the edges $1$, $\theta$ and $\theta^2$. The shaded box has the edges $1$, $\theta$ and $b = (1 + \theta + \theta^2)/3$. It has the same base and a third of the height, so its volume is a third.
:::

The answer of this chapter is one integer, the discriminant. Up to a constant factor it is the square of a volume, and it can be computed from the traces of products, with integers only. If a list of integers misses a part of the ring $\mathcal{O}_K$, then a square larger than $1$ divides the discriminant of the list. So the discriminant says where to search, and the search is finite. At the end we have a basis of $\mathcal{O}_K$ and a number $d_K$ that belongs to the field and not to the basis.

## Goals

After this chapter you can:

- write the norm and the trace of a number field with its embeddings, and find the units of $\mathcal{O}_K$ from their norms;
- compute the discriminant of a basis in three ways: from traces, from embeddings, and from the derivative of a polynomial;
- state the relation between the discriminant of an order, its index and the discriminant $d_K$ of the field, and use it to prove that $\mathbb{Z}[a]$ is the whole ring of integers;
- find an integral basis of a given number field, by hand for small fields and by a program for others;
- give the ring of integers of every field $\mathbb{Q}(\sqrt[3]{m})$ and of the field of the $p$-th roots of unity;
- prove that $d_K$ has the sign $(-1)^{r_2}$ and is $0$ or $1$ modulo $4$;
- find the integers of a composite of two fields whose discriminants are coprime.

## Prerequisites

From Chapter 1 you need [[number-field|number fields]] and their [[ring-of-integers|rings of integers]], the $n$ embeddings of a field of degree $n$ into $\mathbb{C}$, and the numbers $r_1$ and $r_2$. You also need the theorem that $\mathcal{O}_K$ has an [[integral-basis|integral basis]] with $n$ elements (@thm:nfld-integral-basis). From A5 you need the [[field-norm|norm]] and the [[field-trace|trace]] of a field extension (A5, @def:fext-norm-trace), and the [[polynomial-discriminant|discriminant of a polynomial]] (A5, @def:cgal-discriminant). @sec:nrmd-stickelberger, @sec:nrmd-composite and one exercise use [[galois-extension|Galois extensions]].

From A7 only Chapter 5 is used: [[integral-element|integral elements]], the trace form, and the rings of integers of the quadratic fields (A7, @prop:intx-quadratic). From A4 you need [[eisenstein-criterion|Eisenstein polynomials]] (A4, @thm:irrt-eisenstein) and stacked bases of a subgroup of $\mathbb{Z}^n$ (A4, @prop:snf-stacked). The volume of a box as the absolute value of a [[determinant|determinant]] comes from A1.
