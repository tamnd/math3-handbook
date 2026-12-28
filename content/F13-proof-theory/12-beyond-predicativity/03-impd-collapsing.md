---
title: A large name for a small ordinal
---

A system of names is closed under finitely many functions, and the first ordinal without a name is its limit: $\varepsilon_0$ for sums and powers of $\omega$, and $\Gamma_0$ for the functions of Veblen. To go on, one gives a name to the limit and starts again. If we count these limits, the ordinal $\alpha$ gives a name to the limit number $\alpha$. But $\alpha$ needs a name first, and at some point the counting needs its own result. The way out is due to Bachmann [@rathjensieg2024, Section 5.3.1]. We count with ordinals that are much too large, and they have names from the start.

This section and the next one are ordinary mathematics in set theory. Let $\Omega$ be the first uncountable ordinal.

## The function

::: definition def:impd-psi (The function $\psi$) {lean="none: planned in math3-lean, Mathlib has no such function"}
Let $\alpha$ be an ordinal, and let $\psi(\xi)$ be defined for all $\xi < \alpha$. The set $C(\alpha)$ is the smallest set of ordinals with these properties:

1. $0$ and $\Omega$ are in it;
2. if $a$ and $b$ are in it, then so are $a + b$ and $\omega^a$;
3. if $\xi < \alpha$ is in it, then so is $\psi(\xi)$.

$\psi(\alpha)$ is the least ordinal that is not in $C(\alpha)$. This $\psi$ is our **ordinal collapsing function**.
:::

In words, $C(\alpha)$ has all ordinals that one can *build* with sums, powers of $\omega$ and earlier values of $\psi$. In rule 3 the argument $\xi$ has to be built too. The set $C(\alpha)$ is countable, since each member has a finite recipe. So $\psi(\alpha)$ is a countable ordinal, for all $\alpha$: the [[collapsing-function]] takes large ordinals to small ones. Two more facts come at once. If $\alpha \le \beta$, then $C(\alpha) \subseteq C(\beta)$ and $\psi(\alpha) \le \psi(\beta)$. And if $\xi < \alpha$ is in $C(\alpha)$, then so is $\psi(\xi)$, and therefore $\psi(\xi) < \psi(\alpha)$.

::: example ex:impd-psi-walk (The first values by hand)

1. *$\alpha = 0$.* Rule 3 gives nothing. With sums and powers we get from 0 to each ordinal below $\varepsilon_0$ and not to $\varepsilon_0$. So $\psi(0) = \varepsilon_0$. Far above, $C(0)$ has $\Omega, \Omega + 1, \omega^{\Omega + 1}, \dots$, with a large gap between (@fig:impd-collapse).
2. *$\alpha = 1$.* Now $\varepsilon_0 = \psi(0)$ is built, and then $\varepsilon_0 + 1$, $\omega^{\varepsilon_0 + 1}$ and all ordinals below $\varepsilon_1$. So $\psi(1) = \varepsilon_1$, and we go on in this way: $\psi(\alpha) = \varepsilon_{\alpha}$.
3. *The walk stops.* This goes well as long as $\alpha$ itself is built. Let $\kappa = \varphi_2(0)$ be the first $\alpha$ with $\varepsilon_{\alpha} = \alpha$. All ordinals below $\kappa$ are built, and then $\Omega$ and larger ones. So we may not use $\psi(\kappa)$, and $\psi(\kappa + 1)$ is $\kappa$ again. The same holds for all $\alpha$ up to $\Omega$.
4. *$\Omega$ helps.* $\Omega$ is built by rule 1. So for $\alpha = \Omega + 1$ we may use $\psi(\Omega) = \kappa$, and $\psi$ rises again: $\psi(\Omega + 1) = \varepsilon_{\kappa + 1}$ (@fig:impd-psi).
:::

::: figure fig:impd-collapse {fig=f13-impd-collapse width=0.95}
The sets $C(0)$, $C(1)$ and $C(\Omega + 1)$ on the line of the ordinals, not to scale. Each one fills an initial part, up to $\psi(\alpha)$. Then comes a gap up to $\Omega$, and above $\Omega$ there are members again.
:::

