---
title: Solutions
---

## Check yourself

::: answer chk:cum-stages
1. The set $\{\{\emptyset\}\}$ has code $2^1 = 2$, so $\{\{\{\emptyset\}\}\}$ has code $2^2 = 4$. The members of $V_3$ have the codes $0$ to $3$, so the set is not in $V_3$. It is in $V_4$, whose codes are $0$ to $15$.
2. The sets $\{\{\emptyset\}\}$ and $\{\emptyset, \{\emptyset\}\}$, with codes $2$ and $3$.
3. Each member of $V_\omega$ is in some $V_n$, and the members of $V_n$ are finite sets. The set $V_\omega$ is infinite. Also, no set is a member of itself.
:::

::: answer chk:cum-rank
1. The ranks are $2$, $3$ and $\omega$. For the second set, $\operatorname{rank}(\{\{\emptyset\}\}) = 2$, so the set has rank $\max(0 + 1, 2 + 1) = 3$.
2. $\{\{\{\emptyset\}\}, \{\emptyset\}, \emptyset\}$.
3. $x \in V_\alpha$ exactly when $\alpha > 5$, so $x$ is in $V_6, V_7, \dots$ and in each $V_\alpha$ with $\alpha \ge 6$.
:::

::: answer chk:cum-epsilon-induction
1. Suppose each $y \in x$ is in some stage, and let $\alpha_y$ be the least such index. Replacement gives the set $\{\alpha_y : y \in x\}$, with a supremum $\alpha$. Then $x \subseteq V_\alpha$, so $x \in V_{\alpha + 1}$. The step uses replacement. With $\in$-induction, this gives a second proof of @thm:cum-foundation-hierarchy.
2. No. By induction $F(n) = n$ for $n \in \omega$, but $F(\omega) = \omega + 1$, while $\operatorname{rank}(\omega) = \omega$. The two agree on the sets whose members have a greatest rank, and on $\emptyset$.
:::

::: answer chk:cum-where
1. $\omega + 2$.
2. No. A pair of reals has rank $\omega + 6$, so $\mathbb{R} \times \mathbb{R}$ has rank $\omega + 7$. It is a subset of $V_{\omega + 7}$ and a member of $V_{\omega + 8}$.
3. No. The set $\mathcal{P}(\omega)$ has rank $\omega + 1$, so it is in $V_{\omega + 2}$, but its power set has rank $\omega + 2$. The proof uses that $\operatorname{rank}(x) + 1 < \lambda$, which needs a limit $\lambda$.
:::

::: answer chk:cum-inaccessible
1. $\aleph_\omega$ is singular, since its cofinality is $\omega$. $\aleph_1$ is not a strong limit, since $2^{\aleph_0} \ge \aleph_1$.
2. Yes to both. $\mathbb{R} \in V_{\omega + 6}$ and $V_{\omega + \omega} \in V_{\omega + \omega + 1}$, and both stages are below $\kappa$.
3. Regularity bounds the ranks of the values of $F$ below $\kappa$, and it bounds the sizes of the limit stages. The strong limit property gives $|V_{\alpha + 1}| = 2^{|V_\alpha|} < \kappa$, and with it $|x| < \kappa$ for each $x \in V_\kappa$.
:::

::: answer chk:cum-reflection
1. Yes for the first: $V_\omega$ is transitive, so a member of $x \in V_\omega$ is in $V_\omega$. No for the second: the sentence is true in $V$ but false in $V_\omega$. Each member $x$ of $V_\omega$ is finite, and a bijection from some $n \in \omega$ onto $x$ is itself a member of $V_\omega$, so $x$ is finite in $V_\omega$ too.
2. It is true in $V_{\omega + \omega}$ by @prop:cum-zermelo-model, and true in $V$. It has no parameters, so $V_{\omega + \omega}$ reflects it.
3. The proof needs one sentence $\sigma$ that proves all of ZFC. ZFC proves that each finite part of ZFC has a model $V_\alpha$, one finite part at a time. It does not prove that one $V_\alpha$ is a model of all the axioms.
:::

## Exercises

::: solution exr:cum-list-stages
$V_2 = \{\emptyset, \{\emptyset\}\}$, with codes $0$ and $1$. $V_3 = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$, with codes $0$, $1$, $2$ and $3$. The trees are a single node; a root with one child; a root with one child that has one child; and a root with two children, one of which has a child. @fig:cum-small-stages shows them.
:::

::: solution exr:cum-small-ranks
1. $3$. 2. $\{\emptyset, \{\emptyset\}\}$ has rank $2$, so the set has rank $3$. 3. $\max(5 + 1, 4 + 1) = 6$, since $\{3\}$ has rank $4$. 4. $\{\omega\}$ and $\omega + 1 = \omega \cup \{\omega\}$ both have rank $\omega + 1$. 5. Each pair $(m, n)$ has the finite rank $\max(m, n) + 2$, and these ranks are unbounded, so $\omega \times \omega$ has rank $\omega$.
:::

