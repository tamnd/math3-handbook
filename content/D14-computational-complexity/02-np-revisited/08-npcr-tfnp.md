---
title: Search problems with a promise of a solution
---

For factoring, each number has a solution: every $N \geq 2$ is a product of primes. The difficulty is to find it. This section shows that such problems are probably not NP-hard. For this we need short proofs that a number is a prime.

## A certificate for a prime

By Fermat's little theorem $b^{p-1} \equiv 1 \pmod p$ for each prime $p$ and each $b$ that $p$ does not divide (@thm:fermat-little). V. R. Pratt found in 1975 that a single $g$ and the prime factors of $p - 1$ prove that $p$ is prime [@pratt1975]. To show that a suitable $g$ always exists, we count roots.

::: lemma lem:npcr-generator (A generator modulo a prime) {lean="none: Mathlib has Part 2 as reverse_lucas_primality"}
Let $p$ be a prime.

1. A polynomial of degree $d$ with integer coefficients, whose leading coefficient is not divisible by $p$, has at most $d$ roots among the residues modulo $p$.
2. There is a $g$ with $g^{p-1} \equiv 1$ and $g^{(p-1)/q} \not\equiv 1 \pmod p$ for each prime $q$ that divides $p - 1$.
:::

::: proof
1. Induction on $d$. For $d = 0$ there is no root. Let $d \geq 1$ and let $r$ be a root of $F$ modulo $p$. The difference $X^i - r^i$ is a multiple of $X - r$ for each $i$. So $F(X) - F(r) = (X - r) \, G(X)$, where $G$ has integer coefficients, degree $d - 1$ and the same leading coefficient. If $s$ is another root, then $p$ divides $(s - r) \, G(s)$, but it does not divide $s - r$. By Euclid's lemma (@thm:euclid-lemma) $s$ is a root of $G$. So $F$ has at most $1 + (d - 1)$ roots.

