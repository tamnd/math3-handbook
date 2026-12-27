---
title: Computing
---

Some proofs of this chapter are programs: those of @lem:focl-inversion, @lem:focl-reduction and @thm:focl-cut-elimination, and the step from 1 to 2 in @thm:focl-herbrand. This section writes down two programs: the elimination of cuts, and the search for the terms of Herbrand. The code is in the packages `cutelim` and `herbrand`.

## Derivations as data

A formula in the program is always in negation normal form, and `Not` is the operation of @def:focl-negation-normal-form. A bound variable is stored as a number, the count of quantifiers between it and its own quantifier. So two formulas that differ only in bound names are the same value. A sequent is a sorted list without copies. A derivation is a tree:

```go file=examples/F13/cutelim/derivation.go region=derivation
// A Rule is one of the six rules of the calculus.
type Rule int

// The six rules.
const (
    Ax Rule = iota
    AndR
    OrR
    AllR
    ExR
    Cut
)

// A Derivation is a tree. Seq is its last sequent and Rule its last rule. Main is the main formula of the rule, or
// the cut formula. Side is the part that OrR uses, Term the term of ExR, and Var the eigenvariable of AllR.
type Derivation struct {
    Rule Rule
    Seq  Sequent
    Main *Formula
    Side *Formula
    Term Term
    Var  string
    Prem []*Derivation
}
```

The function `Check` goes through the tree and tests each step against @def:focl-calculus. For a rule with the main formula $A$ and the minor formula $M$, the conclusion $\Gamma$ is given, and the premise may be $\Gamma, M$ with $A$ or without it. For $\forall$ it tests that the eigenvariable is not free in the conclusion. For an axiom it uses @lem:focl-axioms. In the tests each result of the programs below goes through `Check`.

## Removing the cuts

::: algorithm alg:focl-eliminate (Elimination of cuts) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Input: a derivation of $\Gamma$. Output: a derivation of $\Gamma$ without cuts.

1. Let $r$ be the largest rank of a cut formula. If there is no cut, return the derivation.
2. Go through the derivation from the axioms down. At each cut on a formula $C$ of rank $r$, replace the two derivations of the premises by one of the conclusion. If $C$ is a disjunction or begins with $\exists$, exchange $C$ and $\neg C$. Then go up in the derivation of $\Gamma, \neg C$ as in the proof of @lem:focl-reduction.
3. Go to step 1.
:::

The proof of @lem:focl-reduction shows that step 2 ends and gives only cuts of rank less than $r$. So $r$ goes down, and the algorithm ends. If the input has height $d$ and cut rank $\rho$, the output has height at most $2_\rho(d)$. Here is the reduction. `Weaken` and `Invert` are parts 1, 3 and 4 of @lem:focl-inversion, and `avoid` changes an eigenvariable:

```go file=examples/F13/cutelim/eliminate.go region=reduce
// Reduce takes derivations of s, c and of s, Not(c), and derives s. It makes only cuts of a rank below the rank of c,
// and the height of the result is at most the sum of the two heights (Lemma lem:focl-reduction).
func Reduce(d, e *Derivation, c *Formula, s Sequent) *Derivation {
    if Axiom(s) {
        return AxOf(s)
    }
    if c.Op == Or || c.Op == Ex {
        return Reduce(e, d, Not(c), s)
    }
    nc := Not(c)
    if c.Rank() == 0 && e.Rule == Ax {
        if d.Rule == Ax {
            return AxOf(s)
        }
        d, e, c, nc = e, d, nc, c
    }
    e = avoid(e, s)
    if e.Rule != Cut && e.Main.Eq(nc) {
        // The last step of e makes nc from a part b of nc. First the cut on c goes up to its premise.
        b := e.minors()[0]
        up := Reduce(Weaken(d, s.Plus(b, c)), Weaken(e.Prem[0], s.Plus(b, nc)), c, s.Plus(b))
        return CutOf(s, Not(b), Invert(d, c, Not(b), e.Term, s.Plus(Not(b))), up)
    }
    f := *e
    f.Seq, f.Prem = s, nil
    for i, m := range e.minors() {
        t := s.Plus(m)
        f.Prem = append(f.Prem, Reduce(Weaken(d, t.Plus(c)), Weaken(e.Prem[i], t.Plus(nc)), c, t))
    }
    return &f
}
```

