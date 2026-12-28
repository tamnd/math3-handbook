---
title: "The upper bound, in outline"
---

Which ordinals can $\mathsf{ID}_1$ not reach? This section tells how one finds the answer, and it proves no upper bound. Its two theorems are stated with their sources, and no proof of the book uses them. The method is due to Buchholz, and we follow Freund [@freund2022, Sections 5 to 7].

## Where Chapter 4 stops

Suppose that $\mathsf{ID}_1$ proves $\mathrm{TI}_\sqsubset(X)$. Put the sign $\mathrm{Acc}$ of the relation $\sqsubset$ in the place of $X$. By @eq:impd-id-closed $\mathrm{Acc}$ is progressive, so $\mathsf{ID}_1$ proves that every number is in $\mathrm{Acc}$. We want to read off a bound for the stages of these numbers from an infinite derivation, as in @sec:gent-boundedness.

Which rules does the sign $I_A$ get? The axiom @eq:impd-id-closed suggests the rule "from $A(I_A, t)$ infer $I_A(t)$". Now look at a cut on $I_A(t)$. The method of @lem:gent-reduction replaces it by a cut on $A(I_A, t)$, a *longer* formula that contains $I_A$ again. The rank goes up, and the induction breaks down.

So we give the stages names. For each $\alpha \le \Omega$ there is a sign $I^{< \alpha}$, and $I^{< \Omega}$ stands for $I_A$. By @prop:impd-stages there are two rules:

1. from $A(I^{< \gamma}, t)$ for *one* $\gamma < \alpha$ infer $I^{< \alpha}(t)$;
2. from $\neg A(I^{< \gamma}, t)$ for *all* $\gamma < \alpha$ infer $\neg I^{< \alpha}(t)$.

If $I^{< \alpha}(t)$ has the rank $\omega \cdot \alpha$, then all premises have smaller ranks, and $I_A(t)$ has the rank $\Omega$. But now a derivation of $\neg I_A(t)$ has one premise for each $\gamma < \Omega$. Its height can be larger than $\Omega$, and such a bound says nothing about countable orders. One rule more is needed for the axiom @eq:impd-id-closed:

3. from $A(I^{< \Omega}, t)$ infer $I^{< \Omega}(t)$, but only at a height of at least $\Omega$.

Its premise can have a larger rank than its conclusion. So the old method lowers the cut rank as far as $\Omega + 1$ and no further.

## A cut that needs few premises

Must such a derivation stay so large?

::: example ex:impd-collapse-cut (A cut on "7 is in the rumor")
Let $A$ be the formula @eq:impd-rumor-formula and $t = 7$. On the left side stands a derivation of $\Gamma, I^{< \Omega}(7)$. It uses that 1, 2 and 7 come in at the rounds 0, 1 and 2. So it needs only $A(I^{< 2}, 7)$, and the same derivation gives $\Gamma, I^{< 3}(7)$.

On the right side stands a derivation of $\Gamma, \neg I^{< \Omega}(7)$, and its last step is rule 2. It has a premise $\Gamma, \neg A(I^{< \gamma}, 7)$ for each $\gamma < \Omega$. We keep the premises for $\gamma = 0, 1, 2$ and drop all others. The three that are left give $\Gamma, \neg I^{< 3}(7)$. Now a cut on $I^{< 3}(7)$ gives $\Gamma$ (@fig:impd-operator). The rank of the cut formula was $\Omega$, and it is now $\omega \cdot 3$.
:::

::: figure fig:impd-operator {fig=f13-impd-operator width=0.95}
The cut on $I^{< \Omega}(7)$ on the left, with a premise for each $\gamma < \Omega$, and the cut on $I^{< 3}(7)$ that takes its place. The left premise says how many premises on the right are needed.
:::

The whole proof goes in this way. The formula $I^{< \Omega}(t)$ on the left is positive, so nothing in it asks for rule 2 with $\alpha = \Omega$. So one can make this derivation countable, say of the height $\delta < \Omega$. If its witnesses for rule 1 are smaller than $\delta$, then it proves $I^{< \delta}(t)$. After that, the right side needs only its premises below $\delta$. The formula $\neg I^{< \Omega}(t)$ is gone, and we can go on with this side.

## Ordinals under control

How large is $\delta$? A function that takes heights to countable heights and keeps their order does not exist, since there are too many heights. But $\psi$ keeps the order of the ordinals that are *built*: if $\xi < \alpha$ is in $C(\alpha)$, then $\psi(\xi) < \psi(\alpha)$. So one allows only derivations in which each ordinal is built from what is known at its place.

