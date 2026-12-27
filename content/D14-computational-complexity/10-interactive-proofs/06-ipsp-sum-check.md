---
title: The sum-check protocol
---

## One direction at a time

Let $p$ be a prime, let $g$ be a polynomial over $\mathbb{F}_p$ in $x_1, \dots, x_n$, and consider the sum of its values at the corners of a cube,
$$ \sum_{x_1 \in \{0,1\}} \sum_{x_2 \in \{0,1\}} \cdots \sum_{x_n \in \{0,1\}} g(x_1, \dots, x_n) . $$ {#eq:ipsp-sum}
It has $2^n$ terms. A prover claims that the sum is $c$. The verifier can compute $g$ at a point, and it has time for a few points only.

Keep the first variable and sum over the others. This gives a polynomial in one variable,
$$ s_1(X) = \sum_{x_2, \dots, x_n \in \{0,1\}} g(X, x_2, \dots, x_n) . $$
The sum in @eq:ipsp-sum is $s_1(0) + s_1(1)$. If $g$ has a small degree in $x_1$, then $s_1$ is given by few coefficients, and the prover can send them. The verifier checks $s_1(0) + s_1(1) = c$. But is this polynomial the true one? Two different polynomials of degree at most $d$ agree at no more than $d$ points. So the verifier selects a random point $r_1$ and asks for a proof that $s_1(r_1)$ is right. This is again a sum of the form @eq:ipsp-sum, for $g(r_1, x_2, \dots, x_n)$ and with half as many terms. @fig:ipsp-sum-check shows the first steps.

::: figure fig:ipsp-sum-check {fig=d14-ipsp-sum-check width=1}
The values of a polynomial at the corners of a cube for @ex:ipsp-sum, summed in one direction after the other. The verifier replaces the direction $x_1$ by a random point $r_1$.
:::

::: theorem thm:ipsp-sum-check (Sum-check) {lean="none: Mathlib has the bound for the roots of a polynomial, but no protocols"}
Let $g$ be a polynomial over $\mathbb{F}_p$ in $n$ variables with degree at most $d$ in each of them, $d \geq 1$, and let $c \in \mathbb{F}_p$. There is a protocol with $n$ rounds and public coins. The verifier chooses $n$ random elements of $\mathbb{F}_p$, computes $g$ at one point, and makes besides this a number of steps that is polynomial in $n$, $d$ and $\log p$.

1. If the sum @eq:ipsp-sum is $c$, the honest prover makes the verifier accept with probability $1$.
2. If the sum is not $c$, then for each prover the verifier accepts with probability at most $\frac{nd}{p}$.
:::

This is the [[sum-check-protocol|**sum-check protocol**]] of C. Lund, L. Fortnow, H. Karloff and N. Nisan [@lund1992].

::: proof
*The protocol.* Put $c_0 = c$. In round $i$ the points $r_1, \dots, r_{i-1}$ are known, and the present claim is that the polynomial
$$ s_i(X) = \sum_{x_{i+1}, \dots, x_n \in \{0,1\}} g(r_1, \dots, r_{i-1}, X, x_{i+1}, \dots, x_n) $$ {#eq:ipsp-partial}
has $s_i(0) + s_i(1) = c_{i-1}$. The prover sends the $d + 1$ coefficients of a polynomial $\tilde{s}_i$. The verifier rejects if they are not $d + 1$ elements of $\mathbb{F}_p$, or if $\tilde{s}_i(0) + \tilde{s}_i(1) \neq c_{i-1}$. Otherwise it chooses $r_i$ at random, sends it, and puts $c_i = \tilde{s}_i(r_i)$. After round $n$ it accepts if $g(r_1, \dots, r_n) = c_n$.

*Completeness.* If the claim is true, the honest prover sends $\tilde{s}_i = s_i$. By @eq:ipsp-partial, $s_{i+1}(0) + s_{i+1}(1) = s_i(r_i) = c_i$, so each check holds, and $s_n(r_n) = g(r_1, \dots, r_n)$.

*Soundness.* Call $c_i$ *true* if it is the sum of $g(r_1, \dots, r_i, x_{i+1}, \dots, x_n)$ over all $x_{i+1}, \dots, x_n \in \{0, 1\}$. The claim $c_0$ is false. If the verifier accepts, then $c_n$ is true. So in some round $i$ the claim $c_{i-1}$ is false and $c_i$ is true. Then
$$ \tilde{s}_i(0) + \tilde{s}_i(1) = c_{i-1} \neq s_i(0) + s_i(1) , \qquad \tilde{s}_i(r_i) = s_i(r_i) . $$
The first part shows that $\tilde{s}_i - s_i$ is not the zero polynomial. It has degree at most $d$, so it has at most $d$ zeros. The prover fixes $\tilde{s}_i$ before it sees $r_i$. So whatever happened before, the second part has probability at most $\frac dp$. The union bound over the $n$ rounds gives $\frac{nd}{p}$.
:::

*Random elements from coins.* Take a block of $\ell \geq 2 \log p$ coins as a number and reduce it modulo $p$. A residue comes from at most $\frac{2^\ell}{p} + 1$ blocks, so its probability is at most $\frac1p + 2^{-\ell} \leq \frac2p$. With such points all bounds of this section and the next one grow by a factor of at most $2$. The constants below leave room for it.

## A formula becomes a polynomial

The [[arithmetization|**arithmetization**]] of a formula replaces truth values by numbers, with $1$ for true and $0$ for false. The variable $x_i$ stays $x_i$, and
$$ \lnot a \mapsto 1 - a , \qquad a \land b \mapsto a b , \qquad a \lor b \mapsto a + b - ab = 1 - (1-a)(1-b) . $$ {#eq:ipsp-arithmetic}
The result $\hat\varphi$ is a polynomial that has the value of $\varphi$ at each point of $\{0, 1\}^n$. It also has values at all other points of $\mathbb{F}_p^n$, where $\varphi$ has no meaning. A clause contributes the degree $1$ to each of its variables, if no variable occurs twice in it. So for a CNF with $m$ clauses, $\hat\varphi$ has degree at most $m$ in each variable. Nobody has to multiply it out: the verifier puts numbers in and computes.

The number of the satisfying assignments of $\varphi$ is the sum @eq:ipsp-sum for $g = \hat\varphi$, taken modulo $p$.

::: example ex:ipsp-sum (A run modulo 101)
Let $\varphi = (x_1 \lor x_2) \land (\lnot x_1 \lor x_3)$. Its polynomial is
$$ \hat\varphi = (x_1 + x_2 - x_1 x_2)(1 - x_1 + x_1 x_3) . $$
For $x_1 = 0$ it is $x_2$, and for $x_1 = 1$ it is $x_3$. So the sum over the cube is $2 + 2 = 4$. Let $p = 101$. The honest prover sends $s_1 = 2 + x - x^2$, and indeed $s_1(0) + s_1(1) = 4$. With the points $7$, $20$ and $55$ the run is this:

| Round | Message | Sum of the values at $0$ and $1$ | Point | New claim |
| --- | --- | --- | --- | --- |
| 1 | $2 + x - x^2$ | $4$ | $7$ | $-40 = 61$ |
| 2 | $-35 + 30x$ | $-40 = 61$ | $20$ | $565 = 60$ |
| 3 | $72 - 84x$ | $60$ | $55$ | $-4548 = 98$ |

At the end the verifier computes
$$ \hat\varphi(7, 20, 55) = (7 + 20 - 140)(1 - 7 + 385) = (-113) \cdot 379 = 98 $$
modulo $101$, and accepts.

Now a liar claims the sum $5$. The message $2 + x - x^2$ would fail the first check, so it sends for example $2 + 3x - 2x^2$, with the values $2$ and $3$ (@fig:ipsp-cheat). This agrees with the true polynomial only at $x = 0$ and $x = 2$. The point $7$ gives the claim $26$ in the place of $61$. So the liar has to defend a false claim again, with one variable less. After the last round there is nothing left to choose, and the verifier computes the true value itself.
:::

::: figure fig:ipsp-cheat {fig=d14-ipsp-cheat width=0.9}
The true first message and the message of a liar in @ex:ipsp-sum, drawn over the real numbers. They agree at two points. A random point of $\mathbb{F}_{101}$ is one of these with probability $\frac{2}{101}$.
:::

## The program

A `Field` is a prime $p$ with the operations modulo $p$: `Norm` gives the residue, and `At(s, x)` gives the value at `x` of the polynomial whose values at $0, 1, \dots$ are the numbers in `s`. So here a message has $d + 1$ values in the place of $d + 1$ coefficients, which carries the same information for $p > d$. A `Poly` has a bound `Deg[i]` for the degree in each variable and the function `At` for its values. A `Prover` gets the earlier points and the present claim.

```go file=examples/D14/interactive/interactive.go region=sumcheck
// Poly is a polynomial in len(Deg) variables over F_p. Deg[i] bounds its degree in the variable i.
type Poly struct {
    Deg []int
    At  func(point []int64) int64
}

// Prover returns the message of a round: the values at 0, 1, ..., Deg[i] of a polynomial. The number of
// the round is i = len(r), and r has the points of the rounds before. The present claim is c.
type Prover func(r []int64, c int64) []int64

// SumCheck checks the claim that the values of g at all points with coordinates 0 and 1 have the sum c.
// It returns the answer, the points and the claims, the first claim included.
func SumCheck(p Field, g Poly, c int64, prove Prover, rng *rand.Rand) (ok bool, r, claims []int64) {
    claims = []int64{c}
    for _, d := range g.Deg {
        s := prove(r, c)
        if len(s) != d+1 || p.Norm(s[0]+s[1]) != c {
            return false, r, claims
        }
        x := rng.Int64N(int64(p)) // the coins of this round
        c = p.At(s, x)
        r, claims = append(r, x), append(claims, c)
    }
    return g.At(r) == c, r, claims
}
```

The result has the answer of the verifier, its points and all claims. The function `Honest` in the same package makes the honest prover, which adds up the $2^{n-i}$ terms of @eq:ipsp-partial. The function `Liar` makes a prover whose messages pass each check and agree with the true polynomial at as many points as possible. In $100$ runs with the claim $5$ and a fixed seed, the liar was found $95$ times. The theorem allows it to win with probability at most $\frac{3 \cdot 2}{101} < 0.06$. In @exr:ipsp-liar you compute the largest chance of a liar.

## Counting assignments

Modulo $p$, the counts $0$ and $p$ look the same. So one small prime does not prove a count. Several primes together do.

::: theorem thm:ipsp-sharp-sat (Lund, Fortnow, Karloff, Nisan) {lean="none: a statement about formulas and protocols"}
The set of all pairs $\langle \varphi, c \rangle$ of a 3-CNF $\varphi$ and its exact number $c$ of satisfying assignments is in $\mathrm{IP}$, with public coins and completeness $1$.
:::

::: proof
Let $N$ be the length of the input, and let $\varphi$ have $n \geq 1$ variables and $m$ clauses. Remove repeated literals in a clause, and each clause that contains a variable and its negation. This changes no value. Now $n, m \leq N$, and $\hat\varphi$ has degree at most $N$ in each variable. If $c > 2^n$, the verifier rejects.

*The primes.* The verifier finds the $n$ smallest primes above $6 N^2$ by trial division. By @lem:spcx-primes with $64 N^3$, there are at least
$$ \frac{64 N^3}{\log (128 N^3)} = \frac{64 N^3}{7 + 3 \log N} \geq 7 N^2 $$
primes up to $128 N^3$. At most $6N^2$ of them are not above $6N^2$, and $7N^2 - 6N^2 \geq n$. So all these primes are at most $128 N^3$, and trial division takes polynomial time.

*The protocol.* For each of the primes, one after the other, the players run the sum-check protocol for $\hat\varphi$ modulo $p$ and the claim $c \bmod p$. The verifier accepts if all runs accept.

*Completeness.* If $c$ is right, then it is right modulo each prime.

*Soundness.* Let $c$ be wrong and let $c'$ be the right number. Then $0 < |c - c'| \leq 2^n$. The product of the $n$ primes is more than $2^n$, so it does not divide $c - c'$. The primes are different, so one of them does not divide $c - c'$. For this prime the claim is false, and by @thm:ipsp-sum-check its run accepts with probability at most
$$ 2 \cdot \frac{n N}{p} \leq \frac{2 N^2}{6 N^2} = \frac13 , $$
with the factor $2$ for random points from coins.
:::

::: pitfall pit:ipsp-small-prime (A field that is too small)
The bound $\frac{nd}{p}$ is worth nothing if $p \leq nd$. A formula with many clauses modulo $101$ has a run that proves nothing, although each step is correct. Compute $nd$ first and choose $p$ after that.
:::

::: corollary cor:ipsp-ph (The hierarchy has interactive proofs) {lean="none: Mathlib has no such classes"}
$\mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{IP}$. So $\mathrm{PH} \subseteq \mathrm{IP}$, and each set in $\mathrm{coNP}$ has an interactive proof.
:::

::: proof
Let a machine $M$ decide $A$ in polynomial time with questions to a function $g \in \mathrm{\#P}$ (@def:shrp-reductions). On inputs of length $n$ it asks at most $t = t(n)$ questions, $t \geq 1$, and later questions may depend on earlier answers. The verifier runs $M$ itself. When $M$ asks for $g(w)$, the verifier computes a 3-CNF $\varphi_w$ with exactly $g(w)$ satisfying assignments (@thm:shrp-sharp-sat). The prover sends a number $c$ and proves $\langle \varphi_w, c \rangle$ with the protocol of @thm:ipsp-sharp-sat. They repeat this proof for the same $c$ with new coins, $\lceil \log 3t \rceil$ times. The verifier rejects if a run fails. Otherwise it gives $c$ to $M$ as the answer and goes on. At the end it accepts if $M$ accepts.

The honest prover always convinces the verifier for $x \in A$. Let $x \notin A$. If each accepted number $c$ is right, then $M$ gets the true answers and rejects. For each question, whatever happened before, a wrong $c$ is accepted with probability at most $3^{-\lceil \log 3t \rceil} \leq \frac{1}{3t}$. So a wrong number is accepted at some question with probability at most $\frac13$.

By @thm:shrp-toda, $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$, and $\mathrm{coNP} \subseteq \mathrm{PH}$.
:::

For a set in $\mathrm{coNP}$ no theorem of Toda is needed: a formula is not satisfiable exactly if its count is $0$. The steps of this section do not relativize as they stand. The verifier needs $\hat\varphi$ at a point outside $\{0, 1\}^n$, and an oracle answers only questions about words. The next two sections return to this.

::: check chk:ipsp-sum-check
1. In @ex:ipsp-sum the liar with the claim $5$ sends the constant polynomial $\frac52 = 53$ modulo $101$. At how many points does it agree with the true one?
2. Why does the verifier have to check the number of coefficients in each message?
3. A prover claims that $\varphi$ with three variables has $4 + 101$ satisfying assignments. Which step of @thm:ipsp-sharp-sat rejects this?
:::
