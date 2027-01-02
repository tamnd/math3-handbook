---
title: How many lines lie on a cubic surface?
---

A smooth cubic surface in $\mathbb{C}P^3$ contains exactly $27$ lines. This chapter proves this fact with one computation in the cohomology of a Grassmannian. The tool is a family of classes of complex vector bundles, the Chern classes. Before we define them, we look at the simplest case of the count, the zeros of a polynomial in one variable.

## Polynomials as sections

Let $F(z_0, z_1) = \sum_{j=0}^{d} a_j z_0^j z_1^{d-j}$ be a homogeneous polynomial of degree $d \geq 1$ with complex coefficients, not all $0$. Let $L \subseteq \mathbb{C}^2$ be a line, and let $v$ be a vector of $L$ other than $0$. Then $F(\lambda v) = \lambda^d F(v)$ for $\lambda \in \mathbb{C}$. Let $v^* \in L^*$ be the linear form with $v^*(v) = 1$, and put
$$ s_F(L) = F(v) \, (v^*)^{\otimes d} \in (L^*)^{\otimes d} . $$ {#eq:chcl-binary-section}
If we replace $v$ by $\lambda v$, then $v^*$ becomes $\lambda^{-1} v^*$, and the factors $\lambda^d$ and $\lambda^{-d}$ cancel. So $s_F(L)$ depends only on $L$, and $s_F$ is a section of the line bundle $(\gamma^*)^{\otimes d}$ over $\mathbb{C}P^1$, where $\gamma$ is the tautological line bundle. The section is $0$ at $L$ exactly if $F$ is $0$ on $L$.

In the chart $t \mapsto \mathbb{C}(t, 1)$ we take $v = (t, 1)$. Then the section is the function $f(t) = F(t, 1) = \sum_j a_j t^j$ in the frame $(v^*)^{\otimes d}$. This is a polynomial of degree at most $d$. The one point that the chart misses is $\mathbb{C}(1, 0)$, the point at infinity. Near it we use the chart $u \mapsto \mathbb{C}(1, u)$ with $v = (1, u)$, and the section is $F(1, u) = \sum_j a_j u^{d-j}$. So $s_F$ has a zero at infinity exactly if $a_d = 0$, that is, if $f$ has a degree less than $d$. The zeros that $f$ loses in the finite chart are at infinity.

Here is an example with $d = 3$. For $F = z_0^2 z_1 - z_1^3$ we get $f(t) = t^2 - 1$, with the zeros $t = 1$ and $t = -1$. At infinity $F(1, u) = u - u^3$ has a simple zero at $u = 0$. So $s_F$ has three zeros, although $f$ has the degree $2$. @fig:chcl-zeros shows such a section with three zeros.

::: figure fig:chcl-zeros {fig=g11-chcl-zeros width=0.9}
A section of a complex line bundle over the sphere $\mathbb{C}P^1$, drawn as arrows in the fibres near three points. The section comes from the polynomial $F = z_0^2 z_1 - z_1^3$, with the zeros $t = 1$, $t = -1$ and the point at infinity. Around each zero the arrows turn once in the positive sense, so each zero has the sign $+1$.
:::

Suppose that $F$ has no multiple root, so that $f'(t_0) \neq 0$ at each zero $t_0$ of $f$, and the same holds at infinity. In the chart the derivative of the section at $t_0$ is the multiplication by the complex number $f'(t_0)$. As a real linear map of $\mathbb{C}$ it has the determinant $|f'(t_0)|^2 > 0$. So each zero is transverse to the zero section, and it has the sign $+1$. By part 4 of @thm:thsm-zeros the number of zeros is then $\langle e((\gamma^*)^{\otimes d}), [\mathbb{C}P^1] \rangle$. @prop:chcl-hypersurface in Section 5.5 shows that this number is $d$. This is a count of the roots of $F$ that uses no algebra.

## Lines as zeros of a section

Now let $f$ be a homogeneous polynomial of degree $3$ in four variables, and let $S \subseteq \mathbb{C}P^3$ be its zero set. A line in $\mathbb{C}P^3$ is the set $P(W)$ of the lines through $0$ in a plane $W \subseteq \mathbb{C}^4$ of dimension $2$, so it is a point of the Grassmannian $\operatorname{Gr}_2(\mathbb{C}^4)$. The line lies in $S$ exactly if $f$ is $0$ on $W$.

The restriction $f|_W$ is a cubic form on $W$. In a basis of $W$ with the coordinates $y_0, y_1$, it is a combination of the four monomials $y_0^3$, $y_0^2 y_1$, $y_0 y_1^2$ and $y_1^3$. So the restrictions form a section $s_f$ of a complex bundle of rank $4$ over $\operatorname{Gr}_2(\mathbb{C}^4)$. Section 5.6 calls this bundle $\operatorname{Sym}^3 \gamma^*$. The base has the complex dimension $4$, or the real dimension $8$, and the bundle has the real rank $8$. So we expect finitely many zeros, and the lines on $S$ are exactly the zeros of $s_f$.

If each zero is transverse, with the sign $+1$, then the number of lines is the value of a class of degree $8$ on the fundamental class of $\operatorname{Gr}_2(\mathbb{C}^4)$. Section 5.7 proves both parts. If $S$ is smooth, each zero of $s_f$ is transverse and has the sign $+1$. The Chern classes give the value $27$ of the class. For a smooth hypersurface of degree $5$ in $\mathbb{C}P^4$, which has the complex dimension $3$, the same method gives the value $2875$. This is the number of lines on the threefold if all zeros of its section are transverse, and we prove no more about it.

## The plan of the chapter

Section 5.2 defines the Chern classes by the bundle $P(E)$ of the lines in the fibres, and it proves their four properties and the splitting principle. Section 5.3 shows that the first class classifies the complex line bundles, and it compares the classes with the Euler class and the Stiefel-Whitney classes. Section 5.4 finds the cohomology rings of the complex Grassmannians and of the flag manifolds. Section 5.5 treats the projective spaces and their hypersurfaces. Section 5.6 computes the classes of tensor products and of exterior and symmetric powers by roots. Section 5.7 counts the lines, and Section 5.8 defines Chern numbers of almost complex manifolds. Section 5.9 computes with a Go program.

If you read on your own, take Sections 5.2 to 5.4 in order. On a first reading, read the proofs of @thm:chcl-axioms and @thm:chcl-flag for their plans only. Section 5.7 then needs Sections 5.5 and 5.6.

::: check chk:chcl-opening

1. Let $F = z_0 z_1^2$. Find the zeros of $s_F$ in both charts. Which of them are transverse?
2. Give a homogeneous polynomial $F$ of degree $2$ with no multiple root for which $s_F$ has a zero at infinity.
3. A line on a surface of degree $4$ in $\mathbb{C}P^3$ is a zero of a section of which rank? Compare the rank with the dimension of $\operatorname{Gr}_2(\mathbb{C}^4)$.
:::
