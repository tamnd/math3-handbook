---
title: "Girard's theorem"
---

This section proves that every typed term lies in the interpretation of its type, and deduces strong normalization. The proof follows step 2 to step 4 of @sec:stlc-tait, with one case for each rule of $\forall$.

## Adequacy

The case of ${\to}\mathrm{I}$ needs the lemma on abstractions of Chapter 2 for candidates.

::: lemma lem:girsn-abstraction (Abstractions in an arrow)
Let $R$ and $S$ be candidates. If $P[x := N] \in S$ for every $N \in R$, then $\lambda x.P \in R \to S$.
:::

::: proof
The proof of @lem:stlc-abstraction uses only CR1, CR2 and CR3 for $\mathrm{Red}_A$ and $\mathrm{Red}_B$, and @lem:stlc-subst-step. With $R$ and $S$ in their places it proves the lemma.
:::

::: lean lem:girsn-abstraction
:::

As in @thm:stlc-tait, the statement puts terms for all the free variables at once, with the simultaneous substitution $M[\vec{x} := \vec{N}]$ of @sec:stlc-tait and its property @eq:stlc-simultaneous.

::: theorem thm:girsn-adequacy (Adequacy)
Let $x_1 : A_1, \dots, x_n : A_n \vdash M : B$ in System F in the style of Curry. Let $\rho$ be a valuation, and let $N_i \in [\![A_i]\!]\rho$ for $i = 1, \dots, n$. Then $M[x_1 := N_1, \dots, x_n := N_n] \in [\![B]\!]\rho$.
:::

::: proof
By induction on the derivation, for all valuations $\rho$ and all lists $\vec{N}$ at once. Let $\Gamma = x_1 : A_1, \dots, x_n : A_n$.

If the last rule is var, then $M = x_i$ and $B = A_i$, and $M[\vec{x} := \vec{N}] = N_i \in [\![A_i]\!]\rho$.

If the last rule is ${\to}\mathrm{E}$, then $M = P Q$ with $\Gamma \vdash P : C \to B$ and $\Gamma \vdash Q : C$. The induction hypothesis gives $P[\vec{x} := \vec{N}] \in [\![C]\!]\rho \to [\![B]\!]\rho$ and $Q[\vec{x} := \vec{N}] \in [\![C]\!]\rho$, so their application $M[\vec{x} := \vec{N}]$ is in $[\![B]\!]\rho$.

If the last rule is ${\to}\mathrm{I}$, then $M = \lambda y.P$ and $B = C \to D$ with $\Gamma, y : C \vdash P : D$, where $y$ is renamed to differ from each $x_i$ and to be free in no $N_i$. For each $N \in [\![C]\!]\rho$, @eq:stlc-simultaneous and the induction hypothesis with the list $\vec{N}, N$ give $P[\vec{x} := \vec{N}][y := N] \in [\![D]\!]\rho$. The sets $[\![C]\!]\rho$ and $[\![D]\!]\rho$ are candidates by @thm:girsn-candidates, so @lem:girsn-abstraction gives $M[\vec{x} := \vec{N}] = \lambda y.P[\vec{x} := \vec{N}] \in [\![C \to D]\!]\rho$.

If the last rule is ${\forall}\mathrm{I}$, then $B = \forall X.A$ with $\Gamma \vdash M : A$ and $X \notin \operatorname{FTV}(\Gamma)$. Let $R$ be a candidate. The valuations $\rho$ and $\rho[X \mapsto R]$ agree on the free variables of each $A_i$, so $N_i \in [\![A_i]\!]\rho[X \mapsto R]$ by @prop:girsn-substitution. The induction hypothesis, with the valuation $\rho[X \mapsto R]$, gives $M[\vec{x} := \vec{N}] \in [\![A]\!]\rho[X \mapsto R]$. This holds for every $R$, so $M[\vec{x} := \vec{N}]$ is in the intersection $[\![\forall X.A]\!]\rho$.

If the last rule is ${\forall}\mathrm{E}$, then $B = A[X := C]$ with $\Gamma \vdash M : \forall X.A$. The induction hypothesis gives $M[\vec{x} := \vec{N}] \in [\![\forall X.A]\!]\rho$. The set $[\![C]\!]\rho$ is a candidate by @thm:girsn-candidates, so it is one of the $R$ of the intersection, and $M[\vec{x} := \vec{N}] \in [\![A]\!]\rho[X \mapsto [\![C]\!]\rho] = [\![A[X := C]]\!]\rho$ by @prop:girsn-substitution.
:::

::: lean thm:girsn-adequacy
:::

The case of ${\forall}\mathrm{E}$ is where impredicativity enters. The candidate $[\![C]\!]\rho$ may be the interpretation of a type larger than $\forall X.A$, even of $\forall X.A$ itself, and the intersection covers it because it ranges over all candidates. Tait's clause @eq:girsn-tait-forall failed at exactly this point.

@fig:girsn-adequacy follows the induction on a derivation of $\vdash \lambda x.x : \mathrm{Nat} \to \mathrm{Nat}$, whose last rule takes $C = \mathrm{Nat}$.

