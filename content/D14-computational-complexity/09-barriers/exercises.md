---
title: Exercises
---

::: exercise exr:barr-nl-conl {level=1}
Show that $\mathrm{NL}^A = \mathrm{coNL}^A$ for each set $A$, with the machines of @def:barr-relativizing. Which line of the proof of @thm:spcx-immerman-szelepcsenyi uses the oracle, and why does it use that the query tape counts as space?
:::

::: exercise exr:barr-p-poly {level=1}
Show that $\mathrm{P}^A \subseteq \mathrm{P/poly}^A$ for each set $A$, where the circuits of $\mathrm{P/poly}^A$ have gates for $A$ as in @def:barr-relativizing. The query word can have any length up to the time bound. How does the circuit deal with this?
:::

::: exercise exr:barr-count-tables {level=1}
(a) How many truth tables of $n$ variables are there? (b) How many functions of two variables depend on both variables? (c) A property is large with the constant $c = 1$. At least how many functions of $10$ variables does it contain, for $n = 10$ large enough?
:::

::: exercise exr:barr-and {level=1}
Let $f(x_1, x_2) = x_1 \wedge x_2$. (a) Find its multilinear extension over $\mathbb{F}_5$ and the value at $(3, 3)$. (b) Give a second extension with degree at most $2$ in each variable, and compute its value at $(3, 3)$.
:::

::: exercise exr:barr-bpp {level=2}
Find a set $A$ with $\mathrm{P}^A = \mathrm{BPP}^A \neq \mathrm{NP}^A$ in two steps. (a) Show that $\mathrm{BPP}^A \subseteq \mathrm{P}^A$ with probability $1$ for a random oracle $A$: take the coins of the machine from the answers of $A$ to words that are too long for the machine to ask. (b) Combine (a) with @thm:barr-random-oracle.
:::

::: exercise exr:barr-np-pspace {level=2}
Let $A = \mathrm{TQBF}$. (a) Show $\mathrm{NP}^A = \mathrm{PSPACE}^A$, with every step. (b) Show $\mathrm{NP}^A = \mathrm{coNP}^A$ and $\Sigma_k^{p, A} = \mathrm{P}^A$ for all $k$. (c) Where does (a) use that the cells of the query tape count as space?
:::

::: exercise exr:barr-zero-one {level=2}
Without @thm:barr-random-oracle, show that the event $\mathrm{P}^A = \mathrm{NP}^A$ has the probability $0$ or $1$ for a random oracle $A$. (Hint: change $A$ at finitely many words, and use @thm:indep-kolmogorov-01.) Does the same argument work for $\mathrm{NP}^A = \mathrm{coNP}^A$?
:::

::: exercise exr:barr-mcsp-np {level=2}
(a) Write out the proof that $\mathrm{MCSP} \in \mathrm{NP}$: the code of a circuit, the length of the certificate, and the time of the check. (b) In a second problem the input is a circuit $C$ with $n$ inputs and a number $s$. The question is if some circuit with at most $s$ gates computes the same function as $C$. Show that this problem is in $\Sigma_2^p$.
:::

::: exercise exr:barr-not-useful {level=2}
Show that each of the following properties is constructive and large, and find a function with a small circuit in it. (a) $f(0^n) = 0$. (b) $f$ has the value $1$ on an odd number of words. Is (b) useful against disjunctions of conjunctions, with the number of conjunctions as the size?
:::

::: exercise exr:barr-not-large {level=2}
(a) Let $\mathcal{P}_n$ contain the parity of $n$ variables and its negation. Show that $\mathcal{P}$ is constructive and useful against circuits of each constant depth $d$, and that it is not large. (b) Fix $d \geq 2$ and $S$, and suppose that the parity of $n$ variables has no circuit of depth $d + 3$ with at most $2S + 5$ gates. Show that at least half of all functions of $n$ variables have no circuit of depth $d$ with at most $S$ gates. Why does this not give a natural proof?
:::

::: exercise exr:barr-unique {level=2}
(a) Prove by induction on $n$ that a multilinear polynomial over a field that is $0$ at all words of $\{0, 1\}^n$ is the zero polynomial. (b) Let $p$ be a prime. How many polynomials over $\mathbb{F}_p$ in $n$ variables, with degree at most $2$ in each variable, extend a given function on $\{0, 1\}^n$?
:::