::: figure fig:impd-psi {fig=f13-impd-psi width=0.9}
The graph of $\psi$, not to scale. It meets the diagonal at $\varphi_2(0)$ and is constant from there to $\Omega$. After $\Omega$ it rises to $\varphi_2(1)$, and then it is constant again up to $\Omega \cdot 2$.
:::

From $\Omega$ on, $\psi(\Omega + \alpha)$ runs through the next epsilon numbers. It stops at the next fixed point $\varphi_2(1)$ and waits for $\Omega \cdot 2$. So each summand $\Omega$ counts one fixed point of $\alpha \mapsto \varepsilon_{\alpha}$, that is, one value of $\varphi_2$. When $\varphi_2(\alpha) = \alpha$, this counting stops too, and $\psi$ waits for $\Omega^2$.

## What is built

All about $C(\alpha)$ follows from the single ordinal $\psi(\alpha)$.

::: lemma lem:impd-closed (The sets $C(\alpha)$) {lean="none: planned in math3-lean, Mathlib has no such function"}
For an epsilon number $\zeta \le \Omega$ let $D_{\zeta}$ be the smallest set that contains $\Omega$ and all ordinals below $\zeta$ and is closed under $a + b$ and $\omega^a$. We look at the condition
$$ \psi(\nu) < \zeta \quad \text{for all } \nu < \alpha \text{ in } D_{\zeta} . $$ {#eq:impd-psi-least}

1. Each member of $D_{\zeta}$ is below $\zeta$ or at least $\Omega$. With an ordinal, $D_{\zeta}$ contains the terms $\omega^c$ of its Cantor normal form and their exponents $c$.
2. $\psi(\alpha)$ is an epsilon number, and $C(\alpha) = D_{\psi(\alpha)}$. Moreover, $\psi(\alpha)$ is the least epsilon number $\zeta$ with @eq:impd-psi-least.
3. If $\alpha \in C(\alpha)$, then $\psi(\alpha + 1)$ is the next epsilon number after $\psi(\alpha)$. If not, then $\psi(\alpha + 1) = \psi(\alpha)$.
4. If $\lambda$ is a limit, then $\psi(\lambda) = \sup_{\alpha < \lambda} \psi(\alpha)$.
:::

::: proof
*Part 1.* The ordinals $x$ with $x < \zeta$ or $x \ge \Omega$ are closed under sums and powers of $\omega$, since $\zeta$ is an epsilon number. So they contain $D_{\zeta}$. For the second claim, it holds for $\Omega = \omega^{\Omega}$ and for all $x < \zeta$. The terms of $a + b$ are terms of $a$ or of $b$, and $\omega^a$ has one term, with the exponent $a$.

*Part 2.* Let $\zeta = \psi(\alpha)$. All ordinals below $\zeta$ are in $C(\alpha)$, and $\zeta$ is not. So $\zeta$ is no sum of smaller ordinals and no $\omega^c$ with $c < \zeta$, and $\zeta \ne 0$. Hence $\zeta$ is an epsilon number, and $D_{\zeta} \subseteq C(\alpha)$. For the other inclusion we check rule 3 for $D_{\zeta}$. If $\xi < \alpha$ is in $D_{\zeta}$, then it is in $C(\alpha)$. So $\psi(\xi) < \psi(\alpha) = \zeta$, and $\psi(\xi) \in D_{\zeta}$. This also shows @eq:impd-psi-least for $\zeta$. Now let $\zeta'$ be any epsilon number with @eq:impd-psi-least. We may assume $\zeta' < \Omega$. Then $D_{\zeta'}$ has the three properties of the definition, so $C(\alpha) \subseteq D_{\zeta'}$. Since $\zeta' \notin D_{\zeta'}$, we get $\psi(\alpha) \le \zeta'$.

*Part 3.* If $\alpha \in C(\alpha)$, then $\psi(\alpha) < \psi(\alpha + 1)$. The next epsilon number has @eq:impd-psi-least for $\alpha + 1$, since $\psi(\nu) \le \psi(\alpha)$ for all $\nu \le \alpha$. If $\alpha \notin C(\alpha) = D_{\psi(\alpha)}$, then $\psi(\alpha)$ itself has @eq:impd-psi-least for $\alpha + 1$, since $\nu = \alpha$ does not count.

