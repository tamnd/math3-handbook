---
title: Primal algebras and the discriminator
---

In the two-element Boolean algebra each operation on $\{0, 1\}$ is a term operation. This is functional completeness. This section asks which finite algebras share the property, and answers with @thm:jns-baker-pixley.

::: definition def:jns-primal (Primal algebra) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
A finite algebra $A$ is a **primal algebra** when for each $n \ge 1$ each operation $f \colon A^n \to A$ is a term operation of $A$.
:::

This is the definition of Burris and Sankappanavar [@burrissankappanavar1981, Chapter IV, Definition 7.2, p. 150]. Each term operation preserves each subalgebra of each power of $A$, by @prop:hsp-term-preserved (3) and (4). A nonempty subset of a power of $A$ that is closed under the constant operations contains every constant tuple. So primality is a strong condition.

::: proposition prop:jns-primal (Examples and a test) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
1. The two-element Boolean algebra $\mathbf{2}$ is primal.
2. Let $A$ be a finite algebra with a majority term. Then $A$ is primal exactly when the diagonal $\Delta_A$ and $A^2$ are the only subalgebras of $A^2$.
3. For each prime $p$, the field $\mathbb{Z}/p$, with the operations $+$, $-$, $\cdot$, $0$ and $1$, is primal.
:::

::: proof
(1) Read the complement as $\neg$. Then a formula over $\{\neg, \wedge, \vee\}$ in the variables $v_1, \dots, v_n$ is a term in $x_1, \dots, x_n$. Its Boolean function is the term operation of this term on $\mathbf{2}$. By @thm:bool-functional-completeness, each operation $\{0, 1\}^n \to \{0, 1\}$ with $n \ge 1$ arises in this way.

(2) Let $A$ be primal, and let $R$ be a subalgebra of $A^2$. Let $c \in A$. The constant operation $A \to A$ with value $c$ is a term operation, and $R$ is nonempty, so $(c, c) \in R$. Hence $\Delta_A \subseteq R$. Suppose that $R \ne \Delta_A$, and take $(a, b) \in R$ with $a \ne b$. For $(c, d) \in A^2$, some $g \colon A \to A$ has $g(a) = c$ and $g(b) = d$. It is a term operation, so $(c, d) = (g(a), g(b)) \in R$. Hence $R = A^2$. Also $\Delta_A$ and $A^2$ are subalgebras, since the operations act coordinatewise.

Conversely, let $\Delta_A$ and $A^2$ be the only subalgebras of $A^2$, and let $f \colon A^n \to A$. Then $f$ preserves $A^2$, and it preserves $\Delta_A$, since $f((a_1, a_1), \dots, (a_n, a_n)) = (f(a), f(a))$ with $a = (a_1, \dots, a_n)$. A majority term is a near-unanimity term of arity $3$. So $f$ is a term operation by @thm:jns-baker-pixley with $d = 2$.

(3) Let $A = \mathbb{Z}/p$, and put $\chi = 1 - (x - y)^{p-1}$ and $m = \chi x + (1 - \chi) z$. By Fermat's little theorem, $\chi^A(a, b) = 1$ if $a = b$ and $\chi^A(a, b) = 0$ if $a \ne b$. So $m^A(a, b, c) = a$ if $a = b$, and $m^A(a, b, c) = c$ if $a \ne b$. This gives $m(x, x, y) \approx x$ and $m(x, y, x) \approx x$. Also $m(y, x, x) \approx x$: if $y = x$ the value is $y = x$, and otherwise it is $x$. So $m$ is a majority term for $A$.

Let $R$ be a subalgebra of $A^2$ with $R \ne \Delta_A$. It contains $1 = (1, 1)$, so it contains $\Delta_A$, the set of the sums $1 + \dots + 1$. Take $(a, b) \in R$ with $a \ne b$. Then $(a - b, 0) = (a, b) - (b, b) \in R$, and $(a - b, 0)^{p-1} = (1, 0) \in R$ by Fermat's little theorem. So $(0, 1) = (1, 1) - (1, 0) \in R$. For $(c, d) \in A^2$, we get $(c, d) = (c, c)(1, 0) + (d, d)(0, 1) \in R$. So $R = A^2$, and $A$ is primal by (2).
:::

