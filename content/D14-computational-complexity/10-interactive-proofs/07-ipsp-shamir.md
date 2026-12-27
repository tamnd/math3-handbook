---
title: Shamir's theorem
---

## Quantifiers as operators

A quantified formula $\forall x_1 \exists x_2 \cdots \varphi$ is a game with $2^n$ ends, as the sum in the last section was a sum of $2^n$ terms. We replace the sums by other operations. For a polynomial $g$ and a variable $x_i$ let $g|_{x_i = 0}$ and $g|_{x_i = 1}$ be the polynomials with a number put in for $x_i$. Define
$$ \forall_i \, g = g|_{x_i = 0} \cdot g|_{x_i = 1} , \qquad \exists_i \, g = g|_{x_i = 0} + g|_{x_i = 1} - g|_{x_i = 0} \cdot g|_{x_i = 1} . $$ {#eq:ipsp-quantifiers}
On the numbers $0$ and $1$ these are "and" and "or". So we could ask the prover for one variable after the other, as before. But there is a fault. Each operator is a product, and it can double the degree in each variable that is left. After $n$ operators the degree in $x_1$ can be $2^{n-1}$ times the degree in $\hat\varphi$. The prover would have to send a polynomial with exponentially many coefficients.

The way out uses that only the values at $0$ and $1$ matter, and there $x^2 = x$. The *linearization operator*
$$ \Lambda_i \, g = (1 - x_i) \cdot g|_{x_i = 0} + x_i \cdot g|_{x_i = 1} $$ {#eq:ipsp-linearize}
gives a polynomial that has the same values as $g$ at the points with $x_i \in \{0, 1\}$, and its degree in $x_i$ is at most $1$. The [[linearization-operator|**linearization operator**]] is the invention of A. Shen's version of the proof [@shen1992].

::: example ex:ipsp-linearize (Linearization)
Let $g = x^3 y + x^2 y^2$. For $x = 0$ it is $0$, and for $x = 1$ it is $y + y^2$. So linearization in $x$ gives $x (y + y^2)$. For $y = 0$ this is $0$ and for $y = 1$ it is $2x$. So linearization in $y$ gives $2xy$. In general, each power $x^a$ with $a \geq 1$ becomes $x$.
:::

For a formula $Q_1 x_1 \cdots Q_n x_n \, \varphi$ we linearize after each quantifier all variables that are bound outside of the next one:
$$ Q_1 \Lambda_1 \; \; Q_2 \Lambda_1 \Lambda_2 \; \; Q_3 \Lambda_1 \Lambda_2 \Lambda_3 \; \; \cdots \; \; Q_n \Lambda_1 \cdots \Lambda_n \; \hat\varphi . $$ {#eq:ipsp-row}
Here $Q_i$ stands for the operator $\forall_i$ or $\exists_i$. The operator next to $\hat\varphi$ is applied first. There are $M = n + \frac{n(n+1)}2$ operators. @fig:ipsp-operators shows the row for $n = 3$.

::: figure fig:ipsp-operators {fig=d14-ipsp-operators width=1}
The row @eq:ipsp-row for $n = 3$. Below each operator stands a bound for the degree, in its variable, of the polynomial to which it is applied. $D$ is the largest degree of $\hat\varphi$ in one variable.
:::

::: lemma lem:ipsp-row (Values and degrees) {lean="none: Mathlib has multilinear maps, but not these operators on polynomials"}
Let $\hat\varphi$ be a polynomial over $\mathbb{F}_p$ in $x_1, \dots, x_n$ that has at each point of $\{0, 1\}^n$ the value $1$ or $0$ of a formula $\varphi$. Let its degree in each variable be at most $D$, with $D \geq 1$.

1. The row @eq:ipsp-row has the value $1$ in $\mathbb{F}_p$ if $Q_1 x_1 \cdots Q_n x_n \, \varphi$ is true, and $0$ if it is false.
2. Let $d_j$ be the largest degree, in the variable of operator $j$, that the polynomial at the right of operator $j$ can have. Then $d_1 + \dots + d_M \leq n(n + D)$.
:::

::: proof
*Part 1.* Go through the row from the right. Suppose that a polynomial has the values of a formula $\psi$ at all points with coordinates $0$ and $1$. After $\Lambda_i$ this is still so. After $\forall_i$ or $\exists_i$ the new polynomial has the values of $\forall x_i \psi$ or $\exists x_i \psi$ at these points, by @eq:ipsp-quantifiers. All values are $0$ or $1$, so nothing can vanish modulo $p$, for any prime $p$. At the end no variable is left.

*Part 2.* Each $\Lambda_i$ makes the degree in $x_i$ at most $1$, and it does not raise the degree in another variable. So the polynomial at the right of $Q_k$ has degree at most $1$ in all its variables, since $\Lambda_1, \dots, \Lambda_k$ have been applied. These are $n$ operators with $d_j \leq 1$. The operator $Q_k$ then gives a polynomial of degree at most $2$ in each variable. For $k \geq 2$ it meets the $k - 1$ operators $\Lambda_{1}, \dots, \Lambda_{k-1}$ at its left, so these have $d_j \leq 2$. Together these are $\frac{n(n-1)}{2}$ operators. The last $n$ linearizations meet the degree $D$ of $\hat\varphi$. The sum is at most $n + n(n-1) + nD = n^2 + nD$.
:::

::: example ex:ipsp-row (Each x has a different y)
Let the formula be $\forall x \exists y \; (x \lor y) \land (\lnot x \lor \lnot y)$. It is true: take $y = 1 - x$. Its polynomial is $\hat\varphi = (x + y - xy)(1 - xy)$, with degree $2$ in each variable. From the right the row is:

| Operator | Result |
| --- | --- |
| | $(x + y - xy)(1 - xy)$ |
| $\Lambda_x \Lambda_y$ | $x + y - 2xy$ |
| $\exists_y$ | $x + (1 - x) - x(1 - x) = 1 - x + x^2$ |
| $\Lambda_x$ | $1$ |
| $\forall_x$ | $1$ |

Without $\Lambda_x$ in the fourth line, the last value would still be $1 \cdot 1 = 1$. Linearization changes the degrees and leaves the values at $0$ and $1$ alone.
:::

## Shen's protocol

The operators are peeled off from the left. At each moment there is a point $r = (r_1, \dots, r_n)$ and a claim about the value there of the polynomial that the rest of the row defines.

::: lemma lem:ipsp-shen (One row of operators) {lean="none: a statement about protocols"}
Let $\hat\varphi$, $n$, $D$, $p$ and the row be as in @lem:ipsp-row. There is a protocol with $M$ rounds and public coins for the claim that the row has the value $1$. The verifier computes $\hat\varphi$ at one point, and its other work is polynomial in $n$, $D$ and $\log p$. If the claim is true, the honest prover makes it accept with probability $1$. If the claim is false, it accepts with probability at most $\frac{n(n + D)}{p}$ for each prover.
:::

::: proof
Let $g_M = \hat\varphi$, and let $g_{j-1}$ be the result of operator $j$ on $g_j$. So $g_0$ is the value of the row. Start with $r = (0, \dots, 0)$ and the claim $c_0 = 1$ for $g_0$.

*Round $j$.* The claim is $g_{j-1}(r) = c_{j-1}$. (Only the variables that occur in $g_{j-1}$ matter.) Let $x_i$ be the variable of operator $j$, and let $s_j(X)$ be the polynomial $g_j$ at the point $r$ with $X$ in the place of $r_i$. The prover sends a polynomial $\tilde{s}$ of degree at most $d_j$. With $a = \tilde{s}(0)$ and $b = \tilde{s}(1)$ the verifier checks
$$ c_{j-1} = \begin{cases} ab & \text{for } \forall_i , \\ a + b - ab & \text{for } \exists_i , \\ (1 - r_i) a + r_i b & \text{for } \Lambda_i . \end{cases} $$ {#eq:ipsp-checks}
Then it chooses a new random value for $r_i$, sends it, and puts $c_j = \tilde{s}(r_i)$. After round $M$ it accepts if $\hat\varphi(r) = c_M$.

*Completeness.* The honest prover sends $\tilde{s} = s_j$. Then @eq:ipsp-checks holds by the definition of the operators, and the next claim is true.

*Soundness.* If $c_{j-1}$ is false and the check holds, then $\tilde{s} \neq s_j$, because the values of $s_j$ at $0$ and $1$ give the true $g_{j-1}(r)$. Both have degree at most $d_j$. So they agree at the new $r_i$ with probability at most $\frac{d_j}{p}$. As in @thm:ipsp-sum-check, the union bound over the rounds and @lem:ipsp-row give the result.
:::

In Go an operator is a `Step` with the kind of the operator, its variable, and the bound `Deg` for $d_j$. The kinds `ForAll`, `Exists` and `Linear` are constants. The method `join` has the three cases of @eq:ipsp-checks.

```go file=examples/D14/interactive/shen.go region=shen
// Step is one operator: Op is ForAll, Exists or Linear, and Var is its variable. Deg bounds the degree
// in Var of the polynomial to which the operator is applied.
type Step struct {
    Op       rune
    Var, Deg int
}

// join gives the value of the operator from the values a and b at 0 and 1. The point x of the variable
// matters only for Linear.
func (s Step) join(p Field, a, b, x int64) int64 {
    switch s.Op {
    case ForAll:
        return p.Norm(a * b)
    case Exists:
        return p.Norm(a + b - p.Norm(a*b))
    }
    return p.Norm(p.Norm((1-x)*a) + p.Norm(x*b))
}

// Shen checks the claim that all steps applied to g give the value 1. The prover gets the number of the
// step, the point and the claim, and returns values at 0, 1, ..., Deg.
func Shen(p Field, steps []Step, g Poly, prove func(j int, r []int64, c int64) []int64, rng *rand.Rand) bool {
    r, c := make([]int64, len(g.Deg)), int64(1)
    for j, step := range steps {
        s := prove(j, r, c)
        if len(s) != step.Deg+1 || step.join(p, s[0], s[1], r[step.Var]) != c {
            return false
        }
        r[step.Var] = rng.Int64N(int64(p))
        c = p.At(s, r[step.Var])
    }
    return g.At(r) == c
}
```

The argument `prove` is the prover. It gets the number `j` of the operator, the point and the claim, and it returns the values of its polynomial at $0, \dots, d_j$. The function `Steps` in the same file writes the row @eq:ipsp-row for a word such as `"AE"` for $\forall \exists$. In a test with $60$ random formulas in three variables, the verifier with the honest prover accepts exactly the true ones.

## The theorem

::: theorem thm:ipsp-shamir (Shamir) {lean="none: Mathlib has no interactive proofs and no space classes"}
$\mathrm{IP} = \mathrm{PSPACE}$. Each set in $\mathrm{PSPACE}$ has a protocol with public coins and completeness $1$.
:::

This is [[shamir-theorem|**Shamir's theorem**]] [@shamir1992]. The plan of the proof has four lines:

- $\mathrm{IP} \subseteq \mathrm{PSPACE}$ is @prop:ipsp-in-pspace.
- Reduce a set in $\mathrm{PSPACE}$ to true quantified formulas.
- Turn the formula into a row of operators, whose value is $0$ or $1$.
- Check the row with Shen's protocol modulo one prime of polynomial size.

::: proof
Let $A \in \mathrm{PSPACE}$. By @cor:spcx-tqbf-cnf a function in polynomial time takes $x$ to a formula $\Phi = Q_1 x_1 \cdots Q_n x_n \, \varphi$ such that $x \in A$ if and only if $\Phi$ is true. Here $\varphi$ is a conjunction of $m$ clauses with at most three literals. Let $N$ be the length of $\Phi$. As in @thm:ipsp-sharp-sat we remove repeated literals and clauses that are always true. Then $n, m \leq N$, and $\hat\varphi$ has degree at most $D = N$ in each variable.

The verifier computes $\Phi$ and finds by trial division the smallest prime $p > 12 N^2$. Let $K = 12 N^2$. By @lem:spcx-primes there are at least $K^2 / (1 + 2 \log K)$ primes up to $2K^2$, and this is more than $K$ for $K \geq 12$. So $p \leq 2K^2 = 288 N^4$, and the search takes polynomial time. The players then run the protocol of @lem:ipsp-shen.

If $x \in A$, the row has the value $1$, and the honest prover convinces the verifier with probability $1$. If $x \notin A$, the row has the value $0$ and the claim is false. With the factor $2$ for random points from coins, each prover succeeds with probability at most
$$ 2 \cdot \frac{n (n + D)}{p} \leq \frac{4 N^2}{12 N^2} = \frac13 . $$
All messages have polynomial length. So $A \in \mathrm{IP}$.
:::

So a prover without any bound convinces us of exactly those facts that a machine finds in polynomial space. The class is closed under complement, which the definition of $\mathrm{IP}$ does not show.

## With an oracle

The proof looks at a formula from the inside: it puts numbers other than $0$ and $1$ into $\hat\varphi$. This is why it does not relativize, as the next section shows. But it survives if the verifier may treat the oracle as a polynomial too. We say then that the result *algebrizes*. Chapter 9 studies this word. Here is all that we need.

An *extension* $\tilde{A}$ of a set $A$ gives for each length $\ell$ and each finite field $\mathbb{F}$ a polynomial over $\mathbb{F}$ in $\ell$ variables, of degree at most $2$ in each variable. It has the value $1$ at each word $w \in \{0, 1\}^\ell$ with $w \in A$, and the value $0$ at the other words of this length. A machine with the oracle $\tilde{A}$ asks for a field, a length and a point, and it gets the value in one step. For $\mathrm{PSPACE}^A$ we count the cells of the query tape as space. So a machine in space $p(n)$ asks words of length at most $p(n)$.

::: proposition prop:ipsp-algebrizes (Shamir's theorem algebrizes) {lean="none: Mathlib has no oracle machines with bounds"}
For each set $A$ and each extension $\tilde{A}$ of $A$: $\mathrm{PSPACE}^A \subseteq \mathrm{IP}^{\tilde{A}}$.
:::

::: proof
*A formula with $A$.* Let $M$ decide $B$ in space $p(n)$ with the oracle $A$, and let $x$ have length $n$. We use the proof of @thm:spcx-tqbf again. The bits of a configuration now also describe the query tape: for each cell the bits "it is blank", "it has the letter $1$" and "the head is here". There are still $O(p(n))$ bits. Only the formula $\operatorname{step}(C, D)$ changes. If $C$ is in the query state, then the next state depends on the word $w$ on the query tape. For $\ell = 0, \dots, p(n)$ let $A_\ell(w_1, \dots, w_\ell)$ be a new kind of atom, which is true if $w_1 \dots w_\ell \in A$. For each $\ell$ we add to $\operatorname{step}(C, D)$ the condition: if in $C$ the first $\ell$ cells of the query tape are not blank and the next one is blank, then the state of $D$ is "yes" exactly if $A_\ell(w_1, \dots, w_\ell)$. Here $w_i$ is the bit "cell $i$ has the letter $1$" of $C$. In both cases the query tape of $D$ is empty. This adds $O(p(n)^2)$ symbols.

As before, this gives in polynomial time a formula $Q_1 z_1 \cdots Q_n z_n \, \theta$, now with another number $n$, that is true exactly if $x \in B$. Here $\theta$ is built from variables and atoms with $\lnot$, $\land$ and $\lor$.

*A polynomial with $\tilde{A}$.* Fix a prime $p$. Replace the connectives by @eq:ipsp-arithmetic, and each atom $A_\ell(z_{i_1}, \dots, z_{i_\ell})$ by the polynomial of $\tilde{A}$ for $\mathbb{F}_p$ and $\ell$ at $(z_{i_1}, \dots, z_{i_\ell})$. The result $\hat\theta$ has the value of $\theta$ at each point of $\{0, 1\}^n$, because $\tilde{A}$ has the right values there. The degree of a product is at most the sum of the degrees. So each place where a variable stands in $\theta$ adds at most $2$ to its degree. If $\theta$ has $N$ symbols, then $\hat\theta$ has degree at most $D = 2N$ in each variable, and $n \leq N$ if we leave out variables that do not occur.

*The protocol.* The lemmas @lem:ipsp-row and @lem:ipsp-shen use only the values at $\{0, 1\}^n$ and the degree, so they hold for $\hat\theta$. The verifier takes the smallest prime $p > 18 N^2$ and finds it as before. The error is at most $2 \cdot \frac{n(n + 2N)}{p} \leq \frac{6 N^2}{18 N^2} = \frac13$. The verifier needs $\hat\theta$ at one point only, at the end. It computes this value from the inside to the outside, and for each atom it asks $\tilde{A}$ for the field $\mathbb{F}_p$, the length $\ell$ and one point.
:::

The verifier uses $\tilde{A}$ at points outside $\{0, 1\}^\ell$. Without them this protocol breaks off in its last step.

::: check chk:ipsp-shamir
1. Why does one prime suffice here, although @thm:ipsp-sharp-sat needs many?
2. Compute $\Lambda_x$ of $1 - x + x^2$, and compare the values at $x = 2$ before and after.
3. In the row for $\forall x \exists y$ there are five rounds. In which rounds does the point for $x$ change?
:::
