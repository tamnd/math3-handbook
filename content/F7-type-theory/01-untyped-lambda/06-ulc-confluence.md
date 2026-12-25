---
title: Confluence
---

A term can have many redexes, so it can have many reductions. This section proves that the choice does not change the end result: two reductions of one term can always be continued to a common term. This is the theorem of Church and Rosser [@churchrosser1936]. We give the proof of Tait and Martin-Löf with the version of Takahashi [@takahashi1995], which uses parallel reduction and the complete development of a term.

## The diamond property

Let $\to$ be a [[relation|binary relation]] on a set, and let $\twoheadrightarrow$ be the relation of zero or more steps of $\to$, as in @def:ulc-beta-eta.

::: definition def:ulc-confluent (Diamond property and confluence)
1. The relation $\to$ has the **diamond property** if for all $M$, $N_1$ and $N_2$ with $M \to N_1$ and $M \to N_2$ there is a $P$ with $N_1 \to P$ and $N_2 \to P$.
2. The relation $\to$ is **confluent** if $\twoheadrightarrow$ has the diamond property: if $M \twoheadrightarrow N_1$ and $M \twoheadrightarrow N_2$, then $N_1 \twoheadrightarrow P$ and $N_2 \twoheadrightarrow P$ for some $P$.
:::

::: lean def:ulc-confluent
:::

The simplest plan is to prove that $\to_\beta$ has the diamond property. This fails for a small reason: $(\lambda x.x)y \to_\beta y$, and $y$ has no step, so the two equal steps from $(\lambda x.x)y$ cannot be closed. The next plan is to allow zero steps, and to prove the diamond property for the relation "$M \to_\beta N$ or $M = N$". This fails too, for a better reason.

::: proposition prop:ulc-diamond-fails (At most one β-step does not have the diamond property)
The term $M = (\lambda x.x x)((\lambda y.y)z)$ has the steps $M \to_\beta (\lambda y.y)z((\lambda y.y)z)$ and $M \to_\beta (\lambda x.x x)z$, and no term is reached from both of these terms in at most one step.
:::

::: proof
The step at the root gives $(x x)[x := (\lambda y.y)z]$, and the step inside the argument gives $(\lambda x.x x)z$. The term $(\lambda x.x x)z$ has one redex, and its only one-step reduct is $z z$. The term $(\lambda y.y)z((\lambda y.y)z)$ has two redexes, and its one-step reducts are $z((\lambda y.y)z)$ and $(\lambda y.y)z z$. So the first term reaches itself, $z((\lambda y.y)z)$ and $(\lambda y.y)z z$ in at most one step, and the second term reaches itself and $z z$. The two sets have no common term.
:::

::: lean prop:ulc-diamond-fails
:::

@fig:ulc-diamond shows the problem. The step at the root made two copies of the redex $(\lambda y.y)z$, so the left side needs two steps to catch up with the one step on the right. A step can also delete a redex, as in $(\lambda x.y)\,\Omega \to_\beta y$, and then the other side needs zero steps.

::: figure fig:ulc-diamond {fig=f7-ulc-diamond width=1.0}
Left, the diamond property: the two given steps from $M$ are solid, and the two steps that meet at $P$ are dashed. Right, the term $(\lambda x.x x)((\lambda y.y)z)$ of @fig:ulc-opening. Its two one-step reducts meet at $z z$, but the left one needs two steps, since the step at the root copied the redex $(\lambda y.y)z$.
:::

The diamond property of a relation passes to its steps in sequence, by tiling diamonds.

::: lemma lem:ulc-tiling (Tiling)
If $\to$ has the diamond property, then $\twoheadrightarrow$ has the diamond property, so $\to$ is confluent.
:::

::: proof
Write $M \to^n N$ when $N$ is reached from $M$ in exactly $n$ steps. First we prove, by [[proof-by-induction|induction]] on $n$: if $M \to N_1$ and $M \to^n N_2$, then there is a $P$ with $N_1 \to^n P$ and $N_2 \to P$. For $n = 0$ take $P = N_1$. For $n + 1$, let $M \to^n N' \to N_2$. The induction hypothesis gives $P'$ with $N_1 \to^n P'$ and $N' \to P'$. The diamond property, applied to $N' \to P'$ and $N' \to N_2$, gives $P$ with $P' \to P$ and $N_2 \to P$. So $N_1 \to^{n+1} P$ and $N_2 \to P$.

