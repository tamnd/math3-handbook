---
title: Arrow's theorem
---

The majority gives circles, but the dictator never does. Arrow proved in 1950 that, under two conditions that most people accept, the dictator is the only choice. Here the conditions are these. The rules $f$, $g$ and $h$ of @def:nstb-election decide each pair only from the votes on that pair, and they respect unanimous votes. This means $f(-1, \dots, -1) = -1$ and $f(1, \dots, 1) = 1$, and the same for $g$ and $h$: if all voters put $a$ above $b$, then society puts $a$ above $b$. We write $\mathbf{1} = (1, \dots, 1)$. We call the next result **Arrow's theorem for three candidates**.

::: theorem thm:nstb-arrow (Arrow's theorem for three candidates) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $n \ge 1$, and let $f, g, h \colon \{-1, 1\}^n \to \{-1, 1\}$ respect unanimous votes. Suppose that every profile gives a rational result. Then there is a voter $i$ with $f = g = h = x_i$, so society copies the ranking of voter $i$.
:::

::: proof
The proof has two steps. First a choice of profiles shows that $f = g = h$ and that $f$ is odd. Then @thm:nstb-kalai shows that $f$ has all its weight at level 1.

*Step 1.* Let $x \in \{-1, 1\}^n$, and take the pair votes $x$, $y = -x$ and $z = \mathbf{1}$. Each triple $(x_i, -x_i, 1)$ is not all equal, so it comes from a ranking, and these $n$ rankings make a profile. Its result is $(f(x), g(-x), h(\mathbf{1})) = (f(x), g(-x), 1)$, and it is not all equal. So $f(x)$ and $g(-x)$ are not both $1$. The pair votes $x$, $-x$ and $z = -\mathbf{1}$ show in the same way that they are not both $-1$. So
$$ g(-x) = -f(x) \quad \text{for all } x . $$
The same argument with the roles turned round gives $h(-y) = -g(y)$ for all $y$, from the votes $(\pm\mathbf{1}, y, -y)$, and $f(-z) = -h(z)$ for all $z$, from the votes $(-z, \pm\mathbf{1}, z)$. Now put $x = -t$ in the first identity: $g(t) = -f(-t)$. Then $h(t) = -g(-t) = f(t)$, and $f(t) = -h(-t) = -f(-t)$. So $f$ is odd, and then $g(t) = -f(-t) = f(t)$. So $f = g = h$.

*Step 2.* Every profile gives a rational result, so the probability of a rational result is $1$, and @eq:nstb-kalai gives $\operatorname{Stab}_{-1/3}[f] = -\frac{1}{3}$. The function $f$ is odd, so $\hat{f}(S) = 0$ for each $S$ of even size, because $\chi_S(-x) = \chi_S(x)$ for such $S$. So by @eq:nstb-stability,
$$ -\frac{1}{3} = \operatorname{Stab}_{-1/3}[f] = \sum_{k \text{ odd}} \Big( -\frac{1}{3} \Big)^k W^k[f] \ge -\frac{1}{3} \sum_{k \text{ odd}} W^k[f] = -\frac{1}{3} . $$
For odd $k \ge 3$, $(-\frac{1}{3})^k > -\frac{1}{3}$. So equality forces $W^k[f] = 0$ for all odd $k \ge 3$, and $W^1[f] = 1$. By @lem:nstb-degree-one, $f = x_i$ or $f = -x_i$ for some $i$. The rule $-x_i$ has the value $1$ at $-\mathbf{1}$, and $f$ respects unanimous votes. So $f = x_i$.

Last, the rules $f = g = h = x_i$ give the result $(x_i, y_i, z_i)$ of voter $i$, which is the ranking of voter $i$.
:::

A program checks the theorem for $n = 2$. Of the $16^3 = 4096$ triples of rules $(f, g, h)$, exactly $94$ give a rational result for every one of the $36$ profiles. Only $2$ of them respect unanimous votes, namely $f = g = h = x_1$ and $f = g = h = x_2$.

::: pitfall pit:nstb-unanimous (Rules that ignore the voters)
Without unanimous votes the theorem fails. The constant rules $f = g = 1$ and $h = -1$ give the ranking $b > a$, $c > b$, $c$ above $a$, that is $c > b > a$, for every profile. The anti-dictator $f = g = h = -x_i$ gives the reverse of the ranking of voter $i$, which is also a ranking. Step 1 uses unanimous votes at $\pm\mathbf{1}$, and Step 2 uses them to exclude $-x_i$.
:::

Now let there be $m \ge 3$ candidates $1, 2, \dots, m$, and let each voter rank all of them. For each pair $u < w$ a rule $f_{uw} \colon \{-1, 1\}^n \to \{-1, 1\}$ reads the vector $x$ with $x_i = -1$ when voter $i$ puts $u$ above $w$. The value $f_{uw}(x) = -1$ means that society puts $u$ above $w$. The result is *rational* if these pair results make a ranking of the $m$ candidates.

::: corollary cor:nstb-arrow-many (Arrow's theorem for many candidates) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Let $n \ge 1$ and $m \ge 3$, and let each rule $f_{uw}$ respect unanimous votes. If every profile gives a rational result, then there is a voter $i$ with $f_{uw} = x_i$ for all pairs $u < w$.
:::

::: proof
Take three candidates $u < v < w$, and rename them $a = u$, $b = v$ and $c = w$. Each profile of rankings of $a$, $b$, $c$ comes from a profile of the $m$ candidates: put the other candidates below all of $a$, $b$ and $c$, in a fixed order. The votes on $a$ against $c$ have $z_i = -1$ when voter $i$ puts $c$ above $a$, so they are $-z$ in the convention of $f_{uw}$. Let $f = f_{uv}$, $g = f_{vw}$ and $h(z) = -f_{uw}(-z)$. Then $h(z) = -1$ exactly when society puts $c$ above $a$, and $h$ respects unanimous votes. A ranking of the $m$ candidates orders $a$, $b$ and $c$, so $(f, g, h)$ gives a rational result for each profile of three candidates. By @thm:nstb-arrow there is a voter $i$ with $f_{uv} = x_i$, $f_{vw} = x_i$ and $-f_{uw}(-z) = z_i$, that is $f_{uw}(t) = t_i$. So all three rules of the triple are the coordinate $x_i$.

Let $i(T)$ be this voter for the triple $T$. Two triples with two common candidates share a rule $f_{uw}$, and $x_i = x_j$ only if $i = j$. So they have the same voter. Any two triples $T$ and $T'$ are joined by a chain of triples in which each step changes one candidate. So $i(T)$ is the same voter $i$ for all triples, and each pair lies in a triple, since $m \ge 3$.
:::

The proof of @thm:nstb-arrow used the Fourier weights only in Step 2. @exr:nstb-decisive-arrow gives a proof without them. It follows one voter whose move changes the result.

::: check chk:nstb-arrow

1. Do the rules $f = g = h = \mathrm{Maj}_3$ satisfy the conditions of @thm:nstb-arrow? Which condition fails?
2. Let $n = 1$. Which triples $(f, g, h)$ respect unanimous votes?
3. In Step 1, why is the profile with the votes $x$, $-x$ and $\mathbf{1}$ allowed for every $x$?
:::
