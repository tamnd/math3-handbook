---
title: Weak normalization
---

This section proves that every typed term has a normal form. The proof gives each redex a degree, the size of the type of its function, and contracts a redex of the largest degree. A step can copy redexes and create new ones, but the proof shows that the redexes it creates have smaller degrees. The section ends with the price of normalization: the number of steps can be a tower of exponentials.

The terms in this section and the next are Church-style terms with the arrow as the only type former, typed in a context $\Gamma$. By @thm:stlc-subject-reduction every reduct of a typed term is typed, with the same type, so every subterm of every reduct has a type too.

## Degrees

::: definition def:stlc-degree (Degree)
The degree $\delta(A)$ of a type $A$ is its height as a tree: $\delta(A) = 1$ for an atom, and $\delta(A \to B) = 1 + \max(\delta(A), \delta(B))$. The degree of a redex $(\lambda x{:}A.P) Q$ is the degree $\delta(A \to B)$ of the type $A \to B$ of its function $\lambda x{:}A.P$. The degree of a term is the largest degree of its redexes, and $0$ if it has none.
:::

::: lean def:stlc-degree
:::

So $\delta(o \to o) = 2$ and $\delta((o \to o) \to o \to o) = 3$, and every redex has degree at least $2$. Write $N_A$ for the type $(A \to A) \to A \to A$, $N$ for $N_o$, and $2_A = \lambda f{:}A \to A.\lambda x{:}A.f(f x)$ for the Church numeral $2$ at the type $A$, which has the type $N_A$. The term $2_{o \to o}\,2_o$ applies the function "apply twice" at the type $N_{o \to o}$ to the same function at $N$. Its function has the type $N_{o \to o} = ((o \to o) \to o \to o) \to (o \to o) \to o \to o$, of degree $4$, so its one redex has degree $4$.

The proof needs to know where the redexes of a term come from after a step. Let $M \to_\beta M'$ contract the redex $R = (\lambda x{:}A.P) Q$, where $P$ has the type $B$. A redex of $M'$ is a residual of a redex $R'$ of $M$ if it is what $R'$ becomes, and there are five cases. The redex $R$ itself has no residual. If $R'$ is outside $R$, it has one residual, in the same place. If $R'$ contains $R$, it has one residual, in the same place, with the contractum of $R$ in place of $R$. If $R'$ is inside $P$, it has one residual in $P[x := Q]$, with $Q$ put for $x$ in it. If $R'$ is inside $Q$, it has one residual in each copy of $Q$, one for each free occurrence of $x$ in $P$, so possibly none and possibly many. A residual has the same degree as the redex it comes from. The reason is that a substitution of a term of type $A$ for a variable of type $A$ does not change the type of a subterm (@prop:stlc-substitution).

::: lemma lem:stlc-created (Created redexes) {lean="none: the proof needs the residuals of redexes, which are not yet defined in Lean"}
Let $M \to_\beta M'$ contract the redex $R = (\lambda x{:}A.P) Q$ of degree $\delta(A \to B)$. Every redex of $M'$ that is not a residual of a redex of $M$ has the degree $\delta(A)$ or $\delta(B)$, so its degree is smaller than the degree of $R$.
:::

::: proof
A redex of $M'$ is an application whose function is a $\lambda$. The step changes $M$ only at $R$. So a redex of $M'$ that is not a residual is an application that was not a redex in $M$ and has become one. Its function or the application itself is where the contractum $P[x := Q]$ was put or where a copy of $Q$ was put. There are three ways.

1. $R$ is the function of an application $R\,Q'$ in $M$, and $P$ is an abstraction $\lambda y{:}B_1.P'$. Then $R\,Q'$ becomes the redex $(\lambda y{:}B_1.P'[x := Q])\,Q'$, whose function has the type $B$ of $P$.
2. $R$ is the function of an application $R\,Q'$ in $M$, $P = x$ and $Q$ is an abstraction. Then $R\,Q'$ becomes $Q\,Q'$, whose function $Q$ has the type $A$.
3. $P$ has a subterm $x\,P'$ and $Q$ is an abstraction. Then the copy of $Q$ for this $x$ is the function of the redex $Q\,P'[x := Q]$, and $Q$ has the type $A$.

In the first case the new redex has the degree $\delta(B)$, and in the other two $\delta(A)$. Both are smaller than $\delta(A \to B) = 1 + \max(\delta(A), \delta(B))$.
:::

## The proof

Turing wrote this proof in a note that he did not publish, and Gandy published it in 1980 [@gandy1980turing]. It chooses each step with care.

::: theorem thm:stlc-weak-normalization (Weak normalization)
Every term of the simply typed λ-calculus has a normal form. The strategy that contracts, among the redexes of the largest degree, the one that starts furthest to the right reaches it.
:::

