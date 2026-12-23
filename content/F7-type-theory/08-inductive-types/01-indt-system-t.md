---
title: "Gödel's System T"
---

Chapter 2 ended with a calculus that adds the natural numbers and a recursor to the simply typed λ-calculus (@sec:stlc-expressive). Gödel used it in 1958 to interpret arithmetic [@godel1958]. Its recursor is the case of ℕ in the scheme of @sec:indt-recursor, with a motive that does not depend on the number.

::: definition def:indt-system-t (System T)
The types of **System T** are $\mathbb{N}$ and $A \to B$ for types $A$ and $B$. Its terms are the terms of the simply typed λ-calculus in the style of Church, with the constants $0$ and $S$ and a recursor $R_A$ for each type $A$. The new rules are
$$ \frac{}{\Gamma \vdash 0 : \mathbb{N}} \qquad \frac{\Gamma \vdash n : \mathbb{N}}{\Gamma \vdash S\,n : \mathbb{N}} \qquad \frac{\Gamma \vdash a : A \quad \Gamma \vdash g : \mathbb{N} \to A \to A \quad \Gamma \vdash n : \mathbb{N}}{\Gamma \vdash R_A\,a\,g\,n : A} $$
The constants $S$ and $R_A$ are always written with all their arguments. Beside the β-step there are two steps for the recursor:
$$ R_A\,a\,g\,0 \to a, \qquad R_A\,a\,g\,(S\,n) \to g\,n\,(R_A\,a\,g\,n). $$
The numeral $\underline{k}$ is $S(S(\cdots(S\,0)))$ with $k$ symbols $S$.
:::

::: lean def:indt-system-t
:::

The recursor is primitive recursion at every type. On a numeral it unfolds once for each $S$, and the result is $g$ applied as many times (@fig:indt-system-t). The predecessor is $\mathit{pred} = \lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,0\,(\lambda k{:}\mathbb{N}.\lambda r{:}\mathbb{N}.k)\,n$, and addition and multiplication are @exr:indt-add-mul. A recursor at the type $\mathbb{N} \to \mathbb{N}$ defines the Ackermann function, which is not primitive recursive, since the row $m + 1$ is the iteration of the row $m$:
$$ \mathit{ack} = \lambda m{:}\mathbb{N}.R_{\mathbb{N} \to \mathbb{N}}\,(\lambda n{:}\mathbb{N}.S\,n)\,(\lambda k{:}\mathbb{N}.\lambda f{:}\mathbb{N} \to \mathbb{N}.\lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,(f\,\underline{1})\,(\lambda j{:}\mathbb{N}.\lambda r{:}\mathbb{N}.f\,r)\,n)\,m. $$

::: figure fig:indt-system-t {fig=f7-indt-system-t width=1.0}
The recursor of System T on the numeral 3, with free variables $a$ and $g$. Three steps each remove one $S$ from the argument of $R$ and add one $g$, and the fourth replaces $R\,a\,g\,\underline{0}$ by $a$, which gives $g\,\underline{2}\,(g\,\underline{1}\,(g\,\underline{0}\,a))$, as `ExampleNormalize` prints.
:::

The evaluator of `examples/F7/indt` reads these terms, checks their types and reduces them. Its step at the root is the definition of the calculus:

```go file=examples/F7/indt/systemt.go region=indt-system-t
// Contract does the step at the root of m, if m is a redex, and names it.
func Contract(m *Term) (*Term, string, bool) {
    switch {
    case m.Kind == TApp && m.M.Kind == TLam: // (λx:A.b) n → b[x := n]
        return subst(m.M.Name, m.N, m.M.M), "β", true
    case m.Kind == TRec && m.K.Kind == TZero: // R a g 0 → a
        return m.M, "ι", true
    case m.Kind == TRec && m.K.Kind == TSucc: // R a g (S n) → g n (R a g n)
        n := m.K.M
        r := &Term{Kind: TRec, M: m.M, N: m.N, K: n}
        return &Term{Kind: TApp, M: &Term{Kind: TApp, M: m.N, N: n}, N: r}, "ι", true
    }
    return nil, "", false
}
```

`Step` contracts the redex at the root if there is one, and otherwise steps inside, in $R_A\,a\,g\,n$ first in $n$. `ExampleNormalize_counts` gives the type, the value and the steps of each term:

```text
pred 3   : N = 2     3 β   1 ι
ack 2 2  : N = 7    47 β  31 ι
ack 3 1  : N = 13  176 β 117 ι
```

In Lean the recursor $R_A$ is `Nat.rec` with the motive `fun _ => A`, and the kernel computes with it:

