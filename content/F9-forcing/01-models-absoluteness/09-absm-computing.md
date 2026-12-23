---
title: Computing
---

The first section asked what 16 sets know. A program can answer such questions, since a finite transitive set is a finite table. This section gives the sets numbers, evaluates formulas in them, and tests each axiom.

## Sets as numbers

Ackermann's code of F3 gives each hereditarily finite set $x$ a natural number $c(x)$ (@thm:zfc-ackermann). The code of $x$ is the sum of $2^{c(y)}$ for $y \in x$. So $y \in x$ holds exactly when bit $c(y)$ of $c(x)$ is 1. The first codes are
$$ c(0) = 0, \quad c(1) = 2^0 = 1, \quad c(\{1\}) = 2^1 = 2, \quad c(2) = 2^0 + 2^1 = 3 , $$
and the codes 0 to 15 are the 16 elements of $V_4$. So $V_4$ has the code $2^{16} - 1 = 65535$. @fig:absm-codes shows the relation $\in$ on these codes. For example, $13 = 8 + 4 + 1$, so the set with code 13 has the elements with the codes 0, 2 and 3. This is $\{0, \{1\}, 2\}$.

::: figure fig:absm-codes {fig=f9-absm-codes width=0.95}
The 16 elements of $V_4$ by their codes, in rows by rank. An arrow goes from $m$ to $n$ if the set with code $m$ is an element of the set with code $n$. There are 32 arrows, and each goes to a higher row.
:::

The arrows say why each transitive set of codes is easy to find. A set $M$ of codes is transitive if with each point $M$ contains all the points from which an arrow goes to it. In terms of codes, $M$ is itself a number: the bits of $M$ are its elements. The program goes through all numbers below $2^{16}$.

```go file=examples/F9/models/models.go region=transitive
var ts []uint64
size := uint64(1) << len(hfset.StageCodes(n)) // V_n has the codes 0, 1, 2, ... as members
for m := uint64(0); m < size; m++ {           // each subset of V_n
    if hfset.IsTransitive(m) {
        ts = append(ts, m)
    }
}
return ts
```

::: example ex:absm-transitive-subsets (Counting transitive sets)
The transitive subsets of $V_1$, $V_2$, $V_3$ and $V_4$ are 2, 3, 6 and 4131 in number, with the empty set counted. The first three numbers can be checked by hand. For $V_3 = \{0, 1, \{1\}, 2\}$ we use the arrows $0 \to 1$, $1 \to \{1\}$, $0 \to 2$ and $1 \to 2$. The transitive subsets are
$$ \emptyset, \quad \{0\}, \quad \{0, 1\}, \quad \{0, 1, \{1\}\}, \quad \{0, 1, 2\}, \quad V_3 . $$
Their codes are 0, 1, 3, 7, 11 and 15. Of the $65536$ subsets of $V_4$ only 4131 are transitive, about one in sixteen.
:::

## An evaluator for formulas

A formula is a tree, as in @fig:absm-relativization. To evaluate it in $M$, the program walks through the tree and keeps a table $a$ with the values of the variables.

::: algorithm alg:absm-evaluate (Truth of a formula in a finite set)
Input: a finite transitive set $M$, a formula $\varphi$, and a table $a$ with a value in $M$ for each free variable of $\varphi$. Output: the truth value of $\varphi^M$ at $a$.

1. If $\varphi$ is $x \in y$ or $x = y$: look up $a(x)$ and $a(y)$, and compare.
2. If $\varphi$ is $\neg \psi$ or $\psi \wedge \chi$: evaluate the parts and combine the results.
3. If $\varphi$ is $\exists x \in y\ \psi$: let $S = a(y)$. If $\varphi$ is $\exists x\, \psi$: let $S = M$.
4. For each $s \in S$:
   1. set $a(x) = s$, and evaluate $\psi$;
   2. if the result is true, stop with the answer true.
5. Stop with the answer false.
:::

The other connectives and $\forall$ are abbreviations. The algorithm stops, since $M$ is finite and $\psi$ is shorter than $\varphi$. In the program, `m` is the code of $M$.

```go file=examples/F9/models/models.go region=evaluate
switch g := f.(type) {
case Member:
    *steps++
    return hfset.In(a[g.Left], a[g.Right])
case Equal:
    *steps++
    return a[g.Left] == a[g.Right]
case Not:
    return !Eval(m, g.F, a, steps)
case And:
    return Eval(m, g.F, a, steps) && Eval(m, g.G, a, steps)
case ExistsIn: // the values are the members of a[g.Bound] that are in m
    return search(m, a[g.Bound]&m, g.Var, g.F, a, steps)
case Exists: // the values are all members of m
    return search(m, m, g.Var, g.F, a, steps)
}
```

The line for `ExistsIn` shows @thm:absm-delta-zero at work. If `m` is transitive, then `a[g.Bound]&m` is equal to `a[g.Bound]`. So the model `m` does not occur in the evaluation of a $\Delta_0$ formula.

