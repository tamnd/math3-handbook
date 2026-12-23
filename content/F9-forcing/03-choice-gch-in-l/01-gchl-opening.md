---
title: When does a real appear?
---

Suppose that $\mathbf{V} = \mathbf{L}$. Then each set has a birthday: the stage at which it appears in the hierarchy $L_\alpha$. This holds for a set of natural numbers too. When is the last birthday of such a set?

In this chapter a *real* is a subset of $\omega$, if we do not say something else. The set of all reals is $\mathcal{P}(\omega)$, and its cardinal is $\mathfrak{c} = 2^{\aleph_0}$ (@prop:crd-continuum).

## New reals without end

The finite sets of numbers are in $L_\omega = V_\omega$. The first infinite ones come in $L_{\omega + 1}$: the even numbers, the primes, and all other sets that arithmetic can define (@prop:cstr-arithmetical). In $L_{\omega + 2}$ we find the set $\mathrm{Tr}$ of the codes of the true sentences of arithmetic. It was not in $L_{\omega + 1}$.

We count. For an infinite ordinal $\alpha$ the stage $L_\alpha$ has the size $|\alpha|$ (@prop:cstr-levels). So for a countable $\alpha$ the stage $L_\alpha$ is countable, and it contains only countably many reals. By the theorem of Cantor, $\mathcal{P}(\omega)$ is not countable. So after each countable stage some real is still missing, and it must come later.

How much later? The count leaves two cases open.

1. Each real comes at a countable stage. Then new reals come again and again below $\omega_1$, and no new real comes at $\omega_1$ or later.
2. Some real comes only after the stage $\omega_1$. Then it is in none of the $\aleph_1$ many countable stages.

A definition of a real can use parameters. So the second case is not absurd. Take a large stage, for example $L_\alpha$ with $\alpha = \omega_5 + 7$. A formula over $L_\alpha$ can speak about uncountable sets in $L_\alpha$, and it can define a set of natural numbers with their help. Why should this set of numbers be definable in a countable stage as well?

## What the answer decides

In case 1 all reals are in $L_{\omega_1}$. This set has only $\aleph_1$ elements. So $\mathfrak{c} \le \aleph_1$, and the [[continuum-hypothesis|continuum hypothesis]] is true (@def:cof-ch). In case 2 we would know nothing about $\mathfrak{c}$.

The same question exists one step higher. A subset of $\omega_1$ appears at some stage. If all of them appear before the stage $\omega_2$, then there are at most $\aleph_2$ of them, and $2^{\aleph_1} = \aleph_2$. So one good answer for all infinite cardinals $\kappa$ would prove the whole [[generalized-continuum-hypothesis|generalized continuum hypothesis]] (@def:cof-gch) under the hypothesis $\mathbf{V} = \mathbf{L}$.

Gödel found this answer in 1938. The idea is short, and we use it in each section of this chapter. A real may appear for the first time in a large world $L_\delta$. We choose a countable part $X$ of this world, in which the same sentences are true and which contains the real. Then we push $X$ together so that no gaps are left. The real does not change, and the small world is again one of the stages.

::: check chk:gchl-opening
1. Is there a countable $\alpha$ such that each real in $\mathbf{L}$ is in $L_\alpha$? Assume $\mathbf{V} = \mathbf{L}$.
2. How many reals does $L_{\omega_1}$ contain at most?
3. The stage $L_{\omega + 1}$ contains countably many reals. Does this follow from the fact that there are only countably many formulas? What about the parameters?
:::
