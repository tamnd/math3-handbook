---
title: Exercises
---

In these exercises $\kappa$ is a measurable cardinal, if nothing else is said. If $U$ is a nonprincipal $\kappa$-complete ultrafilter on $\kappa$, then $j : \mathbf{V} \to M$ is its embedding from Section 10.5.

::: exercise exr:msbl-principal {level=1}
Let $S$ be a set and $a \in S$. Show that the principal ultrafilter $U = \{A \subseteq S : a \in A\}$ is $\mu$-complete for each infinite cardinal $\mu$. Show also the converse: an ultrafilter on $S$ that is $\mu$-complete for each infinite cardinal $\mu$ is principal.
:::

::: exercise exr:msbl-small-unions {level=1}
Let $\mu$ be an infinite cardinal and $U$ an ultrafilter on $S$. Show that $U$ is $\mu$-complete if and only if each union of fewer than $\mu$ sets of measure $0$ has measure $0$. Then show: if $U$ is $\mu$-complete and $S$ is cut into fewer than $\mu$ parts, then exactly one part is large.
:::

::: exercise exr:msbl-omega {level=1}
Show that $\omega$ satisfies the definition of a measurable cardinal except for the word "uncountable". Which of the two parts of the proof of @thm:msbl-inaccessible are true for $\omega$? Is there a nonprincipal ultrafilter on $\omega$ such that each function with $f(n) < n$ on a large set is constant on a large set?
:::

::: exercise exr:msbl-not-moved {level=1}
Let $f : \kappa \to \omega_5$ be a function. Show that $[f] = \beta$ for some $\beta < \omega_5$. What are $j(\omega)$, $j(\omega_5)$ and $j(\{3, \omega\})$? Show that $j(\kappa + \alpha) = j(\kappa) + \alpha$ for each $\alpha < \kappa$.
:::

::: exercise exr:msbl-small-sets {level=2}
Let $U$ be a nonprincipal $\kappa$-complete ultrafilter on a set $S$. Show that each set $A \subseteq S$ with $|A| < \kappa$ has measure $0$. So if $|S| = \kappa$, then each large set has $\kappa$ elements. Find such a $U$ on $S = \kappa^+$ with a large set that has only $\kappa$ elements.
:::

::: exercise exr:msbl-club {level=2}
Let $U$ be a normal ultrafilter on $\kappa$, and let $C \subseteq \kappa$ be a club. Show that $C \in U$, first with the function $\xi \mapsto \sup(C \cap \xi)$, and then with $j(C)$.
:::

::: exercise exr:msbl-regular-cardinals {level=2}
Let $U$ be a normal ultrafilter on $\kappa$. Show with the methods of Section 10.3 that $\{\alpha < \kappa : \alpha \text{ is a regular cardinal}\} \in U$. Suppose that $\operatorname{cf} \alpha < \alpha$ on a large set. Choose a cofinal function in each such $\alpha$, and use normality once for $\operatorname{cf}$ and then once for each place of the cofinal functions.
:::

::: exercise exr:msbl-gch {level=2}
Suppose that $2^\alpha = \alpha^+$ for each infinite cardinal $\alpha < \kappa$. Show that $2^\kappa = \kappa^+$. It is enough that the equation is true on a set in one normal ultrafilter.
:::

::: exercise exr:msbl-v-kappa {level=2}
Let $U$ be a nonprincipal $\kappa$-complete ultrafilter on $\kappa$. Show that $V_{\kappa + 1} \subseteq M$ and $V_{\kappa + 2} \not\subseteq M$.
:::

::: exercise exr:msbl-principal-ult {level=2}
Let $U$ be the principal ultrafilter on $S$ of the sets that contain the point $a$. Show that the collapse of $\operatorname{Ult}(\mathbf{V}, U)$ sends $[f]$ to $f(a)$. So $M = \mathbf{V}$ and $j$ is the identity.
:::

::: exercise exr:msbl-limits {level=2}
Show that there are $\kappa$ inaccessible cardinals $\alpha < \kappa$ such that $\alpha$ is a limit of inaccessible cardinals. Then show the same for the inaccessible limits of cardinals of this new kind.
:::

::: exercise exr:msbl-tree-property {level=2}
Let $T$ be a tree of height $\kappa$ such that each level is nonempty and has fewer than $\kappa$ nodes. Show that $T$ has a branch that meets each level. So there is no tree on $\kappa$ of the kind that Aronszajn found on $\omega_1$ (@thm:gchl-aronszajn).
:::

::: exercise exr:msbl-iterate {level=3}
Let $U$ be a nonprincipal $\kappa$-complete ultrafilter on $\kappa$.

1. Show that in $M$ the set $j(U)$ is a nonprincipal $j(\kappa)$-complete ultrafilter on $j(\kappa)$. Let $k : M \to N$ be the embedding that $M$ defines from $j(U)$. What is its critical point?
2. Show that $k(j(x)) = j(j(x))$ for each set $x$, and that the restriction $j \restriction M$ is an elementary embedding of $M$ into $N$. So $k$ and $j \restriction M$ are two embeddings of $M$ into $N$ that agree on all sets $j(x)$. Show that they are different.
3. Let $U^2$ be the family of all $X \subseteq \kappa \times \kappa$ with $\{\alpha : \{\beta : (\alpha, \beta) \in X\} \in U\} \in U$. Show that $U^2$ is a nonprincipal $\kappa$-complete ultrafilter, and that its embedding is $k \circ j : \mathbf{V} \to N$.
:::

