---
title: Solutions
---

## Check yourself

::: answer chk:oar-addition
1. $2 + \omega = \omega$, $\omega + 2$ is already in normal form, and $(\omega + 2) + \omega = \omega + (2 + \omega) = \omega \cdot 2$.
2. For example $\alpha = \omega + 1$ and $\beta = \omega + 2$: both $\alpha + \omega$ and $\beta + \omega$ are $\omega \cdot 2$. Any two different ordinals $\omega \cdot n + k$ and $\omega \cdot n + k'$ with $n \ge 1$ work in the same way.
3. Draw the first copy of $\omega$ at the points $\tfrac{1}{2} \bigl( 1 - \tfrac{1}{n + 1} \bigr)$ in $[0, \tfrac{1}{2})$ and the second in $[\tfrac{1}{2}, 1)$. The point $(1, 0)$, the first point of the second copy, has the whole first copy below it and no point immediately below it. It stands for the ordinal $\omega$.
:::

::: answer chk:oar-multiplication
1. $3 \cdot \omega = \omega$, $\omega \cdot 3 = \omega + \omega + \omega$, and $(\omega \cdot 3) \cdot \omega = \omega \cdot (3 \cdot \omega) = \omega \cdot \omega = \omega^2$.
2. $\omega \cdot (\omega + 2) = \omega \cdot \omega + \omega \cdot 2 = \omega^2 + \omega \cdot 2$.
3. $(\omega + 2) \cdot 3 = (\omega + 2) + (\omega + 2) + (\omega + 2)$. Each $2 + \omega$ in the middle is $\omega$, so the result is $\omega \cdot 3 + 2$.
:::

::: answer chk:oar-exponentiation
1. $3^\omega = \sup_n 3^n = \omega$, $3^{\omega + 1} = 3^\omega \cdot 3 = \omega \cdot 3$, and $\omega^{1 + \omega} = \omega^\omega$, as $1 + \omega = \omega$.
2. The function with $f(0) = 1$, $f(1) = 7$ and $f(2) = 4$, that is $(k_0, k_1, k_2) = (1, 7, 4)$.
3. By part 3 of @prop:oar-exp-laws, $(\omega^\omega)^\omega = \omega^{\omega \cdot \omega} = \omega^{\omega^2}$.
:::

::: answer chk:oar-division
1. $\omega \cdot 7 + 4 = \omega \cdot 2 \cdot 3 + (\omega + 4)$, so $q = 3$ and $r = \omega + 4 < \omega \cdot 2$. And $(\omega + 1) \cdot \omega^2 = (\omega + 1) \cdot \omega \cdot \omega = \omega^2 \cdot \omega = \omega^3$, so $q = \omega^2$ and $r = 0$.
2. $\omega^2 - \omega = \omega^2$, since $\omega + \omega^2 = \omega^2$. And $(\omega^2 + \omega) - \omega^2 = \omega$.
3. No: if $\xi < \omega^2$, then $\xi + \omega < \omega^2$, and if $\xi \ge \omega^2$, then $\xi + \omega > \omega^2$. No again: $\xi + 1$ is a successor, and $\omega^2$ is a limit.
:::

::: answer chk:oar-cantor-normal-form
1. $\omega \cdot 2 + 3 + \omega = \omega \cdot 2 + \omega = \omega \cdot 3$. And $(\omega^2 + 1) \cdot \omega = \omega^{2 + 1} = \omega^3$, by part 3 of @lem:oar-normal-arith, or directly as $\sup_n (\omega^2 \cdot n + 1)$.
2. $100 = 81 + 18 + 1 = 3^4 + 3^2 \cdot 2 + 1$.
3. $\omega^\omega = (2^\omega)^\omega = 2^{\omega \cdot \omega} = 2^{\omega^2}$, one term with digit $1$.
:::

::: answer chk:oar-computing
1. $\omega^\omega \cdot 2 + 1 < \omega^{\omega + 1}$, since the leading exponents are $\omega < \omega + 1$. And $\omega^3 \cdot 5 + \omega > \omega^3 \cdot 5 + 7$, since at the second term $1 > 0$.
2. The term $\omega \cdot 2 + 1$ is absorbed: the sum is $\omega^3 + \omega^2 \cdot 4 + 3$. For the product, $(\omega + 1)^2 = (\omega + 1) \cdot \omega + (\omega + 1) = \omega^2 + \omega + 1$, and then $(\omega^2 + \omega + 1) \cdot (\omega + 1) = \omega^3 + \omega^2 + \omega + 1$.
3. Yes: it is a finite tree, so it is below $\varepsilon_0$ by @prop:oar-epsilon-zero. No: $\omega^{\varepsilon_0 + 1} = \varepsilon_0 \cdot \omega > \varepsilon_0 + 1$.
:::

