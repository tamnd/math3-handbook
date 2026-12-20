---
title: An application, the Ax-Grothendieck theorem
---

This section uses the completeness of $\mathrm{ACF}_p$ and compactness to prove a theorem about polynomials over $\mathbb{C}$. A *polynomial map* $f \colon \mathbb{C}^n \to \mathbb{C}^n$ is a map $f = (f_1, \dots, f_n)$, where each $f_i$ is a polynomial in $n$ variables with complex coefficients. The map $x \mapsto x^2$ of $\mathbb{C}$ is onto and not injective. The theorem says that the other direction always holds.

::: proposition prop:dfn-ax-grothendieck (Ax-Grothendieck)
Each injective polynomial map $f \colon \mathbb{C}^n \to \mathbb{C}^n$ is surjective.
:::

::: lean prop:dfn-ax-grothendieck
:::

The proof goes through the finite fields, as @fig:dfn-ax-grothendieck shows. For a finite set the claim is the pigeonhole principle. The algebraic closure of $\mathbb{F}_p$ is a union of finite fields, so the claim holds there. Completeness carries it to all models of $\mathrm{ACF}_p$, and compactness carries it from large $p$ to characteristic $0$.

::: figure fig:dfn-ax-grothendieck {fig=f2-dfn-ax-grothendieck width=0.95}
The plan of the proof of @prop:dfn-ax-grothendieck. Each arrow names the tool that carries the sentence $\sigma_{n,d}$ one step to the right.
:::

## The sentence

The coefficients of $f$ are not symbols of $\mathcal{L}_{\mathrm{ring}}$, so we quantify over them. Fix $n$ and $d$. There are finitely many monomials $m_1, \dots, m_N$ in the variables $x_1, \dots, x_n$ of degree at most $d$. For variables $c_{i,j}$ with $i \leq n$ and $j \leq N$, let $f_i(\bar{x})$ be the term $c_{i,1} m_1 + \dots + c_{i,N} m_N$. Let $\sigma_{n,d}$ be the sentence
$$
\forall \bar{c} \, \Big( \forall \bar{x} \, \forall \bar{y} \, \big( \textstyle\bigwedge_{i} f_i(\bar{x}) = f_i(\bar{y}) \to \bigwedge_{i} x_i = y_i \big) \to \forall \bar{z} \, \exists \bar{x} \, \textstyle\bigwedge_{i} f_i(\bar{x}) = z_i \Big) ,
$$
where $\bar{c}$ lists all $c_{i,j}$ and each conjunction runs over $i = 1, \dots, n$. A field $K$ satisfies $\sigma_{n,d}$ exactly when each injective polynomial map $K^n \to K^n$ of degree at most $d$ is surjective. So @prop:dfn-ax-grothendieck says that $\mathbb{C} \models \sigma_{n,d}$ for all $n$ and $d$.

## Finite fields and their union

::: lemma lem:dfn-ax-finite
Let $L$ be a finite field. Each injective polynomial map $L^n \to L^n$ is surjective. So $L \models \sigma_{n,d}$ for all $n$ and $d$.
:::

::: proof
The set $L^n$ is finite, and an injective map from a finite set to itself is surjective.
:::

Let $p$ be a prime and let $K_p$ be an algebraic closure of $\mathbb{F}_p$. We take one fact from algebra: each finite subset of $K_p$ lies in a finite subfield of $K_p$. Each element of $K_p$ is a root of a polynomial with coefficients in $\mathbb{F}_p$, and finitely many such roots generate a field of finite dimension over $\mathbb{F}_p$, which is a finite field.

::: lemma lem:dfn-ax-closure
For each prime $p$, $K_p \models \sigma_{n,d}$ for all $n$ and $d$. So $\mathrm{ACF}_p \models \sigma_{n,d}$.
:::

::: proof
Let $f \colon K_p^n \to K_p^n$ be an injective polynomial map and let $\bar{b} \in K_p^n$. Let $L$ be a finite subfield of $K_p$ that contains the coefficients of $f$ and the coordinates of $\bar{b}$. Sums and products of elements of $L$ lie in $L$, so $f$ maps $L^n$ to $L^n$, and the restriction is injective. By @lem:dfn-ax-finite it is surjective, so $\bar{b} = f(\bar{a})$ for some $\bar{a} \in L^n$. This proves $K_p \models \sigma_{n,d}$.

The field $K_p$ is a model of $\mathrm{ACF}_p$, and $\mathrm{ACF}_p$ is complete by @prop:dfn-acf-complete. So $\neg \sigma_{n,d} \notin \mathrm{ACF}_p$, and therefore $\sigma_{n,d} \in \mathrm{ACF}_p$.
:::

## From characteristic p to characteristic 0

::: lemma lem:dfn-lefschetz (The Lefschetz principle)
For each sentence $\sigma$ of $\mathcal{L}_{\mathrm{ring}}$ these statements are equivalent.

1. $\mathbb{C} \models \sigma$.
2. $\mathrm{ACF}_0 \models \sigma$.
3. There is a number $N$ such that $\mathrm{ACF}_p \models \sigma$ for each prime $p > N$.
4. $\mathrm{ACF}_p \models \sigma$ for infinitely many primes $p$.
:::

::: proof
(1) and (2) are equivalent by @prop:dfn-complete-iff-equivalent, since $\mathrm{ACF}_0$ is complete and $\mathbb{C}$ is a model of it.

From (2) to (3). The set $F \cup \{\alpha_n : n \geq 1\} \cup \{\neg \chi_n : n \geq 1\}$ has the consequence $\sigma$. By @cor:lsk-compactness-consequence a finite subset has it too, and that subset lies in $F \cup \{\alpha_n : n \geq 1\} \cup \{\neg \chi_n : n \leq N\}$ for some $N$. A model of $\mathrm{ACF}_p$ with $p > N$ satisfies these sentences, so it satisfies $\sigma$. This is the argument of @prop:lsk-char-p.

From (3) to (4) there is nothing to prove.

From (4) to (2). If $\mathrm{ACF}_0 \not\models \sigma$, then $\mathrm{ACF}_0 \models \neg \sigma$ by completeness. By the step from (2) to (3) for $\neg \sigma$, there is $N$ with $\mathrm{ACF}_p \models \neg \sigma$ for $p > N$. Each $\mathrm{ACF}_p$ has a model, so $\mathrm{ACF}_p \not\models \sigma$ for $p > N$. This contradicts (4).
:::

::: lean lem:dfn-lefschetz
:::

::: proof (Proof of @prop:dfn-ax-grothendieck)
Let $f$ be injective of degree at most $d$. By @lem:dfn-ax-closure, $\mathrm{ACF}_p \models \sigma_{n,d}$ for each prime $p$. By @lem:dfn-lefschetz, $\mathbb{C} \models \sigma_{n,d}$. Give the variables $\bar{c}$ the coefficients of $f$: the hypothesis of the implication holds, so $f$ is surjective.
:::

The proof shows that each point has a preimage, but it gives no method to find the preimage. The theorem holds in each algebraically closed field of characteristic $0$ by the same proof, because @lem:dfn-lefschetz holds with $\mathbb{C}$ replaced by any model of $\mathrm{ACF}_0$. It fails for fields that are not algebraically closed (@chk:dfn-ax-grothendieck).

::: check chk:dfn-ax-grothendieck
1. Show that $x \mapsto x^3$ is an injective map from $\mathbb{Q}$ to $\mathbb{Q}$ that is not surjective. Which step of the proof fails for $\mathbb{Q}$?
2. Write out $\sigma_{1,2}$.
3. At which step of the proof is compactness used?
:::
