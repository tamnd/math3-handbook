---
title: A small checker
---

Lean has proof irrelevance built into its kernel. A checker without this rule is not hard to write, and this section describes one. It is the Go package in examples/F11/checker, with about 900 lines and no outside code. It checks a type theory with Π-types, Σ-types, the types $\mathbf{2}$ and $\mathbb{N}$, identity types and one universe. It follows the plan of the kernel in F7: [[bidirectional-type-checking]], and a comparison of types by [[normalization-by-evaluation|normalization by evaluation]].

## The parts

@fig:hlea-checker shows the way of a proof through the program. A term is read from text. The function `Infer` finds the type of a term, and `Check` compares a term with a type that is given. A λ-term and a pair can only be checked, since they do not show their full type. An application and an eliminator can be inferred. When a type is expected and another one is found, both are values, and `Same` compares them.

::: figure fig:hlea-checker {fig=f11-hlea-checker width=0.95}
The parts of the checker. A text becomes a term. `Check` and `Infer` call each other, and `Infer` asks for values when a type depends on a term. `Same` compares two values under fresh variables, and it decides if the answer is yes or an error.
:::

A value is a term whose outermost step cannot go further. The computation rules stand in one function. Each eliminator computes when its main argument is a constructor, and this is the whole list.

```go file=examples/F11/checker/nbe.go region=hlea-reduce
// reduce applies the computation rule of an eliminator whose principal
// argument is a constructor. There is no other rule.
func (g *Globals) reduce(v *Value) *Value {
    i, ok := principal[v.K]
    if !ok {
        return v
    }
    p := v.A[i].v
    switch {
    case v.K == App && p.K == Lam:
        return p.A[0].At(g, v.A[1].v)
    case v.K == Split && p.K == Pair:
        return v.A[1].At(g, p.A[0].v, p.A[1].v)
    case v.K == If && p.K == False:
        return v.A[1].v
    case v.K == If && p.K == True:
        return v.A[2].v
    case v.K == Ind && p.K == Zero:
        return v.A[1].v
    case v.K == Ind && p.K == Succ:
        n := p.A[0].v
        r := g.reduce(&Value{K: Ind, A: []Clo{v.A[0], v.A[1], v.A[2], now(n)}})
        return v.A[2].At(g, n, r)
    case v.K == J && p.K == Refl:
        return v.A[1].v
    }
    return v
}
```

The last case is the rule for path induction: $\mathrm{J}$ computes on $\mathrm{refl}$ and on nothing else. If the path is a variable, the term is stuck, and it stays in the value. `Same` applies the η-rule for functions, and it has no η-rule for pairs and no rule for proofs of equalities. So two paths of one type are equal for the checker only if they compute to the same value.

The rule for path induction is the based one of @thm:mltt-based-induction. For $q : a = b$ in $A$ the motive $C(z, r)$ may use a free end $z$ and a path $r : a = z$.

```go file=examples/F11/checker/check.go region=hlea-path
// path checks J(z r. C, c, q) for q : Id A a b by based path induction.
// The end z and the path r are variables in the motive C.
func (c *Checker) path(t *Term, id, q *Value) (*Value, error) {
    A, a, b := id.A[0], id.A[1], id.A[2]
    c.log("path     %s : %s", c.show(q), c.show(id))
    z := variable(len(c.env))
    free := &Value{K: Id, A: []Clo{A, a, now(z)}}
    err := c.under(t.A[0].Names, func() error {
        if err := c.IsType(t.A[0].T); err != nil {
            return fmt.Errorf("motive: %w", err)
        }
        c.log("motive   %s for %s : %s and %s : %s", c.show(c.eval(t.A[0].T)),
            c.names[len(c.names)-2], c.show(A.v), c.names[len(c.names)-1], c.show(free))
        return nil
    }, A.v, free)
    if err != nil {
        return nil, err
    }
    goal := c.at(t, 0, a.v, &Value{K: Refl, A: []Clo{a}})
    c.log("case     %s", c.show(goal))
    if err := c.Check(t.A[1].T, goal); err != nil {
        return nil, err
    }
    res := c.at(t, 0, b.v, q)
    c.log("result   %s", c.show(res))
    return res, nil
}
```

