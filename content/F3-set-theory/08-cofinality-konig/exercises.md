---
title: Exercises
---

::: exercise exr:cof-small-ordinals {level=1}
Find the cofinality of each ordinal: $0$, $7$, $\omega + 3$, $\omega \cdot 2$, $\omega^2$, $\omega^\omega + \omega$, $\omega_1 + \omega$ and $\omega_1 \cdot 2$.
:::

::: exercise exr:cof-which-regular {level=1}
Say which of these cardinals are regular, and give the cofinality of each: $\aleph_0$, $\aleph_5$, $\aleph_\omega$, $\aleph_{\omega + 1}$, $\aleph_{\omega \cdot 2}$, $\aleph_{\omega_1}$ and $\aleph_{\omega_1 + 1}$.
:::

::: exercise exr:cof-cofinal-subsets {level=1}
Which of these subsets of $\omega + \omega$ are cofinal: $\{\omega\}$, the set of the even numbers, $\{\omega + n^2 : n < \omega\}$, $\{\omega + 1\}$ and $(\omega + \omega) \setminus \omega$?
:::

::: exercise exr:cof-finite-sums {level=1}
1. Compute $\sum_i \kappa_i$ and $\prod_i \lambda_i$ for $\kappa = (1, 2, 3)$ and $\lambda = (2, 3, 4)$, and for $\kappa = (0, 0, 0)$ and $\lambda = (1, 1, 1)$.
2. For $\kappa = \lambda = (2, 2)$, compare $\sum_i \kappa_i$ with $\prod_i \lambda_i$.
3. For $\kappa_n = \lambda_n = 1$ with $n < \omega$, compare $\sum_n \kappa_n$ with $\prod_n \lambda_n$. Which hypothesis of König's theorem fails in parts 2 and 3?
:::

::: exercise exr:cof-cof-cof {level=2}
Prove part 2 of @prop:cof-cof-cof: $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$. Compose a strictly increasing cofinal map from $\operatorname{cf} \alpha$ to $\alpha$ with one from $\operatorname{cf} \operatorname{cf} \alpha$ to $\operatorname{cf} \alpha$.
:::

::: exercise exr:cof-aleph-indices {level=2}
Find $\operatorname{cf} \omega_{\omega + \omega}$, $\operatorname{cf} \omega_{\omega_1}$, $\operatorname{cf} \omega_{\omega_\omega}$ and $\operatorname{cf} \omega_{\omega_1 + 1}$.
:::

::: exercise exr:cof-konig-finite {level=2}
Prove König's theorem for finite families of natural numbers by induction on the number of indices: if $\kappa_i < \lambda_i$ for $i < n$, then $\sum_{i < n} \kappa_i < \prod_{i < n} \lambda_i$.
:::

::: exercise exr:cof-omega1-omega {level=2}
Find $\operatorname{cf} (\omega_1 \cdot \omega)$ and $\operatorname{cf} (\omega \cdot \omega_1)$. First write each product as a supremum.
:::

::: exercise exr:cof-compute {level=2 compute=true}
1. Use `Cof` and `Seq` of @alg:cof-ordinal to find the cofinality and the terms $\alpha[0], \dots, \alpha[3]$ for $\omega^2 \cdot 3$, $\omega^3 + \omega$, $\omega^5$ and $\omega^\omega$.
2. Prove that an ordinal $0 < \alpha < \omega^\omega$ has cofinality $\omega$ exactly when the last term of its normal form has a positive exponent.
:::

::: exercise exr:cof-strong-limits {level=2}
1. Show that $\aleph_1$ is not a strong limit cardinal.
2. Show that $\beth_\omega$ is a singular strong limit cardinal.
3. Show that under $\mathsf{GCH}$, $\aleph_\omega$ is a strong limit cardinal.
:::

::: exercise exr:cof-successor-countable {level=3}
Prove that $\aleph_1$ is regular with countable choice in place of the axiom of choice. Use @prop:cho-countable-union, and say where the proof makes infinitely many choices.
:::

::: exercise exr:cof-aleph-omega-power {level=3}
1. Show that $\sum_{n < \omega} \aleph_n = \aleph_\omega$.
2. Apply König's theorem to $\kappa_n = \aleph_n < \lambda_n = \aleph_{n + 1}$, and deduce that $\aleph_\omega < \aleph_\omega^{\aleph_0}$.
3. Compare this proof with the proof of @thm:cof-power-cof.
:::

::: exercise exr:cof-continuum-values {level=3}
Prove that $2^{\aleph_0} \ne \aleph_{\omega + \omega}$. Then find each ordinal $\alpha$ for which the results of this chapter prove $2^{\aleph_0} \ne \aleph_\alpha$.
:::

::: exercise exr:cof-hausdorff-powers {level=3}
1. Use @thm:cof-hausdorff to prove that $\aleph_n^{\aleph_0} = \aleph_n \cdot 2^{\aleph_0}$ for each $n < \omega$.
2. Deduce that $\aleph_n^{\aleph_0} = 2^{\aleph_0}$ when $\aleph_n \le 2^{\aleph_0}$.
3. Under $\mathsf{GCH}$, check part 1 against @prop:cof-gch-powers.
:::

::: exercise exr:cof-two-to-aleph-omega {level=3}
Prove that $\operatorname{cf} 2^{\aleph_\omega} > \aleph_\omega$. Deduce that $2^{\aleph_\omega} \ne \aleph_{\omega \cdot 2}$ and $2^{\aleph_\omega} \ne \aleph_{\omega_1}$.
:::

::: exercise exr:cof-konig-paper {level=4 source=konig1905}
At the congress of 1904, König stated a weaker form of @thm:cof-konig: if $\kappa_0 < \kappa_1 < \kappa_2 < \dots$ are nonzero cardinals, then $\sum_n \kappa_n < \prod_n \kappa_n$. Derive this form from @thm:cof-konig, and say where the proof needs $\kappa_0 \ne 0$. Use it to prove $\aleph_\omega < \aleph_\omega^{\aleph_0}$. Then read König's paper of 1905, and compare its argument with the proof of @thm:cof-konig.
:::

::: exercise exr:cof-hausdorff-paper {level=4 source=hausdorff1908}
Hausdorff studied the cofinality of linear orders, not only of ordinals. For a linear order $L$, let $\operatorname{cf} L$ be the least order type of a well-ordered cofinal subset of $L$.

1. Prove with choice that each linear order has a well-ordered cofinal subset.
2. Prove that $\operatorname{cf} L$ is $0$, $1$ or a regular cardinal.
3. Find $\operatorname{cf} \mathbb{Q}$, $\operatorname{cf} \mathbb{R}$, and the cofinality of the order $\mathbb{Q}$ followed by $\omega_1$.
:::

::: exercise exr:cof-easton-paper {level=4 source=easton1970}
1. Prove in ZFC that the function $\kappa \mapsto 2^\kappa$ meets the two conditions of @rem:cof-easton.
2. Which of these choices of $2^{\aleph_0}$ and $2^{\aleph_1}$ meet both conditions: $(\aleph_2, \aleph_2)$; $(\aleph_3, \aleph_2)$; $(\aleph_{\omega_1}, \aleph_{\omega_1})$; $(\aleph_{\omega_1}, \aleph_{\omega_1 + 1})$?
:::
