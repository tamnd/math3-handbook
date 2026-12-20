---
title: Where preconditioning goes next
---

The preconditioners of this chapter all have a $\kappa(M^{-1} A)$ that grows as the mesh is refined. IC(0) keeps the order $h^{-2}$, and MIC and SSOR reach $h^{-1}$. Three ideas go further.

**Domain decomposition.** Cut the domain into overlapping subdomains, and let $R_i$ pick the unknowns of subdomain $i$. The additive Schwarz preconditioner is
$$ M^{-1} = \sum_{i} R_i^{\mathsf T} A_i^{-1} R_i , \qquad A_i = R_i A R_i^{\mathsf T} . $$ {#eq:pcd-schwarz}
The local solves are independent, so they run in parallel. Information moves only one subdomain per step, so the method needs a coarse problem added to the sum. With it, $\kappa(M^{-1} A)$ can be bounded independently of $h$ and of the number of subdomains. C10 Numerical PDE develops the theory.

**Multigrid.** One V-cycle of multigrid is a linear map $r \mapsto z$, and it is symmetric positive definite when its smoothing steps are symmetric and convergent. As a preconditioner for CG it gives a $\kappa$ independent of $h$ for the model problem, so the step count does not grow with $n$. Algebraic multigrid builds the coarse levels from the matrix itself. C10 Numerical PDE treats both.

**Deflation and recycling.** If a few eigenvalues near zero hold CG back, as in @prop:cgm-cluster, one can remove them. Deflation projects the iteration onto the complement of a space $W$ that holds approximate eigenvectors for them. When many systems with nearby matrices are solved one after another, recycling keeps such a space from one solve to the next.

## How to choose

There is no best preconditioner, only a best one for a class of matrices on a given machine. The total time is the setup plus the number of steps times the cost of a step. A few rules follow from this chapter.

- Scale first. Jacobi scaling costs nothing and, by @thm:pcd-van-der-sluis, is close to the best diagonal.
- For a symmetric M-matrix from an elliptic problem of moderate size, try IC(0), MIC or SSOR with CG. All exist and cost two triangular solves per step.
- For a nonsymmetric matrix, use ILU(0) or ILUT with GMRES preconditioned on the right, so that the stopping test sees the true residual. Raise the fill until the steps stop falling faster than the cost grows.
- On a parallel machine, prefer the preconditioners without triangular solves: Jacobi, polynomials, sparse approximate inverses and additive Schwarz.
- For a saddle point system, use a block preconditioner with cheap approximations of $A$ and of the Schur complement.
- For large problems from partial differential equations, use multigrid or domain decomposition, whose cost per unknown does not grow with $n$.

::: check chk:pcd-next
1. What does the coarse problem add to the additive Schwarz preconditioner?
2. Why can a V-cycle serve as a preconditioner for CG?
3. Which preconditioners of this chapter need no triangular solves?
:::
