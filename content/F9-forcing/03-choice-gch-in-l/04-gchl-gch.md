---
title: The generalized continuum hypothesis
---

Now we can answer the question of @sec:gchl-opening. A real $x$ may appear at an uncountable stage, as far as we know. We catch it in a countable submodel, and the collapse carries it down to a countable stage.

## Subsets of a cardinal come early

::: lemma lem:gchl-subsets (Subsets of $\kappa$ appear before $\kappa^+$)
Assume $\mathbf{V} = \mathbf{L}$. Let $\kappa$ be an infinite cardinal and $A \subseteq \kappa$. Then $A \in L_{\kappa^+}$.
:::

::: proof
By $\mathbf{V} = \mathbf{L}$ the set $A$ is in some stage. By part 1 of @prop:cstr-l-kappa there is a limit ordinal $\delta > \kappa$ such that $A \in L_\delta$ and $\sigma$ is true in $L_\delta$.

*A submodel of size $\kappa$.* The set $\kappa \cup \{A\}$ is a subset of $L_\delta$ and has the size $\kappa$. The axiom of choice is true (@thm:gchl-choice). So we may use the downward theorem of Löwenheim and Skolem in its general form (@rem:lsk-downward-general). It gives a set $X$ with
$$ \kappa \cup \{A\} \subseteq X, \qquad (X, \in) \preccurlyeq (L_\delta, \in), \qquad |X| = \kappa . $$

*The collapse.* By @thm:gchl-condensation the collapse is an isomorphism $\pi : X \to L_\beta$ for some limit ordinal $\beta$. The set $\kappa$ is a transitive subset of $X$. So $\pi(\gamma) = \gamma$ for each $\gamma < \kappa$. As $A \subseteq \kappa \subseteq X$, we get
$$ \pi(A) = \{\pi(\gamma) : \gamma \in A \cap X\} = \{\gamma : \gamma \in A\} = A . $$
So $A \in L_\beta$.

*The height.* The map $\pi$ is a bijection, so $|L_\beta| = |X| = \kappa$. The ordinal $\beta$ is infinite, so $|\beta| = |L_\beta| = \kappa$ by @prop:cstr-levels. So $\beta < \kappa^+$, and $A \in L_\beta \subseteq L_{\kappa^+}$.
:::

@fig:gchl-real shows the case $\kappa = \omega$, with a real in place of $A$.

::: figure fig:gchl-real {fig=f9-gchl-real width=0.95}
A real $x$ that we find in a large stage $L_\delta$. A countable submodel $X$ contains all natural numbers and $x$. The collapse carries $X$ onto a countable stage $L_\beta$, and it does not move $x$. So $x$ is in $L_\beta$, and it was there before $\omega_1$ all the time.
:::

The proof does not say that the definition of $A$ over a large stage was wrong or useless. It says that there is a second definition over a small stage. The parameters $p$ of the first definition go to other sets $\pi(p)$, and the small stage says about $\pi(p)$ what the large stage says about $p$.

::: theorem thm:gchl-gch (Gödel: GCH holds in L)
Assume $\mathbf{V} = \mathbf{L}$. Then $2^\kappa = \kappa^+$ for each infinite cardinal $\kappa$.
:::

::: proof
By @lem:gchl-subsets, $\mathcal{P}(\kappa) \subseteq L_{\kappa^+}$. The size of $L_{\kappa^+}$ is $\kappa^+$ (@prop:cstr-levels). So $2^\kappa = |\mathcal{P}(\kappa)| \le \kappa^+$. By the theorem of Cantor, $2^\kappa > \kappa$, so $2^\kappa \ge \kappa^+$.
:::

Both statements are theorems of ZF with the axiom $\mathbf{V} = \mathbf{L}$. The axiom of choice is not an extra hypothesis, since @thm:gchl-choice proves it.

## The answer to the question

Let $\kappa = \omega$. Under $\mathbf{V} = \mathbf{L}$ each real is in $L_{\omega_1}$, so each real appears at a countable stage. No new real comes at $\omega_1$ or later, and $\mathfrak{c} = \aleph_1$. This is case 1 of @sec:gchl-opening.

Each countable stage misses some real, and this real comes at a later countable stage. So the countable $\alpha$ for which $L_{\alpha + 1}$ contains a new real are unbounded in $\omega_1$. The new reals do not come at each step. Take $\alpha$ and $L_\beta$ as in @ex:gchl-collapse-omega-two. In $L_{\omega_2}$ it is true that each real is in $L_{\omega_1}$. So in $L_\beta$ it is true that each real is in $L_\alpha$, and no new real comes between the stages $\alpha$ and $\beta$. The reals come in waves, and there is no last wave below $\omega_1$.

::: example ex:gchl-powers (All powers are known)
Assume $\mathbf{V} = \mathbf{L}$. The reals number $\aleph_1$, the subsets of $\omega_1$ number $\aleph_2$, and the subsets of $\omega_\omega$ number $\aleph_{\omega + 1}$. GCH also computes powers with other bases (@prop:cof-gch-powers): there are $\aleph_1^{\aleph_0} = \aleph_1$ functions from $\omega$ to $\omega_1$, and $\aleph_\omega^{\aleph_0} = \aleph_{\omega + 1}$ functions from $\omega$ to $\omega_\omega$. Nothing in the arithmetic of cardinals stays open.

The sets of real numbers number $2^{\aleph_1} = \aleph_2$. At which stage do they appear? Let $S \subseteq \mathcal{P}(\omega)$. By @lem:gchl-subsets, $\mathcal{P}(\omega) \subseteq L_{\omega_1}$. So $S$ is a subset of $L_{\omega_1}$, and this is a transitive set of size $\aleph_1$. The proof of the lemma works with $L_{\omega_1}$ in place of $\kappa$. It gives $S \in L_{\omega_2}$.
:::

The argument in the example is general. If $T$ is a transitive set of size $\kappa$ and $A \subseteq T$, then under $\mathbf{V} = \mathbf{L}$ both $T$ and $A$ are in $L_{\kappa^+}$. So $L_{\kappa^+}$ contains exactly the sets whose transitive closure has at most $\kappa$ elements, and $H(\kappa^+) = L_{\kappa^+}$.

*What if $\mathbf{V} \ne \mathbf{L}$?* The theorem then speaks about the inner model. In $\mathbf{L}$ the sentences AC and GCH are true, and $\mathbf{L}$ has its own cardinals. All reals of $\mathbf{L}$ are in $L_\gamma$ for $\gamma = \omega_1^{\mathbf{L}}$, and this ordinal may be countable (@ex:cstr-cardinals). In $\mathbf{V}$ there may be more reals, and the theorem says nothing about their number.

::: pitfall
The proof does not work for a subset $B$ of $\omega_1$ and a countable submodel. Here $\pi(B) = B \cap \alpha$ by @eq:gchl-restrict, and this is another set if $B$ is unbounded in $\omega_1$. To keep a subset of $\kappa$ in its place we need $\kappa \subseteq X$, so $X$ has at least $\kappa$ elements. This is why the bound is $\kappa^+$ and not smaller.
:::

::: check chk:gchl-gch
1. Where does the proof of @lem:gchl-subsets use that $\kappa$ is a cardinal, and not an ordinal such as $\omega + \omega$?
2. In the proof we take $A \in X$. What goes wrong if $\kappa \subseteq X$ but $A \notin X$?
3. Assume $\mathbf{V} = \mathbf{L}$. In which stage do we find all functions from $\omega$ to $\omega$?
4. Why is $\delta$ in the proof in general not a cardinal?
:::