The universe $\mathcal{U}$ is a type, and it is not an element of itself. With $\mathcal{U} : \mathcal{U}$ every type would have an element, by the paradox of Girard, which F7 treats in its chapter on universes. There is no second universe above it, so the checker has no family into $\mathcal{U}$ that takes $\mathcal{U}$ as a value. There is no general recursion. That evaluation ends on each well-typed term is the normalization theorem of this theory, which the program uses and does not prove. The program implements the rules of a known theory, and it does not prove anything about this theory.

## Twelve proofs

The file proofs.go holds twelve proofs of Chapters 1 to 3, and the test checks each of them. Here $\mathrm{refl}$ is written `refl a`, and `J(z q. C, c, p)` is path induction on `p`.

| Name | Statement | In this book |
| --- | --- | --- |
| `sym`, `conc` | inverse and concatenation | @def:pths-concatenation |
| `ap`, `transport` | maps and families on paths | Chapter 2 |
| `based` | based path induction | @thm:mltt-based-induction |
| `right-unit`, `left-unit`, `assoc` | laws of concatenation | Chapter 2 |
| `sigma-eta` | each element of a Σ-type is a pair | @prop:mltt-sigma-eta |
| `false-true` | $0_{\mathbf{2}} = 1_{\mathbf{2}}$ gives an element of each type | @prop:mltt-true-false |
| `zero-add` | $0 + n = n$ | @ex:mltt-zero-plus |
| `singleton` | singletons are contractible | @prop:eqvt-singleton |

The proof of `right-unit` is `refl p`, and the proof of `left-unit` needs path induction. This is the choice of Chapter 2, where concatenation uses induction on the second path. For the opposite choice the two would change places.

::: example ex:hlea-symmetry (Symmetry, step by step)
The proof of symmetry is the term `λA x y p. J(z q. Id A z x, refl x, p)` against the type of `sym`. After the four variables the checker must check the term $\mathrm{J}$ against `Id A y x`. The program writes a log of the steps of path induction:

```text
path     p : Id A x y
motive   Id A z x for z : A and q : Id A x z
case     Id A x x
refl x : Id A x x
result   Id A y x
```

The first line is the type of the path. The second line shows the motive with its two variables. In the third line $z$ becomes $x$, and the case to prove is $x = x$. The fourth line accepts $\mathrm{refl}_x$ for it. In the last line $z$ becomes the end $y$. This is the expected type, so the proof is accepted.
:::

## Six terms that fail

The same file holds six wrong terms, and the test compares each message with the expected one.

- `wrong-end` uses the motive $x = z$ in the proof of symmetry. The result is $x = y$, and the message is `Id A x y is not Id A y x`.
- `left-unit-refl` claims the left unit law by $\mathrm{refl}$. The two sides are not the same value, since the induction is stuck on the variable $p$.
- `sigma-eta-refl` claims that $z$ is a pair by $\mathrm{refl}$. This holds in Lean, and here it is only a path.
- `funext-refl` claims function extensionality by $\mathrm{refl}$.
- `universe` uses the universe as an element of itself.
- `K` is the interesting one. It claims $p = \mathrm{refl}_a$ for each loop $p : a = a$, with the motive $q = \mathrm{refl}_a$. The checker answers:

```text
motive: refl a has no type Id A a z
```

In the motive the path $q$ has the type $a = z$ with a free end $z$, so $q = \mathrm{refl}_a$ is not a type. This is the step that we could not make in @sec:hlea-opening. In Lean the claim holds by `rfl`.

Be careful with the meaning of this answer. The checker rejects one term, and this does not show that no other term proves [[axiom-k|axiom K]]. That no term proves it is a theorem on all proofs, and it needs a model. The groupoid model of Hofmann and Streicher gives it (@thm:idty-hofmann-streicher).

::: check chk:hlea-checker

1. Which kinds of terms can `Check` handle that `Infer` refuses?
2. Why is `refl p` a proof of $p \bullet \mathrm{refl} = p$ in this checker?
3. What would you add to `Same` to give the checker the proof irrelevance of Lean for identity types, and which information does `Same` then need? What would happen to `K`?
:::
