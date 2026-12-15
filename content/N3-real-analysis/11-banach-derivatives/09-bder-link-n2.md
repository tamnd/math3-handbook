---
title: "Link: derivatives in R^n"
---

This section restates the results of the chapter for maps between spaces $\mathbb{R}^n$, where N2 proved them first. The later chapters do not depend on it.

## Jacobians and the inverse function theorem in R^n {#sec:bder-jacobian link=N2}

N2 defines the [[total-derivative]] of a map $f \colon U \to \mathbb{R}^m$ with $U \subseteq \mathbb{R}^n$ open (@def:total-derivative), proves that it is unique (@thm:total-derivative-unique), and represents it by the [[jacobian-matrix]] of the partial derivatives (@def:jacobian-matrix, @thm:jacobian-represents-derivative). Each linear map of $\mathbb{R}^n$ is bounded and all norms are equivalent, so the total derivative is the Fréchet derivative of @def:bder-frechet for any choice of norms. The [[directional-derivative]] of N2 (@def:directional-derivative) is the one of @sec:bder-gateaux. In $\mathbb{R}^n$ a Gâteaux derivative is a linear map given by the partial derivatives. The function of @prop:bder-gateaux-not-frechet has one, but it has no total derivative.

N2 calls a map with continuous partial derivatives a [[class-c1-rn]] (@def:class-c1-rn), and proves that it is differentiable (@thm:c1-implies-differentiable). In $\mathbb{R}^n$ the operator norm of a matrix is equivalent to the max of its entries, so this class is the class of @def:bder-c1. The chain rule (@thm:chain-rule-rn) is the matrix form of @thm:bder-chain-rule. The mean value inequality (@thm:mean-value-inequality) and the zero derivative test (@prop:zero-derivative-constant-rn) are the cases $X = \mathbb{R}^n$ of @thm:bder-mean-value and @prop:bder-zero-derivative.

N2 proves the inverse function theorem (@thm:inverse-function) with the contraction principle in $\mathbb{R}^n$ (@thm:contraction-rn), and finds the contraction constant from a bound on the derivative (@prop:inv-derivative-contraction). The proof of @thm:bder-inverse-function is the same proof with $\mathbb{R}^n$ replaced by a Banach space. Two points change. The derivative must have a bounded inverse, which is automatic for an invertible matrix. And the openness of the invertible operators comes from the Neumann series, since the determinant is not available. A $C^1$ map with a $C^1$ local inverse is a local diffeomorphism in the sense of N2 (@def:local-diffeomorphism). The implicit function theorem (@thm:implicit-function) and Newton's method in $\mathbb{R}^n$ (@thm:newton-rn) are the finite-dimensional cases of @thm:bder-implicit-function and @thm:bder-newton.
