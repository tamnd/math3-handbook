---
title: "Link: from kernels to operators"
---

This section shows how the determinants of this chapter continue in the theory of operators of N7 and N12. Nothing later depends on it.

## The classes of operators {#sec:fdet-link-schatten link=N12}

N7 has the singular values $s_n(T)$ of a compact operator (@def:cst-singular-values), and N12 sorts the compact operators by the sums $\sum_n s_n(T)^p$. The operators with a finite sum form the class $\mathcal{S}_p$ (@def:trid-schatten). Two of these classes are in this chapter. $\mathcal{S}_2$ is the class of the Hilbert-Schmidt operators, on which $\det_2$ lives. $\mathcal{S}_1$ is the trace class, on which $\det(I + T)$ lives. @sec:fdet-trace-class shows that $\mathcal{S}_1$ is the set of the products $AB$ with $A, B \in \mathcal{S}_2$. This is a case of an inequality of Hölder's type for operators (@thm:trid-holder). For an operator in $\mathcal{S}_p$ with an integer $p > 2$ one takes more terms from the logarithm and uses the factors $(1 - z) \exp \big( z + \frac{z^2}{2} + \dots + \frac{z^{p-1}}{p-1} \big)$. These are the factors $E_{p-1}(z)$ from N5.

A continuous kernel gives an operator in $\mathcal{S}_2$, and in general no smaller class. So Fredholm's determinant also exists for operators that are not in $\mathcal{S}_1$. The kernel gives the diagonal that the operator does not have.

The theorem of Lidskii (@thm:fdet-lidskii) says that for $T \in \mathcal{S}_1$ the trace from the diagonal is the sum of the eigenvalues. N12 states it as @thm:trid-lidskii and proves it for normal operators, where the spectral theorem is available. The usual proof for all $T \in \mathcal{S}_1$ uses the determinant: $\det(I + zT)$ is an entire function of $z$, its zeros are the numbers $-\frac{1}{\mu_j}$, and its growth is so slow that Hadamard's product has no exponential factor. This is the method of @thm:fdet-trace-formula, with an operator in place of a kernel.

Where N12 leads to operators that are not compact, a determinant can still help. If two operators differ by a trace class operator, then $(A - z)(A_0 - z)^{-1}$ is the identity plus a trace class operator, and its determinant as a function of $z$ sees the change of the spectrum.