::: answer chk:oar-goodstein
1. $100 = 3^4 + 3^2 \cdot 2 + 1$ and $4 = 3 + 1$, so $100 = 3^{3 + 1} + 3^2 \cdot 2 + 1$. Then $o_3(100) = \omega^{\omega + 1} + \omega^2 \cdot 2 + 1$ and $B_3(100) = 4^{4 + 1} + 4^2 \cdot 2 + 1 = 1057$.
2. $2 = 2^1$ bumps to $3$, so $g_1 = 2$, then $g_2 = 1$ and $g_3 = 0$. The ordinals are $\omega$, $2$, $1$, $0$.
3. $g_3 = 60 = 5^2 \cdot 2 + 5 \cdot 2$ bumps to $6^2 \cdot 2 + 6 \cdot 2 = 84$, so $g_4 = 83 = 6^2 \cdot 2 + 6 + 5$. One copy of the term $6$ became the digit $5 = 6 - 1$, and the ordinal fell from $\omega^2 \cdot 2 + \omega \cdot 2$ to $\omega^2 \cdot 2 + \omega + 5$.
:::

## Exercises

::: solution exr:oar-compute-sums
1. $3 + \omega + 5 = \omega + 5$.
2. $\omega + 3 + \omega^2 = \omega^2$.
3. $(\omega + 1) + (\omega + 1) = \omega + (1 + \omega) + 1 = \omega \cdot 2 + 1$.
4. $2 \cdot \omega \cdot 3 = \omega \cdot 3$, since $2 \cdot \omega = \omega$.
5. $\omega \cdot 2 \cdot \omega = \omega \cdot (2 \cdot \omega) = \omega^2$.
6. $(\omega \cdot 2 + 1) \cdot 2 = \omega \cdot 2 + 1 + \omega \cdot 2 + 1 = \omega \cdot 4 + 1$.
7. $(\omega + 5) \cdot \omega = \omega^2$, by part 3 of @lem:oar-normal-arith.
8. $\omega \cdot (\omega + 5) = \omega^2 + \omega \cdot 5$, by left distributivity.
:::

::: solution exr:oar-normal-forms
1. $\omega \cdot 3 + \omega^2 \cdot 2 + \omega^3 + 4 = \omega^3 + 4$, as the first two terms are absorbed. $(\omega^2 + \omega + 1) \cdot 3 = \omega^2 \cdot 3 + \omega + 1$, by part 2 of @lem:oar-normal-arith. $(\omega + 2)^2 = (\omega + 2) \cdot \omega + (\omega + 2) \cdot 2 = \omega^2 + \omega \cdot 2 + 2$. And $\omega^{1 + \omega} = \omega^\omega$ is absorbed by $\omega^{\omega + 1}$, so the last one is $\omega^{\omega + 1}$.
2. $2^{\omega + 3} = 2^\omega \cdot 2^3 = \omega \cdot 8$, and $2^{\omega \cdot 2 + 1} = (2^\omega)^2 \cdot 2 = \omega^2 \cdot 2$.
3. $\omega + 5 = 2^\omega + 2^2 + 2^0$.
:::

::: solution exr:oar-which-equalities
1. Fails: $1 + \omega = \omega \ne \omega + 1$.
2. Fails: $(1 + 1) \cdot \omega = \omega$, but $1 \cdot \omega + 1 \cdot \omega = \omega \cdot 2$.
3. Holds: part 3 of @prop:oar-mul-laws.
4. Fails: $(2 \cdot 2)^\omega = 4^\omega = \omega$, but $2^\omega \cdot 2^\omega = \omega^2$.
5. Holds: part 2 of @prop:oar-exp-laws.
6. Fails: $1 + \omega = 2 + \omega$.
7. Fails, with the same example: $1 < 2$, but $1 + \omega = 2 + \omega$.
8. Holds: $\alpha^2 = \alpha^{1 + 1} = \alpha^1 \cdot \alpha = \alpha \cdot \alpha$.
:::

