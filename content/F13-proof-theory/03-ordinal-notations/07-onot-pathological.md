---
title: A strange clock
---

Chapter 4 will show that the descent principle for the codes proves the consistency of $\mathsf{PA}$. This sounds as if the size of $\varepsilon_0$ did the work: a longer well-order is a stronger principle. This section shows that the size does not decide. A clock that counts $0, 1, 2, \dots$ has the smallest infinite type there is. We build a clock of this type for which the descent principle also proves the consistency of $\mathsf{PA}$.

## The construction

Let $P(n)$ be the formula "no number up to $n$ is a proof of a contradiction in $\mathsf{PA}$",
$$ P(n) \; = \; \forall q \le n \; \neg \mathrm{Prf}_{\mathsf{PA}} \bigl( q, \overline{\ulcorner \bot \urcorner} \bigr) . $$ {#eq:onot-good}
A program can check $P(n)$, and $\mathrm{Con}_{\mathsf{PA}}$ is equivalent to $\forall n \, P(n)$. Call $n$ *good* if $P(n)$ holds and *bad* if not. If $n$ is bad, then all larger numbers are bad. The new order $\sqsubset$ counts up as long as the numbers are good, and it counts down when they are bad:
$$ n \sqsubset m \; \leftrightarrow \; \bigl( P(\max(n, m)) \wedge n < m \bigr) \vee \bigl( \neg P(\max(n, m)) \wedge m < n \bigr) . $$ {#eq:onot-strange}

@fig:onot-pathological shows the two cases. If $\mathsf{PA}$ is consistent, all numbers are good, and $\sqsubset$ is the usual order $<$. If $\mathsf{PA}$ is not consistent, let $k$ be the smallest number of a proof of a contradiction. Then $0, \dots, k - 1$ are good, and $k, k + 1, \dots$ are bad. Two good numbers have their usual order. In a pair with a bad number the larger number comes first. So the order is
$$ \dots \sqsubset k + 2 \sqsubset k + 1 \sqsubset k \sqsubset 0 \sqsubset 1 \sqsubset \dots \sqsubset k - 1 . $$ {#eq:onot-strange-bad}

::: figure fig:onot-pathological {fig=f13-onot-pathological width=0.95}
The strange order. The first row shows it if $\mathsf{PA}$ is consistent: the usual order of the numbers. The second row shows it if a contradiction has the smallest proof $k$, here with $k = 4$ for the picture. The good numbers $0$ to $3$ keep their order, and the bad numbers stand before them and go down for ever to the left.
:::

::: proposition prop:onot-pathological (A strange order of the type $\omega$) {lean="none: Mathlib has no arithmetization of proofs"}
Let $\sqsubset$ be the relation in @eq:onot-strange.

1. $\sqsubset$ is primitive recursive, and $\mathsf{PRA}$ proves that it is a linear order of all numbers.
2. If $\mathsf{PA}$ is consistent, then $n \sqsubset m$ is equivalent to $n < m$ for all $n$ and $m$. So $\sqsubset$ is a well-order of the type $\omega$.
3. Let $f(x, i) = x + i$. Then $\mathsf{PRA}$ proves
$$ \forall x \, \exists i \; \neg \bigl( f(x, i + 1) \sqsubset f(x, i) \bigr) \rightarrow \mathrm{Con}_{\mathsf{PA}} . $$ {#eq:onot-strange-descent}
4. $\mathsf{PRA}$ proves that $P$ is progressive for $\sqsubset$. So over $\mathsf{PRA}$ transfinite induction along $\sqsubset$ for $P$ implies $\mathrm{Con}_{\mathsf{PA}}$.

If $\mathsf{PA}$ is consistent, then $\mathsf{PA}$ proves neither the left side of @eq:onot-strange-descent nor transfinite induction along $\sqsubset$ for $P$.
:::

::: proof

1. $\mathrm{Prf}_{\mathsf{PA}}$ is primitive recursive, and $P$ has one more bounded quantifier. So $P$ and $\sqsubset$ are primitive recursive. Now we work in $\mathsf{PRA}$. If $P(n)$ and $m \le n$, then $P(m)$, so each bad number is larger than each good one. We claim that $n \sqsubset m$ holds exactly in these three cases: both are good and $n < m$; $n$ is bad and $m$ is good; both are bad and $m < n$. If both are good, then so is $\max(n, m)$. If at least one is bad, the maximum is bad, and $n \sqsubset m$ means $m < n$. If exactly one is bad, it is the larger one, so $m < n$ means that $n$ is the bad one. This proves the claim. In each case exactly one of $n \sqsubset m$, $n = m$ and $m \sqsubset n$ holds. Let $n \sqsubset m$ and $m \sqsubset l$. If $n$ is good, then $m$ is good, and then $l$ is good, and $n < m < l$. If $n$ is bad and $l$ is good, then $n \sqsubset l$. If $n$ and $l$ are bad, then $m$ is bad, and $l < m < n$. So $\sqsubset$ is transitive.
2. Then $P(n)$ holds for each $n$, and @eq:onot-strange reduces to $n < m$.
3. We work in $\mathsf{PRA}$ and assume that $\mathrm{Con}_{\mathsf{PA}}$ fails. Then there is a proof $q$ of a contradiction. All numbers $q + i$ are bad. So $q + i + 1 \sqsubset q + i$ for each $i$, and the left side fails for $x = q$.
4. We work in $\mathsf{PRA}$. Suppose that $P(y)$ holds for all $y \sqsubset x$. If $x$ were bad, then $x + 1$ would be bad and $x + 1 \sqsubset x$. This contradicts $P(x + 1)$. So $P(x)$ holds. This says that $P$ is progressive. Transfinite induction for $P$ then gives $P(x)$ for all $x$, and this is $\mathrm{Con}_{\mathsf{PA}}$.

For the last claim, suppose that $\mathsf{PA}$ proves one of the two sentences. $\mathsf{PA}$ contains $\mathsf{PRA}$, so it proves $\mathrm{Con}_{\mathsf{PA}}$ by part 3 or part 4. By @thm:hilp-second it is then not consistent.
:::

The sequence $q, q + 1, q + 2, \dots$ in part 3 is the sequence of a machine that counts. It goes up in the usual order. If a contradiction exists, then it goes down for ever in the strange order. So the statement "this clock never runs backwards for ever" hides a statement about proofs.

## What makes the codes natural?

The strange order has the type $\omega$, and $\mathsf{PA}$ does not prove that it is a well-order, not even for one sequence. So we cannot say "a theory proves that $\omega$ is a well-order" without saying how the order is given. A sentence such as "the consistency of $\mathsf{PA}$ needs an induction of length $\varepsilon_0$" is only correct for an order that is given in a reasonable way.

What is reasonable? The definition of $\sqsubset$ speaks about proofs in $\mathsf{PA}$. The definition of the codes does not speak about any theory. The codes have more good properties:

- The comparison, the sums, the power and the fundamental sequences are primitive recursive, and $\mathsf{PRA}$ proves their laws (@prop:onot-arithmetization).
- Each code is built from smaller codes by operations with a meaning for ordinals, and the value of a code follows its construction.
- One can add signs for larger ordinals, as Chapter 11 does, and the comparison of the old codes stays the same.

This is a description and not a definition. Kreisel discussed in 1968 which well-orders of the numbers are natural [@kreisel1968]. A survey by Rathjen takes up the question with examples like the one above [@rathjen1999]. No definition has found general agreement. So no theorem of this book says "for each natural order of type $\varepsilon_0$". The theorems speak about the codes of @def:onot-code.

::: pitfall pit:onot-type (The type is not the principle)
"$T$ proves transfinite induction up to $\alpha$" is a statement about a code $\alpha$ in a fixed system of codes. It is not a statement about an ordinal. Two orders of the same type can be isomorphic in truth when $T$ does not prove that they are. For the strange order and the usual one, a proof of the isomorphism in $\mathsf{PA}$ would give a proof of $\mathrm{Con}_{\mathsf{PA}}$.
:::

::: check chk:onot-pathological

1. Suppose that $4$ is the smallest proof of a contradiction. Sort $0, 1, \dots, 7$ by $\sqsubset$.
2. Why does $\mathsf{PRA}$ prove that $\sqsubset$ is a linear order, although it does not know which of the two cases holds?
3. Replace $\mathsf{PA}$ in the construction by set theory $\mathsf{ZFC}$. What does the descent principle for the new order imply, and what is its type?
:::