A finite lattice $L$ with at least two elements is not primal. The order $\{(a, b) : a \le b\}$ is a sublattice of $L^2$. Take $u \ne v$ in $L$; then $u \wedge v < u \vee v$. So the order contains $(u \wedge v, u \vee v)$, which is not in $\Delta_L$, and misses $(u \vee v, u \wedge v)$. By @prop:jns-primal (2), with the majority term of @prop:jns-majority-cd, $L$ is not primal. In words, each term operation of a lattice is monotone, and an operation that reverses $u \wedge v < u \vee v$ is not. @exr:jns-lattice-two-clone finds all term operations of the lattice $\mathbf{2}$.

The operation $m^A$ in the proof of (3) picks $a$ or $c$ according to whether $a = b$. Its mirror image has a name.

::: definition def:jns-discriminator (Discriminator term) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
The *discriminator* on a set $A$ is the operation on $A^3$ that sends $(a, b, c)$ to $a$ if $a \ne b$, and to $c$ if $a = b$. A **discriminator term** for an algebra $A$ is a term $t \in T(\{x, y, z\})$ such that $t^A$ is the discriminator on $A$.
:::

This is the definition of Burris and Sankappanavar [@burrissankappanavar1981, Chapter IV, Definition 9.1, p. 164]. For $A = \mathbb{Z}/p$ the term $x + (z - x)(1 - (x - y)^{p-1})$ is a discriminator term, by Fermat's little theorem. A primal algebra has a discriminator term, since the discriminator is an operation on $A$.

::: example ex:jns-discriminator (What a discriminator term gives)
Let $A$ have a discriminator term $t$. Then $t^A(a, b, b) = a$, $t^A(a, b, a) = a$ and $t^A(a, a, b) = b$ for all $a, b \in A$, in both cases $a = b$ and $a \ne b$. So $t$ is a Pixley term for $\{A\}$. By @lem:hsp-identities-preserved it is a Pixley term for $\mathsf{V}(A)$, and $\mathsf{V}(A)$ is arithmetical by @thm:jns-pixley.

Let $A$ also have at least two elements, and let $\theta \ne \Delta_A$ be a congruence of $A$. Take $(a, b) \in \theta$ with $a \ne b$, and let $c \in A$. By @prop:hsp-term-preserved (2),
$$ c = t^A(a, a, c) \mathrel{\theta} t^A(a, b, c) = a . $$
So each element is related to $a$, and $\theta = \nabla_A$. Hence $A$ is simple. Each subalgebra $B$ of $A$ has the discriminator term $t$ too, by @prop:hsp-term-preserved (4). So each subalgebra with at least two elements is simple.
:::

The second paragraph is part (b) of a lemma of Burris and Sankappanavar [@burrissankappanavar1981, Chapter IV, Lemma 9.2, pp. 164-165]. They call a finite algebra with a discriminator term *quasiprimal* [@burrissankappanavar1981, Chapter IV, Definition 10.6, p. 173]. Pixley's theorem on such algebras is the following; this book states it without proof.

> A finite algebra $A$ is quasiprimal exactly when $\mathsf{V}(A)$ is arithmetical and each subalgebra of $A$ with more than one element is simple [@burrissankappanavar1981, Chapter IV, Theorem 10.7, p. 173].

Burris and Sankappanavar count one-element algebras as simple [@burrissankappanavar1981, Chapter II, Definition 8.8, p. 59]. So they state the theorem with *hereditarily simple* algebras, in which each subalgebra is simple [@burrissankappanavar1981, Chapter IV, Definition 10.5, p. 173]. @ex:jns-discriminator proves one direction. Their proof of the other direction uses the majority case of @thm:jns-baker-pixley. Burris and Sankappanavar also derive a criterion for primality [@burrissankappanavar1981, Chapter IV, Corollary 10.8, p. 174]. A finite algebra is primal exactly when it is quasiprimal, its only subalgebra is itself, and its only automorphism is the identity. Burris and Sankappanavar credit the quasiprimal algebras to Pixley [@burrissankappanavar1981, Chapter IV, §10, p. 169]. Their references for that section include his paper of 1971 [@pixley1971]; this book did not open that paper.

::: check chk:jns-primal

1. Is the two-element lattice $\mathbf{2}$, without complement, primal? Which subalgebra of $\mathbf{2}^2$ shows the answer?
2. Find a discriminator term for the two-element Boolean algebra.
:::
