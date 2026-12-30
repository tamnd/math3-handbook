---
title: Which irreducible modules are integrable
---

The module $L(\Lambda)$ is integrable exactly when $\Lambda$ is dominant integral. This holds for every generalized Cartan matrix, and the proof needs no invariant form.

::: theorem thm:ihwm-integrable (Integrable irreducible highest weight modules) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $A$ be a generalized Cartan matrix, let $\Lambda \in \mathfrak{h}^*$, and let $v$ be the highest weight vector of $L(\Lambda)$. Then the following are equivalent:

1. $L(\Lambda)$ is integrable;
2. $\Lambda \in P_+$;
3. for each $i$ some power of $f_i$ kills $v$.

In this case $f_i^{m_i + 1} v = 0$ and $f_i^{m_i} v \ne 0$ for each $i$, where $m_i = \langle \Lambda, \alpha_i^\vee \rangle$.
:::

::: proof
*From 1 to 3.* This is part of the definition.

*From 3 to 2.* Fix $i$, and let $k \ge 1$ be the least number with $f_i^k v = 0$. By @lem:sltw-commutation in the copy $\mathfrak{s}_i$, and since $e_i v = 0$,
$$ 0 = e_i f_i^k v = k f_i^{k-1} (\alpha_i^\vee - k + 1) v = k (m_i - k + 1) f_i^{k-1} v . $$
Here $f_i^{k-1} v \ne 0$, so $m_i = k - 1$, an integer $\ge 0$. This also proves the last sentence of the theorem, once we know that 2 implies 3.

*From 2 to $f_i^{m_i + 1} v = 0$.* Let $u = f_i^{m_i + 1} v$. For $j \ne i$ we have $[e_j, f_i] = 0$, so $e_j u = f_i^{m_i + 1} e_j v = 0$. For $j = i$, @lem:sltw-commutation gives
$$ e_i u = (m_i + 1) f_i^{m_i} (\alpha_i^\vee - m_i) v = (m_i + 1)(m_i - m_i) f_i^{m_i} v = 0 . $$
So all $e_j$ kill $u$, and $u$ has the weight $\Lambda - (m_i + 1)\alpha_i \ne \Lambda$. By part 2 of @prop:ihwm-schur, $u = 0$. In particular 2 implies 3.

*From 2 to 1.* The module $L(\Lambda)$ is in $\mathcal{O}$ by @prop:ihwm-verma, so it is the direct sum of its weight spaces. Each $e_i$ is locally nilpotent: for $u \in L(\Lambda)_\lambda$, the vector $e_i^k u$ lies in the weight $\lambda + k\alpha_i$, and $\lambda + k\alpha_i \not\le \Lambda$ for large $k$.

For $f_i$, let $L^{(i)}$ be the set of $u$ with $f_i^N u = 0$ for some $N$. It is a subspace, and it contains $v$. In the algebra of operators, left multiplication by $f_i$ is the sum of right multiplication by $f_i$ and of $\operatorname{ad} f_i$, and these two maps commute. So the binomial formula gives, for $x \in \mathfrak{g}$,
$$ f_i^M x = \sum_{p=0}^{M} \binom{M}{p} \big((\operatorname{ad} f_i)^p x\big) f_i^{M - p} . $$
Let $u \in L^{(i)}$ with $f_i^N u = 0$. By @prop:kmal-locally-nilpotent some $(\operatorname{ad} f_i)^R$ kills $x$. For $M = N + R$, each term of the sum kills $u$: either $p \ge R$, or $M - p > N$. So $xu \in L^{(i)}$. Hence $L^{(i)}$ is a submodule that contains $v$, and it is $L(\Lambda)$.
:::

The step from 2 to $f_i^{m_i + 1}v = 0$ is the place where the irreducibility of $L(\Lambda)$ enters. In $M(\Lambda)$ the same computation shows only that $f_i^{m_i + 1} v_\Lambda$ is a highest weight vector, as in @ex:ihwm-verma-affine.

::: corollary cor:ihwm-dominant-orbit (Dominant weights in an orbit) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $\Lambda \in P_+$, and let $P(\Lambda)$ be the set of weights of $L(\Lambda)$.

