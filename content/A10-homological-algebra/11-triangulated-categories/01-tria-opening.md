---
title: Where did the kernels go?
---

## A mono that is no longer mono

The homotopy category $\mathsf{K}(\mathcal{A})$ has the same objects as $\mathsf{Ch}(\mathcal{A})$, but homotopic morphisms are equal in it. Which of the notions kernel, cokernel and exactness survive?

::: example ex:tria-opening (Multiplication by 2)
Read $2\colon \mathbb{Z} \to \mathbb{Z}$ as a morphism of complexes in degree $0$. Its cone $P$ is $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $-1$ and $0$. The projection $\pi\colon P \to \mathbb{Z}[1]$ is the identity in degree $-1$.

A homotopy from $0$ to a morphism $f\colon P \to \mathbb{Z}[1]$ is one integer $s\colon P^0 \to \mathbb{Z}$, and it says $f^{-1} = 2s$. So $\pi$ is not homotopic to $0$, since $1 = 2s$ has no solution. But $2\pi$ is homotopic to $0$, with $s = 1$. In $\mathsf{K}(\mathsf{Ab})$ we have
$$ \pi \neq 0, \qquad 2[1] \circ \pi = 0 . $$
So $2[1]$ is not mono in $\mathsf{K}(\mathsf{Ab})$, and neither is $2\colon \mathbb{Z} \to \mathbb{Z}$.
:::

@fig:tria-opening shows the two morphisms and the homotopy.

In the same way $\mathbb{Z} \to \mathbb{Z}/2$ is not epi in $\mathsf{K}(\mathsf{Ab})$. The next section shows that every mono in $\mathsf{K}(\mathcal{A})$ is the inclusion of a direct summand. So a morphism has a kernel there only if the kernel splits off, and @exr:tria-semisimple shows that $\mathsf{K}(\mathsf{Ab})$ is not an abelian category.

## What is left

The cone is a substitute for the cokernel. By @eq:lexh-hom-into a morphism $g\colon B \to W$ with $gf = 0$ in $\mathsf{K}(\mathcal{A})$ extends to $\operatorname{cone}(f)$. The extension is not unique, because it depends on the homotopy from $gf$ to $0$. The cone is also a substitute for the kernel, after a shift: a morphism $e\colon W \to A$ with $fe = 0$ factors through $\operatorname{cone}(f)[-1] \to A$.

So we no longer have short exact sequences, but we have the triangles $A \to B \to \operatorname{cone}(f) \to A[1]$. They turn (@thm:lexh-rotation), and the functors $\operatorname{Hom}(W, -)$ make long exact sequences from them (@cor:lexh-hom-sequence). Verdier took such properties as axioms [@verdier1996]. A category with these axioms can replace an abelian category in many proofs.

::: check chk:tria-opening
1. Let $k$ be a field. Is a mono $f\colon V \to W$ of vector spaces, read as complexes in degree $0$, mono in $\mathsf{K}(\mathsf{Vect}_k)$?
2. Show that $\mathbb{Z} \to \mathbb{Z}/2$ is not epi in $\mathsf{K}(\mathsf{Ab})$. (Hint: find a morphism from $\mathbb{Z}/2$ to a complex with two terms.)
3. For which integers $n$ is $n\pi = 0$ in $\mathsf{K}(\mathsf{Ab})$?
:::
