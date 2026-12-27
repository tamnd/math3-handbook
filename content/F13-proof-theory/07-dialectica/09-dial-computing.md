---
title: A program that reads proofs
---

The proof of @thm:dial-soundness is a table with one line for each rule. A program can work through this table. We give it the first proof of @sec:dial-opening. Then we use the same term for a question about sequences.

## The algorithm

::: algorithm alg:dial-extract (Extraction) {lean="none: the program in examples/F13/extract checks it by tests"}
Input: a derivation $d$ of $A$ in $\mathsf{HA}^\omega$ without the rule for equality. Its leaves are assumptions, formulas without quantifiers that $\mathsf{T}$ proves, and formulas $P \vee \neg P$ with $P$ without quantifiers. Output: the terms $t$ with $\mathsf{T} \vdash A_D(t, x)$. Two procedures call each other.

1. $\mathrm{Witnesses}(d)$ goes from the last rule of $d$ to its premises. It gives the witness $t(\vec{u})$ of the conclusion, as in the proof of @thm:dial-soundness.
2. $\mathrm{Challenges}(d, y)$ takes a challenge $y$ to the conclusion of $d$ and gives for each open assumption $A_i$ the challenge $s_i(\vec{u}, y)$.
3. If two premises send challenges to the same assumption, $\mathrm{Challenges}$ joins them with the term of @lem:dial-contraction.
4. For $\rightarrow$-introduction, $\mathrm{Witnesses}$ asks $\mathrm{Challenges}$ for the term $X$. For $\rightarrow$-elimination, $\mathrm{Challenges}$ asks $\mathrm{Witnesses}$ for the terms $a$ and $X$.
:::

Both procedures end, since each call goes to a smaller derivation, and each line repeats a case of the proof. In Go the first procedure is a switch over the rules.

```go file=examples/F13/extract/extract.go region=witnesses
// Witnesses gives the witnesses of the conclusion of d. The context has the
// witnesses of the open assumptions.
func Witnesses(d *Deriv, c Context) []*Term {
    switch d.Rule {
    case Hyp:
        return c[d.L].W
    case AndI:
        return slices.Concat(Witnesses(d.P[0], c), Witnesses(d.P[1], c))
    case ImpI: // V = \v. t(v) and X = \v \y. p(v, y)
        wit, _ := Types(d.End.A)
        _, chal := Types(d.End.B)
        v, y := vars("v", wit), vars("y", chal)
        in := c.with(d.L, d.End.A, v)
        p := attack(d.P[0], in, y, d.L)
        return slices.Concat(lams(v, Witnesses(d.P[0], in)), lams(slices.Concat(v, y), p))
    case ImpE: // V a
        wit, _ := Types(d.End)
        return each(Witnesses(d.P[0], c)[:len(wit)], Witnesses(d.P[1], c)...)
    case AllI:
        return lams([]*Term{d.X}, Witnesses(d.P[0], c))
    case AllE:
        return each(Witnesses(d.P[0], c), d.T)
    case Ind: // U(0) = a and U(x + 1) = g(x, U(x))
        in, v := inductionStep(d, c)
        wit, _ := Types(d.End)
        return recursion(wit, Witnesses(d.P[0], c), d.X, v, Witnesses(d.P[1], in), d.T)
    }
    return otherWitnesses(d, c)
}
```

Here `Types` gives the types of the witnesses and of the challenges of a formula. The function `lams` puts $\lambda$ in front of each term of a list, and `each` applies each term of a list. The function `recursion` is part 2 of @lem:dial-lists. The rules for $\vee$, $\exists$ and $\bot$ are in `otherWitnesses`. Of the second procedure we show only the step that joins two challenges.

```go file=examples/F13/extract/extract.go region=merge
// merge makes one challenge of two to the same assumption: s if the
// assumption fails at s, and t if not.
func merge(c Context, one, two map[string][]*Term) map[string][]*Term {
    for l, t := range two {
        if s, twice := one[l]; twice {
            _, chal := Types(c[l].F)
            one[l] = nil
            if len(chal) > 0 {
                one[l] = ifs(chal, Chi(Matrix(c[l].F, c[l].W, s)), s, t)
            }
        } else {
            one[l] = t
        }
    }
    return one
}
```

The program knows the rules for the connectives, for the quantifiers and for induction. It has no rule for equality, and it does not know the three principles of @eq:dial-principles. The functions that build a derivation compare the premises of a rule, and the assumptions that it discharges, with the formulas that the rule needs. So a wrong premise in modus ponens stops the program. Formulas count as the same only up to the names of bound variables, not up to conversion.

The variable of a rule gets a new name in the derivation above it. If an open assumption there speaks about this variable, its formula changes too, and the program stops when a later rule discharges the assumption. For the elimination of $\exists$ the program also checks the existence formula and the conclusion at once. An assumption that stays open is never compared. So for such an assumption the user must check the condition on variables, and two different ones must have different names. The functions do not check the types of terms. They believe each leaf, and they do not check that it is free of quantifiers and of $\vee$. The tests evaluate each leaf of our four derivations at 200 random choices of small values. This finds mistakes, but it is no proof in $\mathsf{T}$.

