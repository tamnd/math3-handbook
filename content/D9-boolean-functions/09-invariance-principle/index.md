---
title: Gaussian space and the invariance principle
---

The central limit theorem says that a sum of many small independent signs looks like a Gaussian variable. This chapter asks the same question for polynomials of higher degree in the signs. The answer is the invariance principle of Mossel, O'Donnell and Oleszkiewicz. Let $F$ be a multilinear polynomial of degree at most $k$, and let $x$ be uniform random signs and $G$ independent standard Gaussian variables. For each test function $\psi$ with a bounded fourth derivative,
$$ \big\lvert \mathbb{E}[\psi(F(x))] - \mathbb{E}[\psi(F(G))] \big\rvert \le \frac{\lVert \psi'''' \rVert_\infty}{12} \, 9^k \sum_{t = 1}^n \operatorname{Inf}_t[F]^2 . $$
So if the degree is fixed and every influence is small, the polynomial hardly tells random bits from Gaussian variables. The first half of the chapter builds the space where the Gaussian side lives. It gives correlated Gaussian vectors, the Gaussian noise operator, the Hermite polynomials and the hypercontractive inequality in Gaussian space. The second half proves the principle one variable at a time and extends it to tests that are not smooth. The last section prepares the proof of the theorem "majority is stablest" in Chapter 10. @fig:gsip-histograms compares the two sides for a polynomial with small influences and for one with large influences, the two examples of @sec:gsip-opening.

::: figure fig:gsip-histograms {fig=d9-gsip-histograms width=0.95}
Left: the law of the cyclic sum $f$ for $n = 200$, with uniform signs (bars) and with Gaussian variables (curve). Right: the law of $x_1 x_2$, with two atoms of mass $\frac{1}{2}$ for the signs, against the density $K_0(\lvert u \rvert)/\pi$ of $g_1 g_2$, cut at the height $1$.
:::

## Goals

After this chapter you can:

- work with $\rho$-correlated Gaussian vectors and the Gaussian noise operator $U_\rho$, and prove that $U_\rho$ is symmetric, a contraction on each $L^p(\gamma_n)$ and a semigroup;
- expand a function of $L^2(\gamma_n)$ in the Hermite polynomials $h_\alpha$, prove that they form an orthonormal basis, and compute $U_\rho f$ and $\operatorname{Stab}_\rho[f]$ from the expansion;
- derive the hypercontractive inequality in Gaussian space from the inequality on the cube by the central limit theorem;
- prove the invariance principle with the explicit constant $\frac{1}{12} 9^k$, and use it for Lipschitz test functions and, in degree $1$, for distribution functions;
- take a function $f$ on the cube with values in $[a, b]$ and small influences of low degree, and show that the Gaussian version of $T_{1 - \gamma} f$ is close to $[a, b]$.

## Prerequisites

From this volume you need:

- the Fourier expansion and Parseval's identity (@thm:wcub-expansion, @thm:wcub-parseval);
- the influences on a product space of @sec:infl-product, with @def:infl-product-influence and @ex:infl-multilinear;
- the [[noise-operator|noise operator]] and noise stability (@def:nstb-correlated, @def:nstb-noise-operator, @prop:nstb-noise-operator) and Sheppard's formula (@lem:nstb-sheppard);
- the [[hypercontractive-inequality|hypercontractive inequality]] (@thm:hypc-main) and the lemma of Bonami for other variables (@prop:hypc-biased).

From probability you need:

- [[gaussian-random-vector|Gaussian vectors]] (@def:lind-gaussian-vector, @prop:lind-gaussian-linear) and the moment generating function of the normal law (@prop:mgf-normal);
- weak convergence (@def:wconv-weak), the central limit theorem in $\mathbb{R}^d$ (@thm:lind-multivariate) and the uniqueness of characteristic functions (@prop:chf-vector-uniqueness);
- the theorem of Berry and Esseen (@thm:lind-berry-esseen).

From measure theory you need:

- the [[lp-norm|$L^p$ norms]] (@def:lsp-norm), Hölder's inequality (@thm:lsp-holder), the dense classes of @thm:lsp-dense and the completeness of $L^2$ (@thm:lsp-riesz-fischer);
- the theorems of Fubini and Tonelli (@thm:fub-fubini, @thm:fub-tonelli), dominated convergence (@thm:mct-dominated) and Fatou's lemma (@thm:mct-fatou);
- differentiation under the integral sign (@thm:mct-parameter-derivative).
