---
title: Exercises
---

::: exercise exr:mtyp-empty-types {level=1}
Find all 1-types over $\emptyset$ of an infinite set and of $(\mathbb{Q}, <)$.
:::

::: exercise exr:mtyp-naturals {level=1}
Show that $\{\underline{n} < x : n \in \mathbb{N}\}$ is a partial type over $\mathbb{N}$ in $(\mathbb{N}, <)$ that $\mathbb{N}$ omits. Show that each infinite structure $\mathfrak{M}$ omits a partial type over $M$.
:::

::: exercise exr:mtyp-successor {level=1}
Let $S(x) = x + 1$ on $\mathbb{Z}$. Find all types over $\{0\}$ of $(\mathbb{Z}, S)$. Use automorphisms of elementary extensions, not elimination.
:::

::: exercise exr:mtyp-finite {level=1}
Show that a finite structure realizes each type over each subset. So it is saturated and $\kappa$-saturated for each $\kappa$.
:::

::: exercise exr:mtyp-finite-parameters {level=2}
Show that each type over a finite subset of $\mathbb{Q}$ is realized in $(\mathbb{Q}, <)$.
:::

::: exercise exr:mtyp-count-cuts {level=2}
Show that $\lvert S_1(\mathbb{Q}) \rvert = 2^{\aleph_0}$ in $(\mathbb{Q}, <)$.
:::

::: exercise exr:mtyp-closed-set {level=2}
In $S_1(\mathbb{Q})$ for $(\mathbb{Q}, <)$, show that $[\Sigma_0] = \{0^+\}$ is closed and not open. Show that the realized types form an open dense subset: each nonempty open set contains one.
:::

::: exercise exr:mtyp-one-point {level=2}
Show that $[\varphi]$ has exactly one point if and only if $[\varphi] \neq \emptyset$ and for each $\psi$ one of $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$ and $\mathfrak{M}_A \models \forall x \, (\varphi \to \neg \psi)$ holds.
:::

::: exercise exr:mtyp-constants {level=2}
Let $\mathfrak{M}$ be $\kappa$-saturated and $B \subseteq M$ with $\lvert B \rvert < \kappa$. Show that $\mathfrak{M}_B$ is $\kappa$-saturated. Show that $(\mathbb{Q}, <)_{\mathbb{Q}}$ is not saturated.
:::

::: exercise exr:mtyp-vector-space {level=2}
Let $V$ be an infinite vector space over a field $K$, in $\mathcal{L}_K$. Using $\lvert V \rvert = \max(\lvert K \rvert, \dim V)$, show that $V$ is saturated if and only if $\dim V = \lvert V \rvert$. Deduce that each infinite vector space over a finite field is saturated.
:::

::: exercise exr:mtyp-ordered-field {level=2}
Show that an $\aleph_0$-saturated ordered field has an element $\varepsilon > 0$ with $\varepsilon < 1/n$ for each $n \geq 1$.
:::

::: exercise exr:mtyp-restriction {level=2}
Let $\pi \colon S_{n+1}(A) \to S_n(A)$ send $p$ to its formulas in $x_1, \dots, x_n$. Show that $\pi$ is continuous and onto, and that $\pi([\varphi]) = [\exists x_{n+1} \, \varphi]$, so $\pi$ maps open sets to open sets.
:::

::: exercise exr:mtyp-algebraic-numbers {level=2}
Show that $\overline{\mathbb{Q}}$ is homogeneous and not saturated. (Extend a partial elementary map with finite domain to an isomorphism of the generated fields.)
:::

::: exercise exr:mtyp-dense-aleph-one {level=3}
Let $\mathfrak{M}$ be an $\aleph_1$-saturated dense order without endpoints. Show that each countable subset is bounded above, and that for countable $A < B$ some element lies between $A$ and $B$. Deduce again that $(\mathbb{R}, <)$ is not $\aleph_1$-saturated.
:::

::: exercise exr:mtyp-definable-size {level=3}
Let $\mathfrak{M}$ be an infinite saturated model and $X \subseteq M^n$ an infinite set definable with parameters. Show that $\lvert X \rvert = \lvert M \rvert$.
:::

::: exercise exr:mtyp-prime-cones {level=3}
Let $R$ be a real closed field and $x = (x_1, \dots, x_n)$. A *prime cone* of $R[x]$ is a set $P \subseteq R[x]$ with $P + P \subseteq P$, $P P \subseteq P$, $P \cup (-P) = R[x]$, $f^2 \in P$ for all $f$, $-1 \notin P$, and such that $\mathfrak{p} = P \cap (-P)$ is a prime ideal. Show that $p \mapsto \{f : (f(x) \geq 0) \in p\}$ is a bijection from $S_n(R)$ onto the prime cones $P$ with $P \cap R = R_{\geq 0}$. (For onto, order the field of fractions of $R[x]/\mathfrak{p}$ and use @thm:rcfm-real-closure and @cor:rcfm-decidable.)
:::

::: exercise exr:mtyp-svenonius {level=4}
Let $\mathcal{L}' = \mathcal{L} \cup \{R\}$ with a new $k$-ary relation $R$, and $T'$ an $\mathcal{L}'$-theory. Assume that for each model $\mathfrak{M}'$ of $T'$ each automorphism of its reduct $\mathfrak{M}'|_{\mathcal{L}}$ maps $R$ onto itself. Prove the theorem of Svenonius: there are $\mathcal{L}$-formulas $\varphi_1, \dots, \varphi_m$ such that in each model of $T'$ one of them defines $R$.

1. If not, show that $T' \cup \{\neg \forall x \, (R(x) \leftrightarrow \varphi(x))\}$, for all $\mathcal{L}$-formulas $\varphi$ at once, has a model $\mathfrak{M}'$; reduce first to a complete $T'$.
2. Show that the $\mathcal{L}$-reduct of a $\kappa$-saturated $\mathcal{L}'$-structure is $\kappa$-saturated.
3. Build $\mathfrak{U}' \succcurlyeq \mathfrak{M}'$ by @thm:mtyp-big-model, and show that $\mathfrak{U}'|_{\mathcal{L}}$ has property 2 of that theorem.
4. Find $a, b$ in $\mathfrak{U}'$ with the same $\mathcal{L}$-type, $R(a)$ and $\neg R(b)$. Reach a contradiction.
:::

::: exercise exr:mtyp-lean {level=2 lean=true}
In Lean with Mathlib, let `T : L.Theory` and `p : L[[α]].Theory` with `p` finitely satisfiable and containing the image of `T`. Prove that `p` lies in some `q : T.CompleteType α` that is realized in a model of `T`.
:::

## Talk about it

- A friend says: "A saturated model has every element you can describe." Which descriptions does it have, and which does it miss?
- *Teach it.* Explain with @fig:mtyp-cuts why $(\mathbb{Q}, <)$ is saturated and $(\mathbb{R}, <)$ is not, although $\mathbb{R}$ fills the gaps of $\mathbb{Q}$.
