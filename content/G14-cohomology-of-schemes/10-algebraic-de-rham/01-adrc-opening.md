---
title: A form with no integral
---

## One integral is missing

Let $k$ be a field of characteristic $0$. On the punctured line $\mathbb{G}_m = \operatorname{Spec} k[z, z^{-1}]$ a function is a sum of monomials $cz^m$, and a form is a sum of terms $cz^m\,dz$ with $m \in \mathbb{Z}$. For $m \neq -1$ we can integrate:
$$ z^m\,dz = d\Bigl(\frac{z^{m+1}}{m+1}\Bigr) . $$ {#eq:adrc-integral}
For $m = -1$ the rule fails. No other rule helps, because $d\bigl(\sum c_mz^m\bigr) = \sum mc_mz^{m-1}\,dz$ has no term $z^{-1}\,dz$. So the space of all forms modulo the differentials of functions has dimension $1$, and the class of $\frac{dz}{z}$ is a basis.

For $k = \mathbb{C}$ there is a reason that we can see (@fig:adrc-loop). The integral of $dg$ over a closed path is $0$ for every function $g$. But the integral of $\frac{dz}{z}$ over a loop around $0$ is $2\pi i$. The form with no integral notices the missing point.

Our functions are only the Laurent polynomials. The space of forms modulo differentials still has the right dimension, one for the one hole.

## Where the rule fails more often

Now let $k$ have the characteristic $\ell > 0$. (In this chapter $\ell$ is a positive characteristic. We need the letter $p$ for the degree of a form.) The denominator $m + 1$ in @eq:adrc-integral is $0$ in $k$ for all $m \equiv -1$ modulo $\ell$. So none of the forms $z^{m\ell-1}\,dz$ has an integral on $\mathbb{G}_m$. For $m \geq 1$ these forms live on the whole line $\mathbb{A}^1$, which has no hole (@fig:adrc-monomials).

::: figure fig:adrc-monomials {fig=g14-adrc-monomials width=0.95}
The forms $z^m\,dz$ with $-7 \leq m \leq 8$ in the characteristics $0$, $3$ and $5$. A filled circle means that the form is not the differential of a function on $\mathbb{G}_m$. The forms with $m \geq 0$ live on $\mathbb{A}^1$ too.
:::

So in characteristic $\ell$ the forms on $\mathbb{A}^1$ modulo differentials are a space of infinite dimension. For a projective scheme the numbers will stay finite in every characteristic.

## Two obstacles

A form $\alpha$ with $d\alpha = 0$ is *closed*, and a form $d\beta$ is *exact*. On a curve every form of degree $1$ is closed, since there are no forms of degree $2$. On an affine scheme of higher dimension we compare the closed forms of each degree with the exact ones.

On a projective scheme this is not enough. The line $\mathbb{P}^1$ over $\mathbb{C}$ is a sphere, and a sphere has a class in degree $2$, its area. But $\mathbb{P}^1$ has no forms of degree $2$, and no global form of degree $1$ except $0$. A smooth projective curve of genus $g$ over $\mathbb{C}$ is a surface with $2g$ independent loops. It has only $g$ independent global forms $\alpha$, and each of them is closed.

Constant sheaves do not help in the Zariski topology. On an irreducible $X$ a constant sheaf is flasque, so its cohomology is $0$ in all positive degrees (@thm:drvf-flasque).

But on the curve of genus $g$ the space $H^1(X, \mathcal{O}_X)$ has the dimension $g$ too. This suggests that we use the forms of all degrees together with their cohomology. So here is the question of this chapter. Which cohomology of algebraic forms gives the topological answer for every smooth $X$ over $\mathbb{C}$, affine or not, and makes sense over every field?

Grothendieck gave the answer in a letter to Atiyah, which was printed in 1966 [@grothendieck1966a]: take the cohomology of the whole complex $\mathcal{O}_X \to \Omega^1_X \to \Omega^2_X \to \cdots$ at once.

::: check chk:adrc-opening

1. Let $k$ have characteristic $0$. For which $a, b \in k$ is $(az^{-2} + bz^{-1})\,dz$ the differential of a function on $\mathbb{G}_m$?
2. Let $k$ have characteristic $0$. Find a function $g$ on $\mathbb{A}^2$ with $dg = 2xy\,dx + x^2\,dy$. Why is there none for $y\,dx$?
3. Let $k$ have characteristic $3$. Which of the forms $z^m\,dz$ with $-4 \leq m \leq 8$ are not exact on $\mathbb{G}_m$?
:::
