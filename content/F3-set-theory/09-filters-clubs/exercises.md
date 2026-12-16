---
title: Exercises
---

::: exercise exr:club-which-filters {level=1}
Which of these families of subsets of $\omega$ are filters, which are ideals, and which are neither? For each filter, say whether it is principal.

1. The sets that contain $3$.
2. The finite sets.
3. The sets that contain each multiple of $10$.
4. The sets with at least two elements.
5. The sets whose complement has at most three elements.
:::

::: exercise exr:club-three-point {level=1}
Let $S = \{a, b, c\}$.

1. List the ultrafilters on $S$. How many members does each have, and which of them contain $\{a, b\}$?
2. Show that $\{\{a, b\}, \{a, c\}, \{b, c\}, \{a, b, c\}\}$ is not a filter. Which property of @def:club-filter fails?
3. How many filters on $S$ contain $\{a, b\}$?
:::

::: exercise exr:club-clubs-omega1 {level=1}
Which of these sets are clubs in $\omega_1$? Give a reason for each answer.

1. $\{\alpha : \omega^\omega \le \alpha < \omega_1\}$.
2. $\{\omega \cdot \alpha + 1 : \alpha < \omega_1\}$.
3. The countable limit ordinals that are not limits of limit ordinals.
4. The epsilon numbers below $\omega_1$.
5. $\{\omega \cdot n : n \in \omega\} \cup \{\omega^2\}$.
:::

::: exercise exr:club-ultrafilter-char {level=2}
Let $U$ be a filter on $S$.

1. Prove that $U$ is an ultrafilter if and only if, for each partition of $S$ into finitely many disjoint sets $A_1, \dots, A_k$, exactly one $A_i$ is in $U$.
2. Deduce part 3 of @prop:club-ultrafilter-char from part 1.
3. Prove that if $U$ is an ultrafilter and $A \in U$, then $\{B \cap A : B \in U\}$ is an ultrafilter on $A$.
:::

::: exercise exr:club-finite-principal {level=2}
1. Prove that a filter $F$ is principal if and only if the intersection of all its members is in $F$.
2. Find a nonprincipal filter on $\omega$ that is not an ultrafilter and is not the Fréchet filter.
3. Prove that a nonprincipal ultrafilter on $S$ contains each cofinite subset of $S$.
:::

::: exercise exr:club-two-clubs {level=2}
1. Prove, without @thm:club-club-filter, that the intersection of two clubs $C$ and $D$ in $\omega_1$ is a club. Choose points $c_0 < d_0 < c_1 < d_1 < \dots$ alternately from $C$ and $D$.
2. Let $C$ be a club in $\omega_1$. Prove that the set $C'$ of the limit ordinals $\alpha < \omega_1$ with $\sup(C \cap \alpha) = \alpha$ is a club, and that $C' \subseteq C$.
:::

::: exercise exr:club-stationary-unbounded {level=2}
Let $\kappa$ be a regular uncountable cardinal.

1. Prove that each stationary subset of $\kappa$ is unbounded.
2. Prove that the ordinals of cofinality $\omega_1$ form a stationary set in $\omega_2$.
3. Deduce that the club filter on $\omega_2$ is not an ultrafilter.
:::

::: exercise exr:club-ultralimit {level=2}
Let $U$ be an ultrafilter on $\omega$, and let $(x_n)$ and $(y_n)$ be bounded sequences of real numbers.

1. Prove that $\lim_U (x_n + y_n) = \lim_U x_n + \lim_U y_n$ and $\lim_U (x_n y_n) = \lim_U x_n \cdot \lim_U y_n$.
2. Prove that if $x_n \le y_n$ for each $n$, then $\lim_U x_n \le \lim_U y_n$.
3. Let $U$ be nonprincipal. Prove that $\lim_U x_n = L$ whenever $x_n \to L$ in the usual sense, and find a bounded sequence whose limit along $U$ depends on $U$.
:::

::: exercise exr:club-count-filters {level=2 compute=true}
Use the package `examples/F3/filter`.

1. Run @alg:club-filters and @alg:club-ultrafilters for $n \le 4$, and check the counts $2^n - 1$ and $n$.
2. Drop the test for intersections from @alg:club-filters. How many families does the program now find for $n = 0, 1, 2, 3, 4$?
3. Explain the count in part 2 for $n = 2$ by a list of the families.
:::

::: exercise exr:club-ultrafilter-exists {level=3}
Prove @thm:club-ultrafilter-exists again, with Tukey's lemma (@prop:cho-tukey) in place of Zorn's lemma. Let $\mathcal{T}$ be the set of the families $\mathcal{B} \subseteq \mathcal{P}(S)$ such that $F \cup \mathcal{B}$ has the finite intersection property. Show that $\mathcal{T}$ has finite character, and that a maximal member $\mathcal{B}$ of $\mathcal{T}$ is an ultrafilter that contains $F$.
:::

::: exercise exr:club-ramsey {level=3}
1. Prove @thm:club-ramsey without the axiom of choice. Build infinite sets $X_0 \supseteq X_1 \supseteq \dots$ and points $h_k = \min X_k$, where $X_{k+1}$ is an infinite set of the $m \in X_k$ with $m > h_k$ on which $c(h_k, m)$ is constant. Then use the colours of the $h_k$.
2. Prove the theorem for colourings with $r$ colours, for each $r \ge 2$.
3. Deduce that each sequence of distinct real numbers has a monotone subsequence.
:::

::: exercise exr:club-fodor {level=3}
Let $\kappa$ be a regular uncountable cardinal, and let $S \subseteq \kappa$ be nonstationary. Prove that there is a regressive function $f$ on $S$ such that $\{\alpha \in S : f(\alpha) = \gamma\}$ is bounded for each $\gamma$. So the converse of @thm:club-fodor holds. Use a club $C$ disjoint from $S$, and let $f(\alpha) = \sup(C \cap \alpha)$.
:::

::: exercise exr:club-ulam {level=3}
Let $\lambda$ be an infinite cardinal. Prove that there is no nonprincipal ultrafilter on $\lambda^+$ that contains the intersection of each family of at most $\lambda$ of its members. Follow the proof of @thm:club-ulam, with injections $f_\beta : \beta \to \lambda$ for $\beta < \lambda^+$.
:::

::: exercise exr:club-tarski {level=4 source=tarski1930}
Tarski's paper of 1930 has the title "A contribution to the theory of measure" [@tarski1930]. It contains the first proof of the ultrafilter lemma. Find the statement that corresponds to @thm:club-ultrafilter-exists, and write it with the words of this chapter. Which form of the axiom of choice does the proof use, and how does it compare with the proof by Zorn's lemma?
:::

::: exercise exr:club-fodor-paper {level=4 source=fodor1956}
Read Fodor's note of 1956 on regressive functions [@fodor1956]. Write his main theorem in the words of this chapter. How does his hypothesis on the set compare with "stationary", and how does his proof compare with the proof of @thm:club-fodor by diagonal intersection?
:::

::: exercise exr:club-ulam-paper {level=4 source=ulam1930}
Read Ulam's paper of 1930 on measure in general set theory [@ulam1930]. Find the matrix of @thm:club-ulam, and the conclusion that he draws for sets of size $\aleph_1$. Which hypotheses does he put on the measure, and does he consider measures with values other than $0$ and $1$?
:::

::: exercise exr:club-ramsey-paper {level=4 source=ramsey1930}
Read the lemma on colourings in Ramsey's paper "On a problem of formal logic" [@ramsey1930]. State its infinite form and its finite form. How does the infinite form differ from @thm:club-ramsey, and why did Ramsey need the theorem for a question in logic?
:::
