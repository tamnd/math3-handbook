---
title: A long proof
---

We now build a proof of exponential length that is checked by reading a constant number of bits. Exponential length is no harm later, because we shall use this proof only for objects of constant size.

## Quadratic equations

A *quadratic equation* over $\mathbb{F}_2$ in the variables $z_1, \dots, z_s$ is an equation
$$ \sum_{i, j = 1}^{s} a_{ij} z_i z_j = b $$ {#eq:pcpg-quadratic}
with $a_{ij}, b \in \mathbb{F}_2$. Since $z_i^2 = z_i$, the entries $a_{ii}$ give the linear terms. A system is a list of $m \geq 1$ such equations.

::: proposition prop:pcpg-quadratic (Circuits as equations) {lean="none: an encoding of circuits, routine and long"}
From a circuit $C$ with $k$ inputs and $s_0 \geq 1$ gates one can compute in polynomial time a system of $s_0 + 1$ quadratic equations in $s = k + s_0$ variables such that for each input $x$:

1. if $C(x) = 1$, the system has exactly one solution $z$ with $z_i = x_i$ for $i \leq k$;
2. if $C(x) = 0$, it has no such solution.

It is $\mathrm{NP}$-complete to decide if a system of quadratic equations has a solution.
:::

::: proof
Take one variable for each input and for each gate. A gate has two entries with values $a, b$ and computes a function $h(a, b)$. Each function of two bits is a polynomial over $\mathbb{F}_2$,
$$ h(a, b) = h(0,0) + \bigl( h(0,0) + h(1,0) \bigr) a + \bigl( h(0,0) + h(0,1) \bigr) b + \bigl( h(0,0) + h(0,1) + h(1,0) + h(1,1) \bigr) a b , $$
as the four pairs $(a, b)$ show. If $a$ or $b$ is a constant, insert it. So the statement "the variable of the gate is $h(a, b)$" is a quadratic equation. One more equation says that the output is $1$. The first $s_0$ equations fix the values of the gates one after the other, and they are the values in the computation of $C(x)$. This proves Parts 1 and 2.

Systems with a solution are in $\mathrm{NP}$, since the solution is a certificate. By @thm:ckl-three-sat it is enough to reduce $3$-SAT. A $3$-CNF formula is a circuit of polynomial size. It accepts some input exactly if its system has a solution.
:::

::: example ex:pcpg-and-gate (An AND and an OR)
The circuit $(x_1 \wedge x_2) \vee x_3$ has $k = 3$ inputs and two gates. With $z_4$ for the first gate and $z_5$ for the second, the system is $z_4 = z_1 z_2$, $z_5 = z_4 + z_3 + z_4 z_3$ and $z_5 = 1$. For $x = (0, 0, 1)$ the only solution is $z = (0, 0, 1, 0, 1)$.
:::

## Two tables

Fix a system with $s$ variables and $m$ equations. The equation number $i$ has the matrix $A_i \in \mathbb{F}_2^{s \times s}$ and the right side $b_i$. For two matrices write $A \cdot B = \sum_{i,j} a_{ij} b_{ij}$ in $\mathbb{F}_2$. For words $u, v$ let $u v^T$ be the matrix with the entries $u_i v_j$. Then the equation $i$ says $A_i \cdot z z^T = b_i$, and
$$ (u u^T) \cdot (y {y'}^T) = (u \cdot y) (u \cdot y') . $$ {#eq:pcpg-tensor}

A person who knows a solution $z$ writes down two tables:

- $f(y) = z \cdot y$ for all $y \in \mathbb{F}_2^s$, which are $2^s$ bits;
- $g(B) = z z^T \cdot B$ for all $B \in \mathbb{F}_2^{s \times s}$, which are $2^{s^2}$ bits.

The verifier gets some tables $f$ and $g$ and does not trust them. In one run it chooses $y, y' \in \mathbb{F}_2^s$, $B, B' \in \mathbb{F}_2^{s \times s}$ and $c \in \mathbb{F}_2^m$ independently and uniformly. It puts $A_c = \sum_i c_i A_i$ and $b_c = \sum_i c_i b_i$, and it reads the eight bits
$$ f(y), \; f(y'), \; f(y + y'), \; g(B), \; g(B'), \; g(B + B'), \; g(B + y {y'}^T), \; g(B + A_c) . $$
It accepts if all of the following hold.

1. *Linear:* $f(y) + f(y') = f(y + y')$ and $g(B) + g(B') = g(B + B')$.
2. *Tensor:* $g(B + y {y'}^T) + g(B) = f(y) f(y')$.
3. *Equations:* $g(B + A_c) + g(B) = b_c$.

The program does one run. It writes the entry $(i, j)$ of a matrix, with $i$ and $j$ counted from $0$, as the bit $i s + j$ of a number. Tables have the points as indices, as in the last section. `Outer(s, y, z)` is the matrix $y z^T$. The set $c$ of equations is also given by the bits of a number.

```go file=examples/D14/pcp/quadratic.go region=quadratic
// Equation is a quadratic equation over F_2: the sum of z_i z_j over the pairs (i, j) in A is B. The pair
// (i, j) is the bit i*s+j of A, for i and j from 0 to s-1. A pair (i, i) stands for z_i.
type Equation struct {
    A uint32
    B uint8
}

// System is a list of equations in s variables, with s at most 4.
type System struct {
    S  int
    Eq []Equation
}

// Proof has the two tables. F has 2^s bits, and G has 2^(s*s) bits.
type Proof struct{ F, G []uint8 }

// Coins are the random choices of one run: two points, two matrices and a set of equations.
type Coins struct{ Y, Z, B, D, C uint32 }

// Accept is one run of the verifier. It reads eight bits of the proof.
func (sys System) Accept(p Proof, c Coins) bool {
    y, z, b := p.F[c.Y], p.F[c.Z], p.G[c.B]
    if y^z != p.F[c.Y^c.Z] || b^p.G[c.D] != p.G[c.B^c.D] {
        return false // a table is not linear
    }
    if y&z != p.G[c.B^Outer(sys.S, c.Y, c.Z)]^b {
        return false // the tables do not belong together
    }
    var sum Equation // the sum of the equations in the set C
    for i, e := range sys.Eq {
        if c.C>>i&1 == 1 {
            sum.A ^= e.A
            sum.B ^= e.B
        }
    }
    return p.G[c.B^sum.A]^b == sum.B
}
```

::: lemma lem:pcpg-long-proof (One run) {lean="none: uses the linearity test, which is not in Mathlib"}
If the system has a solution, some pair of tables is accepted for all coins. If the system has no solution, each pair of tables is rejected with probability at least $\frac{1}{20}$.
:::

::: proof
The first statement follows from @eq:pcpg-tensor. For the second one let $\theta = \frac{1}{20}$. If $\mathrm{dist}(f) \geq \theta$ or $\mathrm{dist}(g) \geq \theta$, then Test 1 rejects with probability at least $\theta$ by @thm:pcpg-blr. So let $f$ have a distance less than $\theta$ from the function $y \mapsto u \cdot y$, and $g$ from $B \mapsto w \cdot B$, with $u \in \mathbb{F}_2^s$ and $w \in \mathbb{F}_2^{s \times s}$.

*The matrix does not belong to $u$.* Let $w \neq u u^T$. Then the matrix $M = w - u u^T$ has a row that is not zero. The bilinear form $w \cdot y {y'}^T - (u \cdot y)(u \cdot y') = \sum_{i, j} M_{ij} y_i y'_j$ is a sum $\sum_j r_j y'_j$ with the row vector $r = y^T M$. Let the row $i$ of $M$ be not zero. If the bit $y_i$ is changed, then $r$ changes by this row. So for each choice of the other bits at least one of the two values of $y_i$ gives $r \neq 0$. Hence $r \neq 0$ with probability at least $\frac12$ over $y$, and then the sum is $1$ for half of all $y'$. So
$$ w \cdot y {y'}^T \neq (u \cdot y)(u \cdot y') $$
with probability at least $\frac14$. The right side of Test 2 is $(u \cdot y)(u \cdot y')$ unless $f$ is wrong at $y$ or $y'$, which has probability at most $2 \theta$. For each fixed $y, y'$ the left side is $w \cdot y {y'}^T$ with probability at least $1 - 2\theta$ over $B$, by @lem:pcpg-correct. So Test 2 rejects with probability at least $\frac14 - 4 \theta = \frac{1}{20}$.

*The matrix belongs to $u$.* Let $w = u u^T$. Since $u$ is not a solution, some of the numbers $w \cdot A_i - b_i$ is $1$. So $w \cdot A_c - b_c = \sum_i c_i (w \cdot A_i - b_i)$ is $1$ for half of all $c$. For each fixed $c$ the left side of Test 3 is $w \cdot A_c$ with probability at least $1 - 2 \theta$. So Test 3 rejects with probability at least $\frac12 - 2 \theta > \frac{1}{20}$.
:::

::: example ex:pcpg-two-equations (Two equations)
Let $s = 2$. The system $z_1 + z_2 = 1$, $z_1 z_2 = 0$ has the solution $z = (1, 0)$. Its tables have $4$ and $16$ bits, and all $2^{14} = 16\,384$ coin words of a run accept.

The system $z_1 + z_2 = 1$, $z_1 z_2 = 1$ has no solution. Take the honest tables of $z = (1, 1)$. They violate the first equation, and Test 3 rejects for exactly half of the coin words. A better forgery takes $u = (1, 0)$ and a matrix $w$ with the entries $w_{11} = w_{12} = 1$ and $w_{21} = w_{22} = 0$. It satisfies both equations, but it is not $u u^T$. Now only Test 2 can reject, and it does so for $4096$ coin words, a quarter. Among all $4 \cdot 16$ pairs of linear tables no pair does better.
:::

::: theorem thm:pcpg-exponential (Exponential proofs with a constant number of questions) {lean="none: Mathlib has no probabilistic machines"}
$\mathrm{NP} \subseteq \mathrm{PCP}(\mathrm{poly}(n), O(1))$. Here $112$ questions are enough for each set in $\mathrm{NP}$.
:::

::: proof
Let $A \in \mathrm{NP}$. By @prop:pcpg-quadratic there is a reduction from $A$ to systems of quadratic equations. For an input of length $n$ let the system have $s$ variables and $m$ equations. The proof is a pair of tables for this system. The place $(y, \text{table } f)$ or $(B, \text{table } g)$ is a number with at most $s^2 + 1$ binary digits, so the verifier can write it down in polynomial time.

The verifier makes $14$ runs. By @lem:pcpg-long-proof each run rejects a false claim with probability at least $\frac{1}{20}$, and $\bigl( \frac{19}{20} \bigr)^{14} < 0.49 < \frac12$. It reads $14 \cdot 8 = 112$ bits. One run needs $2s + 2s^2 + m$ coins, and all runs together need $14$ times as many. This number is at most $n^c + c$ for some constant $c$, and the verifier ignores the coins that it does not need.
:::

This theorem says less than the PCP theorem, since $\mathrm{poly}(n)$ coins allow a proof of exponential length. But the number of questions does not depend on the system. For a system of constant size the length is a constant too.

::: check chk:pcpg-exponential
1. How many bits have the two tables for $s = 5$?
2. Write the gate $z_3 = \neg (z_1 \wedge z_2)$ as a quadratic equation.
3. Why does the verifier read $g(B + A_c) + g(B)$ and not $g(A_c)$?
:::