Now let $M \to^m N_1$ and $M \twoheadrightarrow N_2$, and induct on $m$. For $m = 0$ take $P = N_2$. For $m + 1$, let $M \to^m N' \to N_1$. The induction hypothesis gives $P'$ with $N' \twoheadrightarrow P'$ and $N_2 \twoheadrightarrow P'$. The first part, applied to $N' \to N_1$ and $N' \twoheadrightarrow P'$, gives $P$ with $P' \to P$ and $N_1 \twoheadrightarrow P$. So $N_2 \twoheadrightarrow P' \to P$.
:::

::: lean lem:ulc-tiling
:::

The tiling lemma also works with a second relation in place of $\to$. If $\to \subseteq \Rightarrow \subseteq \twoheadrightarrow$ for some relation $\Rightarrow$, then zero or more steps of $\Rightarrow$ are the same as zero or more steps of $\to$. So if $\Rightarrow$ has the diamond property, $\to$ is confluent. The plan is to find such a relation $\Rightarrow$ for β.

## Parallel reduction

A parallel step contracts any set of redexes of a term at once, including the empty set.

::: definition def:ulc-parallel (Parallel reduction)
The relation $M \Rightarrow N$ on terms is the least relation with these four rules.

1. $x \Rightarrow x$ for every variable $x$.
2. If $M \Rightarrow M'$, then $\lambda x.M \Rightarrow \lambda x.M'$.
3. If $M \Rightarrow M'$ and $N \Rightarrow N'$, then $M N \Rightarrow M' N'$.
4. If $M \Rightarrow M'$ and $N \Rightarrow N'$, then $(\lambda x.M) N \Rightarrow M'[x := N']$.
:::

::: lean def:ulc-parallel
:::

Rule 3 for $(\lambda x.M) N$ keeps the redex, and rule 4 contracts it. A term $N$ with $M \Rightarrow N$ is a parallel reduct of $M$. So the term $(\lambda x.x x)((\lambda y.y)z)$ has four parallel reducts: itself, $(\lambda y.y)z((\lambda y.y)z)$, $(\lambda x.x x)z$ and $z z$. The last one contracts both redexes in one parallel step, and this closes the gap of @prop:ulc-diamond-fails.

::: lemma lem:ulc-parallel (Parallel reduction)
1. $M \Rightarrow M$ for every term $M$.
2. If $M \to_\beta N$, then $M \Rightarrow N$. If $M \Rightarrow N$, then $M \twoheadrightarrow_\beta N$.
3. If $M \Rightarrow M'$ and $N \Rightarrow N'$, then $M[x := N] \Rightarrow M'[x := N']$.
:::

::: proof
1. By induction on the size of $M$, with rules 1, 2 and 3.
2. For the first claim, induct on the step $M \to_\beta N$. A step at the root is rule 4 with $M \Rightarrow M$ and $N \Rightarrow N$ from part 1. A step inside a term is rule 2 or 3, with part 1 for the part that does not change. For the second claim, induct on the rules of $\Rightarrow$. In rule 4, the induction hypothesis gives $M \twoheadrightarrow_\beta M'$ and $N \twoheadrightarrow_\beta N'$, so $(\lambda x.M) N \twoheadrightarrow_\beta (\lambda x.M') N' \to_\beta M'[x := N']$. The other rules are similar.
3. By induction on the rules of $M \Rightarrow M'$, with the substitution lemma (@thm:ulc-substitution-lemma) in the case of rule 4. @exr:ulc-triangle-proof asks for the details.
:::

::: lean lem:ulc-parallel
:::

So $\to_\beta \subseteq \Rightarrow \subseteq \twoheadrightarrow_\beta$, as the plan needs.

## The complete development

One parallel reduct of a term is special: the one that contracts all of its redexes.

::: definition def:ulc-development (Complete development)
The **complete development** $M^*$ of a term $M$ is defined by recursion on $M$:
$$ \begin{gathered} x^* = x, \qquad (\lambda x.M)^* = \lambda x.M^*, \\ ((\lambda x.M) N)^* = M^*[x := N^*], \\ (M N)^* = M^* N^* \text{ if } M \text{ is not a } \lambda\text{-abstraction}. \end{gathered} $$
:::

::: lean def:ulc-development
:::

By rule 4 and an induction on $M$, $M \Rightarrow M^*$. The function `Develop` of the package follows the four clauses on terms with indices, with the function `Beta` of @alg:ulc-subst for the third clause.

