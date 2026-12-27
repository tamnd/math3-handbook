---
title: Computing
---

Two procedures of this chapter are short programs. The first one classifies an induction formula. The second one reads witnesses from a proof.

## The class of a formula

To see how strong an induction is, one counts the quantifiers of its formula in prenex form. The program finds the count without the prenex form. For each formula $A$ it computes two numbers: a level $s$ such that $A$ is $\Sigma_s$, and a level $p$ such that $A$ is $\Pi_p$.

::: algorithm alg:frag-classify (Class of a formula) {lean="none: the program in examples/F13/fragments checks it by tests"}
Input: a formula $A$ of arithmetic. Output: numbers $s$, $p$ and $c$ such that $A$ is $\Sigma_s$ and $\Pi_p$ in each theory that contains $\mathsf{B}\Sigma_c$, or in $\mathsf{I}\Sigma_0$ if $c = 0$.

1. An atomic formula has $s = p = c = 0$.
2. For $\neg A$ exchange $s$ and $p$. For $A \wedge B$ and $A \vee B$ take the larger number of each kind. Read $A \rightarrow B$ as $\neg A \vee B$.
3. For $\exists x \, A$ take $s' = \max(1, s)$ and $p' = s' + 1$. For $\forall x \, A$ take $p' = \max(1, p)$ and $s' = p' + 1$.
4. A quantifier with a bound does not change $s$ and $p$. For $\exists x < t$ with $0 < p \le s$ take $c' = \max(c, p)$. For $\forall x < t$ with $0 < s \le p$ take $c' = \max(c, s)$. In all other cases $c$ stays.
:::

Each step is one of the facts of @sec:frag-principles, and step 4 is @lem:frag-bounded. The program follows the form of the formula.

```go file=examples/F13/fragments/classify.go region=classify
// Classify finds a class by the form of the formula.
func Classify(f *Formula) Class {
    if f.Op == Atom {
        return Class{}
    }
    a := Classify(f.P[0])
    switch f.Op {
    case Not:
        return Class{a.P, a.S, a.C}
    case Imp: // not A, or B
        return join(Class{a.P, a.S, a.C}, Classify(f.P[1]))
    case And, Or:
        return join(a, Classify(f.P[1]))
    case Ex:
        s := max(1, a.S)
        return Class{s, s + 1, a.C}
    case All:
        p := max(1, a.P)
        return Class{p + 1, p, a.C}
    case ExTo: // free for Sigma, collection for Pi
        if 0 < a.P && a.P <= a.S {
            a.C = max(a.C, a.P)
        }
    case AllTo:
        if 0 < a.S && a.S <= a.P {
            a.C = max(a.C, a.S)
        }
    }
    return a
}

func join(a, b Class) Class {
    return Class{max(a.S, b.S), max(a.P, b.P), max(a.C, b.C)}
}
```

For @eq:frag-ackermann-exists the program answers $\Pi_2$. For $\exists y \, P \wedge \forall z \, Q$ it answers $s = p = 2$: the formula is $\Sigma_2$ and also $\Pi_2$. The test compares the program with a table of 20 formulas that we classified by hand.

The answer is an upper bound. The formula $\exists y \, \forall z \; y = y$ gets the class $\Sigma_2$, although it is true and so equivalent to $0 = 0$. No program finds the best class. $\mathsf{PA}$ decides each bounded sentence. So a sentence is equivalent in $\mathsf{PA}$ to a bounded one if and only if $\mathsf{PA}$ proves or refutes it. Suppose that a program could test this for the $\Pi_1$ sentences "program $e$ does not halt on $e$". If the answer is no, then $e$ does not halt, since $\mathsf{PA}$ would see a run that ends. If it is yes, search for the proof. This would decide the halting problem.

## Witnesses from a proof

The second program works with derivations whose formulas are in the set $\Phi$ of @eq:frag-simple-class, and each matrix is one literal. It has five rules: a leaf without quantifiers, the rules for $\exists$ and $\forall$, the cut and the induction. Here is the derivation of @ex:frag-witness-power for it.

