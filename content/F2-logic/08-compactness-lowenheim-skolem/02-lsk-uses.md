---
title: Uses of compactness
---

This section applies the pattern of @sec:lsk-compactness four times. The first two results are about the size of the universe. The third moves sentences from fields of characteristic $0$ to fields of large prime characteristic. The fourth builds a model of the true sentences of arithmetic that is not the natural numbers.

## Finite and infinite models

::: proposition prop:lsk-large-finite-models (Large finite models give an infinite model)
Let $T$ be a set of sentences such that for each $n$ there is a finite model of $T$ with at least $n$ elements. Then $T$ has an infinite model.
:::

::: proof
Let $T' = T \cup \{\lambda_n : n \geq 1\}$, with the sentences $\lambda_n$ of @prop:fol-at-least-n. A finite subset $T_0$ of $T'$ contains $\lambda_n$ only for $n$ up to some bound $m$. By the hypothesis, $T$ has a finite model with at least $m$ elements, and by @prop:fol-at-least-n it satisfies $\lambda_n$ for each $n \leq m$. So it is a model of $T_0$. By @thm:lsk-compactness, $T'$ has a model $\mathfrak{A}$. It is a model of $T$, and it satisfies each $\lambda_n$, so its universe is infinite by part 3 of @prop:fol-at-least-n. @fig:lsk-finite-models shows the case of @ex:lsk-infinite.
:::

::: lean prop:lsk-large-finite-models
:::

::: figure fig:lsk-finite-models {fig=f2-lsk-finite-models width=0.95}
The models of the theory of @ex:lsk-infinite. Its finite models have $2$, $4$, $6$, $\dots$ elements, in pairs. A finite subset of $T \cup \{\lambda_n : n \geq 1\}$ names finitely many $\lambda_n$, and one of the finite models satisfies them. On the right is the infinite model that @prop:lsk-large-finite-models gives, with infinitely many pairs.
:::

@fig:lsk-finite-models shows the proof for the theory of @ex:lsk-infinite. A consequence is that "finite" cannot be said in first-order logic, by one sentence or by many.

::: proposition prop:lsk-finite-not-axiomatizable (Finiteness is not first-order)
Let $\mathcal{L}$ be a language. There is no set $T$ of sentences of $\mathcal{L}$ whose models are exactly the $\mathcal{L}$-structures with a finite universe. There is no single sentence whose models are exactly the structures with an infinite universe.
:::

::: proof
Suppose that the models of $T$ are the finite structures. For each $n$, a structure with $n$ elements and any interpretation of the symbols of $\mathcal{L}$ is a model of $T$. By @prop:lsk-large-finite-models, $T$ has an infinite model, which contradicts the hypothesis. Next suppose that the models of a sentence $\sigma$ are the infinite structures. Then the models of $\{\neg \sigma\}$ are the finite structures, which the first part excludes.
:::

::: lean prop:lsk-finite-not-axiomatizable
:::

So the set $\{\lambda_n : n \geq 1\}$ says "infinite", but no finite part of it does. A theory with no finite model may still say something about each finite size. This is the content of @prop:lsk-large-finite-models: the finite models of a theory either stop at some size, or the theory has an infinite model too.

## Fields of characteristic 0 and of characteristic p

Let $\mathcal{L}_{\mathrm{ring}} = \{0, 1, +, -, \cdot\}$ with constant symbols $0$ and $1$, a unary function symbol $-$ and binary function symbols $+$ and $\cdot$. The field axioms are sentences of this language. Let $F$ be the set of the following sentences, with $x + y$ for $+(x, y)$ and so on:
$$ \forall x \, \forall y \, \forall z \, ((x + y) + z = x + (y + z)), \quad \forall x \, \forall y \, (x + y = y + x), \quad \forall x \, (x + 0 = x), \quad \forall x \, (x + (-x) = 0), $$
$$ \forall x \, \forall y \, \forall z \, ((x \cdot y) \cdot z = x \cdot (y \cdot z)), \quad \forall x \, \forall y \, (x \cdot y = y \cdot x), \quad \forall x \, (x \cdot 1 = x), $$
$$ \forall x \, \forall y \, \forall z \, (x \cdot (y + z) = x \cdot y + x \cdot z), \quad \neg (0 = 1), \quad \forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1)) . $$
A model of $F$ is a field, and each field, with its $0$, $1$, negation, sum and product, is a model of $F$. For $n \geq 1$ let $\chi_n$ be the sentence $1 + 1 + \cdots + 1 = 0$ with $n$ terms $1$. A field has *characteristic* $p$, for a prime $p$, when it satisfies $\chi_p$, and *characteristic* $0$ when it satisfies $\neg \chi_n$ for each $n \geq 1$. In a field the least $n$ with $\chi_n$, if one exists, is a prime. If $n = ab$ with $a, b < n$, then the product of $a \cdot 1$ and $b \cdot 1$ is $n \cdot 1 = 0$, but a field has no two nonzero elements with product $0$. So each field has characteristic $0$ or a prime characteristic. The field $\mathbb{Q}$ has characteristic $0$, and the integers modulo a prime $p$ form a field $\mathbb{F}_p$ of characteristic $p$.

::: proposition prop:lsk-char-p (From characteristic 0 to large characteristic)
Let $\sigma$ be a sentence of $\mathcal{L}_{\mathrm{ring}}$ that is true in each field of characteristic $0$. Then there is a number $N$ such that $\sigma$ is true in each field of characteristic $p$, for each prime $p > N$.
:::