```go file=examples/F7/ulc/develop.go region=develop
// Develop gives the complete development M* of m: it contracts every redex
// of m at once, from the inside out. x* = x, (λx.M)* = λx.M*,
// ((λx.M)N)* = M*[x := N*], and (MN)* = M* N* when M is not a λ.
func Develop(m *Term) *Term {
    switch m.Kind {
    case Lam:
        return &Term{Kind: Lam, Name: m.Name, Body: Develop(m.Body)}
    case App:
        if m.Fun.Kind == Lam {
            return Beta(Develop(m.Fun.Body), Develop(m.Arg))
        }
        return A(Develop(m.Fun), Develop(m.Arg))
    }
    return m
}

```

@fig:ulc-development shows the complete development of the term $(\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$ of @sec:ulc-beta-eta, as three steps from the inside out. `ExampleDevelop` prints $M^*$ and the parallel reducts of $M$, each with the answer to the question whether it reaches $M^*$ in one parallel step:

```text
(λx.x((λy.y)x))((λz.z)w) * = ww redexes 3
  => (λx.x((λy.y)x))((λz.z)w) true
  => (λx.x((λy.y)x))w true
  => (λx.xx)((λz.z)w) true
  => (λx.xx)w true
  => (λz.z)w((λy.y)((λz.z)w)) true
  => w((λy.y)w) true
  => (λz.z)w((λz.z)w) true
  => ww true
```

The term has three redexes and so at most $2^3 = 8$ sets of redexes to contract, and here the eight sets give eight different terms.

::: figure fig:ulc-development {fig=f7-ulc-development width=1.0}
The complete development of $M = (\lambda x.x((\lambda y.y)x))((\lambda z.z)w)$, one redex at a time from the inside out. The label above each arrow is the redex that the step contracts: first $(\lambda y.y)x$ inside the function, then the argument $(\lambda z.z)w$, then the redex at the root. The result is $M^* = w w$.
:::

::: theorem thm:ulc-triangle (Triangle property)
If $M \Rightarrow N$, then $N \Rightarrow M^*$.
:::

::: proof
By induction on the size of $M$.

1. If $M$ is a variable, then $N = M = M^*$.
2. If $M = \lambda x.P$, then $N = \lambda x.P'$ with $P \Rightarrow P'$, since rule 2 is the only rule for a λ-abstraction. The induction hypothesis gives $P' \Rightarrow P^*$, and rule 2 gives $N \Rightarrow \lambda x.P^* = M^*$.
3. If $M = P Q$ and $P$ is not a λ-abstraction, then $N = P' Q'$ with $P \Rightarrow P'$ and $Q \Rightarrow Q'$, by rule 3. The induction hypothesis and rule 3 give $N \Rightarrow P^* Q^* = M^*$.
4. If $M = (\lambda x.P) Q$, then $M^* = P^*[x := Q^*]$, and there are two cases. If the last rule is rule 3, then $N = (\lambda x.P') Q'$ with $P \Rightarrow P'$ and $Q \Rightarrow Q'$, and rule 4 with the induction hypothesis $P' \Rightarrow P^*$ and $Q' \Rightarrow Q^*$ gives $N \Rightarrow P^*[x := Q^*]$. If the last rule is rule 4, then $N = P'[x := Q']$ with $P \Rightarrow P'$ and $Q \Rightarrow Q'$, and part 3 of @lem:ulc-parallel with the same induction hypotheses gives $N \Rightarrow P^*[x := Q^*]$.
:::

::: lean thm:ulc-triangle
:::

@fig:ulc-triangle draws the triangle and shows it on one term with four parallel reducts.

::: figure fig:ulc-triangle {fig=f7-ulc-triangle width=1.0}
Left, the triangle property: from $M \Rightarrow N$ follows $N \Rightarrow M^*$, so every parallel reduct of $M$ meets $M^*$ in one more parallel step. Right, the four parallel reducts of $(\lambda x.x x)((\lambda y.y)z)$, which all reach $M^* = z z$ in one parallel step.
:::

The function `TriangleCounterexample` of the package checks the triangle property on all terms of size at most $8$ whose free variables are among $\{ z \}$, closed terms included. The function `ExampleTriangleCounterexample` prints, for each size $n$, the number of such terms of size $n$, the number of pairs $M \Rightarrow N$ checked so far, and whether no pair fails:

```text
1 1 1 true
2 2 3 true
3 4 7 true
4 12 21 true
5 38 72 true
6 127 254 true
7 464 973 true
8 1763 3949 true
```

## The theorem of Church and Rosser

::: theorem thm:ulc-church-rosser (Church and Rosser)
The relation $\to_\beta$ is confluent: if $M \twoheadrightarrow_\beta N_1$ and $M \twoheadrightarrow_\beta N_2$, then there is a term $P$ with $N_1 \twoheadrightarrow_\beta P$ and $N_2 \twoheadrightarrow_\beta P$.
:::

::: proof
If $M \Rightarrow N_1$ and $M \Rightarrow N_2$, then $N_1 \Rightarrow M^*$ and $N_2 \Rightarrow M^*$ by @thm:ulc-triangle, so $\Rightarrow$ has the diamond property. By @lem:ulc-parallel, $\to_\beta \subseteq \Rightarrow \subseteq \twoheadrightarrow_\beta$, so zero or more steps of $\Rightarrow$ are the same as zero or more steps of $\to_\beta$. By @lem:ulc-tiling, $\twoheadrightarrow_\beta$ has the diamond property.
:::

::: lean thm:ulc-church-rosser
:::

The theorem has consequences that the rest of the volume uses all the time.

::: proposition prop:ulc-unique-normal-form (Consequences of confluence)
1. $M =_\beta N$ if and only if $M$ and $N$ have a common reduct: $M \twoheadrightarrow_\beta P$ and $N \twoheadrightarrow_\beta P$ for some $P$.
2. A term has at most one normal form.
3. Two different normal forms are not β-equal. In particular $\lambda x.\lambda y.x \neq_\beta \lambda x.\lambda y.y$, so not all terms are β-equal.
:::

::: proof
1. A common reduct gives $M =_\beta P =_\beta N$. For the converse, @exr:ulc-church-rosser-proof shows that the relation "have a common reduct" is an [[equivalence-relation|equivalence relation]], with @thm:ulc-church-rosser for transitivity. It contains $\to_\beta$, so it contains $=_\beta$.
2. If $N_1$ and $N_2$ are normal forms of $M$, then they have a common reduct $P$ by @thm:ulc-church-rosser. A term in normal form has no step, so $N_1 = P = N_2$.
3. If $N_1 =_\beta N_2$ are in normal form, part 1 gives a common reduct, and as in part 2, $N_1 = N_2$. The terms $\lambda x.\lambda y.x$ and $\lambda x.\lambda y.y$ are in normal form, and they are not α-equivalent.
:::

::: lean prop:ulc-unique-normal-form
:::

Part 3 is the consistency of the calculus: the equations $M =_\beta N$ do not prove every equation. Church and Rosser proved their theorem for this reason [@churchrosser1936].

## Confluence with η

The same questions arise for η and for βη. For η the proof is short, since an η-step never copies or deletes a redex.

::: proposition prop:ulc-eta-confluent (η is confluent)
If $M \to_\eta N_1$ and $M \to_\eta N_2$, then $N_1 = N_2$ or there is a $P$ with $N_1 \to_\eta P$ and $N_2 \to_\eta P$. So $\to_\eta$ is confluent.
:::

::: proof
The first claim is @exr:ulc-eta. It says that the relation "$M \to_\eta N$ or $M = N$" has the diamond property. Zero or more steps of this relation are the same as zero or more steps of $\to_\eta$, so @lem:ulc-tiling gives the second claim.
:::

::: lean prop:ulc-eta-confluent
:::

The relation $\to_{\beta\eta}$ is confluent too. The proof shows that $\twoheadrightarrow_\beta$ and $\twoheadrightarrow_\eta$ commute, and then joins the two confluent relations; see Barendregt [@barendregt1984, Chapter 3]. So a term has at most one βη-normal form, and $M =_{\beta\eta} N$ if and only if $M \twoheadrightarrow_{\beta\eta} P$ and $N \twoheadrightarrow_{\beta\eta} P$ for some $P$.

::: check chk:ulc-confluence
1. List the parallel reducts of $(\lambda x.y)((\lambda z.z)w)$, and find its complete development.
2. Does $\to_\eta$ itself have the diamond property? Look at $\lambda x.f x$.
3. Why does part 2 of @prop:ulc-unique-normal-form not say that a term has exactly one normal form?
:::
