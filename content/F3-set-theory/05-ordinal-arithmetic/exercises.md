---
title: Exercises
---

::: exercise exr:oar-compute-sums {level=1}
Compute each ordinal, and write it in Cantor normal form.

1. $3 + \omega + 5$
2. $\omega + 3 + \omega^2$
3. $(\omega + 1) + (\omega + 1)$
4. $2 \cdot \omega \cdot 3$
5. $\omega \cdot 2 \cdot \omega$
6. $(\omega \cdot 2 + 1) \cdot 2$
7. $(\omega + 5) \cdot \omega$
8. $\omega \cdot (\omega + 5)$
:::

::: exercise exr:oar-normal-forms {level=1}
1. Write in Cantor normal form: $\omega \cdot 3 + \omega^2 \cdot 2 + \omega^3 + 4$; $(\omega^2 + \omega + 1) \cdot 3$; $(\omega + 2)^2$; $\omega^{1 + \omega} \cdot 2 + \omega^{\omega + 1}$.
2. Write in Cantor normal form, with $2^\omega = \omega$: $2^{\omega + 3}$ and $2^{\omega \cdot 2 + 1}$.
3. Write $\omega + 5$ in base-$2$ normal form.
:::

::: exercise exr:oar-which-equalities {level=1}
Which of these hold for all ordinals $\alpha$, $\beta$ and $\gamma$? For each one that fails, give ordinals for which it fails.

1. $\alpha + \beta = \beta + \alpha$
2. $(\alpha + \beta) \cdot \gamma = \alpha \cdot \gamma + \beta \cdot \gamma$
3. $\alpha \cdot (\beta + \gamma) = \alpha \cdot \beta + \alpha \cdot \gamma$
4. $(\alpha \cdot \beta)^\gamma = \alpha^\gamma \cdot \beta^\gamma$
5. $\alpha^{\beta + \gamma} = \alpha^\beta \cdot \alpha^\gamma$
6. if $\beta + \alpha = \gamma + \alpha$, then $\beta = \gamma$
7. if $\alpha < \beta$, then $\alpha + \gamma < \beta + \gamma$
8. $\alpha^2 = \alpha \cdot \alpha$
:::

::: exercise exr:oar-order-pictures {level=1}
Give the order type of each well-order.

1. $\mathbb{N}$ followed by a copy of $\{0, 1, 2\}$.
2. $\{0, 1, 2\}$ followed by a copy of $\mathbb{N}$.
3. $\mathbb{N} \times \{0, 1, 2\}$, ordered by the first coordinate and then by the second; and the same set ordered by the second coordinate and then by the first.
4. The set $\{m - \tfrac{1}{n} : m, n \ge 1\}$ with the usual order of $\mathbb{Q}$.
5. The set $\mathbb{N}^3$, ordered by the first coordinate, then the second, then the third.
6. The finite subsets of $\mathbb{N}$, with $A < B$ when the greatest element of the symmetric difference $(A \setminus B) \cup (B \setminus A)$ is in $B$.
:::

::: exercise exr:oar-left-cancellation {level=2}
1. Prove part 4 of @prop:oar-add-laws from part 3, and part 5 of @prop:oar-mul-laws from part 4.
2. Find all ordinals $\xi$ with $\xi + \omega = \omega$, and all $\xi$ with $\xi \cdot \omega = \omega$.
3. Conclude that cancellation on the right fails for both operations.
:::

::: exercise exr:oar-omega-plus-one-squared {level=2}
1. Compute $(\omega + 1)^2$ in Cantor normal form. Compare it with $\omega^2 + \omega \cdot 2 + 1$, the value that the binomial formula of the natural numbers would give.
2. Show that $\omega^n \le (\omega + 1)^n < \omega^{n + 1}$ for each natural number $n \ge 1$, and conclude that $(\omega + 1)^\omega = \omega^\omega$.
3. Compute $(\omega + 1)^{\omega + 1}$.
:::

::: exercise exr:oar-absorption {level=2}
1. Let $\alpha < \omega^\gamma \le \beta$. Prove that $\alpha + \beta = \beta$. Hint: write $\beta = \omega^\gamma + \delta$ by @thm:oar-division, and use @lem:oar-absorb.
2. Prove that $\alpha + \beta = \beta$ holds exactly when $\alpha \cdot \omega \le \beta$.
:::

::: exercise exr:oar-two-to-omega {level=2}
1. Prove $2^\omega = \omega$ from @def:oar-exponentiation, and then $n^\omega = \omega$ for each natural number $n \ge 2$.
2. Compute $2^{\omega + 1}$, $2^{\omega \cdot 2}$ and $4^\omega$.
3. Compare $(2^2)^\omega$ with $2^{2 \cdot \omega}$ and with $2^{\omega \cdot 2}$. Which of them does part 3 of @prop:oar-exp-laws give?
:::

::: exercise exr:oar-no-right-division {level=2}
1. Show that the solutions $\xi$ of $\xi + \omega = \omega \cdot 2$ are the ordinals $\omega + n$, for $n \in \omega$. So a right difference, when it exists, need not be unique.
2. Show that $\xi \cdot \omega$ is $0$ or a power of $\omega$ for each $\xi$. Conclude that $\xi \cdot \omega = \omega \cdot 2$ has no solution.
3. Show that there are no ordinals $q$ and $r < 2$ with $\omega = q \cdot 2 + r$. So division with the divisor on the right fails.
:::

::: exercise exr:oar-compute-goodstein {level=2 compute=true}
Use the package `examples/F3/cnf` or your own program.

