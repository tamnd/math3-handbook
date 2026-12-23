---
title: Verifiers and NP
---

## Certificates and verifiers

No algorithm in polynomial time is known for CLIQUE. But if someone claims that $G$ has a clique of $k$ vertices and names the vertices, the claim is easy to check: test that there are $k$ different vertices and that each pair is joined. The list of vertices is a certificate of the yes answer. The check is fast, and the certificate is short.

::: definition def:npc-verifier (Verifier)
A **verifier** for a decision problem $L$ is an algorithm $V$ with two inputs, together with a polynomial $p$, such that $V$ runs in time polynomial in $|x|$ and, for all $x$,
$$
x \in L \iff \text{there is } y \in \{0, 1\}^* \text{ with } |y| \le p(|x|) \text{ and } V(x, y) = 1 .
$$
A string $y$ with $V(x, y) = 1$ is a certificate for $x$.
:::

::: lean def:npc-verifier
:::

Both directions matter. A yes instance has at least one certificate. A no instance has none, so no string can fool the verifier. The definition says nothing about how to find a certificate.

::: definition def:npc-class-np (The class NP)
The **class NP** is the set of the decision problems that have a verifier.
:::

::: lean def:npc-class-np
:::

The name stands for nondeterministic polynomial time. A nondeterministic Turing machine may have several moves in a configuration, and it accepts $x$ if some run accepts. A problem is in NP exactly when a nondeterministic machine decides it in polynomial time. The certificate is the record of the choices of an accepting run. This chapter uses verifiers, which need no new kind of machine.

## Four problems in NP

@fig:npc-verifier shows the verifier for CLIQUE. Its certificate is a list of $k$ vertices, at most $n \lceil \log_2 (n + 1) \rceil$ bits. It tests that the vertices are distinct and pairwise adjacent, with $O(k^2)$ lookups in the matrix.

::: figure fig:npc-verifier {fig=d12-npc-verifier width=0.95}
A verifier for CLIQUE. The instance is a graph and $k = 4$, and the certificate is the list 1, 2, 4, 5. The verifier tests the six pairs within a bounded number of steps and answers yes.
:::

::: algorithm alg:npc-verify-clique (Verify a clique)
Input: a graph $G$, a number $k$ and a list $c$.

1. if $c$ does not have $k$ entries: return 0
2. for each pair $i < j$ of places in $c$:
3. $\quad$ if $c_i = c_j$ or $c_i c_j$ is not an edge of $G$: return 0
4. return 1
:::

```go file=examples/D12/np/verify.go region=verify-clique
if len(c) != k {
    return false
}
for i, u := range c {
    if u < 0 || u >= len(g) {
        return false
    }
    for _, v := range c[:i] {
        if u == v || !g[u][v] { // distinct and adjacent
            return false
        }
    }
}
return true
```

For HAM-CYCLE the certificate is an order $v_1, \dots, v_n$ of the vertices. The verifier tests that each vertex occurs once and that $v_i v_{i+1}$ is an edge for each $i$, with $v_{n+1} = v_1$. Then the order is a [[hamiltonian-cycle|Hamiltonian cycle]] (@def:hamiltonian-cycle). The graph needs at least 3 vertices for this.

::: algorithm alg:npc-verify-hamiltonian (Verify a Hamiltonian cycle)
Input: a graph $G$ with $n \ge 3$ vertices and a list $c$ of length $n$.

1. for $i = 1, \dots, n$:
2. $\quad$ if $c_i$ was seen before: return 0
3. $\quad$ mark $c_i$ as seen; if $c_i c_{i+1}$ is not an edge, with $c_{n+1} = c_1$: return 0
4. return 1
:::

```go file=examples/D12/np/verify.go region=verify-hamiltonian
n := len(g)
if n < 3 || len(c) != n {
    return false
}
seen := make([]bool, n)
for i, v := range c {
    if v < 0 || v >= n || seen[v] {
        return false
    }
    seen[v] = true
    if !g[v][c[(i+1)%n]] {
        return false
    }
}
return true
```

