---
title: Closed unbounded sets
---

On $\omega$, the cofinite sets are the natural large sets. On $\omega_1$ there are more natural candidates. A countable subset of $\omega_1$ is bounded, by @prop:wo-sup and @prop:cho-countable-union, so the sets with countable complement form a filter that contains each tail. But the order of $\omega_1$ gives a finer notion. It is the subject of the rest of the chapter. In this section and the next three, $\kappa$ is a regular uncountable cardinal (@def:cof-regular), and you may think of $\kappa = \omega_1$. Each successor cardinal is regular by @thm:cof-successor-regular, so $\omega_1$ and $\omega_2$ are examples.

::: definition def:club-club (Club)
Let $C \subseteq \kappa$. The set $C$ is *closed* in $\kappa$ if $\alpha \in C$ for each limit ordinal $\alpha < \kappa$ with $\sup(C \cap \alpha) = \alpha$. It is *unbounded* in $\kappa$ if for each $\beta < \kappa$ there is $\gamma \in C$ with $\gamma \ge \beta$. A **club** in $\kappa$ is a closed unbounded subset of $\kappa$.
:::

::: lean def:club-club
:::

A set $C$ is closed if and only if $\sup X \in C$ for each nonempty $X \subseteq C$ with $\sup X < \kappa$. If $X$ has a greatest element, $\sup X$ is that element. If not, $\alpha = \sup X$ is a limit ordinal and $\sup (C \cap \alpha) = \alpha$. So the limit of each increasing sequence of points of $C$ is in $C$, if it is below $\kappa$. @fig:club-club shows a club in $\omega_1$.

::: figure fig:club-club {fig=f3-club-club width=0.9}
A club in $\omega_1$, drawn on a line that goes up to $\omega_1$. Each increasing sequence of points of the club, in colour, has its supremum in the club, at a filled ring. The successor ordinals, as hollow dots, form an unbounded set that is not closed.
:::

*Examples in* $\omega_1$. The set $\omega_1$ is a club, and so is each tail $\{\alpha : \beta < \alpha < \omega_1\}$. The countable limit ordinals form a club: a supremum of limit ordinals is a limit ordinal, and $\beta + \omega$ is a limit above $\beta$. The successor ordinals form an unbounded set that is not closed: $\omega$ is the supremum of the successors below it. A countable set is not a club, since it is bounded. The set $\omega + 1 = \{0, 1, \dots, \omega\}$ is closed but bounded.

The next theorem is the main tool. It needs $\operatorname{cf} \kappa > \omega$, the reason we take $\kappa$ regular and uncountable.

::: theorem thm:club-club-filter (The club filter)
Let $\kappa$ be a regular uncountable cardinal.

1. The intersection of fewer than $\kappa$ clubs in $\kappa$ is a club.
2. The sets $A \subseteq \kappa$ that contain a club form a filter on $\kappa$, the *club filter*. It contains the intersection of each family of fewer than $\kappa$ of its members, and it contains no bounded set.
:::

::: proof
*Part 1.* Let $\lambda < \kappa$, and let $C_\xi$ be a club for each $\xi < \lambda$, with intersection $C$. Let $\alpha < \kappa$ be a limit with $\sup(C \cap \alpha) = \alpha$. For each $\xi$, $C_\xi \cap \alpha \supseteq C \cap \alpha$, so $\sup (C_\xi \cap \alpha) = \alpha$ and $\alpha \in C_\xi$. So $C$ is closed.

For the bound, let $\beta < \kappa$. We build $\beta_0 < \beta_1 < \dots$ below $\kappa$. Let $\beta_0 = \beta$. Given $\beta_n$, let $\gamma_{n, \xi}$ be the least element of $C_\xi$ above $\beta_n$, for each $\xi < \lambda$, and let $\beta_{n+1} = \sup_{\xi < \lambda} (\gamma_{n, \xi} + 1)$. This is a supremum of $\lambda < \kappa$ ordinals below $\kappa$, so $\beta_{n+1} < \kappa$, as $\kappa$ is regular. Let $\alpha = \sup_n \beta_n$. Then $\alpha < \kappa$, since $\operatorname{cf} \kappa > \omega$, and $\alpha$ is a limit ordinal. For each $\xi$, the points $\gamma_{n, \xi}$ of $C_\xi$ satisfy $\beta_n < \gamma_{n, \xi} < \beta_{n+1} < \alpha$. So $\sup (C_\xi \cap \alpha) = \alpha$, and $\alpha \in C_\xi$. Thus $\alpha \in C$ and $\alpha > \beta$.