::: proof
Let $M$ be a typed term. To each term assign the pair $(d, n)$, where $d$ is its degree and $n$ is the number of its redexes of degree $d$; a normal term has the pair $(0, 0)$. Let $M$ have the pair $(d, n)$ with $d > 0$, and let $R = (\lambda x{:}A.P) Q$ be the redex of degree $d$ that starts furthest to the right. Every redex inside $R$, in $P$ or in $Q$, starts to the right of the start of $R$, so it has a degree smaller than $d$. Contract $R$, and look at the redexes of degree $d$ in the new term $M'$. By @lem:stlc-created they are residuals of redexes of degree $d$ in $M$, other than $R$, which is gone. None of these is inside $Q$, so each has exactly one residual. So $M'$ has $n - 1$ redexes of degree $d$, and no redex of a larger degree. Its pair is $(d, n - 1)$ if $n > 1$, and a pair $(d', n')$ with $d' < d$ if $n = 1$.

So the pair goes down in the lexicographic order at each step. There is no infinite strictly decreasing sequence of pairs of natural numbers in this order. The first entries can decrease only finitely often, and between two decreases of the first entry the second entry decreases at each step. So the strategy stops after finitely many steps, at a term with the pair $(0, 0)$, which is a normal form of $M$.
:::

::: lean thm:stlc-weak-normalization
:::

The choice of the redex matters. A redex of degree $d$ inside $Q$ would be copied by the step, once for each occurrence of $x$ in $P$, and the count $n$ could go up. Choosing the rightmost redex of the largest degree avoids this, and the proof shows that one step of this strategy removes one redex of the largest degree and creates none of that degree. The proof gives an algorithm.

::: algorithm alg:stlc-normalize (Normalization by degrees) {lean="none: the algorithm needs the degree of each redex and the trace of the pairs, which are not yet defined in Lean"}
Input: a term $M$ with the arrow as the only type former, typed in a context $\Gamma$. Output: the normal form of $M$, with a trace of the pairs $(d, n)$.

1. List the redexes of $M$ from left to right, by the place of their first symbol, each with its degree, computed from the type of its function.
2. If there is none, stop: $M$ is normal.
3. Let $d$ be the largest degree and $n$ the number of redexes of degree $d$. Print $(d, n)$.
4. Contract the last redex of degree $d$ in the list, and go to step 1 with the new term.
:::

`Redexes` lists the redexes with their paths and with their degrees. A path is in the notation of Chapter 1: `b` for the body of a $\lambda$, `f` for the function and `a` for the argument of an application. `Pick` takes the last one of the largest degree, and `WeakNormalize` repeats.

```go file=examples/F7/stlc/normalize.go region=stlc-weak
// Pick chooses the redex that the proof of weak normalization contracts: of
// the redexes of the largest degree, the one that starts furthest to the
// right. No redex of that degree lies inside it.
func Pick(rs []Redex) (Redex, bool) {
    d, _ := Measure(rs)
    for k := len(rs) - 1; k >= 0; k-- {
        if rs[k].Degree == d {
            return rs[k], true
        }
    }
    return Redex{}, false
}

// Step is one line of a trace of WeakNormalize.
type Step struct {
    Term     *Tm
    D, N     int   // the measure of Term
    Contract Redex // the redex contracted next, if Term is not normal
}

// WeakNormalize contracts the redex that Pick chooses until the term is
// normal or limit steps are done.
func WeakNormalize(g Context, m *Tm, limit int) ([]Step, bool) {
    var steps []Step
    for k := 0; ; k++ {
        rs := Redexes(g, m)
        d, n := Measure(rs)
        r, ok := Pick(rs)
        steps = append(steps, Step{Term: m, D: d, N: n, Contract: r})
        if !ok {
            return steps, true
        }
        if k == limit {
            return steps, false
        }
        m = Contract(m, r.Path)
    }
}

```

## A trace

Take the term $2_{o \to o}\,2_o$ of the start of this section, with its one redex of degree $4$. `ExampleWeakNormalize` prints the trace, with the step, the pair $(d, n)$, the redex contracted next, and the term with its types erased. Then it prints the line `true`, which says that the normal form was reached. The rest of its output is shown under the next heading:

```text
0   (4,1)  contract degree 4 at ""  (λf.λx.f(fx))(λf.λx.f(fx))
1   (3,2)  contract degree 3 at "ba"  λx.(λf.λx.f(fx))((λf.λx.f(fx))x)
2   (3,1)  contract degree 3 at "b"  λx.(λf.λx.f(fx))(λx'.x(xx'))
3   (2,2)  contract degree 2 at "bba"  λx.λx'.(λx'.x(xx'))((λx'.x(xx'))x')
4   (2,1)  contract degree 2 at "bb"  λx.λx'.(λx'.x(xx'))(x(xx'))
5   (0,0)  normal  λx.λx'.x(x(x(xx')))
```

The first step contracts the redex of degree $4$ and creates two redexes of degree $3$, by case 3 of @lem:stlc-created. The body $f(f x)$ has two occurrences of $f$ in function places, and the argument is an abstraction. In the term of step 1 both redexes have the function $2_o$, of the type $N$ of degree $3$. The redex at `ba` starts to the right of the one at `b` and lies inside its argument, and the strategy contracts it first. Contracting the one at `b` first would copy the one at `ba` twice. @fig:stlc-degrees shows the term of step 1 as a tree. The pairs go $(4,1)$, $(3,2)$, $(3,1)$, $(2,2)$, $(2,1)$, $(0,0)$, down at each step, and the normal form is $\lambda x.\lambda x'.x(x(x(x x')))$, the numeral $4$ with $x$ as its first bound variable.