::: solution exr:cum-v4-size
$|V_4| = 2^4 = 16$. The members of rank exactly $3$ are those of $V_4$ that are not in $V_3$, so there are $16 - 4 = 12$ of them. A member of $V_5$ with two members is a pair of distinct members of $V_4$, so there are $\binom{16}{2} = 120$ of them.
:::

::: solution exr:cum-stage-transitive
Let $x$ be transitive, and let $z \in y \in \mathcal{P}(x)$. Then $y \subseteq x$, so $z \in x$, so $z \subseteq x$, and $z \in \mathcal{P}(x)$. Conversely, let $\mathcal{P}(x)$ be transitive, and let $z \in y \in x$. Then $y \in \{y\} \in \mathcal{P}(x)$, so $y \in \mathcal{P}(x)$, that is $y \subseteq x$, and $z \in x$. For the second proof, use induction on $\alpha$: $V_0$ is transitive, $V_{\alpha + 1} = \mathcal{P}(V_\alpha)$ is transitive when $V_\alpha$ is, and a union of transitive sets is transitive.
:::

::: solution exr:cum-rank-powerset
By @exr:cum-subset-rank, $y \subseteq x$ implies $\operatorname{rank}(y) \le \operatorname{rank}(x)$. Each $y \in \mathcal{P}(x)$ has rank at most $\operatorname{rank}(x)$, and $x$ itself is in $\mathcal{P}(x)$. So by @prop:cum-rank-properties, part 3, $\operatorname{rank}(\mathcal{P}(x)) = \operatorname{rank}(x) + 1$. The same part gives $\operatorname{rank}(\{x\}) = \operatorname{rank}(x) + 1$. Each member of $\bigcup x$ is a member of some $y \in x$, so it has rank below $\operatorname{rank}(y) < \operatorname{rank}(x)$; thus $\operatorname{rank}(\bigcup x) \le \operatorname{rank}(x)$. For $x = \omega$, $\bigcup \omega = \omega$, and the ranks are equal.
:::

::: solution exr:cum-subset-rank
By @def:cum-rank, $\operatorname{rank}(x) \le \alpha$ gives $x \subseteq V_{\operatorname{rank}(x)} \subseteq V_\alpha$. Conversely, if $x \subseteq V_\alpha$, then $\alpha$ is one of the ordinals in the definition, so the least one is at most $\alpha$. If $x \subseteq y$, then $x \subseteq y \subseteq V_{\operatorname{rank}(y)}$, so $\operatorname{rank}(x) \le \operatorname{rank}(y)$. Finally, $V_\alpha \subseteq V_\alpha$ gives $\operatorname{rank}(V_\alpha) \le \alpha$, and $\alpha \subseteq V_\alpha$ by @prop:cum-rank-properties, part 1, so $\alpha = \operatorname{rank}(\alpha) \le \operatorname{rank}(V_\alpha)$.
:::

::: solution exr:cum-v-omega-countable
The Ackermann coding of @thm:zfc-ackermann is a bijection from $V_\omega$ onto $\omega$, so $V_\omega$ is countable, and the proof defines the bijection with no choice. For the second claim, use induction on $\alpha$. For $\alpha = 0$, $|V_\omega| = \aleph_0 = \beth_0$. For a successor, $|V_{\omega + \alpha + 1}| = 2^{|V_{\omega + \alpha}|} = 2^{\beth_\alpha} = \beth_{\alpha + 1}$. For a limit $\lambda$, $V_{\omega + \lambda}$ is the union of the $V_{\omega + \alpha}$ with $\alpha < \lambda$. Its size is at least each $\beth_\alpha$, and at most $|\lambda| \cdot \sup_{\alpha < \lambda} \beth_\alpha = \beth_\lambda$ by @thm:crd-union-bound. The union bound needs choice, to pick a bijection for each set of the union; so does the use of cardinals for sets that are not well-ordered.
:::

::: solution exr:cum-compute-sizes
The program gives $|V_n| = 0, 1, 2, 4, 16, 65536$. In $V_5$ there are $1, 1, 2, 12, 65520$ members of the ranks $0, 1, 2, 3, 4$. These are the differences $|V_{r+1}| - |V_r|$ for $r = 0, \dots, 4$, since the members of rank $r$ are the members of $V_{r+1}$ that are not in $V_r$.
:::

::: solution exr:cum-compute-rank
The ranks of the codes $0$ to $20$ are $0, 1, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 4$. The codes $1000$ and $65535$ have rank $4$, and $2^{40}$ has rank $5$, since $40$ has the members $3$ and $5$, of rank $2$ and $3$. The rank equals the bit length exactly for the codes $0$ to $7$. From $8$ on, the rank is $r$ for the codes from $t(r)$ to $t(r + 1) - 1$, which grows much more slowly than the bit length.
:::

::: solution exr:cum-compute-closure
$\operatorname{TC}(4) = 7$, with the members $0, 1, 2$. $\operatorname{TC}(16) = 23$, with the members $0, 1, 2, 4$. $\operatorname{TC}(100) = 103$, with the members $0, 1, 2, 5, 6$. $\operatorname{TC}(1000) = 1007$, with the members $0, 1, 2, 3, 5, 6, 7, 8, 9$. The transitive codes below $64$ are $0, 1, 3, 7, 11, 15, 23, 31, 39, 47, 55, 63$. The von Neumann numbers $0, 1, 2, 3, 4$ have the codes $0, 1, 3, 11, 2059$, so the first four of them are in this list. The others are transitive sets that are not ordinals, as $7 = \{0, 1, \{1\}\}$ in codes, that is $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$.
:::