For SUBSET-SUM the certificate is the set $S$ of indices, and the verifier adds the $a_i$ for $i \in S$ and compares the sum with $t$. The sum has at most $\log_2 n$ more bits than the largest $a_i$, so the additions take time polynomial in the size of the input.

::: algorithm alg:npc-verify-subset-sum (Verify a subset sum)
Input: numbers $a_1, \dots, a_n$, a target $t$ and a list $c$ of indices.

1. set $\sigma = 0$; for each $i$ in $c$:
2. $\quad$ if $i$ is not in $\{1, \dots, n\}$ or occurred before in $c$: return 0
3. $\quad$ set $\sigma = \sigma + a_i$
4. return 1 if $\sigma = t$, else 0
:::

```go file=examples/D12/np/verify.go region=verify-subset-sum
used := make([]bool, len(a))
sum := 0
for _, i := range c {
    if i < 0 || i >= len(a) || used[i] {
        return false
    }
    used[i] = true
    sum += a[i]
}
return sum == t
```

The fourth problem is COMPOSITE, the set of the composite numbers $x \ge 4$, written in binary. A certificate is a divisor $d$ with $1 < d < x$. The verifier divides $x$ by $d$ and tests that the remainder is 0. Long division of numbers of $N$ bits takes $O(N^2)$ bit operations, so COMPOSITE is in NP. Its complement, the primes, also have short certificates, but they are harder to find. The Link section at the end of the chapter gives them.

The tests in `np_test.go` check that each verifier accepts a true certificate and rejects changed ones: a repeated vertex, a missing edge, an index used twice. For CLIQUE they compare the verifier with a direct test on random graphs.

## P, NP and EXP

::: theorem thm:npc-p-in-np (P is in NP) {lean="none: the proof turns a decider into a verifier that ignores the certificate, and Mathlib has no composition of machines with several stacks"}
$\mathrm{P} \subseteq \mathrm{NP}$.
:::

::: proof
Let a machine $M$ decide $L$ in polynomial time. Let $V(x, y)$ run $M$ on $x$ and ignore $y$, and let $p = 0$. Then $V$ runs in polynomial time. If $x \in L$, the empty string is a certificate. If $x \notin L$, then $V(x, y) = 0$ for all $y$.
:::

Let EXP be the set of the problems that a machine decides in time $O(2^{n^k})$ for a constant $k$. The certificates give a bound for NP.

::: theorem thm:npc-np-in-exp (NP is in EXP) {lean="none: the proof runs the verifier on every certificate, and Mathlib has no composition of machines with several stacks"}
$\mathrm{NP} \subseteq \mathrm{EXP}$.
:::

::: proof
Let $V$ and $p$ be a verifier for $L$, where $V$ takes at most $q(n)$ steps on inputs $x$ of length $n$. On input $x$, run $V(x, y)$ for each string $y$ of length at most $p(n)$, and accept if one run returns 1. This decides $L$ by @def:npc-verifier. There are $2^{p(n) + 1} - 1$ strings $y$, and each run takes $q(n)$ steps, plus the time to write $y$. The total is $O(2^{p(n) + 1} (q(n) + p(n)))$, which is $O(2^{n^k})$ for a suitable $k$.
:::

For most problems in NP, the best known algorithm is the search through all certificates, up to improvements in the base of the exponential. An example is the $O(2^n n^2)$ table of @thm:dyp-held-karp against the $(n - 1)!$ tours. Whether $\mathrm{P} = \mathrm{NP}$ is open. Most researchers believe that $\mathrm{P} \ne \mathrm{NP}$: that finding a certificate can be much harder than checking one [@fortnow2009].

::: check chk:npc-np
1. Give a certificate that the graph of @fig:npc-verifier has a Hamiltonian cycle.
2. What is a certificate for the problem "does $G$ have an independent set of $k$ vertices"? How long is it?
3. For the instance $(3, 34, 4, 12, 5, 2;\ 9)$ of SUBSET-SUM, give two certificates.
:::
