---
title: Ulam's theorem
---

Lebesgue measure gives each subset of $[0, 1]$ in a large family a size between $0$ and $1$, and the size adds over countably many disjoint sets. Can each subset of a set get a size with these properties? We ask the question for measures that take only the values $0$ and $1$. On $\omega_1$ the answer is no.

::: theorem thm:club-ulam (Ulam's theorem)
Assume the axiom of choice. There is no function $\mu : \mathcal{P}(\omega_1) \to \{0, 1\}$ with these three properties.

1. $\mu(\omega_1) = 1$.
2. $\mu(\{\alpha\}) = 0$ for each $\alpha < \omega_1$.
3. $\mu(\bigcup_n A_n) = \sum_n \mu(A_n)$ for each sequence $(A_n)_{n \in \omega}$ of pairwise disjoint subsets of $\omega_1$.
:::

First we turn $\mu$ into an ultrafilter. Let $U = \{A : \mu(A) = 1\}$. By property 3, $\mu(A) + \mu(\omega_1 \setminus A) = 1$, so $U$ contains $A$ or its complement, and not both. If $A \subseteq B$, then $\mu(B) = \mu(A) + \mu(B \setminus A) \ge \mu(A)$. A countable union of sets of measure $0$ has measure $0$: write it as a disjoint union of subsets of the given sets. So $U$ is an ultrafilter that is closed under countable intersections, by De Morgan's laws, and it contains no singleton. Conversely, such an ultrafilter gives a $\mu$ with the three properties. So @thm:club-ulam says this:

*There is no nonprincipal ultrafilter on* $\omega_1$ *that is closed under countable intersections.*

Such an ultrafilter $U$ would contain no countable set $A$. The set $\omega_1 \setminus A$ is the intersection of the countably many sets $\omega_1 \setminus \{\alpha\}$ for $\alpha \in A$, each in $U$. So $\omega_1 \setminus A \in U$. The same argument shows that if a countable union $\bigcup_n A_n$ is in $U$, then some $A_n$ is in $U$.

::: proof
Suppose that $U$ is a nonprincipal ultrafilter on $\omega_1$ that is closed under countable intersections. Each $\beta < \omega_1$ is countable. With the axiom of choice, we fix for each $\beta$ an injection $f_\beta : \beta \to \omega$. For $\alpha < \omega_1$ and $n \in \omega$, let
$$
A_{\alpha, n} = \{\beta < \omega_1 : \alpha < \beta \text{ and } f_\beta(\alpha) = n\}.
$$ {#eq:club-ulam-matrix}
This is the *Ulam matrix*, shown in @fig:club-ulam-matrix. It has two properties.

1. *The sets in a row are disjoint.* Let $\alpha \ne \alpha'$. If $\beta \in A_{\alpha, n} \cap A_{\alpha', n}$, then $f_\beta(\alpha) = f_\beta(\alpha') = n$, which is impossible since $f_\beta$ is injective.
2. *A column covers almost all of* $\omega_1$. For fixed $\alpha$, $\bigcup_n A_{\alpha, n} = \{\beta : \beta > \alpha\}$, whose complement $\alpha + 1$ is countable.

By property 2, $\bigcup_n A_{\alpha, n} \in U$ for each $\alpha$. So some $A_{\alpha, n}$ is in $U$. Let $n_\alpha$ be the least such $n$. The map $\alpha \mapsto n_\alpha$ goes from $\omega_1$ to $\omega$, so it is not injective, and there are $\alpha \ne \alpha'$ with $n_\alpha = n_{\alpha'} = n$. Then $A_{\alpha, n}$ and $A_{\alpha', n}$ are both in $U$, and they are disjoint by property 1. This is impossible.
:::

::: figure fig:club-ulam-matrix {fig=f3-club-ulam-matrix width=0.8}
The Ulam matrix: a row for each $n \in \omega$ and a column for each $\alpha < \omega_1$. The sets $A_{\alpha, n}$ in one row are pairwise disjoint. The sets in one column cover all $\beta > \alpha$. If $U$ chooses one set from each column, in colour, two of the choices are in one row.
:::

So the club filter on $\omega_1$ is not an ultrafilter: it is closed under countable intersections by @thm:club-club-filter, and it contains no countable set. The Ulam matrix proves more. For fixed $\alpha$, the union $\bigcup_n A_{\alpha, n}$ contains a tail, so it is stationary, and by Section 9.5 some $A_{\alpha, n}$ is stationary. Take the least such $n$ as $n_\alpha$. By @prop:cho-countable-union, $\omega_1$ is not a countable union of countable sets, so uncountably many $\alpha$ have the same $n_\alpha$. Their sets $A_{\alpha, n}$ are pairwise disjoint and stationary. So $\omega_1$ is the union of $\aleph_1$ pairwise disjoint stationary sets, and a set left over.

The same proof works for each successor cardinal $\lambda^+$ in place of $\omega_1$, with injections $f_\beta : \beta \to \lambda$ (@exr:club-ulam). An uncountable cardinal $\kappa$ that carries a nonprincipal ultrafilter closed under intersections of fewer than $\kappa$ sets is called *measurable*. Ulam's theorem says that $\omega_1$ is not measurable, and @exr:club-ulam says the same for each successor cardinal.

::: check chk:club-ulam
1. Let $\mu(A) = 1$ if $\omega_1 \setminus A$ is countable, and $\mu(A) = 0$ if not. Which property of @thm:club-ulam fails?
2. Which $\beta$ are in $\bigcup_n A_{5, n}$? Can $A_{5, n}$ be empty for some $n$?
3. Where does the proof use the axiom of choice?
:::