::: solution exr:cum-foundation-converse
Suppose that each set is in $\mathrm{WF}$, and let $x$ be a nonempty set. Each member of $x$ has a rank, so some $y \in x$ has the least rank. If $z \in x \cap y$, then $\operatorname{rank}(z) < \operatorname{rank}(y)$ by @prop:cum-rank-properties, part 2, which is against the choice of $y$. So $x \cap y = \emptyset$, and foundation holds. The proofs of the parts of @prop:cum-rank-properties use only the stages, not foundation, so they hold in $\mathrm{WF}$ without it.
:::

::: solution exr:cum-omega-one
Each relation $R \subseteq \omega \times \omega$ has rank at most $\omega$, so $R \in V_{\omega + 1}$, and the set $W$ of the well-orders of $\omega$ is in $V_{\omega + 2}$. Each infinite countable ordinal $\beta$ is the order type of some $R \in W$, and each order type of some $R \in W$ is infinite and countable. The Mostowski collapse of $R$ is an isomorphism onto $\beta$, a set of pairs of rank below $\omega_1$, so it is in $V_{\omega_1}$. So the formula "$\beta$ is the order type of $R$" has the same meaning in $V_{\omega_1}$ as in $V$. Replacement in $V_{\omega_1}$ would make the range $\omega_1 \setminus \omega$ of this map a member of $V_{\omega_1}$, but the rank of this range is $\omega_1$.
:::

::: solution exr:cum-inaccessible-model
1. Power set: if $x \in V_\kappa$, then $\operatorname{rank}(\mathcal{P}(x)) = \operatorname{rank}(x) + 1 < \kappa$, since $\kappa$ is a limit. The subsets of $x$ in $V_\kappa$ are all the subsets of $x$, so $\mathcal{P}(x)$ means the same in $V_\kappa$. This uses only that $\kappa$ is a limit ordinal. Replacement is the proof of @thm:cum-inaccessible-model. It uses the strong limit property to get $|x| < \kappa$, and regularity to bound the ranks of the values.
2. Let $\mu < \kappa$ be a cardinal. Then $\mu \in V_\kappa$, and $\mathcal{P}(\mu) \in V_\kappa$ by the power set axiom in $V_\kappa$, with the same meaning as in $V$. By choice in $V_\kappa$, there is a bijection in $V_\kappa$ from $\mathcal{P}(\mu)$ onto an ordinal $\beta \in V_\kappa$. Then $2^\mu = |\beta| \le \beta < \kappa$.
:::

::: solution exr:cum-reflection-one
For each $x$ with $\exists y\, \psi(x, y)$, let $f(x)$ be the least $\gamma$ with a witness $y \in V_\gamma$, and let $f(x) = 0$ for the other $x$. For an ordinal $\delta$, let $g(\delta) = \sup\{f(x) + 1 : x \in V_\delta\} + \delta + 1$, which exists by replacement. Let $\beta_0 = \beta$, $\beta_{m+1} = g(\beta_m)$ and $\alpha = \sup_m \beta_m$. For $x \in V_\alpha$, if $\varphi(x)$, then a witness lies in $V_\alpha$, and $\psi^{V_\alpha}(x, y)$ holds since $\psi$ is bounded and $V_\alpha$ is transitive. Conversely, $\varphi^{V_\alpha}(x)$ gives a $y \in V_\alpha$ with $\psi(x, y)$. For the closed class, let $\alpha$ be a limit of ordinals $\alpha_i$ with the property. Each $x \in V_\alpha$ lies in some $V_{\alpha_i}$, so a witness lies in $V_{\alpha_i} \subseteq V_\alpha$.
:::

::: solution exr:cum-zermelo-paper
Zermelo's boundary numbers are the heights of the models of his axioms, read with replacement for all subclasses of the model and not only the definable ones. With no urelements, such a model is a stage $V_\kappa$. In ZFC, a cardinal $\kappa$ is inaccessible exactly when $V_\kappa$ is a model of ZFC in this second-order sense; this is Zermelo's categoricity theorem. @thm:cum-inaccessible-model is the direction from $\kappa$ to the model, for the first-order axioms. The urelements change only the bottom stage: the hierarchy over a set $U$ of urelements starts with $U$ in place of $\emptyset$.
:::

::: solution exr:cum-levy-paper
The principles of the paper ask for more than @thm:cum-reflection. Ours gives a stage $V_\alpha$ with $\alpha$ a limit ordinal, and it is a theorem of ZF. A principle that asks for a reflecting stage $V_\alpha$ with an extra property, such as an inaccessible $\alpha$, proves that ordinals with this property exist. If it proves that an inaccessible cardinal exists, it is not a theorem of ZFC, if ZFC is consistent, by Section 10.5. Such principles are new axioms, axioms of strong infinity as the title of the paper says.
:::
