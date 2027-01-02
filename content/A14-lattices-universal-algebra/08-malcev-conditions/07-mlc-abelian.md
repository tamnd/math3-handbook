---
title: "Abelian algebras"
---

A group is commutative exactly when its multiplication passes a test that speaks only of term operations. The test makes sense in every algebra. In a congruence modular variety it picks out the algebras that are close to modules (see @thm:mlc-herrmann).

An algebra $A$ is *abelian* when it satisfies the *term condition*: for each term $t(x, y_1, \dots, y_k)$, all $a, b \in A$ and all $c, d \in A^k$,
$$
t^A(a, c) = t^A(a, d) \quad \text{implies} \quad t^A(b, c) = t^A(b, d).
$$ {#eq:mlc-term-condition}
Burris and Sankappanavar define the center $Z(A)$ of $A$ by this condition [@burrissankappanavar1981, Chapter II, Definition 13.1, p. 83]. Their definition asks for the implication of @eq:mlc-term-condition in both directions. So $A$ satisfies the term condition exactly when $Z(A) = \nabla_A$. Freese and McKenzie state the condition through the center of $A$ too [@freesemckenzie1987, Definitions 5.1 and 5.3, p. 35].

*A group is abelian exactly when it is commutative.* Let $G$ be commutative. By induction on terms, each term operation of $G$ in the variables $x, y_1, \dots, y_k$ has the form $x^{e} w(y_1, \dots, y_k)$. Here $e \in \mathbb{Z}$, and $w$ is a product of powers of the $y_l$. If $a^e w(c) = a^e w(d)$, then $w(c) = w(d)$, and so $b^e w(c) = b^e w(d)$. Conversely, let $G$ be abelian, and let $t(x, y_1, y_2) = x^{-1} y_1 x y_2^{-1}$. For $g, b \in G$ we have $t(1, g, g) = 1 = t(1, 1, 1)$. The term condition gives $b^{-1} g b g^{-1} = t(b, g, g) = t(b, 1, 1) = 1$. So $gb = bg$.

So each group $\mathbb{Z}/n$ is abelian. The symmetric group $S_3$ is not. For $b = (1\,2)$ and $g = (2\,3)$ we have $bg \neq gb$. So $t(1, g, g) = t(1, 1, 1)$, but $t(b, g, g) = b^{-1} g b g^{-1} \neq 1 = t(b, 1, 1)$.

The semilattice $(\{0, 1\}, \min)$ is not abelian either. Take $t(x, y_1) = \min(x, y_1)$, $a = 0$, $b = 1$, $c = 0$ and $d = 1$. Then $t(0, 0) = t(0, 1)$, but $t(1, 0) \neq t(1, 1)$. The meet of the lattice $\mathbf{2}$ is $\min$, so the lattice $\mathbf{2}$ is not abelian.

Modules give more examples. Freese and McKenzie call $A$ *affine* when there is an abelian group $(A, +, -, 0)$ on the set $A$ with two properties [@freesemckenzie1987, Definition 5.4, p. 35]. First, $x - y + z$ is a term operation of $A$. Second, each $n$-ary term operation $f$ satisfies
$$
f(a - b + c) = f(a) - f(b) + f(c) \qquad (a, b, c \in A^n),
$$ {#eq:mlc-affine}
where $+$ and $-$ act on $A^n$ coordinate by coordinate. It suffices to check @eq:mlc-affine for the basic operations, since composition keeps it. So each module is affine, and so is the algebra $(\mathbb{Z}/3, x - y + z)$ of @chk:mlc-abelian.

Next we show that each affine algebra $A$ is abelian and generates a congruence permutable variety. The second claim holds since $x - y + z$ is a Mal'cev term operation (@thm:mlc-malcev and @prop:mlc-condition-satisfied). For the first, let $t$, $a$, $b$, $c$, $d$ be as in @eq:mlc-term-condition, and $f = t^A$. In $A^{k+1}$ we have $(b, c) = (b, d) - (a, d) + (a, c)$. So @eq:mlc-affine gives
$$
f(b, c) = f(b, d) - f(a, d) + f(a, c).
$$
If $f(a, c) = f(a, d)$, the last two terms cancel, and $f(b, c) = f(b, d)$.

In a congruence modular variety the converse holds. Herrmann proved it in 1979 [@herrmann1979]. Freese and McKenzie call it the fundamental theorem on abelian algebras [@freesemckenzie1987, p. 42].

::: theorem thm:mlc-herrmann (Herrmann's theorem) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Let $\mathcal{V}$ be a congruence modular variety. Then each abelian algebra in $\mathcal{V}$ is affine.
:::

Freese and McKenzie prove it with the commutator [@freesemckenzie1987, Corollary 5.9, p. 41]. They credit Herrmann [@herrmann1979], and they credit the congruence permutable case to Gumm and to McKenzie [@freesemckenzie1987, p. 42]. They add that each abelian algebra in such a variety is polynomially equivalent to a module [@freesemckenzie1987, p. 41]. Two algebras on one set are *polynomially equivalent* when they have the same polynomial operations [@burrissankappanavar1981, Chapter II, Definition 13.3, pp. 84-85]. A polynomial operation comes from a term operation when we put constants in some of its places. Kearnes and Kiss state the theorem in the same form as we do [@kearneskiss2013, p. 9].

Burris and Sankappanavar prove the congruence permutable case in another form [@burrissankappanavar1981, Chapter II, Theorem 13.4, p. 85]. Let $\mathsf{V}(A)$ be congruence permutable. Then $A$ is polynomially equivalent to a module exactly when $Z(A) = \nabla_A$. This book states these results without proof.

::: check chk:mlc-abelian

1. Show that each subalgebra of an abelian algebra is abelian.
2. Is $x + y$ a term operation of $(\mathbb{Z}/3, x - y + z)$?
:::