::: solution exr:oar-order-pictures
1. $\omega + 3$.
2. $3 + \omega = \omega$.
3. Ordered by the first coordinate first, the set is $\omega$ blocks of $3$, of type $3 \cdot \omega = \omega$. Ordered by the second coordinate first, it is $3$ copies of $\mathbb{N}$, of type $\omega \cdot 3$.
4. For each $m$ the points $m - \tfrac{1}{n}$ fill $[m - 1, m)$ as a copy of $\omega$, and the copies follow one another. The type is $\omega \cdot \omega = \omega^2$.
5. $\omega^3$, by @prop:oar-mul-type applied twice, or by @prop:oar-finite-support with $F(3, \omega)$.
6. The indicator functions of the finite sets are the set $F(\omega, 2)$, with the order @eq:oar-finite-support. So the type is $2^\omega = \omega$ by @prop:oar-finite-support. In other words, $A \mapsto \sum_{a \in A} 2^a$ is an isomorphism onto $\mathbb{N}$.
:::

::: solution exr:oar-left-cancellation
1. If $\beta \ne \gamma$, say $\beta < \gamma$, then $\alpha + \beta < \alpha + \gamma$ by part 3, so $\alpha + \beta \ne \alpha + \gamma$. For $\alpha > 0$, part 4 of @prop:oar-mul-laws gives $\alpha \cdot \beta < \alpha \cdot \gamma$ in the same way.
2. $\xi + \omega = \omega$ exactly when $\xi < \omega$. For $\xi = n$, the sum is $\sup_m (n + m) = \omega$. For $\xi \ge \omega$, the sum is at least $\omega + \omega > \omega$. Next, $\xi \cdot \omega = \omega$ exactly when $1 \le \xi < \omega$: $0 \cdot \omega = 0$, $n \cdot \omega = \sup_m n \cdot m = \omega$ for $n \ge 1$, and $\xi \cdot \omega \ge \omega \cdot \omega > \omega$ for $\xi \ge \omega$.
3. $1 + \omega = 2 + \omega$ and $1 \cdot \omega = 2 \cdot \omega$, with $1 \ne 2$.
:::

::: solution exr:oar-omega-plus-one-squared
1. $(\omega + 1)^2 = (\omega + 1) \cdot \omega + (\omega + 1) = \omega^2 + \omega + 1$, by left distributivity and part 3 of @lem:oar-normal-arith. It is smaller than $\omega^2 + \omega \cdot 2 + 1$: the second terms are $\omega < \omega \cdot 2$.
2. In the same way $(\omega + 1)^{n + 1} = (\omega + 1)^n \cdot \omega + (\omega + 1)^n = \omega^{n + 1} + (\omega + 1)^n$, so by induction $(\omega + 1)^n = \omega^n + \omega^{n - 1} + \dots + \omega + 1$. By @lem:oar-normal-bound, $\omega^n \le (\omega + 1)^n < \omega^{n + 1}$. As $\omega$ is a limit, $(\omega + 1)^\omega = \sup_n (\omega + 1)^n$, and this lies between $\sup_n \omega^n = \omega^\omega$ and $\sup_n \omega^{n + 1} = \omega^\omega$.
3. $(\omega + 1)^{\omega + 1} = (\omega + 1)^\omega \cdot (\omega + 1) = \omega^\omega \cdot \omega + \omega^\omega = \omega^{\omega + 1} + \omega^\omega$.
:::

::: solution exr:oar-absorption
1. As $\omega^\gamma \le \beta$, part 1 of @thm:oar-division gives $\beta = \omega^\gamma + \delta$. Then $\alpha + \beta = (\alpha + \omega^\gamma) + \delta = \omega^\gamma + \delta = \beta$, by associativity and @lem:oar-absorb.
2. Suppose $\alpha \cdot \omega \le \beta$, and write $\beta = \alpha \cdot \omega + \delta$. Then $\alpha + \alpha \cdot \omega = \alpha \cdot (1 + \omega) = \alpha \cdot \omega$, so $\alpha + \beta = \beta$. Conversely, let $\alpha + \beta = \beta$. Then $\alpha \cdot n + \beta = \beta$ for each $n$, by induction: $\alpha \cdot (n + 1) + \beta = \alpha \cdot n + (\alpha + \beta) = \alpha \cdot n + \beta$. So $\alpha \cdot n \le \beta$ by part 6 of @prop:oar-add-laws, and $\alpha \cdot \omega = \sup_n \alpha \cdot n \le \beta$.
:::

