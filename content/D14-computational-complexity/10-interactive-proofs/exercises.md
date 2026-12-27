---
title: Exercises
---

::: exercise exr:ipsp-three-graphs {level=1}
Three graphs $G_0, G_1, G_2$ have the vertices $1, \dots, n$ with $n \geq 1$. You want to be convinced that no two of them are isomorphic. You choose $i \in \{0, 1, 2\}$ and a permutation $\pi$ uniformly, send $\pi(G_i)$ and accept the answer $i$. How large is the best chance of a prover if exactly two of the graphs are isomorphic, and if all three are? How many runs bring the error to at most $\frac13$?
:::

::: exercise exr:ipsp-few-coins {level=1}
Show that $\mathrm{NP} \subseteq \mathrm{MA}$ with error $0$. Then show: if $D$ in Part 1 of @def:ipsp-am looks only at the first $\lfloor c \log n \rfloor$ letters of $r$, for a constant $c$ and all $n \geq 2$, then the set is in $\mathrm{NP}$.
:::

::: exercise exr:ipsp-product {level=1}
Let $A, B \in \mathrm{IP}$. Show that $A \cap B$ and $A \cup B$ are in $\mathrm{IP}$ by running two verifiers one after the other.
:::

::: exercise exr:ipsp-clause {level=1}
Find the polynomial of the clause $x_1 \lor \lnot x_2 \lor x_3$ by @eq:ipsp-arithmetic and multiply it out. What is its sum over $\{0, 1\}^3$, and why? What does the rule for $\lor$ give for $x_1 \lor x_1$?
:::

::: exercise exr:ipsp-colours {level=2}
You have a red and a green ball that are otherwise equal. Your friend cannot see colours and does not believe that the balls differ. Describe a protocol that convinces your friend with an error of at most $10^{-6}$. What corresponds to the graphs, to the permutation and to the coin in @thm:ipsp-gni? What does your friend still not know at the end?
:::

::: exercise exr:ipsp-one-sided {level=2}
(a) Show that each set in $\mathrm{IP}$ has a verifier with completeness $1$. (b) Show that a set is in $\mathrm{NP}$ if it has a verifier with soundness error $0$ and completeness $\frac23$.
:::

::: exercise exr:ipsp-gap {level=2}
Let $s$ be a polynomial with $s(n) \geq 1$, and let $a(n)$ be a rational number in $[0, 1]$ that is computed from $1^n$ in polynomial time. Change Part 1 of @def:ipsp-am: for $x \in A$ some $y$ has probability at least $a(n) + \frac{1}{s(n)}$, and for $x \notin A$ each $y$ has probability at most $a(n)$. Show that the class is still $\mathrm{MA}$.
:::

::: exercise exr:ipsp-conp-am {level=2}
Suppose that the set of the 3-CNFs without a satisfying assignment has a protocol with public coins and at most $100$ messages, with errors at most $\frac13$. Show that $\mathrm{PH} = \Sigma_2^p$. Why does @sec:ipsp-sum-check not give such a protocol?
:::

::: exercise exr:ipsp-triangles {level=2}
A graph has $n = 2^l$ vertices with $l \geq 1$, named by the words of length $l$. Write the number of its triangles as a sum over $\{0, 1\}^{3l}$ of a polynomial of degree at most $2$ in each variable. Give a protocol with $3l$ rounds and error at most $\frac13$ in which the honest prover takes polynomial time in $n$ and the verifier multiplies and adds $O(n^2 l)$ times, besides the search for a prime.
:::

::: exercise exr:ipsp-three-values {level=2}
Change the sum-check protocol for sums over $\{0, 1, 2\}^n$ in the place of $\{0, 1\}^n$, for a prime $p \geq 3$. What is the error? For which $p$ does the protocol prove the number of $x \in \{0, 1, 2\}^n$ with $g(x) = 1$, if $g$ has only the values $0$ and $1$ there?
:::