*Part 4.* Let $\zeta$ be the supremum. It is an epsilon number, and $\zeta \le \psi(\lambda)$. We check @eq:impd-psi-least for $\zeta$ and $\lambda$. Let $\nu < \lambda$ be in $D_{\zeta}$. Only finitely many ordinals below $\zeta$ are used to build $\nu$. So $\nu \in D_{\psi(\alpha)} = C(\alpha)$ for some $\alpha < \lambda$, and we can take $\alpha > \nu$. Then $\psi(\nu) < \psi(\alpha) \le \zeta$.
:::

## The step

Our goal is the size of $\psi(\sigma + \Omega^{\gamma})$. For large $\gamma$ the function $\varphi_{1 + \gamma}$ is not the right one, since $\gamma$ can be larger than the ordinals that we compare. So we take only the indices that are there already. Let $E_{\gamma}$ be the class of the epsilon numbers $\eta$ such that
$$ \varphi_{1 + \delta}(x) < \eta \quad \text{for all } x < \eta \text{ and all } \delta < \gamma \text{ with } \delta < \eta . $$ {#eq:impd-step-class}
If $\gamma < \eta$, then $\eta \in E_{\gamma}$ says that $\eta$ is a value of $\varphi_{1 + \gamma}$. For by continuity $\varphi_{1 + \delta}(\eta) \le \eta$ for all $\delta < \gamma$, so $\eta$ is a common fixed point. A value of $\varphi_{1 + \gamma}$ is always in $E_{\gamma}$. In the same way, $\eta \in E_{\Omega}$ says for countable $\eta$ that $\varphi_{\eta}(0) = \eta$. The least such $\eta$ is $\Gamma_0$, and the next one is called $\Gamma_1$.

The proof uses the normal form to the base $\Omega$ (@thm:oar-cantor-normal-form). Its terms are $\Omega^{\delta} \cdot \beta$ with $1 \le \beta < \Omega$. If $\delta = \omega^{d_1} + \dots + \omega^{d_m}$ and $\beta = \omega^{b_1} + \dots + \omega^{b_k}$ in normal form, with $\delta < \Omega$, then
$$ \Omega^{\delta} \cdot \beta = \omega^{\Omega \cdot \delta + b_1} + \dots + \omega^{\Omega \cdot \delta + b_k} , \qquad \Omega \cdot \delta = \omega^{\Omega + d_1} + \dots + \omega^{\Omega + d_m} . $$ {#eq:impd-base-omega}
By part 1 of the lemma, the term is in $D_{\zeta}$ exactly if $\delta$ and $\beta$ are below $\zeta$. And if $\nu$ is in $D_{\zeta}$, then so are all terms of $\nu$ to the base $\Omega$ and all sums of its first terms.

::: lemma lem:impd-step (A step of length $\Omega^{\gamma}$) {lean="none: planned in math3-lean, Mathlib has no such function"}
Let $\gamma \le \Omega$, let $\sigma$ be a multiple of $\Omega^{\gamma}$, and let $\sigma \in C(\sigma)$. Then $\psi(\sigma + \Omega^{\gamma})$ is the least member of $E_{\gamma}$ above $\psi(\sigma)$.
:::

::: proof
By induction on $\gamma$. Let $\zeta = \psi(\sigma)$ and $\theta = \psi(\sigma + \Omega^{\gamma})$. From $\sigma \in C(\sigma)$ we get $\zeta < \theta$.

*Step 1: $\theta \in E_{\gamma}$.* Let $x < \theta$, $\delta < \gamma$ and $\delta < \theta$. We look for many values of $\varphi_{1 + \delta}$ below $\theta$.

Let $\alpha$ be the least ordinal $\ge \sigma$ such that $x$ and $\delta$ are below $\psi(\alpha)$. By part 4 of @lem:impd-closed, $\alpha < \sigma + \Omega^{\gamma}$, and either $\alpha = \sigma$ or $\alpha$ is a successor. In the second case $\alpha = \alpha_0 + 1$ with $\psi(\alpha_0) < \psi(\alpha)$, so $\alpha_0 \in C(\alpha_0)$ by part 3. Hence $\alpha \in C(\alpha)$ in both cases.

Write $\alpha = \sigma + \rho_1 + \rho_2$, where $\rho_1$ is a multiple of $\Omega^{\delta}$ and $\rho_2 < \Omega^{\delta}$, and put
$$ \tau_y = \sigma + \rho_1 + \Omega^{\delta} \cdot (1 + y) \quad \text{for } y \le x + 1 . $$
Then $\alpha < \tau_y < \sigma + \Omega^{\gamma}$. The sum $\sigma + \rho_1$ consists of first terms of $\alpha$, so it is in $C(\alpha)$. Since $\delta$ and $y$ are below $\psi(\alpha)$, we get $\tau_y \in C(\alpha) \subseteq C(\tau_y)$. So by the hypothesis for $\delta$, $\psi(\tau_{y + 1})$ is the next member of $E_{\delta}$ after $\psi(\tau_y)$. It is above $\delta$, so it is a value of $\varphi_{1 + \delta}$, say
$$ \psi(\tau_{y + 1}) = \varphi_{1 + \delta}(h(y)) \quad \text{for } y \le x . $$
The function $h$ is strictly increasing, so $y \le h(y)$, as in @ex:tfr-increasing. For $y = x$ this gives $\varphi_{1 + \delta}(x) \le \psi(\tau_{x + 1})$. And $\psi(\tau_{x + 1}) < \theta$, since $\tau_{x + 1}$ is in its own $C$.

*Step 2: a bound.* For $\delta < \gamma$ and $y < \Omega$ we show
$$ \psi(\sigma + \Omega^{\delta} \cdot y) \le \varphi_{1 + \delta}(\zeta + y) $$ {#eq:impd-step-bound}
by induction on $y$. For $y = 0$ it says $\zeta \le \varphi_{1 + \delta}(\zeta)$. For a limit $y$ both sides are continuous. Now let it hold for $y$, and let $\sigma' = \sigma + \Omega^{\delta} \cdot y$. If $\sigma' \in C(\sigma')$, then by the hypothesis for $\delta$ the ordinal $\psi(\sigma' + \Omega^{\delta})$ is the least member of $E_{\delta}$ above $\psi(\sigma')$. The value $\varphi_{1 + \delta}(\zeta + y + 1)$ is such a member. If $\sigma' \notin C(\sigma')$, let $\sigma' \le \nu < \sigma' + \Omega^{\delta}$. Then $\sigma'$ is a sum of first terms of $\nu$, so $\nu \notin C(\sigma')$. So by @eq:impd-psi-least $\psi$ does not change up to $\sigma' + \Omega^{\delta}$.

*Step 3: $\theta \le \eta$ for each $\eta > \zeta$ in $E_{\gamma}$.* We may take $\eta < \Omega$. We check @eq:impd-psi-least for $\eta$. Let $\nu < \sigma + \Omega^{\gamma}$ be in $D_{\eta}$. If $\nu \le \sigma$, then $\psi(\nu) \le \zeta < \eta$. If not, then $\nu = \sigma + \Omega^{\delta} \cdot \beta + \rho$ with $\delta < \gamma$, $1 \le \beta < \Omega$ and $\rho < \Omega^{\delta}$, and $\delta$ and $\beta$ are below $\eta$. By step 2, $\psi(\nu) \le \varphi_{1 + \delta}(\zeta + \beta + 1)$. This is below $\eta$ by @eq:impd-step-class.
:::

## The values

::: theorem thm:impd-psi-values (Values of $\psi$) {lean="none: planned in math3-lean, Mathlib has no such function"}
The function $\psi$ has these values.

| $\alpha$ | $\psi(\alpha)$ | in words |
| --- | --- | --- |
| $\alpha \le \varphi_2(0)$ | $\varepsilon_{\alpha}$ | $\psi$ counts epsilon numbers |
| $\varphi_2(0) \le \alpha \le \Omega$ | $\varphi_2(0)$ | $\psi$ waits for $\Omega$ |
| $\Omega + 1$ | $\varepsilon_{\varphi_2(0) + 1}$ | $\psi$ counts again |
| $\Omega \cdot 2$ | $\varphi_2(1)$ | each $\Omega$ is one value of $\varphi_2$ |
| $\Omega^{\gamma}$ for $0 < \gamma < \Gamma_0$ | $\varphi_{1 + \gamma}(0)$ | each exponent is one function |
| $\Omega^{\Omega}$ | $\Gamma_0$ | $\psi$ uses all functions |
| $\Omega^{\Omega} \cdot 2$ | $\Gamma_1$ | $\psi$ counts the ordinals $\Gamma$ |
:::

::: proof
*Rows 1 and 2.* Let $\kappa = \varphi_2(0)$. By @eq:impd-psi-least $\psi(0)$ is the least epsilon number. If $\alpha < \kappa$ and $\psi(\alpha) = \varepsilon_{\alpha}$, then $\alpha < \varepsilon_{\alpha}$, so $\alpha \in C(\alpha)$ and $\psi(\alpha + 1) = \varepsilon_{\alpha + 1}$ by part 3 of @lem:impd-closed. Limits are part 4. So $\psi(\kappa) = \varepsilon_{\kappa} = \kappa$. Now let $\kappa \le \alpha \le \Omega$. A member $\nu < \alpha$ of $D_{\kappa}$ is below $\kappa$, so $\psi(\nu) = \varepsilon_{\nu} < \kappa$. Hence $\kappa$ has @eq:impd-psi-least for $\alpha$, and $\psi(\alpha) = \kappa$.

*Rows 3 and 4.* $\Omega \in C(\Omega)$. Use part 3 of @lem:impd-closed, and then @lem:impd-step with $\sigma = \Omega$ and $\gamma = 1$.

*Row 5.* Take $\sigma = 0$ in @lem:impd-step. Then $\theta = \psi(\Omega^{\gamma})$ is the least member of $E_{\gamma}$ above $\varepsilon_0$. The ordinal $\varphi_{1 + \gamma}(0)$ is one of them, so $\theta \le \varphi_{1 + \gamma}(0)$. If $\gamma < \theta$, then $\theta$ is a value of $\varphi_{1 + \gamma}$, and the two are equal. If $\theta \le \gamma$, then $\theta$ satisfies @eq:impd-step-class for all $\delta < \theta$, so $\theta \in E_{\Omega}$ and $\theta \ge \Gamma_0 > \gamma$, a contradiction.

*Rows 6 and 7.* These are @lem:impd-step for $\gamma = \Omega$, with $\sigma = 0$ and $\sigma = \Omega^{\Omega}$.
:::

So $\psi(\Omega^2) = \varphi_3(0)$ and $\psi(\Omega^{\omega}) = \varphi_{\omega}(0)$. At $\Omega^{\Omega}$ the whole work of Chapter 11 is done, and there is still much room above: $\Omega^{\Omega^{\Omega}}$, and all towers of this kind.

::: definition def:impd-bachmann-howard (The ordinal of Bachmann and Howard) {lean="none: planned in math3-lean, Mathlib has no such function"}
Let $\varepsilon_{\Omega + 1}$ be the first epsilon number after $\Omega$. The **Bachmann-Howard ordinal** is $\psi(\varepsilon_{\Omega + 1})$.
:::

The next epsilon number is the limit of $\Omega + 1$, $\omega^{\Omega + 1}$, $\omega^{\omega^{\Omega + 1}}, \dots$, so the [[bachmann-howard-ordinal]] is the limit of the values of $\psi$ at these places. There the walk stops for good. No $D_{\zeta}$ with $\zeta < \Omega$ has a member from $\varepsilon_{\Omega + 1}$ on, so $\psi$ is constant from there. Other books use other functions $\psi$ or $\vartheta$ and reach the same ordinal, as the notes of this chapter explain. The survey [@rathjensieg2024, Section 5.3.1] has our function in a more general form, and [@freund2022, Section 3] works with a function $\vartheta$.

::: check chk:impd-collapsing

1. Is $\varphi_2(0)$ in $C(\Omega)$? Is it in $C(\Omega + 1)$?
2. Give an $\alpha$ with $\psi(\alpha) = \varepsilon_{\varphi_2(0) + 2}$.
3. What is $\psi(\Omega^2 \cdot 2)$? Which $\sigma$ and $\gamma$ do you use in @lem:impd-step?
:::
