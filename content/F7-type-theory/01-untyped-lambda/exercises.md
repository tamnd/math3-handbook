---
title: Exercises
---

::: exercise exr:ulc-free-variables {level=1}
For each term, draw its tree, join each bound occurrence to its $\lambda$ as in @fig:ulc-tree, and find its free variables and its size. Which of the terms are closed?

1. $\lambda x.x y(\lambda y.y x)$
2. $(\lambda x.x x)(\lambda y.y z)x$
3. $x(\lambda x.\lambda y.x z)y$
4. $\lambda x.\lambda y.y(\lambda z.z x)$
:::

::: exercise exr:ulc-reduce-k {level=1}
Reduce $(\lambda x.\lambda y.x)a b$ and $(\lambda x.\lambda y.y)a b$ to normal form, one β-step at a time. Then reduce $S K K a$ in normal order, with $S$ and $K$ as in @sec:ulc-beta-eta, and say which function the term $S K K$ behaves as.
:::

::: exercise exr:ulc-indices {level=1}
1. Translate $\lambda x.\lambda y.x(\lambda z.z y)$, $\lambda x.(\lambda y.y x)(\lambda z.x z)$ and $Y = \lambda f.(\lambda x.f(x x))(\lambda x.f(x x))$ to de Bruijn indices.
2. Translate $\lambda.\lambda.0\,(\lambda.2\,1\,0)$ and $(\lambda.0\,0)(\lambda.\lambda.1)$ back to named terms.
:::

::: exercise exr:ulc-alpha {level=1}
Decide which pairs are α-equivalent, first with @def:ulc-alpha and then with the translation of @def:ulc-de-bruijn.

1. $\lambda x.\lambda y.x y(\lambda z.z)$ and $\lambda y.\lambda x.y x(\lambda x.x)$
2. $\lambda x.\lambda y.x y z$ and $\lambda z.\lambda y.z y x$
3. $\lambda x.x(\lambda x.x)$ and $\lambda y.y(\lambda x.y)$
4. $\lambda x.\lambda x.x$ and $\lambda y.\lambda x.x$
:::

::: exercise exr:ulc-rename {level=2}
Compute each substitution with @def:ulc-substitution, and name the clause that applies at each $\lambda$.

1. $(\lambda y.x y)[x := y z]$
2. $(\lambda x.\lambda y.x y z)[z := x y]$
3. $(\lambda y.y(\lambda x.x y))[x := y]$
:::

::: exercise exr:ulc-develop {level=2}
1. Prove that $M \Rightarrow M^*$ for every term $M$.
2. Compute $M^*$ for $M = \Omega$, for $M = (\lambda x.(\lambda y.y x)z)w$, and for $M = (\lambda x.x x x)(\lambda x.x x x)$.
3. Let $M = (\lambda x.x x)(\lambda y.(\lambda z.z)y)$. Show that $M^*$ is not in normal form, and that $M^{**}$ is the normal form of $M$.
:::

::: exercise exr:ulc-weak-not-strong {level=2}
1. Give a closed term that is weakly normalizing and not strongly normalizing.
2. Prove that every subterm of a strongly normalizing term is strongly normalizing.
3. Show that part 2 fails for weakly normalizing terms.
4. Give strongly normalizing terms $M$ and $N$ such that $M N$ is not weakly normalizing.
:::

::: exercise exr:ulc-eta {level=2}
Prove the first claim of @prop:ulc-eta-confluent: if $M \to_\eta N_1$ and $M \to_\eta N_2$, then $N_1 = N_2$, or there is a $P$ with $N_1 \to_\eta P$ and $N_2 \to_\eta P$. First show that an η-step does not change the set of free variables.
:::

::: exercise exr:ulc-substitution-lemma-fails {level=2}
Show by an example that @thm:ulc-substitution-lemma is false without the condition $x \notin \operatorname{FV}(L)$, and find the case of the proof that uses the condition.
:::

::: exercise exr:ulc-twenty {level=2 compute=true}
Reduce rows 5, 13 and 19 of the table of @sec:ulc-strategies by hand, in normal order and in applicative order, and check the numbers of steps in the table. Then check your reductions with the command `ulc` of the package, which prints the trace of normal order, and with the flag `-a` the trace of applicative order.
:::

