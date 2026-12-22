---
title: Transforms that are not functions
---

The constant function $1$ on $\mathbb{R}$ has no transform as an integral. The truncated integrals
$$ \int_{-R}^{R} e^{-2\pi i x \xi} \, dx = \frac{\sin 2\pi R \xi}{\pi \xi} $$
have no limit as $R \to \infty$, for any $\xi$. For $\xi \ne 0$ they oscillate, and for $\xi = 0$ they are $2R$. We look for the transform of $1$ in another way.

## The constant 1

Damp the constant by a Gaussian. By @thm:ftr-gaussian the function $e^{-\pi \delta x^2}$ has the transform $G_\delta(\xi) = \delta^{-1/2} e^{-\pi \xi^2 / \delta}$. As $\delta \to 0$, the function tends to $1$, while $G_\delta(\xi) \to 0$ for $\xi \ne 0$ and $G_\delta(0) \to \infty$. So the transforms have no limit that is a useful function. Their integrals against a fixed function do have a limit. Let $\varphi \in \mathcal{S}(\mathbb{R})$. The substitution $\xi = \sqrt\delta \, t$ and dominated convergence (@thm:mct-dominated) give
$$ \int G_\delta(\xi) \, \varphi(\xi) \, d\xi = \int e^{-\pi t^2} \varphi(\sqrt\delta \, t) \, dt \to \varphi(0) . $$ {#eq:tdis-gauss-limit}
For $\varphi(\xi) = e^{-\pi \xi^2}$ the integral is $(1 + \delta)^{-1/2}$. It is $0.7071$, $0.8944$ and $0.9701$ for $\delta = 1, \frac14, \frac1{16}$, and the limit is $\varphi(0) = 1$.

So the transform of $1$ should be the rule that sends $\varphi$ to $\varphi(0)$. This rule is not a function, but it is a linear functional: it takes a function $\varphi$ and returns a number. N7 calls it the Dirac delta $\delta$ at $0$.

There is a second way to the same rule. The multiplication formula (@thm:ftr-multiplication) says that $\int \hat f \, \varphi = \int f \, \hat \varphi$ for integrable $f$ and $\varphi$. The right side has a meaning for $f = 1$ and $\varphi \in \mathcal{S}(\mathbb{R})$. By inversion (@thm:ftr-inversion) it is
$$ \int 1 \cdot \hat \varphi(x) \, dx = \varphi(0) . $$ {#eq:tdis-one}
The formula gives the value that "$\int \hat 1 \, \varphi$" must have, with no limit to choose.

## A wave and a sine

Let $a \in \mathbb{R}$ and $f(x) = e^{2\pi i a x}$. Inversion again gives $\int e^{2\pi i a x} \, \hat \varphi(x) \, dx = \varphi(a)$. So the transform of the pure wave of frequency $a$ should be the delta at $a$. All of the wave sits at one frequency.

Let $f(x) = \frac{\sin x}{x}$. This function is not integrable, but it lies in $L^2(\mathbb{R})$, so Chapter 6 gives it a transform. Let $s(x) = \frac{\sin \pi x}{\pi x}$, so that $\mathcal{F} s = \mathbf{1}_{[-1/2, 1/2]}$ by Section 6.3. Since $f(x) = s(x/\pi)$, scaling gives
$$ \mathcal{F} f(\xi) = \pi \, \mathcal{F} s(\pi \xi) = \pi \, \mathbf{1}_{[-1/(2\pi), \, 1/(2\pi)]}(\xi) . $$
Here the transform is a function. Does it satisfy the same formula? Plancherel's theorem (@thm:plch-plancherel) gives $\int (\mathcal{F} f) \varphi = \int f \hat \varphi$ for all $f \in L^2(\mathbb{R})$ and $\varphi \in \mathcal{S}(\mathbb{R})$. We prove this in Section 8.4. So the one formula covers $L^1$, $L^2$ and the examples that have no transform there.

## The plan

The examples suggest three steps.

1. Replace the function $f$ by the functional $\varphi \mapsto \int f \varphi$ on $\mathcal{S}(\mathbb{R}^n)$. Every function of polynomial growth gives such a functional, and so do the deltas.
2. Define the transform of a functional $T$ by $\hat T(\varphi) = T(\hat \varphi)$. This makes sense since $\hat \varphi$ is again in $\mathcal{S}(\mathbb{R}^n)$.
3. Transfer the theorems of Chapters 5 and 6 from the test functions to the functionals.

Step 2 is the reason for the Schwartz space. The transform of a test function with compact support never has compact support, unless the function is $0$. So the functionals on $C_c^\infty(\mathbb{R}^n)$, the distributions of N7, are too many for step 2. We must take those that extend to $\mathcal{S}(\mathbb{R}^n)$.

Sections 8.2 and 8.3 set up the functionals and their operations. Section 8.4 defines the transform and computes examples, and Section 8.5 proves the milestone. The last three sections use it: for periodic distributions and the comb in 8.6, for smoothness in 8.7, and for differential equations in 8.8.

::: check chk:tdis-examples
1. What number does the formula $\int \hat f \, \varphi = \int f \, \hat \varphi$ assign to $f = 1$ and $\varphi(x) = e^{-\pi (x - 1)^2}$?
2. Which functional should be the transform of $f(x) = \cos 2\pi x$?
3. Why is $\int e^x \, \hat \varphi(x) \, dx$ not defined for every $\varphi \in \mathcal{S}(\mathbb{R})$?
:::
