---
title: Exercises
---

::: exercise exr:bqpc-hadamard {level=1}
Show that $H H = I$, $H X H = Z$ and $H Z H = X$.
:::

::: exercise exr:bqpc-measure {level=1}
Two qubits are in the state $\frac{1}{\sqrt6} (\lvert 00 \rangle + 2 \lvert 01 \rangle - \lvert 10 \rangle)$. Measure (a) the first qubit, (b) the second qubit. Give the probabilities of the results and the states after them.
:::

::: exercise exr:bqpc-product {level=1}
(a) Write $\frac12 (\lvert 00 \rangle - \lvert 01 \rangle + \lvert 10 \rangle - \lvert 11 \rangle)$ as a product of two states. (b) Show that a state of two qubits with the amplitudes $a_{00}, a_{01}, a_{10}, a_{11}$ is a product exactly if $a_{00} a_{11} = a_{01} a_{10}$.
:::

::: exercise exr:bqpc-cnot {level=1}
The *controlled sign* is the gate $\lvert ab \rangle \mapsto (-1)^{ab} \lvert ab \rangle$. Build the controlled NOT from it and two Hadamard gates.
:::

::: exercise exr:bqpc-and {level=2}
We want a circuit of Toffoli gates that adds $x_1 x_2 \cdots x_n$ modulo $2$ to a qubit $y$, keeps the word $x$, and gives all work qubits back as they were. Find such a circuit with

(a) $n - 2$ work qubits that start as $0$, and $2n - 3$ gates, for $n \geq 3$;

(b) $n - 2$ work qubits that start with any word, and $4 (n-2)$ gates, for $n \geq 3$;

(c) one work qubit that starts with any letter, and $8 (n - 3)$ gates, for $n \geq 5$. Hint: the qubits of $x$ and $y$ that a part of the circuit does not use can be its work qubits for (b).
:::

::: exercise exr:bqpc-closure {level=2}
Let $A, B \in \mathrm{BQP}$. Show that (a) the complement of $A$ and (b) $A \cap B$ are in $\mathrm{BQP}$. The circuit for $A$ may change the two qubits that start as $1$.
:::

::: exercise exr:bqpc-subroutine {level=2}
Let $B \in \mathrm{BQP}$. Show that $\mathrm{BQP}^B = \mathrm{BQP}$. So $\mathrm{BQP}^{\mathrm{BQP}} = \mathrm{BQP}$, where the left side is the union of the $\mathrm{BQP}^B$ over all $B \in \mathrm{BQP}$. Hint: replace a question $u$ by a copy of $u$, a run of a circuit for $B$ on the copy, a controlled NOT, and the steps back. How far is the result from the state after the question?
:::

::: exercise exr:bqpc-deutsch-jozsa {level=2}
Let $n \geq 1$. A function $f : \{0, 1\}^n \to \{0, 1\}$ is constant, or it takes the value $1$ exactly $2^{n-1}$ times. This is the problem of D. Deutsch and R. Jozsa. (a) Decide between the two cases with one sign question and without error. (b) How many questions does a deterministic algorithm need at most, and why not fewer? (c) Show that a randomized algorithm with $3$ questions has an error of at most $\frac14$.
:::

::: exercise exr:bqpc-bernstein-vazirani {level=2}
Let $s \in \{0, 1\}^n$ and $f(x) = s \cdot x$, as in @eq:bqpc-hadamard-all. (a) Find $s$ with one sign question and without error. (b) Show that for each randomized algorithm with $q \leq n$ questions there is an $s$ that it finds with probability at most $2^{q-n}$.
:::

::: exercise exr:bqpc-no-message {level=2}
Alice has the first $k$ qubits of a state, and Bob has the other $l$ qubits. The state may be entangled. Bob measures his qubits. Show that his results have the same probabilities (a) if Alice first applies an orthogonal matrix to her qubits, (b) if she first measures them and does not tell him the result.
:::

::: exercise exr:bqpc-grover {level=2}
In Grover's algorithm let one of $N = 2^n$ places be marked, with $n \geq 1$, and let $0 < \theta < \frac{\pi}{2}$ with $\sin \theta = \frac{1}{\sqrt N}$. (a) Show that after $t$ steps the marked place has the probability $\sin^2 ((2t + 1) \theta)$. (b) Show that for $t = \lfloor \frac{\pi}{4 \theta} \rfloor$ this is at least $1 - \frac1N$, and that $t \leq \frac{\pi}{4} \sqrt N$.
:::

