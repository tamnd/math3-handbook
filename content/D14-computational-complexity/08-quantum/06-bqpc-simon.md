---
title: Simon's problem
---

Now we give a problem where the signs win. The input is a function that we can only ask. We count the questions.

## Questions

::: definition def:bqpc-query (Quantum query) {lean="none: Mathlib has no quantum circuits"}
Let $f : \{0, 1\}^n \to \{0, 1\}^l$. A [[quantum-query|**quantum query**]] or *question* to $f$ is the gate on $n + l$ qubits with
$$ \lvert x \rangle \lvert y \rangle \mapsto \lvert x \rangle \lvert y \oplus f(x) \rangle . $$
For a set $A \subseteq \{0, 1\}^*$ and $k \geq 0$, a question to $A$ is the gate $\lvert u \rangle \lvert b \rangle \mapsto \lvert u \rangle \lvert b \oplus A(u) \rangle$ on $k + 1$ qubits, with $u \in \{0, 1\}^k$, where $A(u) = 1$ if $u \in A$ and $A(u) = 0$ if not.

The class $\mathrm{BQP}^A$ is defined as in @def:bqpc-bqp, but the circuits may also contain questions to $A$. The machine that writes the circuits has no oracle.
:::

The gate permutes the words, so it is an orthogonal matrix, and it is its own inverse. By linearity one question acts on a sum of words. The size of a circuit and the number of its questions are polynomial in $n$, and so are the lengths $k$. For a randomized algorithm a question is a word $x$ with the answer $f(x)$. It may choose the next question after it has seen the answers.

