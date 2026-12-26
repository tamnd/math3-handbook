---
title: One survivor
---

A search is often easier if there is exactly one solution, because then partial answers cannot belong to different solutions. L. G. Valiant and V. V. Vazirani showed that for $\mathrm{SAT}$ this does not help [@valiantvazirani1986]. With random coins a formula with many satisfying assignments becomes a formula with exactly one.

The idea is to throw away solutions at random. A random linear equation modulo $2$ removes about half of them. If the number of equations fits the number of solutions, there is a good chance that one solution survives. We do not know the number, so we guess it from a short list.

## Random equations

Let $n \geq 1$. For words $a, y \in \{0, 1\}^n$ put $a \cdot y = a_1 y_1 + \dots + a_n y_n$ modulo $2$. A *random equation* is the condition $a \cdot y = b$, where the $n + 1$ bits of $a$ and $b$ are independent fair coins. The program keeps $a$ and $b$ as numbers.

```go file=examples/D14/counting/unique.go region=equations
// Equations draws k random linear equations modulo 2 for n bits. Each one is a pair of a mask and
// a bit: the sum of the bits of y under the mask must be equal to the bit.
func Equations(n, k int, rng *rand.Rand) [][2]uint64 {
    eq := make([][2]uint64, k)
    for i := range eq {
        eq[i] = [2]uint64{rng.Uint64() & (1<<n - 1), rng.Uint64() & 1}
    }
    return eq
}

// Survivors returns the words of the set that fulfil all equations.
func Survivors(set []uint64, eq [][2]uint64) []uint64 {
    var left []uint64
    for _, y := range set {
        if fulfils(y, eq) {
            left = append(left, y)
        }
    }
    return left
}
```

::: lemma lem:shrp-survivor (One survivor) {lean="none: a sum over pairs of words; Mathlib has no such statement"}
Let $k$ independent random equations be given.

1. A word $y$ fulfils all of them with probability $2^{-k}$. Two different words $y$ and $z$ both fulfil all of them with probability $2^{-2k}$.
2. Let $S \subseteq \{0, 1\}^n$ and $2^{k-2} \leq |S| \leq 2^{k-1}$. Then exactly one word of $S$ fulfils all equations with probability at least $\frac{3}{16}$.
:::

::: proof
*Part 1.* Take one equation. For each value of $a$ the bit $b$ is equal to $a \cdot y$ with probability $\frac12$. Both words fulfil it if and only if $a \cdot (y + z) = 0$ and $b = a \cdot y$, where $y + z$ is the sum modulo $2$. Since $y + z$ has a letter $1$ at some place $i$, the coin $a_i$ makes $a \cdot (y+z)$ a fair bit. The bit $b$ is independent of $a$. So the probability is $\frac12 \cdot \frac12$. The $k$ equations are independent.

*Part 2.* Fix $y \in S$. The probability that $y$ fulfils all equations and no other word of $S$ does is at least
$$ 2^{-k} - \sum_{z \in S, \, z \neq y} 2^{-2k} \geq 2^{-k} \left( 1 - |S| \, 2^{-k} \right) . $$
For different $y$ these events exclude each other. So the probability of one survivor is at least $\alpha (1 - \alpha)$ with $\alpha = |S| \, 2^{-k}$. Here $\frac14 \leq \alpha \leq \frac12$, and $\alpha(1 - \alpha)$ increases on this interval. So it is at least $\frac14 \cdot \frac34$.
:::

@fig:shrp-survivors shows a set of seven words that shrinks. The words that fulfil a system of equations form an affine subspace of $\mathbb{F}_2^n$, and each new equation cuts it in half, keeps it or makes it empty.

::: figure fig:shrp-survivors {fig=d14-shrp-survivors width=1}
The $64$ words of length $6$ as squares, and a set of seven words as dots. From left to right, no, one, two and three equations hold on the shaded squares. One dot remains.
:::

## The reduction

::: theorem thm:shrp-valiant-vazirani (Valiant and Vazirani) {lean="none: a statement about machines with coins and formulas"}
There is a probabilistic machine in polynomial time that turns each 3-CNF $\varphi$ with $n \geq 1$ variables into a 3-CNF $\psi$ such that

1. if $\varphi$ is not satisfiable, then $\psi$ is never satisfiable;
2. if $\varphi$ is satisfiable, then $\psi$ has exactly one satisfying assignment with probability at least $\frac{1}{8n}$.
:::

This is the [[valiant-vazirani-theorem|**Valiant-Vazirani theorem**]].