::: solution exr:oar-two-to-omega
1. As $\omega$ is a limit, $2^\omega = \sup_n 2^n$. Each $2^n$ is a natural number, and $2^n \ge n$, so the supremum is $\omega$. The same argument works for $n^\omega = \sup_m n^m$.
2. $2^{\omega + 1} = 2^\omega \cdot 2 = \omega \cdot 2$. $2^{\omega \cdot 2} = 2^{\omega + \omega} = 2^\omega \cdot 2^\omega = \omega^2$. $4^\omega = \omega$.
3. $(2^2)^\omega = 4^\omega = \omega$ and $2^{2 \cdot \omega} = 2^\omega = \omega$ agree, while $2^{\omega \cdot 2} = \omega^2$ differs. Part 3 of @prop:oar-exp-laws gives $(2^2)^\omega = 2^{2 \cdot \omega}$, with the factors in the order of the exponents.
:::

::: solution exr:oar-no-right-division
1. If $\xi < \omega$, then $\xi + \omega = \omega$. If $\xi \ge \omega \cdot 2$, then $\xi + \omega > \omega \cdot 2$. The ordinals $\xi$ with $\omega \le \xi < \omega \cdot 2$ are $\omega + n$, by left subtraction, and $(\omega + n) + \omega = \omega + (n + \omega) = \omega \cdot 2$.
2. For $\xi \ge 1$ with leading exponent $\beta_1$, part 3 of @lem:oar-normal-arith gives $\xi \cdot \omega = \omega^{\beta_1 + 1}$. But $\omega^1 < \omega \cdot 2 < \omega^2$, and $\beta \mapsto \omega^\beta$ is strictly increasing, so $\omega \cdot 2$ is no power of $\omega$.
3. If $q$ is a natural number, so is $q \cdot 2 + r$. If $q \ge \omega$, then $q \cdot 2 + r \ge \omega \cdot 2 > \omega$, by part 6 of @prop:oar-mul-laws.
:::

::: solution exr:oar-compute-goodstein
1. The sequence of $2$ is $2, 2, 1, 0$, with ordinals $\omega, 2, 1, 0$. The sequence of $3$ is $3, 3, 3, 2, 1, 0$, with ordinals $\omega + 1, \omega, 3, 2, 1, 0$.
2. The terms are $4, 26, 41, 60, 83, 109, 139, 173, 211, 253, 299, 348$. In base $11$, $g_9 = 253 = 11^2 \cdot 2 + 11$, with ordinal $\omega^2 \cdot 2 + \omega$. In base $12$, $g_{10} = 299 = 12^2 \cdot 2 + 11$, with ordinal $\omega^2 \cdot 2 + 11$. The last digit is $0$ at $g_0 = 2^2$, $g_3 = 60$ and $g_9 = 253$. After each of these the next term takes one copy of the base from a higher term, and the last digit starts again at the base minus one.
3. The terms are $5, 27, 255, 467, 775$. Their ordinals are $\omega^\omega + 1$, $\omega^\omega$, $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 3$, $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 2$ and $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 1$. For example $255 = 4^4 - 1 = 4^3 \cdot 3 + 4^2 \cdot 3 + 4 \cdot 3 + 3$.
:::

::: solution exr:oar-division-least
1. As $\beta \ge 1$, part 6 of @prop:oar-mul-laws gives $\beta \cdot (\alpha + 1) \ge 1 \cdot (\alpha + 1) > \alpha$. So the set of $\xi \le \alpha + 1$ with $\alpha < \beta \cdot \xi$ is nonempty, and it has a least element $\xi_0$, which is the least such $\xi$ of all.
2. $\beta \cdot 0 = 0 \le \alpha$, so $\xi_0 \ne 0$. If $\xi_0$ were a limit, part 8 of @prop:oar-mul-laws would give $\beta \cdot \xi_0 = \sup_{\xi < \xi_0} \beta \cdot \xi \le \alpha$, as each $\xi < \xi_0$ has $\beta \cdot \xi \le \alpha$.
3. By the choice of $\xi_0$, $\beta \cdot q \le \alpha < \beta \cdot (q + 1) = \beta \cdot q + \beta$. By part 1 of @thm:oar-division, $\alpha = \beta \cdot q + r$ for some $r$. If $r \ge \beta$, then $\alpha \ge \beta \cdot q + \beta$, by part 3 of @prop:oar-add-laws. So $r < \beta$.
:::