1. $P(\Lambda)$ is $W$-stable, and $\dim L(\Lambda)_{w\lambda} = \dim L(\Lambda)_\lambda$ for all $w \in W$.
2. For each $\lambda \in P(\Lambda)$ there is a $w \in W$ with $w\lambda \in P_+$.
3. If $\mu \in P_+$ and $w \in W$, then $w\mu \le \mu$.
:::

::: proof
Part 1 follows from @thm:ihwm-integrable and @prop:ihwm-weyl-invariance. For part 2, all $w\lambda$ lie in $P(\Lambda) \subseteq D(\Lambda)$, so the heights $\operatorname{ht}(\Lambda - w\lambda)$ are integers $\ge 0$. Choose $w$ with the least height, and let $\mu = w\lambda$. If $\langle \mu, \alpha_i^\vee \rangle < 0$ for some $i$, then $r_i\mu = \mu - \langle \mu, \alpha_i^\vee \rangle \alpha_i$ has a smaller height, which is impossible. So $\mu \in P_+$, since $\mu \in P$ by @prop:ihwm-weyl-invariance. For part 3, $L(\mu)$ is integrable, so $w\mu$ is one of its weights by part 1, and all its weights are $\le \mu$.
:::

::: example ex:ihwm-strings (Strings in $L(\Lambda_0)$)
For $\widehat{\mathfrak{sl}}_2$ the weight $\Lambda_0$ lies in $P_+$, so $L(\Lambda_0)$ is integrable. Write $\lambda = \Lambda_0 + m\alpha_1 - n\delta$. Then $\langle \lambda, \alpha_1^\vee \rangle = 2m$ and $\langle \lambda, \alpha_0^\vee \rangle = 1 - 2m$, so
$$ r_1(m, n) = (-m, n), \qquad r_0(m, n) = (1 - m, n + 1 - 2m) $$
in the coordinates $(m, n)$. The $\alpha_1$-string through $\lambda$ is horizontal, and it contains all points between $(m, n)$ and $(-m, n)$. Since $\alpha_0 = \delta - \alpha_1$, the $\alpha_0$-string goes along the diagonal direction $(1, 1)$. For example the $\alpha_0$-string through $\Lambda_0$ is $\Lambda_0, \Lambda_0 - \alpha_0$, and the $\alpha_1$-string through $\Lambda_0 - \alpha_0 = (1, 1)$ is $(1, 1), (0, 1), (-1, 1)$, as in @sec:ihwm-opening. Both maps keep $n - m^2$: for $r_0$, $(n + 1 - 2m) - (1 - m)^2 = n - m^2$. @fig:ihwm-strings shows the strings.
:::

::: figure fig:ihwm-strings {fig=a20-ihwm-strings width=0.95}
The weights $\Lambda_0 + m\alpha_1 - n\delta$ of $L(\Lambda_0)$ with $n \le 4$, at the points $(m, -n)$, with their multiplicities. Left: the $\alpha_1$-strings are horizontal and symmetric under $m \mapsto -m$. Right: the $\alpha_0$-strings go down along the direction $(1, -1)$, and $r_0$ reverses each of them. Along each string the multiplicities are symmetric, by part 1 of @cor:ihwm-dominant-orbit.
:::

::: pitfall pit:ihwm-dominant-not-enough (Dominant is not enough for $M(\Lambda)$)
For $\Lambda \in P_+$ the Verma module $M(\Lambda)$ is still not integrable. Integrability needs the quotient $L(\Lambda)$, where the vectors $f_i^{m_i + 1} v$ become $0$. A highest weight module between $M(\Lambda)$ and $L(\Lambda)$ can fail too: $M(\Lambda_0)/U(\mathfrak{g})f_1 v_{\Lambda_0}$ for $\widehat{\mathfrak{sl}}_2$ still has $f_0^k v \ne 0$ for all $k$.
:::

::: check chk:ihwm-dominant

1. For $\widehat{\mathfrak{sl}}_2$ and $\Lambda = 2\Lambda_0 + \Lambda_1$, which powers of $f_0$ and of $f_1$ kill $v$ in $L(\Lambda)$?
2. Use @ex:ihwm-strings to find the image of $\Lambda_0 - 2\delta$ under $r_0 r_1$, and decide whether it is a weight of $L(\Lambda_0)$.
:::
