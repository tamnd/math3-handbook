---
title: Exercises
---

::: exercise exr:stlc-first-types {level=1}
Derive each judgement with the rules of @def:stlc-typing, or find the rule that fails.

1. $\vdash \lambda x{:}o \to o.\lambda y{:}o.x y : (o \to o) \to o \to o$
2. $\vdash \lambda x{:}o.\lambda f{:}o \to o \to o.f x x : o \to (o \to o \to o) \to o$
3. $\vdash \lambda g{:}(o \to o) \to o.g(\lambda z{:}o.z) : ((o \to o) \to o) \to o$
4. $\vdash \lambda x{:}o \to o.x x : (o \to o) \to o$
:::

::: exercise exr:stlc-typable {level=1}
Decide which of these pure terms have a type in the style of Curry. Give the principal type of each one that has a type, with @alg:stlc-infer, and say why the others have none.

1. $\lambda x.\lambda y.y x$
2. $\lambda x.x(\lambda y.y)$
3. $\lambda x.\lambda y.x y y$
4. $(\lambda x.\lambda y.y)(\lambda z.z z)$
5. $\lambda f.\lambda x.x$
:::

::: exercise exr:stlc-twice {level=1}
Let $\mathit{twice} = \lambda f.\lambda x.f(f x)$, the untyped numeral $\overline{2}$.

1. Find the principal types of $\overline{0} = \lambda f.\lambda x.x$, $\overline{1} = \lambda f.\lambda x.f x$, $\overline{2}$ and $\overline{3}$. Why is the principal type of $\overline{1}$ more general than the principal type of $\overline{2}$?
2. Show that $\mathit{twice}\,\mathit{twice}$ has a type in the style of Curry, and give the types of the two copies of $\mathit{twice}$ in a derivation of its principal type.
:::

::: exercise exr:stlc-church-s {level=2}
Give Church-style versions $S_{A,B,C}$ of $S = \lambda x.\lambda y.\lambda z.x z(y z)$ and $K_{A,B}$ of $K = \lambda x.\lambda y.x$, with the types $A$, $B$ and $C$ on the bound variables, and give their types. Then choose the types of the three parts of $S K K$ so that the Church-style term has the type $A \to A$. Check your answer for $A = o$ with the command `stlc` of the package.
:::

::: exercise exr:stlc-expansion {level=2}
1. Show that $(\lambda x.\lambda y.y)(\lambda z.z z) \to_\beta \lambda y.y$, where the reduct has a type and the term has none.
2. Do the same for $(\lambda i.i\,i)(\lambda x.x) \to_\beta (\lambda x.x)(\lambda x.x)$, where the variable of the redex occurs in its body.
3. In the style of Church, let $\Gamma \vdash Q : A$, with $x \notin \operatorname{dom}(\Gamma)$ and no bound variable of $P$ free in $Q$. Prove that if $\Gamma \vdash P[x := Q] : B$, then $\Gamma, x : A \vdash P : B$, and so $\Gamma \vdash (\lambda x{:}A.P) Q : B$. Which proposition of @sec:stlc-properties does the case $P = x$ use?
:::

::: exercise exr:stlc-skk {level=2}
Let $M = S K K$, with $S$ and $K$ as in @exr:stlc-church-s, written out as a pure term. Write the type $\tau(M)$ and the five equations of $E(M)$, numbering the type variables as in the example of $S$ in @sec:stlc-inference, and solve them with @alg:stlc-infer. Check the steps with `go run ./F7/stlc/cmd/stlc -infer`, which prints them.
:::

::: exercise exr:stlc-weak-trace {level=2}
Run @alg:stlc-normalize by hand on the term
$$ (\lambda x{:}o \to o.\lambda y{:}o.x(x y))((\lambda z{:}o \to o.z)(\lambda w{:}o.w)). $$
Give the degree of each redex, the pair $(d, n)$ at each step and the normal form. What happens to the pair if the redex at the root is contracted first?
:::

::: exercise exr:stlc-closed-normal {level=2}
Use the method of the proof of @lem:stlc-closed-normal to list the closed normal Church-style terms of each type.

1. $o \to o \to o$
2. $(o \to o) \to o$
3. $o \to (o \to o) \to o$
:::

::: exercise exr:stlc-infer-combinators {level=2 compute=true}
Find the principal types of $S K$, $K I$, $C = \lambda x.\lambda y.\lambda z.x z y$, $B = \lambda x.\lambda y.\lambda z.x(y z)$ and $\lambda x.\lambda y.x(\lambda z.y)$, with $I = \lambda x.x$, by hand for $C$ and $B$, and with `go run ./F7/stlc/cmd/stlc -infer` for all five. Which of the five types are instances of each other?
:::

::: exercise exr:stlc-tower-count {level=2 compute=true}
Run the strategy of @alg:stlc-normalize with the command `stlc -weak` on the terms $2_{o \to o}\,3_o$, $3_{o \to o}\,2_o$ and $3_{o \to o}\,3_o$, where $3_A = \lambda f{:}A \to A.\lambda x{:}A.f(f(f x))$. For each term, give the number of steps, the pairs of the first four steps, and the numeral that the normal form is. Check the numerals against the rule that $\overline{m}\,\overline{n}$ reduces to $\overline{n^m}$.
:::

::: exercise exr:stlc-lean-numerals {level=2 lean=true}
In Lean, define `Num (α : Type) := (α → α) → α → α`, the numerals `two` and `four` with an implicit type, and a function `num : Nat → Num α` that gives the numeral of each natural number. Prove `two (α := Nat → Nat) two = (four : Num Nat)` by `rfl`. Define `pow (m : Num (α → α)) (n : Num α) : Num α := m n`, and check two values of it with `rfl`. Then try `two (α := Nat) two`, and explain the error with @sec:stlc-weak.
:::