::: exercise exr:barr-up {level=2}
A set is in $\mathrm{UP}^A$ if a nondeterministic machine with the oracle $A$ decides it in polynomial time and has at most one accepting path on each input. (a) Show $\mathrm{P}^B \neq \mathrm{UP}^B$ for the set $B$ of @thm:phie-baker-gill-solovay. (b) The machine for $L_A$ in @sec:barr-random-oracle guesses a witness. Compute the probability that it has at most one accepting path on $1^{10}$ for a random oracle. (c) Show that it has at most one accepting path on all inputs with probability $0$.
:::

::: exercise exr:barr-fix-polynomial {level=2}
Let $K$ be a field with at least $3$ elements, and let $V$ be the space of polynomials over $K$ in $n$ variables with degree at most $2$ in each variable. (a) Show that the values at the $3^n$ points of $\{0, 1, c\}^n$, for some $c \in K \setminus \{0, 1\}$, fix each polynomial of $V$. (b) Show that no set of fewer than $3^n$ points does. (c) A machine knows that the polynomial extends a known function on the words. How many further points fix it, and why is this number also necessary?
:::

::: exercise exr:barr-parity-natural {level=3}
Take as given this consequence of Håstad's method. For all $d$ and $k$ there are $\delta > 0$ and $n_0$ with the following property. Let $n \geq n_0$, and take a circuit of depth $d$ with at most $n^k$ gates and $n$ inputs. Then one can fix the values of some of its inputs so that the circuit becomes constant and at least $n^\delta$ inputs stay free. Let $r(n) = \lceil 2 \log_2 n \rceil + 1$, and let $\mathcal{R}_n$ contain the functions that are constant on no subcube of dimension $r(n)$. Show that $\mathcal{R}$ is natural and useful against circuits of each constant depth and polynomial size, and that the parity has it.
:::

::: exercise exr:barr-factoring {level=3}
Take as given this fact, which combines the generators of C9 with the construction of Goldreich, Goldwasser and Micali. Suppose that for some $\delta > 0$ and all large $n$ no circuit of size $2^{n^\delta}$ finds the two factors of at least a part $2^{-n^\delta}$ of the products of two primes with $\lceil n/2 \rceil$ bits each. Then for some $\varepsilon > 0$ there is a family in $\mathrm{P/poly}$ that is pseudorandom against circuits of size $2^{k^\varepsilon}$. (a) Show that @cor:barr-mcsp stays true with $\mathrm{BPP}$ in place of $\mathrm{P}$. (b) Conclude: if $\mathrm{MCSP} \in \mathrm{BPP}$, then for each $\delta > 0$ there are infinitely many $n$ with a circuit of size $2^{n^\delta}$ that factors a part $2^{-n^\delta}$ of these products.
:::

::: exercise exr:barr-np-conp-oracle {level=3}
Build a set $A$ with $\mathrm{P}^A \neq \mathrm{NP}^A \cap \mathrm{coNP}^A$. (Hint: let $A$ have exactly one word of each length $n \geq 1$, and let $L_A$ contain $1^n$ if this word begins with $1$. Choose the word at some lengths as in @thm:phie-baker-gill-solovay.)
:::

::: exercise exr:barr-size-random {level=2 compute=true}
(a) Use `Size` from `examples/D14/barriers/size.go` on all $256$ tables of three variables, and check the numbers $5, 33, 114, 80, 24$ of @sec:ckts-opening. (b) What is the mean size of a random function of three variables? (c) With which probability does a random function need at least as many gates as $x_1 \oplus x_2 \oplus x_3$?
:::

::: exercise exr:barr-lean {level=2 lean=true}
Prove in Lean that the multilinear polynomial of @eq:barr-multilinear agrees with the function at each word. A word is a map `v : Fin n → Bool`, and the letter `v i` is the element $1$ or $0$ of the ring.

```lean
import Mathlib

open Finset

theorem extension_agrees {R : Type*} [CommRing R] {n : ℕ} (f : (Fin n → Bool) → R)
    (v : Fin n → Bool) :
    (∑ w, f w * ∏ i, (if w i then (if v i then (1 : R) else 0)
      else 1 - (if v i then (1 : R) else 0))) = f v := by
  sorry
```
:::