*Part 2.* The set $\kappa$ is a club. The empty set contains no club, since a club is unbounded and so not empty. A superset of a set that contains a club contains it too. If $A_\xi \supseteq C_\xi$ for $\xi < \lambda < \kappa$, then $\bigcap_\xi A_\xi$ contains the club $\bigcap_\xi C_\xi$, by part 1. A bounded set contains no unbounded set, so it contains no club.
:::

::: lean thm:club-club-filter
:::

For $\kappa = \omega_1$, the club filter is closed under countable intersections, and it contains no countable set. Section 9.7 shows that it is not an ultrafilter. Normal functions give many clubs. Chapter 4 defined them on all the ordinals (@def:tfr-normal). Here a function $f : \kappa \to \kappa$ is *normal* if it is strictly increasing and $f(\alpha) = \sup_{\beta < \alpha} f(\beta)$ for each limit $\alpha < \kappa$. As in Chapter 4, $f(\beta) \ge \beta$ for each $\beta$ (@lem:wo-increasing).

::: proposition prop:club-fixed-points (Clubs from normal functions)
Let $\kappa$ be a regular uncountable cardinal, and let $f : \kappa \to \kappa$ be normal. Then the range of $f$ and the set $\{\alpha < \kappa : f(\alpha) = \alpha\}$ of the fixed points of $f$ are clubs in $\kappa$.
:::

::: proof
*The range.* It is unbounded, since $f(\beta) \ge \beta$. Let $\alpha < \kappa$ be a limit with $\sup(\operatorname{ran} f \cap \alpha) = \alpha$. The set $\{\beta : f(\beta) < \alpha\}$ is an initial segment of $\kappa$, so it is an ordinal $\delta$, and $0 < \delta \le \alpha$. If $\delta = \gamma + 1$, then $f(\gamma)$ is the greatest element of $\operatorname{ran} f \cap \alpha$, and the supremum is $f(\gamma) < \alpha$. So $\delta$ is a limit, and $f(\delta) = \sup_{\beta < \delta} f(\beta) = \sup(\operatorname{ran} f \cap \alpha) = \alpha$.

*The fixed points.* Let $\alpha < \kappa$ be a limit with $\sup(D \cap \alpha) = \alpha$, where $D$ is the set of the fixed points. Then $f(\alpha) = \sup_{\beta < \alpha} f(\beta) = \sup_{\beta \in D \cap \alpha} f(\beta) = \sup (D \cap \alpha) = \alpha$, since $f$ is increasing and $D \cap \alpha$ is cofinal in $\alpha$. So $D$ is closed. For the bound, let $\beta < \kappa$, and let $\beta_0 = \beta + 1$ and $\beta_{n+1} = f(\beta_n)$. The sequence does not decrease, and $\alpha = \sup_n \beta_n < \kappa$ since $\operatorname{cf} \kappa > \omega$. If the sequence is constant from some $n$ on, $\alpha = \beta_n$ is a fixed point. If not, $\alpha$ is a limit, and $f(\alpha) = \sup_n f(\beta_n) = \sup_n \beta_{n+1} = \alpha$. In both cases $\alpha > \beta$.
:::

::: lean prop:club-fixed-points
:::

The second half is @thm:tfr-fixed-point inside $\kappa$. For example, $\alpha \mapsto \omega^\alpha$ is normal by @prop:oar-exp-laws, and it sends $\omega_1$ to $\omega_1$. So the epsilon numbers below $\omega_1$ form a club in $\omega_1$. The map $\alpha \mapsto \omega \cdot \alpha$ is normal too, and its range is $0$ together with the countable limit ordinals.

::: check chk:club-clubs
1. Which of these sets are clubs in $\omega_1$? (a) $\{\omega \cdot \alpha : \alpha < \omega_1\}$. (b) $\{\alpha + 1 : \alpha < \omega_1\}$. (c) $\{\alpha : \omega^2 < \alpha < \omega_1\}$. (d) The set of the countable $\alpha$ such that $\alpha$ is a limit of limit ordinals.
2. Why is a countable subset of $\omega_1$ bounded?
3. Where does the proof of @thm:club-club-filter use the fact that $\kappa$ is regular, and where does it use $\operatorname{cf} \kappa > \omega$?
:::
