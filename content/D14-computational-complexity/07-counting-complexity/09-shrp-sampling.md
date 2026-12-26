---
title: Counting by sampling
---

The machine of the last section needs an oracle. For some counting problems random samples replace it. A sample is a random object from a set whose size we know, and we count how often it lies in the part that we want to measure.

## Approximation schemes

::: definition def:shrp-fpras (Approximation scheme for a count) {lean="none: Mathlib has no class of counting functions and no probabilistic machines in polynomial time"}
Let $f \colon \{0, 1\}^* \to \{0, 1, 2, \dots\}$. A [[approximation-scheme-counting|**fully polynomial randomized approximation scheme**]] for $f$ is a probabilistic machine that gets a word $x$ and a word $1^e$ with $e \geq 1$, works in time polynomial in $|x| + e$, and computes a rational number $F$ with
$$ |F - f(x)| \leq \tfrac1e \, f(x) $$
with probability at least $\frac34$.
:::

The number $e$ is written in unary, so an error of one percent costs a hundred letters, not seven. The probability $\frac34$ becomes $1 - 2^{-k}$ if we take the median of $O(k)$ independent results. For $f(x) = 0$ the scheme must answer $0$ with probability at least $\frac34$. This has a price.

::: proposition prop:shrp-no-scheme (A scheme for #SAT) {lean="none: a statement about probabilistic machines"}
If $\mathrm{\#SAT}$ has a fully polynomial randomized approximation scheme, then $\mathrm{NP} = \mathrm{RP}$.
:::

::: proof
Run the scheme with $e = 2$. If $\varphi$ is satisfiable, then $F \geq \frac12 \mathrm{\#SAT}(\varphi) > 0$ with probability at least $\frac34$, and otherwise $F = 0$ with probability at least $\frac34$. So $\mathrm{SAT} \in \mathrm{BPP}$, and $\mathrm{NP} \subseteq \mathrm{BPP}$. Then $\mathrm{NP} = \mathrm{RP}$ by @exr:shrp-np-in-bpp.
:::

## Formulas in disjunctive normal form

A *term* is a conjunction of literals, and a formula in *disjunctive normal form* is a disjunction $t_1 \vee \dots \vee t_m$ of terms. It is easy to satisfy: one term without a contradiction is enough. But the exact count is as hard as before. If $\varphi$ is a CNF with $n$ variables, then $\neg \varphi$ has a disjunctive normal form with one term for each clause, and it has $2^n - \mathrm{\#SAT}(\varphi)$ satisfying assignments. So this count is $\mathrm{\#P}$-complete.

The naive method draws random assignments and counts the good ones. If only $2^{-n/2}$ of all assignments are good, it sees none in polynomial time (@exr:shrp-naive). R. M. Karp, M. Luby and N. Madras draw from a smaller set [@karplubymadras1989].

The idea: for one term we know the number of good assignments, and we can draw one. We put the sets of all terms side by side. An assignment that fulfils five terms then occurs five times, and we count it only once, at the first term that it fulfils.

::: theorem thm:shrp-karp-luby (Karp and Luby) {lean="none: a statement about probabilistic machines in polynomial time"}
The number of satisfying assignments of a formula in disjunctive normal form has a fully polynomial randomized approximation scheme. For $m$ terms without a contradiction and the error $\frac1e$, $8 m e^2$ samples are enough.
:::

::: proof
*Empty cases.* Remove all terms that contain a variable and its negation, since no assignment fulfils them. If no term is left, answer $0$, and this is exact. Let $t_1, \dots, t_m$ be the other terms, $m \geq 1$, and let $n$ be the number of variables of the formula.

*The two sets.* Let $S_i \subseteq \{0, 1\}^n$ be the set of the assignments that fulfil $t_i$. If $t_i$ contains $l_i$ variables, then $|S_i| = 2^{n - l_i}$. Let
$$ U = \{ (i, a) : 1 \leq i \leq m , \ a \in S_i \} , \qquad V = \{ (i, a) \in U : a \notin S_1 \cup \dots \cup S_{i-1} \} . $$
Each satisfying assignment $a$ is in exactly one pair of $V$, the pair with its first term. So $|V| = |S_1 \cup \dots \cup S_m| = s$ is the number that we want. Also $|U| = \sum_i |S_i| \leq m s$, because each $S_i$ has at most $s$ elements.

*A sample.* Let $2^L$ be the least power of $2$ with $2^L \geq |U|$. A machine that tosses $L$ fair coins gets a uniform number $z \in \{0, \dots, 2^L - 1\}$. If $z \geq |U|$, the sample is no hit. If $z < |U|$, the machine takes the pair number $z$ of $U$ in the order of the terms: it subtracts $|S_1|, |S_2|, \dots$ from $z$ as long as possible, and the binary digits of the rest are the values of the free variables. The sample is a *hit* if the pair is in $V$. So a hit has the probability $\rho = s \, 2^{-L}$. Since $2^L < 2 |U|$, we have
$$ \rho \geq \frac{s}{2 |U|} \geq \frac{1}{2m} . $$ {#eq:shrp-hits}

*The error.* Take $t = 8 m e^2$ independent samples with $H$ hits, and let $F = 2^L H / t$. The mean of $F$ is $2^L \rho = s$, and
$$ \frac{\operatorname{Var}(F)}{s^2} = \frac{\rho (1 - \rho)}{t \rho^2} \leq \frac{1}{t \rho} \leq \frac{2m}{8 m e^2} = \frac{1}{4 e^2} . $$
By @thm:chebyshev-inequality $|F - s| > \frac1e s$ has probability at most $e^2 \cdot \frac{1}{4 e^2} = \frac14$. Each sample costs polynomial time.
:::

The bound @eq:shrp-hits is the reason for the success. The set $U$ is at most $m$ times larger than $V$, while $\{0, 1\}^n$ can be larger by an exponential factor.

::: example ex:shrp-karp-luby (Three terms)
Let $n = 6$ and take the formula
$$ (x_1 \wedge x_2 \wedge x_3 \wedge x_4) \vee (x_3 \wedge x_4 \wedge x_5 \wedge x_6) \vee (\neg x_1 \wedge x_2 \wedge x_5 \wedge x_6) . $$
Each term leaves two variables free, so $|S_1| = |S_2| = |S_3| = 4$ and $|U| = 12$. The word $111111$ is in $S_1$ and $S_2$, the word $011111$ is in $S_2$ and $S_3$, and $S_1 \cap S_3$ is empty. So $s = 12 - 2 = 10$. Here $2^L = 16$, and a sample is a hit with probability $\frac{10}{16}$. A random assignment is good with probability $\frac{10}{64}$. For an error of $5$ percent the theorem asks for $8 \cdot 3 \cdot 400 = 9600$ samples.
:::

The program represents a term by two masks of bits. It has a method `assignment` for the pair number $z$ inside a term, and a function `first` for the first term that an assignment fulfils.

```go file=examples/D14/counting/karpluby.go region=karp-luby
// KarpLuby estimates the number of assignments of n <= 50 bits that fulfil at least one term. It
// takes 8 m e^2 samples for m terms, and the error is at most 1/e with probability at least 3/4.
func KarpLuby(n int, terms []Term, e int, rng *rand.Rand) float64 {
    var good []Term // the terms without a contradiction
    var size []uint64
    var all uint64 // the number of pairs (term, assignment that fulfils it)
    for _, t := range terms {
        if t.Pos&t.Neg == 0 {
            free := n - bits.OnesCount64(t.Pos|t.Neg)
            good, size = append(good, t), append(size, 1<<free)
            all += 1 << free
        }
    }
    if len(good) == 0 {
        return 0
    }
    box := uint64(1) << bits.Len64(all-1) // the least power of 2 that is at least all
    samples, hits := 8*len(good)*e*e, 0
    for range samples {
        z := rng.Uint64() & (box - 1)
        i := 0
        for i < len(good) && z >= size[i] {
            z -= size[i]
            i++
        }
        if i < len(good) && first(good, good[i].assignment(z)) == i {
            hits++
        }
    }
    return float64(box) * float64(hits) / float64(samples)
}
```

For ten random formulas with $20$ variables and $12$ terms and $e = 20$ the error was below one percent each time. The theorem promises five percent, with probability $\frac34$.

## Samples and counts

Counts give samples. If we can count the satisfying assignments of each formula, then we can draw one uniformly, bit by bit (@exr:shrp-sampling). In the other direction the fraction of the samples with $x_1 = 1$ shows how the count splits into two parts, and we go on with the larger part. M. R. Jerrum, L. G. Valiant and V. V. Vazirani made this exact for all problems whose certificates can be chosen bit by bit, such that the rest is a problem of the same kind [@jerrumvaliantvazirani1986]. For these problems there is a fully polynomial randomized approximation scheme if and only if there is a machine in polynomial time that draws certificates almost uniformly. We state this without proof.

::: theorem thm:shrp-permanent-scheme (Jerrum, Sinclair and Vigoda) {lean="none: stated only; a statement about probabilistic machines"}
The permanent of a square matrix with entries $0$ and $1$ has a fully polynomial randomized approximation scheme. The same holds for matrices with nonnegative integers in binary as entries.
:::

This theorem is stated and not proved here [@jerrumsinclairvigoda2004]. Its samples come from a Markov chain on the matchings of a bipartite graph. The link at the end of the chapter describes a simpler chain.

::: pitfall pit:shrp-scheme-hardness (Complete, but easy to approximate)
The permanent of a matrix with entries $0$ and $1$ is $\mathrm{\#P}$-complete and has an approximation scheme. $\mathrm{\#SAT}$ is $\mathrm{\#P}$-complete too, and it has none unless $\mathrm{NP} = \mathrm{RP}$. Is this a contradiction? No. A parsimonious reduction carries a scheme from one function to another, but the reduction to the permanent is not parsimonious. It computes with the answer, and it takes a remainder modulo a large number. A small relative error destroys this remainder.
:::

A bipartite graph has the permanent as its count of perfect matchings. For graphs that are not bipartite a preprint of September 23, 2026 claims a fully polynomial randomized approximation scheme for the number of perfect matchings [@openai2026ar]. It is not refereed, and nothing in this book rests on it.

::: check chk:shrp-sampling
1. A formula in disjunctive normal form has the two terms $x_1$ and $x_2$, and $n = 2$. What are $|U|$, $s$, $2^L$ and the probability of a hit?
2. What goes wrong in the proof of @thm:shrp-karp-luby if we count all pairs of $U$ as hits?
3. Does the scheme of @thm:shrp-karp-luby give a scheme for $\mathrm{\#SAT}$ of a CNF $\varphi$, as $2^n$ minus the count for $\neg \varphi$?
:::