::: proof
The fields of characteristic $0$ are the models of $F \cup \{\neg \chi_n : n \geq 1\}$. So $F \cup \{\neg \chi_n : n \geq 1\} \models \sigma$. By @cor:lsk-compactness-consequence there is a finite subset with the same consequence, and it is contained in $F \cup \{\neg \chi_n : n \leq N\}$ for some $N$. Let $K$ be a field of characteristic $p > N$. Then $K$ satisfies $\neg \chi_n$ for each $n \leq N$, since the least $n$ with $\chi_n$ in $K$ is $p$. So $K$ is a model of $F \cup \{\neg \chi_n : n \leq N\}$, and $K \models \sigma$.
:::

::: lean prop:lsk-char-p
:::

The converse fails. The sentence
$$ \exists x \, \exists y \, (x \cdot x + y \cdot y + 1 = 0) $$
is true in each field of prime characteristic $p$. Indeed, $\mathbb{F}_p$ is contained in such a field, and in $\mathbb{F}_p$ the $(p + 1)/2$ squares $x^2$ and the $(p + 1)/2$ values $-1 - y^2$ cannot all differ, for odd $p$. For $p = 2$ take $x = 1$ and $y = 0$. But the sentence is false in $\mathbb{Q}$, where $x^2 + y^2 + 1 > 0$. @exr:lsk-compute gives more data of this kind.

## A nonstandard model of arithmetic

Let $\mathcal{L}_A = \{0, S, +, \cdot, <\}$ with a constant symbol $0$, a unary function symbol $S$, two binary function symbols and a binary relation symbol. Let $\mathfrak{N}$ be the $\mathcal{L}_A$-structure with universe $\mathbb{N}$, the number $0$, the map $n \mapsto n + 1$, sum, product and the usual order. For each $n \in \mathbb{N}$ the *numeral* $\bar{n}$ is the closed term $S(S(\cdots S(0) \cdots))$ with $n$ symbols $S$, and its value in $\mathfrak{N}$ is $n$. For a structure $\mathfrak{A}$, the *theory* of $\mathfrak{A}$ is the set $\operatorname{Th}(\mathfrak{A})$ of all sentences true in $\mathfrak{A}$. So $\operatorname{Th}(\mathfrak{N})$ is the set of the true sentences of arithmetic.

::: definition def:lsk-nonstandard-model (Nonstandard model)
A **nonstandard model** of arithmetic is a model of $\operatorname{Th}(\mathfrak{N})$ that is not isomorphic to $\mathfrak{N}$.
:::

::: proposition prop:lsk-nonstandard-n (Nonstandard models exist)
There is a model $\mathfrak{M}$ of $\operatorname{Th}(\mathfrak{N})$ with an element $c$ such that $\bar{n}^{\mathfrak{M}} <^{\mathfrak{M}} c$ for each $n \in \mathbb{N}$. Each such $\mathfrak{M}$ is a nonstandard model, and it can be chosen countable.
:::

::: proof
Add a new constant symbol $c$ to $\mathcal{L}_A$, and let $T = \operatorname{Th}(\mathfrak{N}) \cup \{\bar{n} < c : n \in \mathbb{N}\}$. A finite subset of $T$ contains $\bar{n} < c$ only for $n$ up to some $m$. The structure $\mathfrak{N}$ with $c$ interpreted as $m + 1$ is a model of the subset. By @thm:lsk-compactness, $T$ has a model, and since the language is countable, it has a countable model by @cor:henk-countable-model. Forget the interpretation of $c$, and call the result $\mathfrak{M}$, with $c$ for the element $c^{\mathfrak{M}}$.

Suppose that $h$ is an isomorphism from $\mathfrak{N}$ to $\mathfrak{M}$. By induction on $n$, $h(n) = \bar{n}^{\mathfrak{M}}$: $h(0) = 0^{\mathfrak{M}}$, and $h(n + 1) = S^{\mathfrak{M}}(h(n))$. So each element of $\mathfrak{M}$ is the value of a numeral. But $c$ is not: if $c = \bar{n}^{\mathfrak{M}}$, then $\bar{n}^{\mathfrak{M}} <^{\mathfrak{M}} \bar{n}^{\mathfrak{M}}$, while $\neg (\bar{n} < \bar{n})$ is true in $\mathfrak{N}$ and so in $\mathfrak{M}$.
:::

The model $\mathfrak{M}$ satisfies each true sentence of arithmetic. For instance, $\forall x \, (x = 0 \vee \exists y \, (x = S(y)))$ is true in $\mathfrak{N}$, so $c$ has a predecessor in $\mathfrak{M}$, and that predecessor is again above all numerals. The sentence that says "$<$ is a linear order with least element $0$, and $S(x)$ is the next element after $x$" holds too. Chapter 10 studies the order of such models. Even the set of all true sentences does not single out $\mathbb{N}$.

::: check chk:lsk-uses
1. The theory of linear orders has models of each finite size. What does @prop:lsk-large-finite-models give? Did you know such a model before?
2. Let $\sigma$ be $\forall x \, (x + x = 0 \to x = 0)$. Is it true in each field of characteristic $0$? For which primes $p$ is it true in $\mathbb{F}_p$? Compare with @prop:lsk-char-p.
3. In the model $\mathfrak{M}$ of @prop:lsk-nonstandard-n, is $c + c$ above all numerals? Is there an element $d$ with $d + d = c$ or $d + d = S(c)$? Use a sentence true in $\mathfrak{N}$.
:::
