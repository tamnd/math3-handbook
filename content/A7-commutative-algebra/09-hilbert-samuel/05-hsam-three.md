---
title: Three numbers
---

Let $(A, \mathfrak{m}, k)$ be a Noetherian local ring. Three numbers now measure its size.

1. $\dim A$, the supremum of the lengths of the chains of primes in $A$ (@def:prsp-krull-dimension).
2. $d(A)$, the degree of the Hilbert-Samuel polynomial, which any ideal of definition computes (@prop:hsam-independent).
3. $\delta(A)$, the least number of elements that generate an ideal of definition of $A$.

The first asks for chains, the second for a count, and the third for equations. The last number is finite, because $\mathfrak{m}$ is finitely generated. It is $0$ exactly when the zero ideal is an ideal of definition, that is, when $A$ is Artinian. The node has $d(A) = 1$ by @eq:hsam-curve-length, and the dimension theorem will give $\dim A = 1$. It has $\delta(A) = 1$, since $x$ generates an ideal of definition: modulo $x$ the equation becomes $y^2 = 0$.

We shall go around the triangle $\delta \ge d \ge \dim \ge \delta$ of @fig:hsam-three. This section proves the first two inequalities.

::: figure fig:hsam-three {fig=a7-hsam-three width=0.6}
The three numbers of a Noetherian local ring. Each arrow points from the larger number to the smaller, with the place where it is proved.
:::

::: proposition prop:hsam-d-le-delta (Growth is at most the number of equations)
For a Noetherian local ring $A$, $d(A) \le \delta(A)$.
:::

::: proof
Let $\mathfrak{q}$ be an ideal of definition with $r = \delta(A)$ generators. By @thm:hsam-samuel the degree of $\chi_{\mathfrak{q}, A}$ is at most $r$, and this degree is $d(A)$.
:::

::: lean prop:hsam-d-le-delta
:::

## Growth in exact sequences

For the second inequality we divide by one element at a time, and we must see that the growth drops. Let $N \subseteq M$ be finitely generated modules and $\mathfrak{q}$ an ideal of definition. The kernel of $M/\mathfrak{q}^nM \to (M/N)/\mathfrak{q}^n(M/N)$ is $N/(N \cap \mathfrak{q}^nM)$, and not $N/\mathfrak{q}^nN$. The Artin-Rees lemma (@thm:acmp-artin-rees) says that the two filtrations of $N$ are close. There is an integer $c \ge 0$ with
$$ N \cap \mathfrak{q}^nM = \mathfrak{q}^{n - c}(N \cap \mathfrak{q}^cM) \qquad \text{for all } n \ge c . $$ {#eq:hsam-artin-rees}

::: lemma lem:hsam-additive (The leading terms add up)
Let $0 \to N \to M \to L \to 0$ be an exact sequence of finitely generated $A$-modules with $N \ne 0$, and let $\mathfrak{q}$ be an ideal of definition of $A$. Then
$$ \chi_{\mathfrak{q}, M} = \chi_{\mathfrak{q}, L} + \chi_{\mathfrak{q}, N} - \rho , $$
where $\rho$ is a polynomial with $\deg \rho < d(N)$. In particular $d(M) = \max(d(N), d(L))$.
:::

::: proof
We may take $N \subseteq M$ and $L = M/N$. Put $\lambda(n) = \ell(N/(N \cap \mathfrak{q}^nM))$. By additivity $\lambda(n) = \ell(M/\mathfrak{q}^nM) - \ell(L/\mathfrak{q}^nL)$, so $\lambda$ is a polynomial for large $n$. By @eq:hsam-artin-rees, for $n \ge c$
$$ \mathfrak{q}^nN \subseteq N \cap \mathfrak{q}^nM \subseteq \mathfrak{q}^{n - c}N , \qquad \text{so} \qquad \chi_{\mathfrak{q}, N}(n - c) \le \lambda(n) \le \chi_{\mathfrak{q}, N}(n) $$
for large $n$. The outer polynomials have the same degree and the same leading coefficient. So $\lambda$ has them too, and $\rho = \chi_{\mathfrak{q}, N} - \lambda$ has degree less than $d(N)$. The last claim follows, since all leading coefficients are positive and cannot cancel.
:::

::: lean lem:hsam-additive
:::

::: corollary cor:hsam-drop (Dividing by a nonzerodivisor)
Let $M \ne 0$ be a finitely generated $A$-module, and let $x \in \mathfrak{m}$ be such that $xu = 0$ with $u \in M$ implies $u = 0$. Then $d(M/xM) \le d(M) - 1$.
:::

::: proof
Multiplication by $x$ is an isomorphism from $M$ to $N = xM$, so $\chi_{\mathfrak{q}, N} = \chi_{\mathfrak{q}, M}$. In @lem:hsam-additive with $L = M/xM$ these two terms cancel, and $\chi_{\mathfrak{q}, L} = \rho$ has degree less than $d(M)$.
:::

::: lean cor:hsam-drop
:::

## Chains are bounded by growth

Let $C \ne 0$ be a quotient ring of $A$. The number $d(C)$ may be computed over $C$ or over $A$, because the powers of the two maximal ideals act on $C$ in the same way.

::: proposition prop:hsam-dim-le-d (The dimension is at most the growth)
For a Noetherian local ring $A$, $\dim A \le d(A)$. In particular $\dim A$ is finite.
:::

::: proof
We use induction on $d(A) \ge 0$. If $d(A) = 0$, then $\ell(A/\mathfrak{m}^n)$ is constant for large $n$, so $\mathfrak{m}^n = \mathfrak{m}^{n + 1}$ for some $n$. By Nakayama's lemma $\mathfrak{m}^n = 0$. Then $\mathfrak{m}$ is the only prime of $A$, and $\dim A = 0$.

Let $d(A) \ge 1$, and let $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_l$ be a chain of primes. We must show that $l \le d(A)$, and we may assume that $l \ge 1$. The domain $B = A/\mathfrak{p}_0$ is a Noetherian local ring. The maximal ideal of $B$ is the image of $\mathfrak{m}$, so $B/\mathfrak{m}^nB$ is a quotient of $A/\mathfrak{m}^n$. Hence $d(B) \le d(A)$.

Choose $x \in \mathfrak{p}_1$ outside $\mathfrak{p}_0$. Its image in the domain $B$ is not zero, so it is a nonzerodivisor, and it is not a unit. Put $C = B/xB$, a nonzero Noetherian local ring. By @cor:hsam-drop, $d(C) \le d(B) - 1 \le d(A) - 1$. By induction $\dim C \le d(C)$. The primes $\mathfrak{p}_1, \dots, \mathfrak{p}_l$ all contain $\mathfrak{p}_0$ and $x$, so they give a chain of length $l - 1$ in $C$. Therefore $l - 1 \le \dim C \le d(A) - 1$.
:::

::: lean prop:hsam-dim-le-d
:::

::: check chk:hsam-three
1. Find $\dim A$, $d(A)$ and $\delta(A)$ for $A = k[x, y]_{(x, y)}$ and for $A = k[x]/(x^3)$.
2. Let $A = \mathbb{Z}_{(p)}$ and $M = \mathbb{Z}_{(p)} \oplus \mathbb{Z}/p$. Find $\ell(M/p^nM)$, and read off $d(M)$.
3. In @lem:hsam-additive take $A = M = k[x]_{(x)}$, $N = xM$ and $\mathfrak{q} = (x)$. Compute $\rho$, and the least $c$ in @eq:hsam-artin-rees.
:::
