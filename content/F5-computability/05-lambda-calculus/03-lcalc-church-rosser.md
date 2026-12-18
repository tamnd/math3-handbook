---
title: "The Church-Rosser theorem"
---

A term with two redexes can be reduced in two ways, and the two results differ. If the two ways could end in two different normal forms, a term would not have one value, and the calculus would not be a model of computation. This section proves that they cannot.

::: theorem thm:lcalc-church-rosser (Church-Rosser theorem)
If $M \twoheadrightarrow_\beta N_1$ and $M \twoheadrightarrow_\beta N_2$, then there is a term $P$ with $N_1 \twoheadrightarrow_\beta P$ and $N_2 \twoheadrightarrow_\beta P$.
:::

The **Church-Rosser theorem** is also called the confluence of β-reduction. A first try at a proof does not work. Suppose one step had the diamond property: if $M \to_\beta N_1$ and $M \to_\beta N_2$, then $N_1 \to_\beta P$ and $N_2 \to_\beta P$ for some $P$. Then the diamonds would tile any two reductions together. But one step does not have it. In @fig:lcalc-reduction-graph, the step from $(\lambda x.\, x x)((\lambda y.\, y) z)$ to $((\lambda y.\, y) z)((\lambda y.\, y) z)$ copies a redex, and two steps are needed to meet the other side. The cure, due to Tait and Martin-Löf, is a relation that contracts many redexes in one step, so that copies of a redex are contracted together.

**Parallel reduction** $M \Rightarrow N$ is defined by four rules:

1. $x \Rightarrow x$;
2. if $M \Rightarrow M'$, then $\lambda x.\, M \Rightarrow \lambda x.\, M'$;
3. if $M \Rightarrow M'$ and $N \Rightarrow N'$, then $M N \Rightarrow M' N'$;
4. if $M \Rightarrow M'$ and $N \Rightarrow N'$, then $(\lambda x.\, M) N \Rightarrow M'[N'/x]$.

So $M \Rightarrow N$ contracts any set of the redexes of $M$ at once, including redexes that are made by the substitution of rule 4 for none of them. Each term is reached by $\Rightarrow$ from itself, by rules 1 to 3. The *complete development* $M^*$ contracts all the redexes of $M$ at once:
$$ x^* = x, \quad (\lambda x.\, M)^* = \lambda x.\, M^*, \quad ((\lambda x.\, M) N)^* = M^*[N^*/x], \quad (M N)^* = M^* N^* \text{ otherwise}. $$ {#eq:lcalc-development}

::: figure fig:lcalc-diamond {fig=f5-lcalc-diamond width=1.0}
The proof of the Church-Rosser theorem. Left: one step of β does not close a diamond in one step on each side, since the outer step copies the inner redex. Middle: the triangle, $M \Rightarrow N$ implies $N \Rightarrow M^*$, so any two parallel steps from $M$ meet at $M^*$. Right: the triangles tile the rectangle spanned by two reductions, one parallel step at a time.
:::

::: proof
The proof has four steps.

1. *$\to_\beta \subseteq\, \Rightarrow\, \subseteq \twoheadrightarrow_\beta$.* One step is a parallel step with one redex chosen. A parallel step contracts its redexes one after another, innermost first. So $\twoheadrightarrow_\beta$ is the reflexive and transitive closure of $\Rightarrow$.
2. *If $M \Rightarrow M'$ and $N \Rightarrow N'$, then $M[N/x] \Rightarrow M'[N'/x]$.* By induction on the derivation of $M \Rightarrow M'$. The only case with work is rule 4, $M = (\lambda y.\, P) Q$ and $M' = P'[Q'/y]$. By induction, $P[N/x] \Rightarrow P'[N'/x]$ and $Q[N/x] \Rightarrow Q'[N'/x]$, so rule 4 gives $M[N/x] \Rightarrow P'[N'/x]\, [\, Q'[N'/x]/y \,]$. This is $M'[N'/x]$ by @prop:lcalc-substitution.
3. *Triangle: if $M \Rightarrow N$, then $N \Rightarrow M^*$.* By induction on $M$. For a redex $M = (\lambda x.\, P) Q$, either $N = (\lambda x.\, P') Q'$ or $N = P'[Q'/x]$, with $P \Rightarrow P'$ and $Q \Rightarrow Q'$. By induction $P' \Rightarrow P^*$ and $Q' \Rightarrow Q^*$. In the first case rule 4 gives $N \Rightarrow P^*[Q^*/x] = M^*$, and in the second step 2 does. The other cases follow from the induction hypothesis rule by rule.
4. *Tiling.* By step 3, if $M \Rightarrow N_1$ and $M \Rightarrow N_2$, then both reach $M^*$ in one parallel step: $\Rightarrow$ has the diamond property. Given $M = A_0 \Rightarrow A_1 \Rightarrow \dots \Rightarrow A_m = N_1$ and $M = B_0 \Rightarrow \dots \Rightarrow B_n = N_2$, fill the rectangle of @fig:lcalc-diamond with $m n$ diamonds, row by row. Its far corner $P$ has $N_1 \Rightarrow \dots \Rightarrow P$ and $N_2 \Rightarrow \dots \Rightarrow P$, which gives the theorem by step 1.
:::