1. Compute the Goodstein sequences of $2$ and of $3$, with the ordinal $o_{k + 2}(g_k)$ of each term.
2. Compute the first 12 terms of the Goodstein sequence of $4$, and the ordinals of $g_9$ and $g_{10}$. At which terms is the last digit $0$?
3. Compute the first 5 terms of the sequence of $5$, with their ordinals.
:::

::: exercise exr:oar-division-least {level=3}
This exercise gives a second proof of part 2 of @thm:oar-division, with a least element in place of the supremum. Let $\beta > 0$.

1. Show that $\alpha < \beta \cdot (\alpha + 1)$, so there is a least $\xi$ with $\alpha < \beta \cdot \xi$. Call it $\xi_0$.
2. Show that $\xi_0$ is not $0$ and not a limit. Hint: use part 8 of @prop:oar-mul-laws.
3. Write $\xi_0 = q + 1$. Show that $\beta \cdot q \le \alpha < \beta \cdot q + \beta$, and finish the proof with left subtraction.
:::

::: exercise exr:oar-change-of-base {level=3}
1. Let $\alpha = 2^{\delta_1} + \dots + 2^{\delta_k}$ be the base-$2$ normal form of $\alpha$, with $\delta_1 > \dots > \delta_k$. Divide each exponent by $\omega$, as $\delta_i = \omega \cdot \eta_i + n_i$ with $n_i < \omega$. Show that $2^{\delta_i} = \omega^{\eta_i} \cdot 2^{n_i}$.
2. Group the terms with the same $\eta_i$, and show that the result is the Cantor normal form of $\alpha$.
3. Use this to write $2^{\omega^2 + \omega \cdot 3 + 1} + 2^{\omega^2 + 4} + 2^{\omega + 2} + 2^{\omega}$ in Cantor normal form.
4. Prove the uniqueness part of @thm:oar-cantor-normal-form for $b = \omega$ from @prop:oar-normal-compare.
:::

::: exercise exr:oar-weak-goodstein {level=3}
The *weak Goodstein sequence* of $n$ writes each term in base $b$ in the ordinary way, without writing the exponents in base $b$. So $h_0 = n$, and if $h_k = \sum_i (k + 2)^{e_i} \cdot d_i$ in base $k + 2$, then $h_{k + 1} = \sum_i (k + 3)^{e_i} \cdot d_i - 1$, while $h_k > 0$.

1. Assign to $h_k$ the ordinal $\sum_i \omega^{e_i} \cdot d_i$, and show that these ordinals strictly decrease. Conclude that each weak Goodstein sequence reaches $0$, with ordinals below $\omega^\omega$.
2. Compute the weak Goodstein sequence of $4$, and show that it reaches $0$ at $h_{21}$.
3. Explain where the proof of @thm:oar-goodstein needs the ordinals up to $\varepsilon_0$, and this proof only those below $\omega^\omega$.
:::

::: exercise exr:oar-epsilon-countable {level=3}
1. Show that $\alpha + \beta$ and $\alpha \cdot \beta$ are countable when $\alpha$ and $\beta$ are countable. Hint: @prop:oar-add-type and @prop:oar-mul-type.
2. Show that $\alpha^\beta$ is countable when $\alpha$ and $\beta$ are countable. Hint: @prop:oar-finite-support.
3. Conclude that each $e_n$ of @eq:oar-epsilon-zero is countable.
4. Prove that $\varepsilon_0$ is countable with no use of the axiom of choice: write each ordinal below $\varepsilon_0$ as a finite string of symbols, by its tree, and use @thm:oar-cantor-normal-form.
:::

::: exercise exr:oar-normal-product {level=3}
Let $\alpha > 0$ and $\alpha' > 0$ have leading exponents $\beta_1$ and $\beta'_1$.

1. Show that the right side of the product formula in @sec:oar-computing is a Cantor normal form as it stands, with no term absorbed or merged, and that the leading exponent of $\alpha \cdot \alpha'$ is $\beta_1 + \beta'_1$.
2. Deduce that the leading exponent of $\alpha^n$ is $\beta_1 \cdot n$ for each natural number $n \ge 1$.
3. Prove that $\alpha^\omega = \omega^{\beta_1 \cdot \omega}$ when $\alpha \ge \omega$. Find $(\omega^2 + 1)^\omega$ and $(\omega^\omega + \omega)^\omega$.
:::

::: exercise exr:oar-cantor-paper {level=4 source=cantor1897}
Read sections 14 to 20 of the second part of Cantor's *Beiträge* [@cantor1897], in German or in Jourdain's English translation. How does Cantor define the sum and the product of two order types, and on which side does he put the multiplier? Compare his normal form of section 19 with @thm:oar-cantor-normal-form, and his epsilon numbers of section 20 with @def:oar-epsilon-number. Which numbers does his theory cover, and which do ours?
:::

::: exercise exr:oar-goodstein-paper {level=4 source=goodstein1944}
Read Goodstein's paper of 1944 [@goodstein1944], with the account of Rathjen [@rathjen2015]. What is the restricted ordinal theorem, and what statement about natural numbers does Goodstein prove equivalent to it? Explain how the proof of @thm:oar-goodstein uses one direction of this equivalence. Why did the theorem of Gentzen [@gentzen1936] make the ordinals below $\varepsilon_0$ of interest in 1944?
:::

::: exercise exr:oar-kirby-paris {level=4 source=kirby1982}
Read the paper of Kirby and Paris [@kirby1982]. State their result on Goodstein sequences, and say in which theory it holds. Describe their hydra game, and the role that the ordinals below $\varepsilon_0$ play in it. Why does the result not contradict @thm:oar-goodstein?
:::
