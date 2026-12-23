---
title: "The Church-Rosser theorem"
---

A term with two redexes can be reduced in two ways. If they could end in two different normal forms, a term would not have one value. This section proves that they cannot.

::: theorem thm:lcalc-church-rosser (Church-Rosser theorem) {lean="none: the proof needs parallel reduction, and it is long"}
If $M \twoheadrightarrow_\beta N_1$ and $M \twoheadrightarrow_\beta N_2$, then there is a term $P$ with $N_1 \twoheadrightarrow_\beta P$ and $N_2 \twoheadrightarrow_\beta P$.
:::

The **Church-Rosser theorem** is also called the confluence of β-reduction. If one step closed a diamond, $N_1 \to_\beta P$ and $N_2 \to_\beta P$, the diamonds would tile any two reductions together. But a step can copy a redex, and then two steps are needed to meet the other side (@fig:lcalc-diamond, left). The cure, due to Tait and Martin-Löf, contracts the copies together.

*Parallel reduction* $M \Rightarrow N$ is defined by four rules:

1. $x \Rightarrow x$;
2. if $M \Rightarrow M'$, then $\lambda x.\, M \Rightarrow \lambda x.\, M'$;
3. if $M \Rightarrow M'$ and $N \Rightarrow N'$, then $M N \Rightarrow M' N'$;
4. if $M \Rightarrow M'$ and $N \Rightarrow N'$, then $(\lambda x.\, M) N \Rightarrow M'[N'/x]$.

So $M \Rightarrow N$ contracts any set of the redexes of $M$ at once, and $M \Rightarrow M$. The *complete development* $M^*$ contracts all of them:
$$ x^* = x, \quad (\lambda x.\, M)^* = \lambda x.\, M^*, \quad ((\lambda x.\, M) N)^* = M^*[N^*/x], \quad (M N)^* = M^* N^* \text{ otherwise}. $$ {#eq:lcalc-development}

::: figure fig:lcalc-diamond {fig=f5-lcalc-diamond width=1.0}
Left: one β-step on each side does not close the diamond, since the outer step copies the inner redex. Middle: the triangle, $M \Rightarrow N$ implies $N \Rightarrow M^*$. Right: the diamonds of $\Rightarrow$ tile the rectangle spanned by two reductions.
:::

::: proof
1. *$\to_\beta \subseteq\, \Rightarrow\, \subseteq \twoheadrightarrow_\beta$.* A parallel step contracts its redexes one after another, innermost first. So $\twoheadrightarrow_\beta$ is the reflexive and transitive closure of $\Rightarrow$.
2. *If $M \Rightarrow M'$ and $N \Rightarrow N'$, then $M[N/x] \Rightarrow M'[N'/x]$.* By induction on the derivation of $M \Rightarrow M'$. The only case with work is rule 4, $M = (\lambda y.\, P) Q$ and $M' = P'[Q'/y]$. By induction, $P[N/x] \Rightarrow P'[N'/x]$ and $Q[N/x] \Rightarrow Q'[N'/x]$, so rule 4 gives $M[N/x] \Rightarrow P'[N'/x]\, [\, Q'[N'/x]/y \,]$. This is $M'[N'/x]$ by @prop:lcalc-substitution.
3. *Triangle: if $M \Rightarrow N$, then $N \Rightarrow M^*$.* By induction on $M$. For a redex $M = (\lambda x.\, P) Q$, either $N = (\lambda x.\, P') Q'$ or $N = P'[Q'/x]$, with $P \Rightarrow P'$ and $Q \Rightarrow Q'$. By induction $P' \Rightarrow P^*$ and $Q' \Rightarrow Q^*$. In the first case rule 4 gives $N \Rightarrow P^*[Q^*/x] = M^*$, and in the second step 2 does. The other cases are direct.
4. *Tiling.* By step 3, two parallel steps from $M$ meet at $M^*$. Given $M = A_0 \Rightarrow A_1 \Rightarrow \dots \Rightarrow A_m = N_1$ and $M = B_0 \Rightarrow \dots \Rightarrow B_n = N_2$, fill the rectangle of @fig:lcalc-diamond with $m n$ diamonds. Its far corner $P$ is reached from $N_1$ and from $N_2$, and step 1 gives the theorem.
:::

::: theorem thm:lcalc-unique-normal-form (Consequences of confluence) {lean="none: the proof needs the Church-Rosser theorem, which this library has not stated yet"}
1. If $M =_\beta N$, then $M$ and $N$ have a common reduct: $M \twoheadrightarrow_\beta P$ and $N \twoheadrightarrow_\beta P$ for some $P$.
2. A term has at most one β-normal form, up to α-equivalence.
3. If $M =_\beta N$ and $N$ is in β-normal form, then $M \twoheadrightarrow_\beta N$.
4. Two different β-normal forms are not β-convertible.
:::

::: proof
1. $M =_\beta N$ is a chain $M = M_0, \dots, M_k = N$ of single steps in either direction. By induction on $k$, let $M$ and $M_{k - 1}$ have a common reduct $P$. If $M_{k - 1} \to_\beta M_k$, @thm:lcalc-church-rosser joins $P$ and $M_k$; the other case is direct.
2. Two normal forms of $M$ have a common reduct, and a normal form reduces only to itself.
3. By part 1, $M$ and $N$ have a common reduct $P$, and $P = N$, since $N$ is normal.
4. As in part 2, by part 1.
:::

Part 4 makes the calculus consistent: $\lambda x y.\, x \ne_\beta \lambda x y.\, y$. Part 3 says that a term β-equal to a numeral reduces to it.

## Standardization

Confluence does not say that every reduction finds the normal form: on $(\lambda x.\, y)\, \Omega$ applicative order never does. One strategy always does.

::: theorem thm:lcalc-standardization (Standardization and normalization) {lean="none: the proof is long and is left to a later pass"}
If $M$ has a β-normal form $N$, then normal order reaches $N$ from $M$ in finitely many steps.
:::

::: proof
A sketch. A reduction is *standard* when no step contracts a residual of a redex that lay to the left of a redex contracted earlier. By the standardization theorem of Curry and Feys, if $M \twoheadrightarrow_\beta N$, then a standard reduction leads from $M$ to $N$ [@curry1958]. Let $N$ be normal, and let $R$ be the leftmost outermost redex of $M$. If the first step contracted another redex, no later step could contract the residual of $R$, which stays, but $N$ has no redex. The same holds for each later step, so the standard reduction is the normal order reduction.
:::

So normal order stops exactly when the term has a normal form. This is the search that @sec:lcalc-equivalence codes by numbers. The price is speed, since normal order copies unreduced arguments.

::: check chk:lcalc-church-rosser
1. Give the complete development of $(\lambda x.\, x x)((\lambda y.\, y) z)$, and check that each term of @fig:lcalc-reduction-graph reaches it in one parallel step.
2. Why does part 2 of @thm:lcalc-unique-normal-form fail without confluence? Give a small abstract example with four objects.
:::