The triangle of step 3 is Takahashi's form of the proof. It gives more than a diamond: one common reduct, $M^*$, that does not depend on $N$.

::: theorem thm:lcalc-unique-normal-form (Consequences of confluence)
1. If $M =_\beta N$, then $M$ and $N$ have a common reduct: $M \twoheadrightarrow_\beta P$ and $N \twoheadrightarrow_\beta P$ for some $P$.
2. A term has at most one β-normal form, up to α-equivalence.
3. If $M =_\beta N$ and $N$ is in β-normal form, then $M \twoheadrightarrow_\beta N$.
4. Two different β-normal forms are not β-convertible.
:::

::: proof
1. $=_\beta$ is the chain $M = M_0, M_1, \dots, M_k = N$ in which each term reduces to the next or the next reduces to it in one step. By induction on $k$, let $M$ and $M_{k - 1}$ have a common reduct $P$. If $M_k \to_\beta M_{k - 1}$, then $P$ is a common reduct of $M$ and $M_k$. If $M_{k - 1} \to_\beta M_k$, then $P$ and $M_k$ are reducts of $M_{k - 1}$, and @thm:lcalc-church-rosser joins them in a term $P'$, a common reduct of $M$ and $M_k$.
2. Two normal forms $N_1$ and $N_2$ of $M$ have a common reduct by @thm:lcalc-church-rosser. A normal form has no reduct but itself, so $N_1 = P = N_2$.
3. By part 1, $M$ and $N$ have a common reduct $P$, and $P = N$, since $N$ is normal.
4. By part 1, two β-convertible normal forms have a common reduct, which is both of them.
:::

Part 4 makes the calculus consistent: $\lambda x y.\, x \ne_\beta \lambda x y.\, y$, so not all terms are β-equal. Part 3 says that a computation can be checked by any reduction: if $M$ is β-equal to a numeral, it reduces to that numeral. @sec:lcalc-equivalence uses parts 2 and 3 for every λ-definable function.

## Standardization

Church-Rosser says that two reductions can be joined, but not that every reduction finds the normal form: on $(\lambda x.\, y)\, \Omega$ applicative order never does. One strategy always does.

::: theorem thm:lcalc-standardization (Standardization and normalization)
If $M$ has a β-normal form $N$, then normal order reaches $N$ from $M$ in finitely many steps.
:::

::: proof
A sketch. Call a reduction *standard* when no step contracts a redex that is to the left of a redex contracted earlier, or that comes from one. The standardization theorem of Curry and Feys says that if $M \twoheadrightarrow_\beta N$, then there is a standard reduction from $M$ to $N$ [@curry1958]. It is proved by moving each step that is out of order to the front, and showing that this ends, with a measure on the steps that depends on the copies a step makes. Now let $N$ be normal, and take a standard reduction from $M$ to $N$. Its first step contracts the leftmost outermost redex of $M$. A standard reduction could not return to that redex later, and it must be contracted, since $N$ has no redex. The same holds for each later step, so the standard reduction is the normal order reduction.
:::

So normal order is a complete strategy: run it, and it stops exactly when the term has a normal form. This is the search that @sec:lcalc-equivalence codes by numbers. The price is speed: normal order copies unreduced arguments, as on the outer path of @fig:lcalc-reduction-graph, and @sec:lcalc-numerals shows terms where it takes more steps than applicative order.

::: check chk:lcalc-church-rosser
1. Give the complete development of $(\lambda x.\, x x)((\lambda y.\, y) z)$, and check that each term of @fig:lcalc-reduction-graph reaches it in one parallel step.
2. Why does part 2 of @thm:lcalc-unique-normal-form fail without confluence? Give a small abstract example with four objects.
3. A term has a normal form, and a reduction of it runs for $10^6$ steps without reaching one. Which strategy might it use, and what does @thm:lcalc-standardization advise?
:::