An *operator* $\mathcal{H}$ takes a set $X$ of ordinals to a set $\mathcal{H}(X)$, the ordinals that can be built from $X$ in a certain way. We write $\mathcal{H} \vdash^{\alpha}_{\rho} \Gamma$ for a derivation of the height $\alpha$ and the cut rank $\rho$ that is *controlled* by $\mathcal{H}$. This means that $\alpha$ and all $\gamma$ in signs $I^{< \gamma}$ of $\Gamma$ are in $\mathcal{H}(\emptyset)$. The same holds at the premises, with one change. At the premise number $\gamma$ of a rule with many premises, $\gamma$ is known too, and the ordinals have to be in $\mathcal{H}(\{ \gamma \})$. In rule 1 the witness $\gamma$ has to be in $\mathcal{H}(\emptyset)$, and it has to be smaller than the height.

Freund's function $\vartheta$ has countable values and the same task as our $\psi$, but it is another function. His set $\mathcal{H}_\eta(X)$ contains all that one can build from $X$ and $\Omega$ with sums, powers of $\omega$, and $\vartheta(\xi)$ for $\xi \le \eta$ [@freund2022, Definition 3.10]. All ordinals here are notations below $\varepsilon_{\Omega + 1}$.

::: theorem thm:impd-collapsing (Collapsing) {lean="none: stated without proof"}
Let $\Gamma$ be a sequent in which no formula contains $\neg I^{< \Omega}(t)$. If $\mathcal{H}_0 \vdash^{\beta}_{\Omega + 1} \Gamma$, then
$$ \mathcal{H}_{\eta} \vdash^{\vartheta(\eta)}_{\vartheta(\eta)} \Gamma \qquad \text{with } \eta = \omega^{\beta} . $$ {#eq:impd-collapsing}
:::

The theorem is not proved here. It is the case $\alpha = 0$, $X = \emptyset$ of [@freund2022, Theorem 6.7]. The proof there is an induction on $\beta$ for the general case, and its main step is the one of our example.

## The bound

Let us put the steps together. Let $\mathsf{ID}_1$ prove that each number is in $\mathrm{Acc}$. Its proof becomes a derivation with a height below $\varepsilon_{\Omega + 1}$ and a cut rank $\Omega + m$. The old method brings the cut rank down to $\Omega + 1$, and the height stays below $\varepsilon_{\Omega + 1}$. Then @thm:impd-collapsing gives a derivation of a countable height $\delta = \vartheta(\eta)$. So all numbers have stages below $\delta$, and the type of $\sqsubset$ is at most $\delta$. All these $\delta$ lie below the [[bachmann-howard-ordinal]].

::: theorem thm:impd-upper (The ordinal of $\mathsf{ID}_1$) {lean="none: stated without proof"}
The proof-theoretic ordinal of $\mathsf{ID}_1$ is the Bachmann-Howard ordinal $\psi(\varepsilon_{\Omega + 1})$.
:::

@sec:impd-lower proves one half, which is @thm:impd-lower. The other half says that the ordinal is not larger, and it is not proved here. The survey states the theorem with a function $\psi_{\Omega_1}$ [@rathjensieg2024, Definition 5.11 and Theorem 5.12]. Its definition has more signs, $\Omega_2, \Omega_3, \dots$, but all that they give is at least $\varepsilon_{\Omega + 1}$ and does not help to build a smaller ordinal. So $\psi_{\Omega_1}(\alpha) = \psi(\alpha)$ for all $\alpha \le \varepsilon_{\Omega + 1}$. The first analysis goes back to Howard in 1972. Freund proves the following form of the upper half [@freund2022, Theorem 7.3]: the theory does not prove that his notations below $\Omega$ are well-ordered. His theorem is about Π¹₁ comprehension without parameters, and his Theorem 4.5 carries it over from $\mathsf{ID}_1$. Both sources define $\mathsf{ID}_1$ without the sign $X$. The substitution at the start of this section is the step from our definition to theirs.

::: check chk:impd-upper

1. Why does rule 3 not occur in the derivations that @thm:impd-collapsing gives?
2. Do the example again for $t = 28$. Which cut formula takes the place of $I^{< \Omega}(28)$, and how many premises on the right are kept?
3. Why must $\Gamma$ in @thm:impd-collapsing not contain $\neg I^{< \Omega}(t)$?
:::
