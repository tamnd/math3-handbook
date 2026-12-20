---
title: Factorization in Noetherian domains
---

## Factorizations exist

Chapter 4 proved that every PID is a UFD in two steps. The first step showed that factorizations into irreducible elements exist, from the chain condition of @lem:ufd-ascending-principal. Only that step uses the chain condition, so it works in every Noetherian domain.

::: proposition prop:noeth-factorization-exists (Factorizations exist)
Let $R$ be a Noetherian domain. Every nonzero element of $R$ that is not a unit is a product of irreducible elements.
:::

::: proof
Let $\mathcal{S}$ be the set of the principal ideals $(a)$ such that $a$ is a nonzero nonunit and not a product of irreducible elements. Suppose that $\mathcal{S}$ is not empty. By @thm:noeth-equivalent it has a maximal element $(a)$. Then $a$ is not irreducible, so $a = bc$ with $b$ and $c$ not units. Both are nonzero, and $(a) \subseteq (b)$. The inclusion is strict: if $(a) = (b)$, then $a$ and $b$ are associates by @prop:ufd-associates-ideal, and $c$ would be a unit. In the same way $(a) \subsetneq (c)$. By the maximality of $(a)$, the ideals $(b)$ and $(c)$ are not in $\mathcal{S}$. So $b$ and $c$ are products of irreducible elements, and so is $a = bc$. This contradicts $(a) \in \mathcal{S}$.
:::

::: lean prop:noeth-factorization-exists
:::

The proof is the proof of Chapter 4 in the language of maximal elements. It uses only principal ideals, so it works in every domain in which ascending chains of principal ideals stop.

## Noetherian and UFD are different conditions

The proposition gives existence, and nothing more. The ring $\mathbb{Z}[\sqrt{-5}] \cong \mathbb{Z}[x]/(x^2 + 5)$ is Noetherian by @ex:noeth-algebras. So every nonzero nonunit of it is a product of irreducible elements, without the norm argument of Chapter 4. But $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ has two different factorizations by @prop:ufd-sqrt-minus-five, so $\mathbb{Z}[\sqrt{-5}]$ is not a UFD.

In the other direction, let $R = F[x_1, x_2, \dots]$ with infinitely many variables over a field $F$. It is not Noetherian, by @ex:noeth-infinitely-many. But it is a UFD. Each polynomial $f$ involves finitely many variables, so it lies in some $F[x_1, \dots, x_n]$, which is a UFD by @cor:pring-z-ufd. If $f = gh$ in $R$ and $x_k$ with $k > n$ appears in $g$ or $h$, view $g$ and $h$ as polynomials in $x_k$ over the domain of polynomials in the other variables. Their degrees in $x_k$ add by @prop:pring-degree, so $f$ would involve $x_k$. So every factorization of $f$ in $R$ takes place in $F[x_1, \dots, x_n]$. The units of both rings are the nonzero constants. So the factorizations of $f$ in $R$ are its factorizations in the UFD $F[x_1, \dots, x_n]$, and they are unique.

In a UFD the ascending chains of principal ideals stop: a strict step $(a) \subsetneq (b)$ makes the number of irreducible factors smaller. But other ideals can form chains that do not stop, such as $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ in $R$. The table compares some rings.

| ring | Noetherian | UFD | PID |
|---|---|---|---|
| $\mathbb{Z}$, $F[x]$, $\mathbb{Z}[i]$ | yes | yes | yes |
| $\mathbb{Z}[x]$, $F[x, y]$ | yes | yes | no |
| $\mathbb{Z}[\sqrt{-5}]$ | yes | no | no |
| $F[x_1, x_2, \dots]$ | no | yes | no |

## Maximal ideals without Zorn's lemma

@prop:rquo-maximal-exists put every proper ideal inside a maximal ideal, with Zorn's lemma. In a Noetherian ring the chain condition does the work.

::: proposition prop:noeth-maximal-ideal (Maximal ideals in a Noetherian ring)
Let $R$ be a Noetherian ring and $I \neq R$ an ideal. Then $I$ lies in a maximal ideal of $R$.
:::

::: proof
The set of the proper ideals that contain $I$ is not empty, since it contains $I$. By @thm:noeth-equivalent it has a maximal element $M$. An ideal $J$ with $M \subsetneq J \subsetneq R$ would be a larger member of the set. So $M$ is a maximal ideal.
:::

::: lean prop:noeth-maximal-ideal
:::

The proof of @thm:noeth-equivalent made a sequence of choices, by dependent choice. This is weaker than the axiom of choice, which Zorn's lemma needs.

::: check chk:noeth-factorization
1. The ring $\mathbb{Z}[x]/(x^2)$ is Noetherian. Does @prop:noeth-factorization-exists apply to it?
2. In $F[x_1, x_2, \dots]$, the chain $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ never stops. Why does it not contradict the existence of factorizations?
3. Find a maximal ideal of $\mathbb{Z}[x]$ that contains $(6, x)$.
:::