::: solution exr:oar-change-of-base
1. By parts 2 and 3 of @prop:oar-exp-laws, $2^{\omega \cdot \eta + n} = (2^\omega)^\eta \cdot 2^n = \omega^\eta \cdot 2^n$.
2. As the $\delta_i$ decrease, the quotients $\eta_i$ do not increase, so equal $\eta_i$ stand next to each other. Left distributivity turns a group $\omega^\eta \cdot 2^{n_1} + \dots + \omega^\eta \cdot 2^{n_j}$ into $\omega^\eta \cdot (2^{n_1} + \dots + 2^{n_j})$. The coefficient is a natural number above $0$, and the $\eta$ of different groups strictly decrease, so the result is a normal form.
3. The exponents divide as $\omega \cdot (\omega + 3) + 1$, $\omega \cdot \omega + 4$, $\omega \cdot 1 + 2$ and $\omega \cdot 1 + 0$. The terms are $\omega^{\omega + 3} \cdot 2$, $\omega^\omega \cdot 16$, $\omega \cdot 4$ and $\omega$. So the normal form is $\omega^{\omega + 3} \cdot 2 + \omega^\omega \cdot 16 + \omega \cdot 5$.
4. Let two normal forms be different. Then one is a proper initial part of the other, or they first differ at some index. In each case @prop:oar-normal-compare says that one ordinal is smaller than the other, so they are not equal.
:::

::: solution exr:oar-weak-goodstein
1. Let $b = k + 2$. Replacing $b$ by $b + 1$ does not change the digits, so the ordinal stays $\sigma = \sum_i \omega^{e_i} \cdot d_i$. Subtracting $1$ changes the last term $(b + 1)^{e} \cdot d$. If $e = 0$, the digit $d$ falls by one, and so does the ordinal. If $e > 0$, the term becomes $(b + 1)^e \cdot (d - 1) + b \cdot (b + 1)^{e - 1} + \dots + b \cdot (b + 1) + b$, with ordinal $\omega^e \cdot (d - 1) + \omega^{e - 1} \cdot b + \dots + b < \omega^e \cdot d$. In both cases the ordinal falls, and all of them are below $\omega^\omega$. A descending sequence of ordinals is finite, so some $h_k$ is $0$.
2. The sequence is $4, 8, 9, 10, 11, 11, 11, 11, 11, 11, 11, 10, 9, \dots, 1, 0$, with ordinals $\omega^2$, $\omega \cdot 2 + 2$, $\omega \cdot 2 + 1$, $\omega \cdot 2$, then $\omega + 5$ down to $\omega$ at $h_9 = 11$ in base $11$, then $11, 10, \dots, 0$. So $h_{21} = 0$.
3. In the weak sequence the exponents $e_i$ never change, so the ordinals have natural number exponents and are below $\omega^\omega$. In the hereditary sequence the exponents are bumped too, and become ordinals in turn. Towers of any height occur, such as the ordinal $e_n$ of the number $2^{2^{\cdot^{\cdot^{2}}}}$, so all of $\varepsilon_0$ is needed.
:::

::: solution exr:oar-epsilon-countable
1. The set $\alpha \oplus \beta$ is the union of two countable sets, and $\alpha \otimes \beta$ is the product of two countable sets. Both are countable, by F1.
2. A function in $F(\beta, \alpha)$ is given by the finite set of pairs $(x, f(x))$ with $f(x) \ne 0$, a finite subset of the countable set $\beta \times \alpha$. The finite subsets of a countable set form a countable set. So $\alpha^\beta$ is countable by @prop:oar-finite-support.
3. $e_0 = \omega$ is countable, and $e_{n + 1} = \omega^{e_n}$ is countable by part 2 and induction.
4. Define a string $s(\alpha)$ for $\alpha < \varepsilon_0$ by recursion: $s(0)$ is the symbol $0$, and for $\alpha$ in normal form, $s(\alpha)$ is the string $(s(\beta_1), c_1; \dots; s(\beta_k), c_k)$, with each $c_i$ in decimal. The recursion makes sense, as $\beta_i < \alpha$ by @prop:oar-epsilon-zero. By the uniqueness in @thm:oar-cantor-normal-form and induction, $s$ is injective. The strings over a finite alphabet can be listed by length and then in dictionary order, so they form a countable set, with no choice made. Part 3 by itself does not give this, since a countable union of countable sets needs countable choice in general (Chapter 7).
:::