For words $x, y$ of length $n$ let $x \cdot y$ be the sum $x_1 y_1 + \dots + x_n y_n$ modulo $2$. If we apply $H$ to each of $n$ qubits, a word $x$ goes to a product of $n$ states, and we multiply out:
$$ \lvert x \rangle \mapsto 2^{-n/2} \sum_{y \in \{0, 1\}^n} (-1)^{x \cdot y} \lvert y \rangle . $$ {#eq:bqpc-hadamard-all}

## One round

In [[simon-problem|**Simon's problem**]] there is a word $s \in \{0, 1\}^n$ and a function $f : \{0, 1\}^n \to \{0, 1\}^n$ with the *promise* that for all $x, x'$
$$ f(x) = f(x') \quad \text{exactly if} \quad x' = x \ \text{ or } \ x' = x \oplus s . $$ {#eq:bqpc-promise}
We may ask $f$, and we want $s$. For $s = 0^n$ the function is a permutation of the words. For $s \neq 0^n$ it takes each of its values exactly twice.

A round of the algorithm uses $2n$ qubits that start as $0$. It applies $H$ to each of the first $n$ qubits, asks $f$ once, applies $H$ to each of the first $n$ qubits again, and measures them (@fig:bqpc-simon).

::: figure fig:bqpc-simon {fig=d14-bqpc-simon width=0.85}
One round of Simon's algorithm. Each line stands for $n$ qubits, and a box with $H$ for a Hadamard gate on each of them. The lower line is not used after the question, but its values make the paths meet in pairs.
:::

::: theorem thm:bqpc-simon (Simon) {lean="none: Mathlib has no quantum circuits and no randomized algorithms with questions"}
Let $n \geq 1$, and let $f$ and $s$ be as in @eq:bqpc-promise.

1. The result $y$ of one round is uniform in the space $V_s = \{ y \in \{0, 1\}^n : s \cdot y = 0 \}$.
2. After $n + 2$ rounds an algorithm finds $s$ with probability more than $\frac34$. It uses $n + 2$ questions.
3. Suppose that a randomized algorithm asks at most $q$ questions and, for each such $f$, decides with probability at least $\frac23$ if $s = 0^n$. Then $q (q - 1) \geq \frac23 (2^n - 1)$.
:::

::: proof (of Part 1 of @thm:bqpc-simon)
Before the last Hadamard gates the state is $2^{-n/2} \sum_x \lvert x \rangle \lvert f(x) \rangle$. By @eq:bqpc-hadamard-all, after them it is
$$ 2^{-n} \sum_{y} \sum_{x} (-1)^{x \cdot y} \lvert y \rangle \lvert f(x) \rangle . $$
*Let $s \neq 0^n$.* Each value $v$ of $f$ comes from two words $x$ and $x \oplus s$. So $\lvert y \rangle \lvert v \rangle$ has the amplitude
$$ 2^{-n} \bigl( (-1)^{x \cdot y} + (-1)^{(x \oplus s) \cdot y} \bigr) = 2^{-n} (-1)^{x \cdot y} \bigl( 1 + (-1)^{s \cdot y} \bigr) . $$
It is $0$ if $s \cdot y = 1$, and $\pm 2^{1-n}$ if $s \cdot y = 0$. There are $2^{n-1}$ values $v$, so each $y$ with $s \cdot y = 0$ has the probability $2^{n-1} \cdot 4^{1-n} = 2^{1-n}$. This is $1 / |V_s|$.

*Let $s = 0^n$.* Then each amplitude is $\pm 2^{-n}$, and there are $2^n$ values. Each $y$ has the probability $2^{-n}$, and $V_s$ contains all words.
:::

Two paths to the same $\lvert y \rangle \lvert v \rangle$ go through $x$ and through $x \oplus s$. They cancel if $s \cdot y = 1$. No one has to know $s$ for this.

::: example ex:bqpc-simon-three (Three bits)
Let $n = 3$ and $s = 110$. Then $s \cdot y = y_1 + y_2$ modulo $2$, and the results are $000$, $001$, $110$ and $111$, each with probability $\frac14$. In the cube of all words they form a plane (@fig:bqpc-simon-lines). The results $001$ and $111$ together give the equations $s_3 = 0$ and $s_1 + s_2 + s_3 = 0$. So $s$ is $000$ or $110$.
:::

::: figure fig:bqpc-simon-lines {fig=d14-bqpc-simon-lines width=0.6}
The words of length $3$ as corners of a cube, for $s = 110$. The grey plane contains the four possible results $y$. The dashed lines join the pairs $x$ and $x \oplus s$ with the same value of $f$.
:::

## Enough equations

Each result $y$ is an equation $s \cdot y = 0$ over the field with two elements. We need enough independent equations.

::: lemma lem:bqpc-span (Random vectors span) {lean="none: Mathlib has the size of such spaces, but no statement on the span of random vectors"}
Let $V$ be a vector space of dimension $d$ over the field with two elements. The probability that $k$ independent uniform vectors of $V$ do not span $V$ is less than $2^{d-k}$.
:::

::: proof
If they do not span $V$, they all lie in a subspace of dimension $d - 1$. Such a subspace is the kernel of a nonzero linear map from $V$ to the field, and there are $2^d - 1$ of these maps. Each kernel has half of the vectors of $V$, so it contains all $k$ vectors with probability $2^{-k}$. The sum of these probabilities is less than $2^d \cdot 2^{-k}$.
:::

::: proof (of Part 2 of @thm:bqpc-simon)
The algorithm finds the solutions $t$ of the $n + 2$ equations $t \cdot y = 0$ by elimination. If $t = 0^n$ is the only solution, it answers $0^n$. If there is exactly one other solution, it answers this one. In all other cases it answers $0^n$.

The space $V_s$ has the dimension $n$ if $s = 0^n$, and $n - 1$ if not. If the results span $V_s$, the solutions are the words orthogonal to $V_s$, and these are $0^n$ and $s$. So the answer is right. By @lem:bqpc-span the results do not span $V_s$ with probability less than $2^{n - (n+2)} = \frac14$.
:::

This is the algorithm, on the simulator. The function `Query` applies one question to `f`, and `Measure` measures all qubits.

```go file=examples/D14/quantum/simon.go region=simon
// Round is one round of Simon's algorithm: a random word y with y.s = 0 for the hidden word s of f.
func Round(n int, f func(uint64) uint64, rng *rand.Rand) uint64 {
    psi := Basis(2*n, 0)
    for q := range n {
        psi.Hadamard(q)
    }
    psi.Query(n, f)
    for q := range n {
        psi.Hadamard(q)
    }
    return psi.Measure(rng) & (1<<n - 1)
}

// Simon runs k rounds. It returns the only nonzero word that fulfils all equations y.s = 0 if the
// rank is n-1, and 0 otherwise. The second value is the rank.
func Simon(n, k int, f func(uint64) uint64, rng *rand.Rand) (s uint64, rank int) {
    row := make([]uint64, n) // row[i] is 0 or has its highest bit at the place i
    for range k {
        y := Round(n, f, rng)
        for i := n - 1; i >= 0 && y != 0; i-- {
            if y>>i&1 == 1 {
                if row[i] == 0 {
                    row[i] = y
                    rank++
                }
                y ^= row[i]
            }
        }
    }
    if rank != n-1 {
        return 0, rank
    }
    for i := range n { // the place without a row is the free bit of s
        if row[i] == 0 || bits.OnesCount64(row[i]&s)%2 == 1 {
            s |= 1 << i
        }
    }
    return s, rank
}
```

The slice `row` keeps the equations in the form of a triangle. After $n - 1$ independent equations one place `i` has no row. There the program sets the bit of `s`, and the rows below give the other bits.

## Machines with coins

::: proof (of Part 3 of @thm:bqpc-simon)
The idea is that the answers of $f$ look the same for $s = 0^n$ and for a random $s$, until two questions differ by $s$.

If $q \geq 2^n$, the claim is true. So let $q < 2^n$. We may assume that the algorithm asks exactly $q$ different words. It keeps the answers in a table and need not repeat a question, and further questions do no harm.

*Two random functions.* Choose different words $z_1, z_2, \dots, z_q$ of length $n$ at random, and fix the coins of the algorithm. In the first case let $s = 0^n$, and let $f$ be a random permutation. Then we can give the word $z_i$ as the answer to question number $i$. Let $x_1, \dots, x_q$ be the questions in this run. In the second case let $s$ be uniform in the $2^n - 1$ nonzero words, independent of all $z_i$ and of the coins, and let $f$ be a random function with the promise for $s$. Each new pair $\{x, x \oplus s\}$ gets a random new value. So we can give $z_i$ as the answer to question number $i$ again, as long as no two questions differ by $s$.

*The difference.* If $s$ is none of the words $x_i \oplus x_j$ with $i < j$, the two runs are equal. The $x_i$ do not depend on $s$. There are at most $\frac{q (q-1)}{2}$ such words, so the runs differ with probability at most
$$ \delta = \frac{q (q-1)}{2 \, (2^n - 1)} . $$
The algorithm says "$s = 0^n$" with probability at least $\frac23$ in the first case, and with probability at most $\frac13$ in the second case. This holds for each $f$, so also for a random $f$. Hence $\frac13 \leq \delta$.
:::

D. R. Simon published the algorithm in 1997 [@simon1997]. For $n = 20$ the quantum algorithm needs $22$ questions. The theorem says that an algorithm with coins needs at least $837$. With $1024$ different random questions one finds two words with the same value with probability $0.393$, and with $1206$ the probability is above $\frac12$. This is the birthday problem.

## An oracle

::: corollary cor:bqpc-simon-oracle (BPP and BQP with an oracle) {lean="none: Mathlib has no classes defined by time and no quantum circuits"}
There is a decidable set $A$ with $\mathrm{BQP}^A \not\subseteq \mathrm{BPP}^A$.
:::

Here $\mathrm{BPP}^A$ is the class $\mathrm{BPP}$ for probabilistic machines with the oracle $A$ on a query tape, as in @def:phie-relativized.

::: proof
*The code.* For each $n \geq 1$ let $f_n$ be a function as in @eq:bqpc-promise. The set $A$ contains the word $x \, 1^j \, 0^{n-j}$ of length $2n$, with $|x| = n$ and $1 \leq j \leq n$, if the letter number $j$ of $f_n(x)$ is $1$. It contains no other words. Let $L$ be the set of all $1^n$ with $n \geq 1$ for which the hidden word of $f_n$ is not $0^n$.

*$L \in \mathrm{BQP}^A$.* A circuit asks $f_n$ with $n$ questions to $A$: for $j = 1, \dots, n$ it changes the letter number $j$ of the second half from $0$ to $1$ and asks, with the qubit $y_j$ as the target. Then it changes these letters back. The circuit does $n + 2$ rounds on separate qubits, without the measurements. By @thm:bqpc-classical a circuit of Toffoli gates then decides if the input is $1^n$ and if the $n + 2$ results do not span the space $\{0, 1\}^n$. This is the output. If $1^n \in L$, the answer is always $1$, since all results lie in $V_s$. If $1^n \notin L$, it is $1$ with probability less than $\frac14$ (@lem:bqpc-span). For all inputs that are not in $\{1\}^*$, and for $n = 0$, it is $0$.

*$L \notin \mathrm{BPP}^A$.* As in @sec:phie-two-oracles there is a list $M_1, M_2, \dots$ of probabilistic oracle machines with clocks. With each oracle $M_i$ runs in time $p_i$, for a polynomial $p_i$. Each set of $\mathrm{BPP}^A$ is decided with error at most $\frac13$ by some $M_i$ with the oracle $A$. Start with $f_n(x) = x$ for all $n$. In stage $i \geq 1$ choose the least $n_i$ with
$$ n_i > n_{i-1} , \qquad 2 n_i > p_j(n_j) \ \text{ for all } j < i , \qquad p_i(n_i)^2 < \tfrac23 (2^{n_i} - 1) , $$ {#eq:bqpc-stage}
where $n_0 = 0$. Now let $f_{n_i}$ run through all functions with the promise, and leave the other $f_n$ as they are. On $1^{n_i}$ the machine $M_i$ asks at most $p_i(n_i)$ words, and each answer needs at most one value of $f_{n_i}$. By Part 3 of @thm:bqpc-simon it cannot be right with probability at least $\frac23$ for each of these functions. We fix $f_{n_i}$ as the first function for which it is not.

The later stages change $A$ only in words of length $2 n_k > p_i(n_i)$ with $k > i$, and $M_i$ on $1^{n_i}$ never asks such a word. So also with the final $A$ the machine $M_i$ does not decide $L$ with error at most $\frac13$. Each stage is a finite search, so $A$ is decidable.
:::

Each promise holds for all $n$, so $L$ is defined for every input. By the remark after @thm:bqpc-pp we have $\mathrm{BQP}^A \subseteq \mathrm{PP}^A$ for each $A$, where $M$ asks the oracle when a path passes a question. A proof of $\mathrm{BQP} = \mathrm{BPP}$ that stays valid with every oracle would contradict the corollary.

::: check chk:bqpc-simon
1. Let $n = 3$ and $s = 111$. Which results $y$ can occur?
2. Why does a randomized algorithm gain nothing if it asks the same word twice?
3. In the proof of @cor:bqpc-simon-oracle, why must the functions $f_n$ fulfil the promise also for the lengths that no stage uses?
:::
