---
title: Exercises
---

::: exercise exr:tdeg-antisymmetric {level=1}
Is $\le_m$ antisymmetric on sets: do $A \le_m B$ and $B \le_m A$ imply $A = B$?
:::

::: exercise exr:tdeg-k-join {level=1}
Show that $K \oplus K \equiv_m K$, and that $K \oplus \overline{K}$ is neither c.e. nor co-c.e.
:::

::: exercise exr:tdeg-finite-simple {level=1}
Is a finite set simple? Is a decidable set with an infinite complement simple?
:::

::: exercise exr:tdeg-zero-degree {level=1}
Show that $\emptyset$, $\mathbb{N}$ and the even numbers all lie in $\mathbf{0}$, although their m-degrees differ.
:::

::: exercise exr:tdeg-m-not-one {level=2}
Show that $\{ 0 \} \equiv_m \{ 0, 1 \}$ but not $\{ 0, 1 \} \le_1 \{ 0 \}$. So the $1$-degrees split some m-degrees.
:::

::: exercise exr:tdeg-diagonal-creative {level=2}
Show that $\{ e : \varphi_e(e) = 0 \}$ is creative.
:::

::: exercise exr:tdeg-productive {level=2}
Show that $\overline{K}$, $E = \{ e : W_e = \emptyset \}$ and $\mathrm{Tot}$ are productive, using @prop:tdeg-k-creative.
:::

::: exercise exr:tdeg-join-lub {level=2}
Show that $\deg(A \oplus B)$ is the least upper bound of $\deg(A)$ and $\deg(B)$ in the Turing degrees.
:::

::: exercise exr:tdeg-simple-intersection {level=2}
Let $S_1$ and $S_2$ be simple. Show that $S_1 \cap S_2$ is simple.
:::

::: exercise exr:tdeg-above-uncountable {level=2}
Show that above each degree $\mathbf{a}$ there are uncountably many degrees.
:::

::: exercise exr:tdeg-injury-bound {level=3}
Show that in @alg:tdeg-friedberg-muchnik the requirement $R_i$ acts at most $2^i$ times.
:::

::: exercise exr:tdeg-independent {level=3}
Build sets $A_0, A_1, A_2, \dots \le_T \emptyset'$ with $A_i \not\le_T A_j$ for all $i \ne j$. Use finite extensions with one string for each set.
:::

::: exercise exr:tdeg-relative {level=3}
Show that for each set $C$ there are sets $A, B$ with $C \le_T A$, $C \le_T B$, $A, B \le_T C'$, $A \not\le_T B$ and $B \not\le_T A$.
:::

::: exercise exr:tdeg-effective-inseparable {level=3}
Let $A = \{ e : \varphi_e(e) = 0 \}$ and $B = \{ e : \varphi_e(e) = 1 \}$. Find a total computable $q$ such that $q(a, b) \notin W_a \cup W_b$ whenever $A \subseteq W_a$, $B \subseteq W_b$ and $W_a \cap W_b = \emptyset$. Deduce @thm:cenum-inseparable again.
:::

::: exercise exr:tdeg-post1944 {level=4 source=post1944}
Read Post's address. He calls a c.e. set $S$ with infinite complement *hypersimple* if there is no computable sequence of pairwise disjoint finite sets $D_0, D_1, \dots$ that all meet $\overline{S}$. Here a program on input $n$ outputs the list of $D_n$. Show that a hypersimple set is simple. Which reductions of $K$ to a hypersimple set did Post rule out?
:::

::: exercise exr:tdeg-friedberg1957 {level=4 source=friedberg1957}
Read Friedberg's note. Compare his construction with @alg:tdeg-friedberg-muchnik: how does he choose witnesses, and how does he protect a computation?
:::

::: exercise exr:tdeg-compute {level=2 compute=true}
Use the Go package `examples/F5/priority`.

1. Run `FriedbergMuchnik(First(50), 300)`. Count the actions, find the last one, and check that no requirement is injured. Explain why.
2. Run it again with `Wait` in front of `First(49)`. Which requirements are injured, and how often?
:::

::: exercise exr:tdeg-lean {level=2 lean=true}
In Lean with Mathlib, prove that two partial recursive functions $f, g \colon \mathbb{N} \rightharpoonup \mathbb{N}$ are Turing equivalent, `f ≡ᵀ g`, using `partrec_iff_forall_turingReducible`. What does this say about the `TuringDegree` of a partial recursive function?
:::

::: lean exr:tdeg-lean
:::