::: figure fig:girsn-adequacy {fig=f7-girsn-adequacy width=1.0}
Adequacy on a derivation of $\vdash \lambda x.x : \mathrm{Nat} \to \mathrm{Nat}$, one row for each judgement, with its rule and the fact that @thm:girsn-adequacy proves for it. The first two rows are under $\rho[X \mapsto R]$ for a candidate $R$. The marked last row uses the intersection over all $R$ at the candidate $R = [\![\mathrm{Nat}]\!]\rho$, which is itself an intersection over all candidates.
:::

## Strong normalization

::: theorem thm:girsn-girard (Girard's normalization theorem)
Every term that is typable in System F, in the style of Church or of Curry, is strongly normalizing.
:::

::: proof
Let $x_1 : A_1, \dots, x_n : A_n \vdash M : B$ in the style of Curry. Let $\rho$ send every type variable to SN, a candidate by @prop:girsn-sn-candidate. Each $[\![A_i]\!]\rho$ is a candidate by @thm:girsn-candidates, so it contains the variable $x_i$. @thm:girsn-adequacy with $N_i = x_i$ gives $M \in [\![B]\!]\rho$, and $[\![B]\!]\rho \subseteq \mathrm{SN}$ by CR1. A derivation in the style of Church erases to a derivation of the erased term in the style of Curry. So a term $M$ of the style of Church has $|M| \in \mathrm{SN}$, and $M$ is strongly normalizing by @lem:girsn-erasure.
:::

::: lean thm:girsn-girard
:::

This is **Girard's normalization theorem**. With @thm:sysf-church-rosser, each typed term has exactly one normal form, and every reduction reaches it. So the closed terms of $\mathrm{Bool}$ reduce to $\mathrm{true}$ or to $\mathrm{false}$, as @sec:sysf-encodings announced, and two typed terms are β-equal exactly when their normal forms are equal, which a program can decide.

## Longest reductions

The theorem says that $\nu(M)$ is defined for each typed term, and gives no bound on it. The type $\mathrm{Nat}$ of @sec:sysf-encodings shows how large $\nu$ is. The erased numeral $\overline{m}$ applied to $\overline{n}$ is the numeral of $n^m$ for $m \ge 1$, by $m$ iterations of the multiplication by $n$. `Longest` computes $\nu$ by recursion on the reducts, with a memo table, so a term that many reductions reach is searched once:

```go file=examples/F7/girsn/nu.go region=girsn-longest
// Longest computes ν(M) = 0 for a normal M, and ν(M) = 1 + max ν(M') over the
// one-step reducts M' of M. The memo table keeps ν of each term met, so a term
// that many reductions reach is searched once. Terms keeps the size of the table.
type Longest struct {
    memo   map[string]int
    active map[string]bool
    Limit  int // the largest number of terms to search
}

func NewLongest(limit int) *Longest {
    return &Longest{memo: map[string]int{}, active: map[string]bool{}, Limit: limit}
}

// Nu gives ν(m), or an error if a reduction of m comes back to a term on
// the current path, so that m is not strongly normalizing, or if the search
// meets more than Limit terms.
func (l *Longest) Nu(m *ulc.Term) (int, error) {
    k := ulc.Key(m)
    if v, ok := l.memo[k]; ok {
        return v, nil
    }
    if l.active[k] {
        return 0, fmt.Errorf("a cycle at %s", ulc.Show(m))
    }
    if len(l.memo)+len(l.active) >= l.Limit {
        return 0, fmt.Errorf("more than %d terms", l.Limit)
    }
    l.active[k] = true
    v := 0
    for _, n := range ulc.Reducts(m, false) {
        w, err := l.Nu(n)
        if err != nil {
            return 0, err
        }
        v = max(v, w+1)
    }
    delete(l.active, k)
    l.memo[k] = v
    return v, nil
}
```

`ExampleLongest` gives $\nu$ of the erased $\overline{m}\,\overline{n}$, the steps of normal order, and the number of terms in the memo table:

| $m$ | $n$ | value $n^m$ | $\nu$ | normal order | terms |
|---|---|---|---|---|---|
| 1 | 0 to 3 | $n$ | 2 | 2 | 3 |
| 2 | 0 | 0 | 3 | 2 | 4 |
| 2 | 1 | 1 | 4 | 4 | 6 |
| 2 | 2 | 4 | 6 | 6 | 12 |
| 2 | 3 | 9 | 8 | 8 | 30 |
| 3 | 0 | 0 | 4 | 2 | 5 |
| 3 | 1 | 1 | 6 | 6 | 13 |
| 3 | 2 | 8 | 14 | 14 | 412 |

In the table, for $n \ge 1$, normal order finds a longest reduction. For $n = 0$ and $m \ge 2$ it does not: $\overline{0}$ discards its first argument, and normal order discards the redexes inside it before it contracts them. The number of terms grows faster than $\nu$ (@fig:girsn-longest). The command `girsn -nu` with the term $\overline{3}\,\overline{3}$ and a limit of $300000$ gives $\nu = 26$ after it searches $175646$ terms, which takes some minutes.

::: figure fig:girsn-longest {fig=f7-girsn-longest width=1.0}
The table plotted, with the row $\overline{3}\,\overline{3}$ added. Left, $\nu(\overline{m}\,\overline{n})$ against $n$ for $m = 1, 2, 3$. Right, the number of terms in the reduction graph, on a logarithmic scale. For $m = 3$, from $n = 2$ to $n = 3$, the count goes from $412$ to $175646$ while $\nu$ goes from $14$ to $26$.
:::
