---
title: The exact value
---

Let CH be true in $M$, and add $\aleph_2$ rows. By the last section the continuum of $M[G]$ is at least $\aleph_2$. Can it be $\aleph_5$? The rows are not the only new reals: from two rows we can make their sum, and from all rows we can make many reals more. So we count all reals of $M[G]$ from above. We cannot count them in $M$, but we can count *names* for them.

## Counting names

Recall from Section 5.7 that a nice name for a subset of $\omega$ is given by one antichain $C_n$ for each $n \in \omega$. Each subset of $\omega$ in $M[G]$ is the value of a nice name in $M$ (@prop:fnam-nice-names). Now the ccc is useful a second time. An antichain is a *countable* set of conditions, so there are not many of them.

::: theorem thm:cnch-continuum (The value of the continuum)
Let $\kappa$ be an infinite cardinal of $M$ such that $\kappa^{\aleph_0} = \kappa$ is true in $M$. Let $G$ be generic on $\operatorname{Fn}(\kappa \times \omega, 2)$ over $M$. Then $M[G]$ has the same cardinals as $M$, and
$$ 2^{\aleph_0} = \kappa \quad \text{is true in } M[G] . $$
:::

::: proof
By @thm:cnch-not-ch the cardinals are the same and $2^{\aleph_0} \ge \kappa$ in $M[G]$. We prove $2^{\aleph_0} \le \kappa$ in $M[G]$.

We count in $M$. A condition is a finite subset of $\kappa \times \omega \times 2$, a set of size $\kappa$. An infinite set of size $\kappa$ has $\kappa$ finite subsets, by @thm:crd-hessenberg and the union bound. So $|\mathbb{P}| = \kappa$. Each antichain is a countable subset of $\mathbb{P}$ by @prop:cnch-ccc. A nonempty countable subset is the range of a function $\omega \to \mathbb{P}$, so there are at most $\kappa^{\aleph_0} = \kappa$ antichains. A nice name for a subset of $\omega$ is a sequence $(C_n)_{n \in \omega}$ of antichains. So there are at most $\kappa^{\aleph_0} = \kappa$ nice names. Let $(\nu_\xi : \xi < \kappa)$ be a list of them all in $M$.

This list and $G$ are in $M[G]$, so the map $\xi \mapsto (\nu_\xi)_G$ is in $M[G]$. By @prop:fnam-nice-names each subset of $\omega$ in $M[G]$ is one of its values. So in $M[G]$ there is a map from $\kappa$ onto $\mathcal{P}(\omega)$, and $2^{\aleph_0} \le \kappa$.
:::