## The first proof gives the walk

In the first proof of @sec:dial-opening we said "the set of values has a smallest member". In $\mathsf{PA}$ this is a proof by induction. After the negative translation it reads as follows.

*Assume $h$: for each $n$, not all $k$ satisfy $f(n) \le f(k)$. We show by induction on $m$ that no $n$ satisfies $f(n) \le m$. If $f(n) \le 0$, then $f(n) \le f(k)$ for all $k$, against $h$. Suppose that the claim holds for $m$ and that $f(n) \le m + 1$. For each $k$ the claim says that $f(k) \le m$ is false. So $f(n) \le m + 1 \le f(k)$ for all $k$, against $h$. This proves the claim for all $m$. Now take $n = 0$ and $m = f(0)$: a contradiction.*

Which terms come out? By @eq:dial-double-negation a witness for $h$ is a function $K$, which names for each $n$ a place $k = K n$ with $f(k) < f(n)$. A challenge to $h$ is a number $n$. The claim for $m$ has no witness, and its challenge is $n$ too. In the step a challenge $n$ goes to two places. It goes to $h$ directly, and as $K n$ it goes to the claim for $m$. The rule for induction in @eq:dial-induction-challenge joins them. If $f(n) \le f(K n)$, then $h$ fails at $n$, and $n$ is the answer. If not, the challenge $K n$ goes on to the claim for $m$. So we get
$$ s(0, n) = n , \qquad s(m + 1, n) = \begin{cases} n & \text{if } f(n) \le f(K n) , \\ s(m, K n) & \text{if not,} \end{cases} \qquad N(K) = s(f(0), 0) . $$ {#eq:dial-walk-term}
This is the walk of @sec:dial-opening. Begin at 0, and go from $n$ to $K n$ as long as the value falls. The number $f(0)$ bounds the number of moves.

The rest of the first proof takes the place $n$ of the smallest value and uses $f(n) \le f(k)$ for $k = n + 1$. Its term is $K = \lambda n . \, S n$. Modus ponens puts $K$ into $N$. For $f = 5, 3, 2, 2, \dots$ the number $N(K)$ is 2, the answer of the second proof, also if $f(1000) = 0$. The term never looks so far.

The program finds these terms from the derivation. A test brings its output and the term @eq:dial-walk-term to normal form by β-steps, η-steps and steps of the recursor, and the two agree up to the names of bound variables. Another test compares $N(K)$ with a program for the walk on 300 random pairs $f$, $K$. For the usual proof by induction of the sentence $E$ in @eq:dial-even the program gives three functions. For $x = 7$ their values are 1, 0 and 3: the side is "odd", the witness for the other side has the value 0 that does not matter, and $7 = 2 \cdot 3 + 1$.

## No counterexamples

Seven years before Gödel's paper, Kreisel looked for the meaning of theorems with many quantifiers. His idea is a debate. You claim $\exists y \, \forall z \, P(y, z)$. If the claim were false, then there would be a function $g$ that gives for each $y$ a counterexample $z = g(y)$. So you win if you can answer each $g$ with a $y$ at which $g$ fails.

::: definition def:dial-ncc (No-counterexample interpretation) {lean="none: planned in math3-lean on Nat.Partrec.Code"}
Let $A$ be the sentence $\forall x \, \exists y_1 \, \forall z_1 \cdots \exists y_k \, \forall z_k \, P(x, y_1, z_1, \dots, y_k, z_k)$ with $P$ without quantifiers. The **no-counterexample interpretation** of $A$ asks for functionals $Y_1, \dots, Y_k$ of $x$ and of functions $g_1, \dots, g_k$ such that for all $x$ and all $g_i \colon \mathbb{N}^i \to \mathbb{N}$ the values $y_i = Y_i(x, \vec{g})$ satisfy
$$ P \bigl( x, \, y_1, \, g_1(y_1), \, y_2, \, g_2(y_1, y_2), \, \dots, \, y_k, \, g_k(y_1, \dots, y_k) \bigr) . $$
:::

::: proposition prop:dial-ncc (Functionals from proofs in Peano arithmetic) {lean="none: Mathlib has no System T"}
If $\mathsf{PA}$ proves the sentence $A$ of @def:dial-ncc, then closed terms of System T satisfy its no-counterexample interpretation.
:::

::: proof
Let $B(x, \vec{g})$ be the formula $\exists y_1 \cdots \exists y_k \, P(x, y_1, g_1 y_1, \dots, y_k, g_k y_1 \cdots y_k)$ of $\mathsf{HA}^\omega$ with free variables $g_i$. By pure logic $A$ implies $B$: take $y_1$ from $A$, put $g_1 y_1$ for $z_1$, take $y_2$, and so on. So $\mathsf{HA}^\omega$ with RAA proves $B$. The proof of @thm:dial-negative works for $\mathsf{HA}^\omega$ in the same way, and so $\mathsf{HA}^\omega$ proves $B^N$, which is equivalent to $\neg \neg \exists \vec{y} \, P(\cdots)$. As in part 2 of @cor:dial-peano, @thm:dial-soundness gives terms $Y_i(x, \vec{g})$ with $\mathsf{T} \vdash P(\cdots)$ for $y_i = Y_i(x, \vec{g})$.
:::

For $k = 1$ this is the formula @eq:dial-three-quantifiers with $g$ in the place of $Z$. For more quantifiers the interpretation of Gödel says more, since there the challenges may depend on whole functionals. In exchange the definition of Kreisel needs no types above level 2.

## A sequence that settles

Let $1 \ge a_0 \ge a_1 \ge a_2 \ge \cdots \ge 0$ be a falling sequence of rational numbers. Such a sequence converges. For a falling sequence this means:
$$ \text{for each } k \ge 1 \text{ there is an } n \text{ such that } a_n - a_m < \tfrac{1}{k} \text{ for all } m \ge n . $$ {#eq:dial-cauchy}
Can we compute $n$ from $k$? In general no. Take $a_n = 1 - \sum 2^{-e-1}$, where the sum goes over the numbers $e \le n$ such that program $e$ halts on $e$ after at most $n$ steps. This sequence is computable. Suppose that a program finds $n$ for $k = 2^{e+1}$. A larger $n$ is good too, so let $n \ge e$. If program $e$ halts on $e$ after more than $n$ steps, then the term $2^{-e-1}$ enters the sum after $n$, and the sequence still falls by at least $1/k$. So $e$ halts on $e$ if and only if it does so within $n$ steps, and we could decide the halting problem.

Now ask as Kreisel does. A counterexample to $n$ is an $m \ge n$ with $a_n - a_m \ge 1/k$. So let $g$ be a function that names for each $n$ the place $m = n + g(n)$ that we are going to look at.

::: proposition prop:dial-metastable (A bound that does not depend on the sequence) {lean="none: planned in math3-lean"}
Let $1 \ge a_0 \ge a_1 \ge \cdots \ge 0$ be rational numbers, $k \ge 1$ and $g \colon \mathbb{N} \to \mathbb{N}$. Put $h(n) = n + g(n)$. Then one of the numbers $n = 0, h(0), h(h(0)), \dots, h^k(0)$ satisfies
$$ a_i - a_j < \tfrac{1}{k} \quad \text{for all } i, j \text{ with } n \le i \le j \le n + g(n) . $$
In particular there is such an $n \le h^k(0)$, and this bound depends on $k$ and $g$ only.
:::

::: proof
Let $f(n)$ be the largest integer that is at most $k \, a_n$. Take the walk of @eq:dial-walk-term for $f$ and $K = h$. It begins at 0 and goes from $n$ to $h(n)$ as long as $f$ falls. Since $f(0) \le k$, it makes at most $k$ moves, so it stops at one of the given numbers. There $f(n) \le f(h(n))$. The sequence falls, so also $f(h(n)) \le f(n)$. Then $k \, a_n$ and $k \, a_{h(n)}$ lie between the same integer $c$ and $c + 1$, where $c + 1$ is not reached, and their difference is less than 1. All $a_i$ and $a_j$ in the window lie between $a_{h(n)}$ and $a_n$. The numbers $0, h(0), h(h(0)), \dots$ do not fall, which gives the bound.
:::

::: example ex:dial-tenths (How often can it fall by one tenth?)
A sequence that falls from 1 to 0 can fall by $1/10$ at most ten times. So for $k = 10$ and each $g$ one of eleven windows is good. The number ten cannot be made smaller. Let $a_n = 1 - n/10$ for $n \le 10$ and $a_n = 0$ after that, and let $g(n) = 1$. In each of the windows from $n$ to $n + 1$ with $n < 10$ the sequence falls by exactly $1/10$. The first good place is $n = 10 = h^{10}(0)$. Now take $g(n) = n + 1$ (@fig:dial-metastable). We have $h(n) = 2n + 1$, and the walk goes through $0, 1, 3, 7, 15$. Then it stops, since $a_{15} = a_{31} = 0$. The bound $h^{10}(0) = 1023$ is much larger than this. It has to cover all sequences.
:::

::: figure fig:dial-metastable {fig=f13-dial-metastable width=0.95}
The sequence $a_n = 1 - n/10$, up to $n = 10$, and the windows from $n$ to $2n + 1$. In the first four windows the sequence falls by $1/10$ or more. The window from 15 to 31 is calm.
:::

T. Tao called this property *metastability*. The sequence need not have settled forever, but it is calm in a window that is as long as you want.

This is where the planned volume F22, Proof Mining, starts. It reads bounds from proofs in analysis that use limits and compactness.

::: check chk:dial-computing

1. In the walk term, which part comes from the rule of induction, which part from @lem:dial-contraction, and which part from modus ponens?
2. Let $a_n = 1$ for $n < 20$ and $a_n = 0$ for $n \ge 20$, with $k = 10$ and $g(n) = 5$. Which $n$ does the walk find? Is @eq:dial-cauchy true for this $n$?
3. Write the no-counterexample interpretation of $\exists y \, \forall z \, (f(y) \le f(z))$. Which formula of @sec:dial-opening is it?
:::