::: example ex:absm-evaluate (Which of the 16 sets are ordered pairs?)
We evaluate "$z$ is an ordered pair" for each of the 16 elements of $V_4$. The answer is true for the codes 2, 4, 10 and 12. They are
$$ (0, 0) = \{1\}, \quad (1, 1) = \{\{1\}\}, \quad (0, 1) = \{1, 2\}, \quad (1, 0) = \{\{1\}, 2\} . $$
The program does the evaluation twice, in $V_4$ and in the least transitive set that contains $z$, and gets the same answers. The bounded formula of @prop:absm-basic-notions looks at 1251 atomic formulas in the 16 cases together. The formula $\exists x\, \exists y\ (z = (x, y))$, in which $x$ and $y$ run over all of $V_4$, looks at 8850. In a larger transitive set the first number stays the same, and the second one grows.

The formula "$x$ is a natural number" is true for the codes 0, 1, 3 and 11, the numbers 0, 1, 2 and 3.
:::

## The axioms in finite sets

Extensionality, foundation, pairing, union, power set, infinity and choice are single sentences, so the program evaluates them. Separation and replacement have infinitely many cases. For a finite transitive set we can still decide them.

::: proposition prop:absm-finite-models (The axioms in a finite transitive set)
Let $M$ be a nonempty finite transitive set.

1. For each $x \in M$ there is a formula $\delta_x(v)$ without parameters such that $x$ is the only element of $M$ with $\delta_x^M(x)$.
2. Separation is true in $M$ if and only if each subset of each element of $M$ is in $M$.
3. Pairing, power set and infinity are false in $M$. Replacement is true in $M$ only for $M = \{0\}$.
:::

::: proof
*Part 1.* We use $\in$-recursion. Let $\delta_x(v)$ be the formula
$$ \forall u\ \Bigl( u \in v \leftrightarrow \bigvee_{y \in x} \delta_y(u) \Bigr) . $$
The disjunction is finite, since $x$ is. In $M$ this says that the elements of $v$ are the elements of $x$, so $v = x$ by extensionality.

*Part 2.* One direction is in @prop:absm-axiom-tests. For the other, let $s \subseteq A \in M$. The formula $\bigvee_{y \in s} \delta_y(v)$ cuts $s$ out of $A$. So $s \in M$ by separation.

*Part 3.* Let $a \in M$ have the largest rank. No element of $M$ contains $a$, since it would have a larger rank. This refutes pairing for $a, a$. It refutes power set for $a$, since the set $p$ of this axiom must contain $a$ itself. An inductive set in $M$ would be infinite. If $M \ne \{0\}$, then an element of $M$ of least rank among the nonempty ones has only the element $0$, so $1 \in M$. The case of replacement for the set $1 = \{0\}$ and the formula $\delta_a(y)$ asks for $B \in M$ with $a \in B$, and it is false. In $M = \{0\}$ there is no $x \in A$ to replace, and replacement is true.
:::

So for finite sets only separation, union and choice remain interesting. The table shows them for the nonempty transitive subsets of $V_3$, and for $V_4$. The sign $\bullet$ means true, and a dash means false. In all these sets extensionality and foundation are true, and pairing, power set and infinity are false.

| $M$ | code | separation | union | replacement | choice |
|---|---|---|---|---|---|
| $\{0\}$ | 1 | $\bullet$ | $\bullet$ | $\bullet$ | $\bullet$ |
| $\{0, 1\}$ | 3 | $\bullet$ | $\bullet$ | - | $\bullet$ |
| $\{0, 1, \{1\}\}$ | 7 | $\bullet$ | $\bullet$ | - | - |
| $\{0, 1, 2\}$ | 11 | - | $\bullet$ | - | $\bullet$ |
| $V_3$ | 15 | $\bullet$ | $\bullet$ | - | - |
| $V_4$ | 65535 | $\bullet$ | $\bullet$ | - | - |

In $\{0, 1, 2\}$ separation is false, since the subset $\{1\}$ of $2$ is missing. Choice is true there. The only sets of nonempty sets in this $M$ are $0$, and $0$ has the empty choice function. The element $1 = \{0\}$ contains the empty set, and so does $2$. In $\{0, 1, \{1\}\}$ choice is false: the family $\{1\}$ needs the choice function $\{(1, 0)\}$. The columns of the table for all the 4130 nonempty transitive subsets of $V_4$ show the same. Separation is true in 91 of them, and union in 4126.

The program tests separation with part 2 of the proposition.

```go file=examples/F9/models/models.go region=separation
for _, x := range hfset.Members(m) {
    for s := x; s != 0; s = (s - 1) & x { // the nonempty subsets s of x
        if !hfset.In(s, m) {
            return false
        }
    }
}
return true // the empty set is in m, since m is transitive
```

No finite set is a model of pairing. So the program will never find a model of the axioms that forcing needs. Its use is a different one: it shows on small sets how truth depends on the world in which the quantifiers live. In Chapter 2 the same codes return as the first stages of the constructible hierarchy, and in Chapter 4 as finite posets with their dense sets.

::: check chk:absm-computing
1. Which set has the code 9? Is it transitive?
2. Evaluate "each nonempty set has an element that is empty" in $V_3$ by hand. Is it true? Is it true in $\{0, 1\}$?
3. Why is $1 \in M$ for each finite transitive $M$ with more than one element?
:::