::: figure fig:stlc-degrees {fig=f7-stlc-degrees width=1.0}
The term $\lambda x.2_o\,(2_o\,x)$ of step 1 of the trace, as a tree. The two redexes are marked with their degree $3$, at the paths `b` and `ba`. The strategy contracts the redex at `ba`, the one of the largest degree that starts furthest to the right, which lies inside the argument of the other one.
:::

The command `go run ./F7/stlc/cmd/stlc -weak '(λf:N.λx:o->o.f(fx))(λf:o->o.λx:o.f(fx))'` prints this trace. The parser reads `N` as $N_o = (o\to o)\to o\to o$, which is also $A\to A$ for $A = o\to o$, so the first abstraction is $2_{o\to o}$.

## The length of normalization

The proof bounds the number of steps, and the bound is large. A step replaces $(\lambda x.P) Q$ by $P[x := Q]$, which puts a copy of $Q$ at each of at most $|P|$ occurrences of $x$, so a term of size $s \ge 2$ becomes a term of size at most $s^2$. In a round of the strategy, the steps at which the degree stays $d$, the count $n$ goes down by one at each step. So a round that starts at size $s$ has at most $s$ steps and ends at size at most $s^{2^s} \le 2^{2^{2s}}$. A term of degree $d$ needs at most $d - 1$ rounds, since every redex has degree at least $2$. So the number of steps is at most the sum of $d - 1$ sizes, each a double exponential of the one before: a tower of exponentials whose height grows with $d$.

No strategy does much better on some terms. Write $2 \uparrow\uparrow k$ for the tower of $k$ twos, with $2 \uparrow\uparrow 0 = 1$ and $2 \uparrow\uparrow (k + 1) = 2^{2 \uparrow\uparrow k}$. The term $T_k$ is $2\,2 \cdots 2$, with $k$ numerals, with application associated to the left, each at the type that makes the next one fit. The last numeral is $2_o$, and each other one is $2_A$ where $A \to A$ is the type of the numeral after it. Then $T_k$ has the type $N$ and the size $8k - 1$, and by the computation of Chapter 1, where $\overline{m}\,\overline{n}$ reduces to $\overline{n^m}$, its normal form is the numeral of $2 \uparrow\uparrow k$, with $2 \cdot (2 \uparrow\uparrow k) + 3$ nodes. Since each step at most squares the size, $t$ steps reach a size of at most $(8k)^{2^t}$, so every strategy needs
$$ t \ge 2 \uparrow\uparrow (k - 2) - \log_2 \log_2 (8k) $$ {#eq:stlc-tower-lower}
steps to reach the normal form. The function `Twos` of the package builds $T_k$.

`ExampleWeakNormalize` runs the strategy of @alg:stlc-normalize and normal order on $T_1$, $T_2$ and $T_3$. It prints the type, the size, the degree, the steps of each, the size of the normal form and the number that it is the numeral of:

```text
1 (o → o) → o → o 7 0 0 true 0 true 7 2
2 (o → o) → o → o 15 4 5 true 6 true 11 4
3 (o → o) → o → o 23 5 24 true 42 true 35 16
```

The degree of $T_k$ is $k + 2$ for $k \ge 2$. The strategy of the proof takes $5$ and $24$ steps on $T_2$ and $T_3$, and normal order takes $6$ and $42$. The term $T_4$ has the normal form $\overline{65536}$, of $131075$ nodes, which the program does not reach within its memory. The normal form of $T_5$ is the numeral of $2^{65536}$, a number with $19729$ decimal digits. @fig:stlc-tower plots the growth.

::: figure fig:stlc-tower {fig=f7-stlc-tower width=0.9}
The terms $T_k = 2\,2 \cdots 2$ with $k$ numerals, for $k = 1, \dots, 5$. The bars show the number of decimal digits of $2 \uparrow\uparrow k$, the numeral that $T_k$ reduces to, on a logarithmic scale: $1, 1, 2, 5, 19729$. The term grows by $8$ nodes from one $k$ to the next. The labels give the steps of the strategy of the proof and of normal order where the program computed them.
:::

So normalization holds, and it is no guide to the cost of a computation. The term $T_6$ has $47$ nodes, and its normal form, the numeral of $2 \uparrow\uparrow 6 = 2^{2^{65536}}$, has more nodes than there are atoms in the observable universe, about $10^{80}$. The bound of @eq:stlc-tower-lower uses only the size of the normal form, so it holds for every strategy, and for the strong normalization of @sec:stlc-tait as well.

::: check chk:stlc-weak
1. Compute the degrees of the types $o \to o \to o$, $(o \to o) \to o$ and $N_{o \to o}$.
2. In the term $(\lambda x{:}o \to o.x\,y)(\lambda z{:}o.z)$, with $y : o$ in the context, which redex does the step create, and by which case of @lem:stlc-created? What is its degree?
3. Why does the proof of @thm:stlc-weak-normalization not choose the leftmost redex of the largest degree?
:::