::: exercise exr:ipsp-prover-power {level=2}
Show that an oracle in $\mathrm{\#P}$ is enough for the honest prover of @thm:ipsp-sharp-sat: a deterministic machine with such an oracle computes the answers in polynomial time.
:::

::: exercise exr:ipsp-degree {level=2}
Let $n \geq 2$. (a) Compute $\forall_2 \forall_3 \cdots \forall_n \, x_1$ without linearization, as a polynomial over the integers. (b) Compute the row $\Lambda_1 \forall_2 \Lambda_1 \forall_3 \cdots \Lambda_1 \forall_n \, x_1$. (c) A verifier uses a prime $p \leq 2^{n-1}$ and no linearization. Why does the proof of soundness say nothing?
:::

::: exercise exr:ipsp-np-bpp {level=2}
Show that $\mathrm{NP}^{\mathrm{BPP}} \subseteq \mathrm{MA}$, where $\mathrm{NP}^{\mathrm{BPP}}$ is the union of all $\mathrm{NP}^B$ with $B \in \mathrm{BPP}$.
:::

::: exercise exr:ipsp-perfect {level=3}
Show that each set in $\mathrm{MA}$ has a protocol as in @def:ipsp-am in which some $y$ is accepted with probability $1$ for each $x \in A$. Conclude that $\mathrm{MA} \subseteq \Sigma_2^p$. (Hint: Merlin also sends shifts, as in @thm:bppr-sigma-two.)
:::

::: exercise exr:ipsp-no-toda {level=3}
Prove $\mathrm{PH} \subseteq \mathrm{IP}$ in two ways without @thm:shrp-toda and without @thm:spcx-tqbf: (a) from @lem:ipsp-shen and the complete sets of @thm:phie-sigma-sat; (b) from @thm:ipsp-sharp-sat and @thm:shrp-ph-parity.
:::

::: exercise exr:ipsp-upper {level=4}
Let $S \subseteq \{0, 1\}^m$ with $S \neq \emptyset$. The verifier has a uniform random element $r$ of $S$ that the prover does not see. The prover claims $|S| \leq K$ for an integer $K \geq 1$. The verifier chooses $k$ with $2^{k-1} < 4K \leq 2^k$ and a random affine map $h(y) = (a_1 \cdot y + b_1, \dots, a_k \cdot y + b_k)$ modulo $2$. It sends $h$ and $h(r)$ and accepts if the prover answers $r$.

1. Show that for $|S| \leq K$ some prover is right with probability at least $\frac34$.
2. Show that for each $S$ and each prover the probability is at most $\frac{2^k}{|S|}$. What follows for $|S| \geq 32K$?
3. What can the prover do if it sees $r$?
:::

::: exercise exr:ipsp-liar {level=2 compute=true}
Take the sum of @ex:ipsp-sum with $p = 101$ and the false claim $5$. The degrees in $x_1, x_2, x_3$ are $2, 1, 1$. (a) Run `SumCheck` $100\,000$ times against `Liar`, with one source `rand.New(rand.NewPCG(10, 7))` for both. How often does the liar win? (b) Compute the largest probability with which a liar can win. (c) Find the smallest prime for which the bound $\frac{2 + 1 + 1}{p}$ is at most $\frac{1}{1000}$.
:::

::: exercise exr:ipsp-lean {level=2 lean=true}
Prove in Lean that one round of the sum-check protocol is sound. Let the message $t$ and the true polynomial $s$ have degree at most $d$ and different sums of their values at $0$ and $1$. Then they agree at no more than $d$ points of the finite field $F$.

```lean
import Mathlib.Algebra.Polynomial.Roots

open Polynomial

theorem one_round {F : Type*} [Field F] [Fintype F] [DecidableEq F] (s t : F[X]) (d : ℕ)
    (hs : s.natDegree ≤ d) (ht : t.natDegree ≤ d)
    (h : t.eval 0 + t.eval 1 ≠ s.eval 0 + s.eval 1) :
    (Finset.univ.filter fun r => t.eval r = s.eval r).card ≤ d := by
  sorry
```
:::