```go file=examples/F13/fragments/proofs.go region=power
// Power is the derivation of "there is a w with P(x, w)" in the text. The
// end of start is the sequent of line 6, and that of chain the one of line 4.
func Power(x *Term) *Proof {
    y, v := V("y"), V("v")
    some := func(x *Term) Line { return exists("w", atom("P", x, V("w"))) }
    step := Fact(atom("P", y, v).Not(), atom("P", Fn("S", y), Fn("+", v, v)))
    step = Exists(step, some(Fn("S", y)), Fn("+", v, v))
    step = Forall(step, some(y).Not(), "v")
    chain := Induct(step, some(y), "y", x)
    start := Exists(Fact(atom("P", N(0), N(1))), some(N(0)), N(1))
    return CutOn(start, chain, some(N(0)))
}
```

The function `find` is the proof of @lem:frag-witnessing, one case for each rule.

```go file=examples/F13/fragments/witness.go region=find
// find follows the cases in the proof of the witnessing lemma.
func (p *Proof) find(e Env, in Values, steps *int) Values {
    *steps--
    must(*steps >= 0, "too many steps")
    key, not := p.F.String(), p.F.Not().String()
    switch p.Rule {
    case ExR:
        out := p.P[0].find(e, in, steps)
        if n, twice := out[key]; !twice || !p.F.TrueAt(e, n) {
            out = set(out, key, p.T.val(e))
        }
        return out
    case AllR:
        return p.P[0].find(set(e, p.X, in[key]), in, steps)
    case Cut:
        out := p.P[0].find(e, in, steps)
        if found(p.End, e, out) {
            return out
        }
        return p.P[1].find(e, set(in, not, out[key]), steps)
    case Ind:
        v := in[p.F.Put(p.X, N(0)).Not().String()] // h(0, v) = v
        next := p.F.Put(p.X, Fn("S", V(p.X))).String()
        for y := range p.T.val(e) {
            out := p.P[0].find(set(e, p.X, y), set(in, not, v), steps)
            if found(p.End, e, out) {
                return out
            }
            v = out[next] // h(S(y), v) = g(y, h(y, v))
        }
        return Values{p.F.Put(p.X, p.T).String(): v}
    }
    return Values{} // a leaf has no quantifiers
}
```

In the case `Cut`, the program first looks at the side formulas of the first premise. Only if none of them has a witness does it give the number for the cut formula to the second premise. In the case `Ind` the loop computes $h(0, v), h(1, v), \dots$ and stops early if a side formula gets a witness. The values for $2^x$ are right for all $x \le 60$. For $x = 5$ the loop goes through the numbers of @ex:frag-witness-power.

What does the program check, and what does it believe? The functions that build a derivation check the form of each rule: the instance in the premise, the two sides of a cut, the class of an induction formula. They check that the variable of $\forall$ and of an induction is not free in the other formulas, and that a term is not caught by a quantifier. For each of these conditions a test has a wrong derivation, and the program refuses it. But a leaf is only tested, for all values of its variables up to 7. That $\mathsf{PRA}$ proves it is for the user to show. A run stops with an error after a given number of steps, or if a number is above $2^{60}$.

The running time tells how the proof was made. A loop runs $x$ times, and a loop in a loop comes from an induction above another one. By @prop:ptot-primitive-recursive each such program is below some $F_k$. No derivation in this format gives the function of Ackermann, and we know this without looking at the derivation.

::: check chk:frag-computing

1. Which numbers $s$, $p$, $c$ does @alg:frag-classify give for $\forall x < t \; \exists y \, \forall z \, B$ with $B$ atomic?
2. The leaf $\neg P(y, v), P(S(y), v + v)$ passes the test up to 7. Why is this not yet a proof?
3. What would go wrong if `Induct` did not check that the variable $y$ is not free in the side formulas?
:::