::: proof
*The number of equations.* Let $S \subseteq \{0, 1\}^n$ be the set of the satisfying assignments of $\varphi$. If $1 \leq |S| \leq 2^n$, then there is a $k \in \{2, \dots, n + 1\}$ with $2^{k-2} \leq |S| \leq 2^{k-1}$: for $|S| = 1$ take $k = 2$, and for $|S| = 2^n$ take $k = n + 1$. These are $n$ possible numbers, also for $n = 1$. The machine reads $L = \lceil \log n \rceil + 2$ coins as a number, and it lets $k - 2$ be the remainder modulo $n$. Each $k$ then has a probability of at least $\frac1n - 2^{-L} \geq \frac1n - \frac{1}{4n} = \frac{3}{4n}$.

*The equations as clauses.* The machine draws $k$ random equations. Let $a \cdot y = b$ be one of them, and let $x_{j_1}, \dots, x_{j_r}$ be the variables with $a_j = 1$. If $r \geq 1$, take new variables $u_1, \dots, u_r$ and demand
$$ u_1 = x_{j_1} , \qquad u_i = u_{i-1} \oplus x_{j_i} \ (2 \leq i \leq r) , \qquad u_r = b . $$
The condition $u = v \oplus x$ is the conjunction of four clauses:
$$ (\neg u \vee v \vee x) \wedge (u \vee \neg v \vee x) \wedge (u \vee v \vee \neg x) \wedge (\neg u \vee \neg v \vee \neg x) . $$ {#eq:shrp-xor}
The first condition is two clauses with two literals, and the last one is a clause with one literal. If $r = 0$, the equation is $0 = b$. For $b = 0$ it needs no clause. For $b = 1$ it is false, and we add the clauses $u$ and $\neg u$ with a new variable $u$.

Add all these clauses to $\varphi$, and fill up the short clauses as in @rem:npcr-three-sat. The result is $\psi$. It has polynomial length. The values of $x_1, \dots, x_n$ determine all new variables. So the satisfying assignments of $\psi$ correspond one to one to the $y \in S$ that fulfil all $k$ equations.

*The probability.* If $S$ is empty, no choice of the coins gives a satisfying assignment. Otherwise the machine finds a fitting $k$ with probability at least $\frac{3}{4n}$, and then @lem:shrp-survivor gives exactly one satisfying assignment with probability at least $\frac{3}{16}$. The product is $\frac{9}{64n} > \frac{1}{8n}$.
:::

::: example ex:shrp-survivor (The chance of one survivor)
Let $n = 6$ and let $S$ contain the first $|S|$ numbers $0, 1, 2, \dots$, written as words of six bits. The table has exact probabilities, rounded to four decimals. The second row takes the best number $k$ of equations. In the third row $k$ is uniform in $\{2, \dots, 7\}$. The theorem promises at least $\frac{1}{48} \approx 0.0208$.

| $\lvert S \rvert$ | $1$ | $2$ | $5$ | $17$ | $40$ |
| --- | --- | --- | --- | --- | --- |
| best $k$ | $0.2500$ | $0.3750$ | $0.3633$ | $0.3119$ | $0.3224$ |
| random $k$ | $0.0820$ | $0.1363$ | $0.2022$ | $0.1648$ | $0.1462$ |
:::

The machine does not know if it was successful. It must not say "exactly one" for a formula $\psi$. But for the decision problem this is enough.

::: corollary cor:shrp-unique (Unique solutions do not help) {lean="none: a statement about machines in polynomial time"}
Let $M$ be a deterministic machine in polynomial time that accepts each 3-CNF with exactly one satisfying assignment and rejects each 3-CNF without one. For all other formulas its answer may be anything. If there is such a machine, then $\mathrm{NP} = \mathrm{RP}$.
:::

::: proof
Apply $M$ to the formula $\psi$ of the theorem. If $\varphi$ is not satisfiable, $M$ always rejects. If it is satisfiable, $M$ accepts with probability at least $\frac{1}{8n}$. After $8n$ independent runs at least one accepts with probability at least $1 - (1 - \frac{1}{8n})^{8n} \geq 1 - e^{-1} > \frac12$. So $\mathrm{3SAT} \in \mathrm{RP}$, and $\mathrm{NP} \subseteq \mathrm{RP}$. The other inclusion is known (@sec:bppr-classes).
:::

The hypothesis is a promise in the sense of @def:bppr-promise. The formula $\psi$ may break the promise, and then $M$ may accept or reject. Both answers are harmless, because $\psi$ is satisfiable only if $\varphi$ is.

::: check chk:shrp-unique
1. Why does the list of the numbers $k$ begin with $2$ and not with $1$?
2. Let $S = \{000, 111\}$ and let one random equation $a \cdot y = b$ be given. With what probability does exactly one word survive?
3. Suppose we take equations $a \cdot y = 0$ without the bit $b$. Which word survives always? Is Part 1 of @lem:shrp-survivor still true for two different words that are not $0$?
:::