The first test is not in the proof; it saves work when the conclusion is an axiom. The case in the middle, where the last step of `e` makes $\neg C$, is case 3 of the proof. There `up` has the old cut one step higher, and `CutOf` makes the new cut on the smaller formula. The other two functions go through the ranks:

```go file=examples/F13/cutelim/eliminate.go region=eliminate
// Lower removes the cuts of rank r from a derivation whose cuts all have a rank of at most r. A height h becomes at
// most 2 to the power h (Theorem thm:focl-cut-elimination).
func Lower(d *Derivation, r int) *Derivation {
    e := *d
    e.Prem = nil
    for _, p := range d.Prem {
        e.Prem = append(e.Prem, Lower(p, r))
    }
    if d.Rule == Cut && d.Main.Rank() == r {
        return Reduce(e.Prem[0], e.Prem[1], d.Main, d.Seq)
    }
    return &e
}

// Eliminate removes all cuts, the ones of the largest rank first.
func Eliminate(d *Derivation) *Derivation {
    for r := d.CutRank() - 1; r >= 0; r-- {
        d = Lower(d, r)
    }
    return d
}
```

The tests compare the heights with the bounds $a + b$ and $2^d$ on random derivations, and they make the table of @sec:focl-lower-bound. The time depends on the size of the derivations in between. For $k = 3$ there are at most 901 sequents at the end of a level.

## Searching for terms

::: algorithm alg:focl-herbrand (Search for a Herbrand disjunction) {lean="none: a search that may not end is not a Lean function without a bound"}
Input: a finite set $\Gamma$ of sentences $\exists \vec x \, A$ with $A$ free of quantifiers, and a bound $N$ for the depth. A universal axiom $\forall \vec y \, B$ is put into $\Gamma$ as $\exists \vec y \, \neg B$. Output: a list of closed instances that are valid together and from which none can be left out, or the answer that depth $N$ is not enough.

1. For $k = 0, 1, \dots, N$ do steps 2 to 4.
2. List the closed terms of depth at most $k$. A constant has depth $0$.
3. Take all instances of the matrices in $\Gamma$ with these terms, and test by @lem:focl-quantifier-free whether they are valid together. If not, go on with the next $k$.
4. Leave out one instance after the other, if the rest is still valid. Return what remains.
5. Return that depth $N$ is not enough.
:::

By @thm:focl-herbrand the search finds a list for some $N$ if $\Gamma$ is derivable.

```go file=examples/F13/herbrand/herbrand.go region=search
// Search tries the terms of depth 0, 1, ..., limit. It returns a list of instances that is valid together and from
// which no member can be left out. It returns nil when it finds none; then the problem may still have a solution
// with deeper terms.
func Search(p Problem, limit int) []*cutelim.Formula {
    for depth := 0; depth <= limit; depth++ {
        ts := Terms(p.Funcs, depth)
        var s cutelim.Sequent
        for _, f := range p.Gamma {
            s = s.Plus(Instances(f, ts)...)
        }
        if !cutelim.ValidQF(s) {
            continue
        }
        for _, f := range slices.Clone(s) {
            if r := s.Minus(f); cutelim.ValidQF(r) {
                s = r
            }
        }
        return s
    }
    return nil
}
```

For a sentence with more quantifiers one takes the Herbrand normal form first. For the drinker the search gives the terms $c$ and $f(c)$, and for the opening question the two pairs of @sec:focl-opening. For $G_0, \dots, G_3$ of @sec:focl-lower-bound a test takes $1$, $2$, $4$ and $16$ instances of $\mathrm{Hyp}_1$ and the instances of the other two formulas that belong to them. They are valid together, and they are not when one instance of $\mathrm{Hyp}_1$ is missing.

A list from which nothing can be left out need not be a shortest one. The function `Fewest` tries all lists with one member, then those with two, and so on. @exr:focl-fewest uses it.

::: check chk:focl-computing
1. Where does `Reduce` use that the sequents are sets?
2. The search for $\exists x \, P(x)$ with the constant $c$ and the symbol $f$ never finds a list. Why can the program not report this after a finite time by the method above?
3. Which statement of the chapter guarantees that `Eliminate` ends?
:::