::: exercise exr:ulc-lean-shift {level=2 lean=true}
Define in Lean the terms with indices and no named variables as an inductive type `Tm` with the constructors `var`, `lam` and `app`, and the shift $\mathrm{shift}^1_c$ of @def:ulc-shift as a function `Tm.shift (c : Nat) : Tm → Tm`. Check $\mathrm{shift}^1_0(M) = 1\,(\lambda.0\,2)$ for $M = 0\,(\lambda.0\,1)$ with `rfl`. Then define the size of a term and prove that a shift does not change it.
:::

::: lean exr:ulc-lean-shift
:::

::: exercise exr:ulc-substitution-alpha {level=3}
Prove the two facts at the start of the proof of @thm:ulc-substitution-lemma.

1. If $x \notin \operatorname{FV}(M)$, then $M[x := N] = M$, as trees.
2. If $M =_\alpha M'$, then $M[x := N] =_\alpha M'[x := N]$.

Also prove that $\operatorname{FV}(M[x := N]) = (\operatorname{FV}(M) \setminus \{ x \}) \cup \operatorname{FV}(N)$ when $x \in \operatorname{FV}(M)$.
:::

::: exercise exr:ulc-de-bruijn-proof {level=3}
Prove part 2 of @thm:ulc-de-bruijn. Choose the bound variables of $M$ different from $x$ and from the free variables of $N$. Then prove, by induction on $M$, a statement for all lists $\Gamma$ of names of bound variables of $M$, of length $k$: $\ulcorner M[x := N] \urcorner_\Gamma = \ulcorner M \urcorner_{x, \Gamma}[k := \ulcorner N \urcorner]$.
:::

::: exercise exr:ulc-triangle-proof {level=3}
Prove part 3 of @lem:ulc-parallel: if $M \Rightarrow M'$ and $N \Rightarrow N'$, then $M[x := N] \Rightarrow M'[x := N']$. First show that $M \Rightarrow M'$ implies $\operatorname{FV}(M') \subseteq \operatorname{FV}(M)$.
:::

::: exercise exr:ulc-church-rosser-proof {level=3}
Write $M \downarrow N$ when $M$ and $N$ have a common reduct. Prove that $\downarrow$ is an equivalence relation, and that it contains $\to_\beta$. Conclude part 1 of @prop:ulc-unique-normal-form. Then prove that if $M =_\beta N$ and $N$ is in normal form, then $M \twoheadrightarrow_\beta N$.
:::

::: exercise exr:ulc-nu {level=3}
1. A tree in which each node has finitely many children and which has no infinite path from the root is finite. Prove this.
2. Conclude that $\nu(M)$ exists for each $M \in \mathrm{SN}$, and that $\nu(M) > \nu(N)$ when $M \to_\beta N$.
3. Show from @fig:ulc-opening that $\nu((\lambda x.x x)((\lambda y.y)z)) = 3$.
:::

::: exercise exr:ulc-church1941 {level=4 source=church1941}
In the λI-calculus, $\lambda x.M$ is a term only when $x \in \operatorname{FV}(M)$. Church's calculus of the 1930s had this restriction, and his book treats the λI-calculus beside the full calculus [@church1941].

1. Show that $K$ is not a λI-term, that $I$ and $\Omega$ are, and that $(\lambda x.y)\,\Omega$ is not.
2. Show that a β-step takes a λI-term to a λI-term, and does not change its set of free variables.
3. Show that in the λI-calculus a β-step never deletes a subterm that has a step: if $(\lambda x.M) N$ is a λI-term and $N$ has an infinite reduction, then so does $M[x := N]$.
4. The term of part 2 of @prop:ulc-omega and the term of row 6 of the table of @sec:ulc-strategies are weakly normalizing and not strongly normalizing. Explain, with part 3, why each of them needs a $\lambda$ that is not allowed in the λI-calculus.
:::

::: exercise exr:ulc-takahashi {level=4 source=takahashi1995}
The method of Takahashi works for other systems of rules. The terms of combinatory logic are built from variables and the two constants $\mathsf{K}$ and $\mathsf{S}$ by application, with the steps $\mathsf{K} P Q \to P$ and $\mathsf{S} P Q R \to P R(Q R)$ anywhere in a term. Define parallel reduction and the complete development for these terms, prove the triangle property, and conclude that the steps are confluent.
:::