::: solution exr:oar-normal-product
1. The terms $\omega^{\beta_1 + \beta'_i} \cdot c'_i$ for $\beta'_i > 0$ have exponents that strictly decrease, by part 3 of @prop:oar-add-laws, and all are above $\beta_1 = \beta_1 + 0$. A last term $\alpha \cdot c'_m$ is $\omega^{\beta_1} \cdot (c_1 c'_m) + \rho$, whose exponents are at most $\beta_1$. So the terms are in normal form as written, and the leading exponent is $\beta_1 + \beta'_1$. When $\alpha'$ is a natural number this is $\beta_1 + 0$.
2. By induction: $\alpha^{n + 1} = \alpha^n \cdot \alpha$ has leading exponent $\beta_1 \cdot n + \beta_1 = \beta_1 \cdot (n + 1)$.
3. If $\alpha \ge \omega$, then $\beta_1 \ge 1$. By part 2 and @lem:oar-normal-bound, $\omega^{\beta_1 \cdot n} \le \alpha^n < \omega^{\beta_1 \cdot n + 1} \le \omega^{\beta_1 \cdot (n + 1)}$. Taking suprema, $\alpha^\omega = \sup_n \omega^{\beta_1 \cdot n} = \omega^{\beta_1 \cdot \omega}$, by part 7 of @prop:oar-exp-laws and part 8 of @prop:oar-mul-laws. So $(\omega^2 + 1)^\omega = \omega^{2 \cdot \omega} = \omega^\omega$ and $(\omega^\omega + \omega)^\omega = \omega^{\omega \cdot \omega} = \omega^{\omega^2}$.
:::

::: solution exr:oar-cantor-paper
An outline. Cantor defines the sum and the product of ordinal numbers through the sum and the product of well-ordered sets [@cantor1897], which he had defined for order types in 1895 [@cantor1895]. The sum is the first set followed by the second, as in @def:oar-ordered-sum. In this paper he writes the multiplicand on the left and the multiplier on the right, as we do, so $\omega \cdot 2$ is $\omega$ taken twice. His earlier work of 1883 used the reverse order. His sections on powers and the normal form treat the numbers of the second number class, the countable ordinals, and section 19 writes each of them in base $\omega$, as in @thm:oar-cantor-normal-form. Section 20 treats the epsilon numbers, the solutions of $\omega^\xi = \xi$, and the least of them, $\varepsilon_0$. Our theory covers all ordinals, not only the countable ones, because transfinite recursion (Chapter 4) defines the operations for all of them at once.
:::

::: solution exr:oar-goodstein-paper
An outline, after Rathjen [@rathjen2015]. The restricted ordinal theorem says that each strictly descending sequence of ordinals below $\varepsilon_0$ is finite. Goodstein proved it equivalent to a statement about natural numbers [@goodstein1944]: that sequences built by changes of base in hereditary notation and by subtraction reach $0$. The sequences of @def:oar-goodstein are of this kind. The proof of @thm:oar-goodstein is the direction from the ordinals to the numbers: a sequence that does not reach $0$ would give an infinite descending sequence below $\varepsilon_0$. Gentzen had proved the consistency of Peano arithmetic by transfinite induction up to $\varepsilon_0$ [@gentzen1936], so a form of this induction that speaks only of numbers was of interest. Goodstein first titled his paper after Gentzen's theorem.
:::

::: solution exr:oar-kirby-paris
An outline. Kirby and Paris proved that the statement "each Goodstein sequence reaches 0" can be stated in Peano arithmetic but not proved in it [@kirby1982]. Their proof uses nonstandard models of arithmetic. In the hydra game, a player cuts heads off a finite tree, and the tree grows new heads after each cut. Each tree stands for an ordinal below $\varepsilon_0$, and each cut lowers it, so each game ends. Kirby and Paris show that this fact, too, cannot be proved in Peano arithmetic. There is no conflict with @thm:oar-goodstein: our proof works in ZF, which can prove the well-order of $\varepsilon_0$ and so proves more than Peano arithmetic.
:::