The proof has two sides. The rows give $\kappa$ reals, and the names allow no more than $\kappa^{\aleph_0}$. The hypothesis $\kappa^{\aleph_0} = \kappa$ makes the two sides equal. It cannot be left out: $(2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$ is a theorem of ZFC. So if $2^{\aleph_0} = \kappa$ in $M[G]$, then $\kappa^{\aleph_0} = \kappa$ there. The functions from $\omega$ to $\kappa$ in $M$ are among those of $M[G]$, and the cardinals are the same. So $\kappa^{\aleph_0} = \kappa$ is also true in $M$.

## Climbing to $\aleph_{17}$

Which cardinals satisfy $\kappa^{\aleph_0} = \kappa$ in $M$? If CH is true in $M$, then the first ones do.

::: example ex:cnch-seventeen ($\aleph_{17}$ to the power $\aleph_0$)
We work in $M$ and suppose CH. Then
$$ \aleph_1^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_1 . $$
Hausdorff's formula (@thm:cof-hausdorff) with $\beta = 0$ says $\aleph_{n + 1}^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n^{\aleph_0}$. So we can climb:
$$ \aleph_2^{\aleph_0} = \aleph_2 \cdot \aleph_1^{\aleph_0} = \aleph_2 \cdot \aleph_1 = \aleph_2, \qquad \aleph_3^{\aleph_0} = \aleph_3 \cdot \aleph_2^{\aleph_0} = \aleph_3 \cdot \aleph_2 = \aleph_3 . $$
After $16$ steps from $\aleph_1$ we get $\aleph_{17}^{\aleph_0} = \aleph_{17}$. So $\operatorname{Fn}(\omega_{17}^M \times \omega, 2)$ makes $2^{\aleph_0} = \aleph_{17}$ true in $M[G]$.

Let us count once more with these numbers. There are $\aleph_{17}$ conditions, and each antichain is countable. So there are at most $\aleph_{17}^{\aleph_0} = \aleph_{17}$ antichains, and at most $\aleph_{17}^{\aleph_0} = \aleph_{17}$ sequences of antichains.
:::

If GCH is true in $M$, then part 3 of @prop:cof-gch-powers answers the question: $\kappa^{\aleph_0} = \kappa$ for each infinite cardinal $\kappa$ with uncountable cofinality.

::: corollary cor:cnch-values (Many values)
Suppose that ZF is consistent.

1. For each natural number $n \ge 1$ the theory ZFC with $2^{\aleph_0} = \aleph_n$ is consistent.
2. ZFC with $2^{\aleph_0} = \aleph_{\omega + 1}$ is consistent.
:::

::: proof
By @thm:gchl-consistency, ZFC with GCH is consistent. We use the form of @thm:fnam-consistency for the base theory ZFC with GCH, as in the text after its proof. So let $M$ be a countable transitive model of a finite list of axioms of ZFC with GCH that is long enough. Let $\kappa$ be $\omega_n^M$ or $\omega_{\omega + 1}^M$. It is regular in $M$, since it is a successor cardinal of $M$, so $\operatorname{cf} \kappa > \omega$. For $n = 1$ this is the case $\kappa = \omega_1^M$. So $\kappa^{\aleph_0} = \kappa$ in $M$, and $2^{\aleph_0} = \kappa$ in $M[G]$. The place of $\kappa$ in the list of the cardinals is the same in $M[G]$, by @thm:cnch-ccc-cardinals.
:::

## The one value that never occurs

Look at @fig:cnch-values. Between $\aleph_n$ and $\aleph_{\omega + 1}$ there is $\aleph_\omega$, and it is not in the list. No forcing can give it: ZFC proves $2^{\aleph_0} \ne \aleph_\omega$ (@cor:cof-continuum-not-aleph-omega). The reason was König's theorem: the cofinality of $2^{\aleph_0}$ is uncountable (@cor:cof-cof-power), and $\aleph_\omega$ is the supremum of the countable set of the $\aleph_n$.

::: figure fig:cnch-values {fig=f9-cnch-values width=0.95}
The infinite cardinals up to $\aleph_{\omega + 1}$. A full disc marks a value that the continuum has in some extension. The values $\aleph_0$ and $\aleph_\omega$ are impossible, the first by Cantor's theorem and the second by König's theorem.
:::

What happens if we use $\aleph_\omega$ rows? Nobody stops us, and the poset has the ccc.

::: example ex:cnch-aleph-omega ($\aleph_\omega$ rows)
Let GCH be true in $M$, and let $\kappa = \omega_\omega^M$. In $M[G]$ we have $2^{\aleph_0} \ge \aleph_\omega$ by @thm:cnch-not-ch. Since $2^{\aleph_0} \ne \aleph_\omega$, even $2^{\aleph_0} \ge \aleph_{\omega + 1}$. For the other direction we count the names as before. In $M$ there are $\aleph_\omega$ conditions, and at most $\aleph_\omega^{\aleph_0}$ nice names. By part 2 of @prop:cof-gch-powers this number is $\aleph_{\omega + 1}$ in $M$, since $\operatorname{cf} \aleph_\omega = \omega$. So $2^{\aleph_0} = \aleph_{\omega + 1}$ is true in $M[G]$.

We put in $\aleph_\omega$ reals, and we get $\aleph_{\omega + 1}$ out. The extra reals are made by the names: a nice name picks countably many conditions, and there are more than $\aleph_\omega$ countable sets of conditions.
:::

With $\aleph_{\omega + 1}$ rows the value is also $\aleph_{\omega + 1}$. So different posets can give the same continuum.

Cohen's theorem is now complete in this form: *the continuum can be each cardinal that König's theorem allows*, if we start from GCH and add enough rows. More exactly, if GCH is true in $M$ and $\kappa$ is a cardinal of $M$ with $\operatorname{cf} \kappa > \omega$, then $2^{\aleph_0} = \kappa$ is true in $M[G]$. Solovay stated the general result in the title of a short note: the continuum "can be anything it ought to be" [@solovay1965]. Chapter 8 asks the same for $2^{\aleph_1}$, $2^{\aleph_2}$ and all other regular cardinals at once.

::: pitfall
The theorem counts in $M$ and speaks about $M[G]$. Adding $\kappa$ rows does not always give $2^{\aleph_0} = \kappa$. If $2^{\aleph_0} = \aleph_5$ in $M$ and we add $\aleph_2$ rows, then the continuum of $M[G]$ is at least $\aleph_5$: the reals of $M$ are still there, and the cardinals are the same.
:::

::: check chk:cnch-value
1. Let $2^{\aleph_0} = \aleph_5$ in $M$. Which number of rows gives $2^{\aleph_0} = \aleph_9$, and why is $\kappa^{\aleph_0} = \kappa$ in $M$ for this number?
2. Let CH be true in $M$. How many nice names for subsets of $\omega$ are there for one row, that is for $\operatorname{Fn}(1 \times \omega, 2)$? What is $2^{\aleph_0}$ in the extension?
3. Which of the cardinals $\aleph_{\omega + \omega}$, $\aleph_{\omega_1}$, $\aleph_{\omega_1 + \omega}$, $\aleph_{\omega_1 + 1}$ can be the value of the continuum?
4. Where does the proof of @thm:cnch-continuum use that antichains are countable? What would the count give without this?
:::