::: lean exr:stlc-lean-numerals
:::

::: exercise exr:stlc-strengthening {level=3}
Prove part 3 of @prop:stlc-weakening: if $\Gamma \vdash M : A$ and $\Gamma'$ is the part of $\Gamma$ with the variables in $\operatorname{FV}(M)$, then $\Gamma' \vdash M : A$.
:::

::: exercise exr:stlc-unify-size {level=3}
Let $D = \lambda y.\lambda f.f y y$, and let $M_k = \lambda x.D(D(\cdots(D x)\cdots))$ with $k$ copies of $D$.

1. Show that $D$ has the principal type $\alpha \to (\alpha \to \alpha \to \beta) \to \beta$, and that the size of $M_k$ is $8k + 2$.
2. Prove that the principal type of $M_k$ has $3 \cdot 2^k - 1$ occurrences of type variables. So the principal type, written out as a tree, can be exponentially larger than the term.
3. Check the types of $M_1$, $M_2$ and $M_3$ with `stlc -infer`.
:::

::: exercise exr:stlc-creation {level=3}
Let $M = \lambda x{:}o \to o.3_o(2_o\,x)$, with $3_o$ as in @exr:stlc-tower-count.

1. Find the redexes of $M$ and their degrees, and the pair $(d, n)$.
2. Contract the leftmost redex of degree $d$, and show that the new term has the pair $(d, n + 1)$.
3. Prove that the proof of @thm:stlc-weak-normalization works for every strategy that contracts a redex of the largest degree with no redex of that degree inside it. Then prove that the redex of the largest degree that starts furthest to the right is such a redex.
:::

::: exercise exr:stlc-products {level=3}
Add the product types $A \times B$, the pairs and the projections of @sec:stlc-rules to the calculus with the arrow only, with the steps $\operatorname{fst} \langle M, N \rangle \to M$ and $\operatorname{snd} \langle M, N \rangle \to N$ beside β.

1. Extend @prop:stlc-generation and @thm:stlc-subject-reduction to the new terms.
2. Call a term neutral if it is neither an abstraction nor a pair, and let $\mathrm{Red}_{A \times B}$ be the set of terms $M$ with $\operatorname{fst} M \in \mathrm{Red}_A$ and $\operatorname{snd} M \in \mathrm{Red}_B$. Prove CR1 to CR3 for $A \times B$.
3. Prove that $\langle M, N \rangle \in \mathrm{Red}_{A \times B}$ when $M \in \mathrm{Red}_A$ and $N \in \mathrm{Red}_B$, and extend @thm:stlc-tait and @thm:stlc-strong-normalization.
:::

::: exercise exr:stlc-extended {level=3}
Prove one direction of @thm:stlc-schwichtenberg: every extended polynomial is definable at $N$. Use the terms $\mathit{add}$, $\mathit{mul}$ and $\mathit{zero}$ of @sec:stlc-expressive and the term $\mathit{nz} = \lambda n{:}N.\lambda f{:}o \to o.\lambda x{:}o.n\,(\lambda y{:}o.f x)\,x$ of @chk:stlc-expressive, and write $\operatorname{ifzero}(f, g, h)$ with sums and products.
:::

::: exercise exr:stlc-tait1967 {level=4 source=tait1967}
Gödel's System T is the calculus of @sec:stlc-expressive with the base type $\mathbb{N}$, the constants $0$, $S$ and $R_A$, and the two steps of $R_A$ beside β. Prove that every typed term of System T is strongly normalizing. Write $S$ and $R_A$ always with all their arguments, as $S\,n$ and $R_A\,a\,g\,n$. Take $\mathrm{Red}_{\mathbb{N}} = \mathrm{SN}$, call a term neutral if it is not an abstraction, not $0$ and not of the form $S\,n$, and show that $R_A\,a\,g\,n \in \mathrm{Red}_A$ for all $a \in \mathrm{Red}_A$, $g \in \mathrm{Red}_{\mathbb{N} \to A \to A}$ and $n \in \mathrm{SN}$. Use an induction on $\nu(a) + \nu(g) + \nu(n)$ inside an induction on the number of symbols $S$ in the normal form of $n$, and say where the second induction is needed.
:::

::: exercise exr:stlc-milner {level=4 source=milner1978}
Extend the pure terms with $\operatorname{let} x = N \operatorname{in} M$, which reduces to $M[x := N]$. A type scheme is $\forall \alpha_1 \dots \alpha_n.A$, a context gives each variable a type scheme, and the rules are var, which gives $x$ any instance of its scheme, ${\to}\mathrm{I}$ and ${\to}\mathrm{E}$ for types, and
$$ \dfrac{\Gamma \vdash N : A \quad \Gamma, x : \forall \vec{\alpha}.A \vdash M : B}{\Gamma \vdash \operatorname{let} x = N \operatorname{in} M : B}\ \mathrm{let}, $$
where $\vec{\alpha}$ are the type variables of $A$ that are not free in $\Gamma$.

1. Derive $\vdash \operatorname{let} i = \lambda x.x \operatorname{in} i\,i : \alpha \to \alpha$.
2. Prove that for closed $N$, $\vdash \operatorname{let} x = N \operatorname{in} M : B$ holds exactly when $N$ has a type and $\vdash M[x := N] : B$ holds, for $M$ without $\operatorname{let}$.
3. Extend @alg:stlc-infer to $\operatorname{let}$: infer the principal type of $N$ first, make its free variables general, and give each occurrence of $x$ in $M$ a new instance. This is Milner's algorithm W.
:::