::: exercise exr:bqpc-unknown {level=2}
Now $M$ of the $N = 2^n$ places are marked, with $1 \leq M < N$, and $M$ is not known. Let $\sin \theta = \sqrt{M / N}$ with $0 < \theta < \frac{\pi}{2}$. (a) Choose $t \in \{0, \dots, m - 1\}$ at random and do $t$ steps. Show that a measurement gives a marked place with probability
$$ \frac12 - \frac{\sin (4 m \theta)}{4 m \sin (2 \theta)} . $$
(b) Give an algorithm with at most $\sqrt N + 2$ questions that finds a marked place with probability at least $\frac14$ for each $M \geq 1$.
:::

::: exercise exr:bqpc-garbage {level=2}
(a) Let $f : \{0, 1\}^n \to \{0, 1\}^n$ take a value twice. Show that no orthogonal matrix has $\lvert x \rangle \mapsto \lvert f(x) \rangle$ for all $x$. (b) In a round of Simon's algorithm, replace the question by a gate with $\lvert x \rangle \lvert y \rangle \lvert z \rangle \mapsto \lvert x \rangle \lvert y \oplus f(x) \rangle \lvert z \oplus x \rangle$, where $z$ starts as $0^n$. What are the probabilities of the results now?
:::

::: exercise exr:bqpc-parity {level=3}
Let $N \geq 1$. A circuit asks the letters of a word $X \in \{0, 1\}^N$ with $T$ questions $\lvert i \rangle \lvert b \rangle \mapsto \lvert i \rangle \lvert b \oplus X_i \rangle$. (a) Show that the probability of acceptance is a polynomial in $X_1, \dots, X_N$ of degree at most $2T$, on $\{0, 1\}^N$. (b) Let $P$ be a polynomial of degree less than $N$. Show that $\sum_X (-1)^{X_1 + \dots + X_N} P(X) = 0$. (c) Suppose that for each $X$ the circuit finds the parity of $X_1 + \dots + X_N$ with probability at least $\frac23$. Show that $T \geq \frac{N}{2}$. (d) Find the parity with $\lceil \frac N2 \rceil$ questions and without error.
:::

::: exercise exr:bqpc-threshold {level=3}
(a) Show that for each $A \in \mathrm{BQP}$ there is a $g \in \mathrm{\#P}$ such that a deterministic machine in polynomial time decides if $x \in A$ with the one question $g(x)$. (b) Change @def:bqpc-bqp: now $x \in A$ exactly if the result is $1$ with a probability above $\frac12$. Show that this gives the class $\mathrm{PP}$.
:::

::: exercise exr:bqpc-space {level=4}
A circuit on $n$ qubits has *depth* $d$ if it consists of $d$ layers, and the gates of one layer act on different qubits. Let $2 \leq d \leq 2^n$. A machine gets the circuit, a start word and the output qubit, and it knows that the result is $1$ with probability at least $\frac23$ or at most $\frac13$. Show that it decides which case holds in space $O(n \log d)$ and in time $d^{O(n)}$. Hint: cut the circuit in the middle, as in the proof of Savitch's theorem. How many bits do the amplitudes need? Measure the errors of the matrices in the norm.
:::

::: exercise exr:bqpc-random-circuit {level=2 compute=true}
Let $p_x$ be the probabilities of the $1024$ words after `RandomCircuit(10, 1000, rand.New(rand.NewPCG(8, 1)))` of the package `examples/D14/quantum`. (a) Compute the length of the state, the largest $p_x$ and $\sum_x p_x^2$. (b) A uniform random point $(a_1, \dots, a_N)$ of the unit sphere is $\frac{1}{|g|} (g_1, \dots, g_N)$ with independent standard normal $g_i$, and it is independent of $|g|$. Compute the mean of $\sum a_i^4$ and compare it with (a).
:::

::: exercise exr:bqpc-lean {level=3 lean=true}
Prove in Lean that a product of unitary matrices is unitary, and prove the case $r = 0$ of the no-cloning theorem, with complex amplitudes. Here `tens u v` is the product of two states, and `star ψ ⬝ᵥ φ` is the scalar product.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.UnitaryGroup

open Matrix

variable {m : Type*} [Fintype m] [DecidableEq m]

/-- The product of two vectors, as a vector on pairs. -/
def tens (u v : m → ℂ) : m × m → ℂ := fun p => u p.1 * v p.2

theorem mul_unitary {U V : Matrix m m ℂ} (hU : U ∈ unitaryGroup m ℂ)
    (hV : V ∈ unitaryGroup m ℂ) : U * V ∈ unitaryGroup m ℂ := by
  sorry

theorem no_cloning {U : Matrix (m × m) (m × m) ℂ} (hU : U ∈ unitaryGroup (m × m) ℂ)
    {e ψ φ : m → ℂ} (he : star e ⬝ᵥ e = 1)
    (hψ : U *ᵥ tens ψ e = tens ψ ψ) (hφ : U *ᵥ tens φ e = tens φ φ) :
    star ψ ⬝ᵥ φ = 0 ∨ star ψ ⬝ᵥ φ = 1 := by
  sorry
```
:::