2. For $p = 2$ take $g = 1$. Otherwise let $q$ be a prime divisor of $p - 1$, and let $q^e$ be the highest power of $q$ that divides $p - 1$. By Part 1 at most $\frac{p-1}q < p - 1$ residues are roots of $X^{(p-1)/q} - 1$. So there is a $b_q$ that $p$ does not divide with $b_q^{(p-1)/q} \not\equiv 1$. Let $c_q = b_q^{(p-1)/q^e}$. Then
$$ c_q^{\,q^e} \equiv 1 \quad \text{and} \quad c_q^{\,q^{e-1}} \not\equiv 1 \pmod p . $$ {#eq:npcr-prime-power-order}
Let $g$ be the product of the $c_q$ for all prime divisors $q$ of $p - 1$. Then $g^{p-1} \equiv 1$. Now fix $q$. For each other prime divisor $q'$, the exponent $\frac{p-1}q$ is still a multiple of the full power of $q'$, so $c_{q'}^{(p-1)/q} \equiv 1$. So $g^{(p-1)/q} \equiv c_q^{(p-1)/q} = a^s$, where $a = c_q^{\,q^{e-1}}$ and $s = \frac{p-1}{q^e}$. If this were $1$, then $a^s \equiv 1$ and $a^q \equiv 1$. Since $q$ does not divide $s$, there are integers $i, j$ with $is + jq = 1$, and so $a \equiv (a^s)^i (a^q)^j \equiv 1$, against @eq:npcr-prime-power-order.
:::

::: proposition prop:npcr-pratt (Pratt certificates) {lean="lucas_primality"}
Let $M \geq 2$, and let $g$ be an integer with $g^{M-1} \equiv 1$ and $g^{(M-1)/q} \not\equiv 1 \pmod M$ for each prime $q$ that divides $M - 1$. Then $M$ is a prime.
:::

::: proof
Let $k \geq 1$ be the least exponent with $g^k \equiv 1 \pmod M$. Division with remainder shows that $k$ divides $M - 1$. If $k < M - 1$, then some prime $q$ divides $\frac{M-1}k$, so $k$ divides $\frac{M-1}q$, and $g^{(M-1)/q} \equiv 1$, a contradiction. So $k = M - 1$, and the powers $g^0, g^1, \dots, g^{M-2}$ are different modulo $M$. They are $M - 1$ residues, and none is $0$. So each residue except $0$ is a power of $g$ and has an inverse. A divisor $d$ of $M$ with $1 < d < M$ has no inverse modulo $M$. So $M$ is a prime.
:::

To check a certificate, we must know that the factors $q$ are primes. So each odd $q$ gets a certificate of its own, and so on. This gives a tree of primes. Let $\nu(p)$ be the number of its nodes, where the prime $2$ needs no node. We claim $\nu(p) \leq \log p$ for each odd prime $p$. If the odd prime factors of $p - 1$, with repetitions, are $q_1, \dots, q_k$, then $2 q_1 \cdots q_k \leq p - 1$. By induction $\nu(p) \leq 1 + \sum_i \log q_i \leq 1 + \log \frac{p-1}2 < \log p$. Each node holds $p$, $g$ and the factors of $p - 1$, which are $O(\log p)$ digits. So the whole certificate has $O(\log^2 p)$ digits. The powers are computed by repeated squaring, so the check takes time polynomial in $\log p$.

## Factoring

Let $\mathrm{FACTOR}$ be the set of all pairs $\langle N, d \rangle$ with $N \geq 1$ such that $N$ has a divisor $e$ with $1 < e \leq d$. Numbers are written in binary.

::: proposition prop:npcr-factoring (Factoring has short proofs for both answers) {lean="none: Mathlib has no classes NP and coNP"}
$\mathrm{FACTOR} \in \mathrm{NP} \cap \mathrm{coNP}$. If $\mathrm{FACTOR}$ is NP-complete, then $\mathrm{NP} = \mathrm{coNP}$.
:::

::: proof
*Answer yes.* The certificate is $e$. The verifier divides.

*Answer no.* The certificate consists of the primes $p_1, \dots, p_k$ with $N = p_1 \cdots p_k$ and a Pratt certificate for each. The verifier multiplies, checks the certificates, and checks that all $p_i > d$. Since $k \leq \log N$, all this takes polynomial time. A certificate exists for each $N \geq 2$ by @lem:npcr-generator. It proves the answer no: each divisor $e > 1$ of $N$ has a prime factor, which is one of the $p_i$ by unique factorization (@thm:fundamental-theorem-arithmetic). So $e \geq p_i > d$. For $N = 1$ the answer is always no.

*NP-completeness.* Suppose that each $A \in \mathrm{NP}$ reduces to $\mathrm{FACTOR}$ by some $f$. Then the same $f$ reduces the complement of $A$ to the complement of $\mathrm{FACTOR}$, which is in $\mathrm{NP}$. So the complement of $A$ is in $\mathrm{NP}$. This holds for each $A \in \mathrm{NP}$, and so $\mathrm{NP} = \mathrm{coNP}$.
:::

::: example ex:npcr-10403 (No divisor up to 100)
We prove that $\langle 10\,403, 100 \rangle \notin \mathrm{FACTOR}$. The certificate starts with $10\,403 = 101 \cdot 103$, and both factors are larger than $100$.

| Prime $p$ | $p - 1$ | $g$ | Powers $g^{(p-1)/q}$ modulo $p$ |
| --- | --- | --- | --- |
| $101$ | $2^2 \cdot 5^2$ | $2$ | $2^{50} \equiv 100$, $2^{20} \equiv 95$ |
| $5$ | $2^2$ | $2$ | $2^2 \equiv 4$ |
| $103$ | $2 \cdot 3 \cdot 17$ | $5$ | $5^{51} \equiv 102$, $5^{34} \equiv 56$, $5^6 \equiv 72$ |
| $3$ | $2$ | $2$ | $2^1 \equiv 2$ |
| $17$ | $2^4$ | $3$ | $3^8 \equiv 16$ |

One also checks $g^{p-1} \equiv 1$ in each row. For so small a number, trial division by the $25$ primes up to $100$ is also fast. But the digits in such a certificate grow at most like $\log^2 N$, and the number of trial divisions grows like a power of $N$.
:::

The program in `examples/D14/npsets/pratt.go` makes and checks such certificates.

## The class TFNP

A search problem asks for a word $y$ that fits to $x$. We now look at those problems for which some $y$ always exists.

::: definition def:npcr-tfnp (Class TFNP) {lean="none: Mathlib has no classes of search problems"}
Let $R$ be a set of pairs of words that can be decided in polynomial time, and let $p$ be a polynomial. Suppose that for each $x$ there is a $y$ with $|y| \leq p(|x|)$ and $(x, y) \in R$. The [[tfnp-class|**class TFNP**]] consists of the search problems for all such $R$: given $x$, find some $y$ with $|y| \leq p(|x|)$ and $(x, y) \in R$.

A *solver* for $R$ is a function that maps each $x$ to such a $y$. A search problem $R$ is *NP-hard* if there is a machine $M$ that decides $\mathrm{SAT}$ in polynomial time with the help of any solver $s$ for $R$: it may write words $x$ and gets the answer $s(x)$ in one step.
:::

Factoring is in $\mathrm{TFNP}$: take the pairs of a number and its list of prime factors, with certificates. In general the promise that a solution exists comes from a theorem. If the theorem has a proof that finds the solution fast, the problem is easy. The interesting cases have a proof that counts or follows a long path.

::: example ex:npcr-odd-vertex (Another odd vertex)
In a finite graph the number of vertices of odd degree is even. So if we know one odd vertex, there is another one. Let the vertices be the words with $n$ letters. The input contains a small machine that computes the list of the neighbors of a vertex, and a time bound in strokes. The list has at most two words, and an edge counts only if each of its ends names the other. Then the graph consists of paths and cycles, and an odd vertex is the end of a path. We can walk from the known end to the other end, as in @fig:npcr-tfnp. But the path can have almost $2^n$ vertices. Nobody knows a method that is always faster than exponential time.
:::

::: figure fig:npcr-tfnp {fig=d14-npcr-tfnp width=0.8}
A graph on the $16$ words of length $4$ in which each vertex has at most two neighbors. The vertex $0000$ has degree $1$ and is known. The other end of its path is $1101$, and it is a solution. The two ends of the second path are solutions too, but a walk from $0000$ never finds them.
:::

::: proposition prop:npcr-tfnp (Problems in TFNP are probably not NP-hard) {lean="none: Mathlib has no classes of search problems"}
If some problem in $\mathrm{TFNP}$ is NP-hard, then $\mathrm{NP} = \mathrm{coNP}$.
:::

::: proof
Let $R$ be the problem, with the polynomial $p$, and let $M$ decide $\mathrm{SAT}$ with any solver for $R$. We give certificates for the formulas that are not satisfiable. A certificate for $\varphi$ is a list $y_1, \dots, y_k$ of answers. The verifier runs $M$ on $\varphi$. When $M$ asks its $i$-th question $x_i$, the verifier checks that $|y_i| \leq p(|x_i|)$ and $(x_i, y_i) \in R$, and that $y_i = y_l$ if $x_i = x_l$ was asked before. Then it goes on with the answer $y_i$. It accepts if all checks succeed and $M$ says that $\varphi$ is not satisfiable. This takes polynomial time.

If $\varphi$ is not satisfiable, take any solver $s$. The list of its answers is a certificate. Conversely let the verifier accept some list. The answers in the list are part of a solver: for all other words take some solution, which exists because $R$ is in $\mathrm{TFNP}$. With this solver $M$ gives the right answer. So $\varphi$ is not satisfiable.

So the complement of $\mathrm{SAT}$ is in $\mathrm{NP}$. Each set in $\mathrm{coNP}$ reduces to it, so $\mathrm{coNP} \subseteq \mathrm{NP}$. Taking complements, we get $\mathrm{NP} \subseteq \mathrm{coNP}$.
:::

This is due to N. Megiddo and C. H. Papadimitriou [@megiddopapadimitriou1991]. So we need other notions of hardness for $\mathrm{TFNP}$. Papadimitriou ordered the problems by the theorem that promises the solution [@papadimitriou1994a]. His class $\mathrm{PPAD}$ contains the search problems that reduce to a version of @ex:npcr-odd-vertex with directed edges: each vertex has at most one edge in and one edge out, a start without an edge in is known, and another end is wanted.

J. F. Nash proved that each finite game has an equilibrium: a choice of random strategies such that no player gains if only this player changes. C. Daskalakis, P. W. Goldberg and C. H. Papadimitriou [@daskalakis2009], and X. Chen, X. Deng and S.-H. Teng [@chendengteng2009] for games with two players, proved that the search for an equilibrium is complete for $\mathrm{PPAD}$. For three or more players one asks for a good approximation, since the numbers can be irrational. We state these results without proof. On 24 December 2026 no algorithm in polynomial time is known for any problem that is complete for $\mathrm{PPAD}$, and no proof that there is none.

The proof of @prop:npcr-tfnp relativizes: the verifier runs $M$ and tests pairs, and both can use an oracle.

::: check chk:npcr-tfnp
1. Check that $g = 3$ does not prove with @prop:npcr-pratt that $13$ is prime. Does $g = 2$ do it?
2. Why must the verifier in the proof of @prop:npcr-tfnp test that equal questions have equal answers?
3. In a graph as in @ex:npcr-odd-vertex, is the problem "find the other end of the path that starts at the known vertex" in $\mathrm{TFNP}$ by the same argument?
:::