```lean
def predT (n : Nat) : Nat := Nat.rec (motive := fun _ => Nat) 0 (fun k _ => k) n
def ackT (m : Nat) : Nat → Nat :=
  Nat.rec (motive := fun _ => Nat → Nat) (fun n => n + 1)
    (fun _ f n => Nat.rec (motive := fun _ => Nat) (f 1) (fun _ r => f r) n) m
example : predT 3 = 2 := rfl
example : ackT 2 2 = 7 := rfl
```

## Normalization

Tait introduced his method of Chapter 2 for this calculus [@tait1967]. The proof needs one new fact, about the recursor, and the rest of the proof of @thm:stlc-tait stays as it is.

::: theorem thm:indt-system-t-sn (Strong normalization of System T) {lean="none: the proof by reducibility for the recursor of System T is long"}
Every typed term of System T is strongly normalizing.
:::

::: proof
Take $\mathrm{Red}_{\mathbb{N}} = \mathrm{SN}$ and $\mathrm{Red}_{A \to B}$ as in @def:stlc-reducible, and call a term neutral if it is not an abstraction, $0$ or $S\,n$. A neutral term applied to an argument makes no new redex, since $R_A$ always has its three arguments, so CR1 to CR3 hold with the proof of @prop:stlc-reducible-sn.

A term $n \in \mathrm{SN}$ has finitely many reducts, by König's lemma, since its tree of reductions is finitely branching with no infinite path. Let $\ell(n)$ be the largest number of symbols $S$ at the head of a reduct of $n$. If $n \to n'$ then $\ell(n') \le \ell(n)$, and $\ell(m) < \ell(S\,m)$.

The new fact is that $R_A\,a\,g\,n \in \mathrm{Red}_A$ for $a \in \mathrm{Red}_A$, $g \in \mathrm{Red}_{\mathbb{N} \to A \to A}$ and $n \in \mathrm{SN}$. Use induction on the pair $(\ell(n), \nu(a) + \nu(g) + \nu(n))$ in the lexicographic order, with $\nu(M)$ the length of the longest reduction of $M$, as in Chapter 2. The term is neutral, so by CR3 it is enough that each one-step reduct is in $\mathrm{Red}_A$. A step inside $a$, $g$ or $n$ keeps them reducible by CR2, does not raise $\ell(n)$ and lowers the sum. If $n = 0$, the step at the root gives $a \in \mathrm{Red}_A$. If $n = S\,m$, it gives $g\,m\,(R_A\,a\,g\,m)$. Here $m \in \mathrm{SN}$ and $\ell(m) < \ell(n)$, so $R_A\,a\,g\,m \in \mathrm{Red}_A$ by the induction hypothesis, and then $g\,m\,(R_A\,a\,g\,m) \in \mathrm{Red}_A$ by the definition of $\mathrm{Red}$ at arrows. This case needs the first component, since $\nu(m) = \nu(S\,m)$.

The proof of @thm:stlc-tait then shows $M[\vec{x} := \vec{N}] \in \mathrm{Red}_A$ for typed $M : A$ and reducible $\vec{N}$, with the new cases $0$, $S\,n$ and $R_A\,a\,g\,n$ given by the fact above and by $0, S\,n \in \mathrm{SN}$ for $n \in \mathrm{SN}$. Then CR1 with $\vec{N} = \vec{x}$ gives the theorem.
:::

The same argument appears as @exr:stlc-tait1967. The proof uses induction on formulas about the sets $\mathrm{Red}_A$, one for each type, and no one induction of first-order arithmetic covers all types. The functions that System T defines match this cost.

::: theorem thm:indt-system-t-pa (Gödel) {lean="none: the statement needs Peano arithmetic and provable totality, which are not defined in Lean"}
A function $f : \mathbb{N}^k \to \mathbb{N}$ is defined by a closed term of System T of type $\mathbb{N} \to \cdots \to \mathbb{N} \to \mathbb{N}$ if and only if it is provably total in Peano arithmetic. That is, there is a $\Sigma_1$ formula $\varphi(\vec{x}, y)$ that defines its graph, such that Peano arithmetic proves $\forall \vec{x}\,\exists y\,\varphi(\vec{x}, y)$.
:::

The theorem is stated without proof [@godel1958; @girard1989]. One direction is Gödel's Dialectica interpretation, which turns a proof of $\forall \vec{x}\,\exists y\,\varphi$ into a term that computes $y$. The other formalizes the normalization of each term separately. The function that evaluates each closed term of type $\mathbb{N} \to \mathbb{N}$ on its own index is total but not defined by a term, by the diagonal argument of @sec:stlc-expressive. So Peano arithmetic does not prove it total. Chapter 6 found the same pattern for System F and second-order arithmetic.