::: exercise exr:msbl-l-of-u {level=3}
Let $U$ be a normal ultrafilter on $\kappa$, and let $W = U \cap \mathbf{L}[U]$.

1. Why is $W$ in $\mathbf{L}[U]$? Show that "$W$ is a normal ultrafilter on $\kappa$" is true in $\mathbf{L}[U]$. So $\kappa$ is measurable there.
2. Show that $\mathbf{L}[U] = \mathbf{L}[W]$. So $\mathbf{L}[U]$ satisfies the sentence "$\mathbf{V} = \mathbf{L}[D]$ for a normal ultrafilter $D$".
:::

::: exercise exr:msbl-real-valued {level=3 source=ulam1930}
Let $m : \mathcal{P}(S) \to [0, 1]$ have the properties 1 to 3 of Section 10.1, and let $m$ have no atom.

1. Let $m(A) > 0$ and $\varepsilon > 0$. Find a $B \subseteq A$ with $0 < m(B) < \varepsilon$.
2. Let $m(A) > 0$. Find a $B \subseteq A$ with $m(B) = m(A) / 2$. Collect disjoint subsets of $A$ step by step. In each step take a set whose measure is at least half of what is possible.
3. Cut $S$ into halves, quarters, and so on. Use the numbers of the parts as binary digits, and get a map $\varphi : S \to [0, 1]$. Show that $\nu(X) = m(\varphi^{-1}(X))$ is a measure on all subsets of $[0, 1]$ with $\nu(\{x\}) = 0$ for each point $x$, and that it extends the Lebesgue measure.
4. Show that $\omega_1$ has no function with the properties 1 to 3. Use injections $f_\beta : \beta \to \omega$ for $\beta < \omega_1$ and the sets $A_{n, \xi} = \{\beta > \xi : f_\beta(\xi) = n\}$. What follows for CH if a measure as in part 3 exists?
:::

::: exercise exr:msbl-kunen {level=4 source=kunen1971}
This exercise proves @thm:msbl-kunen. Let $j : \mathbf{V} \to \mathbf{V}$ be a nontrivial elementary embedding. It is any class for which separation and replacement are true for formulas that mention $j$. Let $\kappa_0 = \operatorname{crit}(j)$, $\kappa_{n + 1} = j(\kappa_n)$ and $\lambda = \sup_n \kappa_n$.

1. Show that $\lambda$ is a cardinal, $j(\lambda) = \lambda$ and $j(\lambda^+) = \lambda^+$.
2. Let $S = \{\beta < \lambda^+ : \operatorname{cf} \beta = \omega\}$. Show that $S$ is the disjoint union of stationary sets $S_\alpha$ for $\alpha < \kappa_0$. Use injections $f_\beta : \beta \to \lambda$ and the sets $\{\beta \in S : \beta > \xi, \ f_\beta(\xi) = \eta\}$ for $\xi < \lambda^+$ and $\eta < \lambda$. You can use that the intersection of at most $\lambda$ clubs in $\lambda^+$ is a club.
3. Let $(T_\alpha)_{\alpha < \kappa_1}$ be the image of the sequence $(S_\alpha)_{\alpha < \kappa_0}$ under $j$. Show that the sets $T_\alpha$ are stationary and cut $S$ into disjoint parts, and that $T_\alpha = j(S_\alpha)$ for $\alpha < \kappa_0$.
4. Show that there is a club $C \subseteq \lambda^+$ with $j(\beta) = \beta$ for each $\beta \in C \cap S$.
5. Look at a $\beta \in C \cap T_{\kappa_0}$ and find the contradiction. Where did you use the axiom of choice, and where did you use that $j$ goes into all of $\mathbf{V}$?
:::

::: exercise exr:msbl-sixty {level=2 compute=true}
Use the package `examples/F9/measurable`. Take the 20 colorings `Random(seed, 2)` for the seeds $1, \dots, 20$ on the pairs of `Points(60)`. What is the largest homogeneous set that `Homogeneous` finds, and what does `Bound` promise? Compare with `Largest`, which finds a homogeneous set of the largest size.
:::

::: exercise exr:msbl-lean {level=2 lean=true}
State and prove @prop:msbl-least in Lean. A countably complete ultrafilter is a `U : Ultrafilter α` with the instance `CountableInterFilter (U : Filter α)`. The word "least" becomes a hypothesis: each type with such a nonprincipal ultrafilter has at least `#α` elements. The conclusion is `CardinalInterFilter (U : Filter α) #α`.
:::

## Talk about it

- *Explain to a friend.* Explain with @fig:msbl-scott why a measurable cardinal contradicts $\mathbf{V} = \mathbf{L}$. Do not use the word "ultrapower".
- Large cardinals cannot be proved to exist, and we cannot prove that they are consistent. Why do people who study sets believe in them? What would change your mind?
- *Teach it.* A group of six people is at a table, and any two of them know each other or do not. Find three people who all know each other, or three of whom no two do. Then ask: what does the proof do if there are $\kappa$ people?
- Project: change the package so that it looks a few steps ahead before it chooses a color. How much better are the sets that it finds for 100 points?
