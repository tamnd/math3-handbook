---
title: Bilinear and quadratic forms
---

The three curves of @fig:form-opening are the solutions of $x^2 + y^2 = 1$, of $x^2 - y^2 = 1$ and of $2xy = 1$. Each left side is a quadratic form in $(x, y)$. The second and the third curve have the same shape, because $2xy = u^2 - v^2$ with $u = (x + y)/\sqrt2$ and $v = (x - y)/\sqrt2$. The first is different, and no change of coordinates turns it into the second. This chapter explains why.

::: figure fig:form-opening {fig=a2-form-opening width=0.95}
The level curves $Q = 1$ (coloured) and $Q = -1$ (black, dashed) of three quadratic forms. Left: $x^2 + y^2$, with no curve $Q = -1$. Middle: $x^2 - y^2$. Right: $2xy$, which is the middle form after a turn by 45 degrees. Grey lines: the vectors with $Q = 0$.
:::

In A1 a quadratic form was $x^{\mathsf T}Ax$ with a real symmetric matrix $A$, and the spectral theorem gave principal axes. Here we drop two of these assumptions. The field can be any field, and the basis changes need not be orthogonal. A change of basis with the matrix $P$ replaces $A$ by $P^{\mathsf T}AP$, not by $P^{-1}AP$. So the question is which matrices are congruent, and what does not change under congruence. Over $\mathbb{R}$ the answer is Sylvester's law of inertia: the numbers of positive, negative and zero squares. The chapter also treats the alternating forms, such as the signed area $u_1v_2 - u_2v_1$, and the Hermitian forms of complex spaces.

## Goals

After this chapter you can:

- write the matrix of a bilinear form in a basis, and change it to a congruent matrix;
- find an orthogonal basis for a symmetric form by symmetric elimination;
- pass between a quadratic form and its symmetric bilinear form when $1 + 1 \neq 0$;
- find the rank and the signature of a real quadratic form, and use Sylvester's law of inertia;
- name a conic or a quadric surface from its signature, and classify a critical point by its Hessian;
- find a symplectic basis for an alternating form;
- extend these facts to Hermitian forms.

## Prerequisites

From A1 you need [[quadratic-form|quadratic forms]], [[positive-definite|positive definite]] matrices and the [[spectral-decomposition|spectral theorem]] for symmetric matrices. From this book you need fields and their characteristic (Chapter 1), the dual space (Chapter 3), and the spectral theorem of Chapter 9 for the link between the signature and the eigenvalues.
