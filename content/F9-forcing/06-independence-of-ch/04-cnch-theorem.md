---
title: Cohen's theorem
---

We now have all parts. The poset $\operatorname{Fn}(\omega_2^M \times \omega, 2)$ gives $\aleph_2$ different reals, if $\omega_2^M$ is the second uncountable cardinal of the extension. It is, because the poset has the ccc in $M$.

## CH is false in the extension

::: theorem thm:cnch-not-ch (Cohen: CH fails in an extension)
Let $M$ be a countable transitive model of ZFC. Let $\kappa$ be an infinite cardinal of $M$, let $\mathbb{P} = \operatorname{Fn}(\kappa \times \omega, 2)$, and let $G$ be generic on $\mathbb{P}$ over $M$. Then:

1. $M[G]$ is a countable transitive model of ZFC with the same cardinals and cofinalities as $M$;
2. $2^{\aleph_0} \ge \kappa$ is true in $M[G]$.

In particular, for $\kappa = \omega_2^M$ the statement $2^{\aleph_0} \ge \aleph_2$ is true in $M[G]$, and CH is false in $M[G]$.
:::

::: proof
*Part 1.* $M[G]$ is a countable transitive model of ZFC by @thm:fnam-zfc. The set $\{0, 1\}$ is countable, so $\mathbb{P}$ has the ccc in $M$ by @prop:cnch-ccc. Now use @thm:cnch-ccc-cardinals.

*Part 2.* By @lem:cnch-rows there is in $M[G]$ a one-to-one map from $\kappa$ into $2^\omega$. By part 1, $\kappa$ is a cardinal in $M[G]$. So $2^{\aleph_0} \ge \kappa$ there.

Let $\kappa = \omega_2^M$. Then $\kappa = \omega_2^{M[G]}$ by part 1. So $2^{\aleph_0} \ge \aleph_2 > \aleph_1$ is true in $M[G]$.
:::

Look at who does what. The person in $M$ builds the poset and proves the ccc. The filter $G$ comes from outside, and it exists because $M$ is countable. The conclusion is about $M[G]$. No step decides whether CH is true in $M$, and none of them says anything about CH in $\mathbf{V}$.

We do not know yet *how large* the continuum of $M[G]$ is. It is at least $\aleph_2$. Section 6.5 finds the exact value.

## The independence of CH

A model $M[G]$ is a set in our hands. The theorem of Cohen is about proofs, and Section 5.8 leads from one to the other.

::: theorem thm:cnch-independence (Gödel and Cohen: CH is independent)
1. If ZFC is consistent, then ZFC with $\neg$CH is consistent.
2. If ZF is consistent, then ZFC proves neither CH nor $\neg$CH.
:::

::: proof
*Part 1.* We use @thm:fnam-consistency with the sentence $\psi = \neg$CH. The proof of @thm:cnch-not-ch is a finite text. It uses finitely many axioms of ZFC in $M$. Some of them serve the forcing theorem for the finitely many formulas that occur. The others serve the cardinals $\omega_1^M$ and $\omega_2^M$, the Δ-system lemma, the union bound, and the approximation in $M$. It also uses finitely many axioms in $M[G]$, and by part 2 of @thm:fnam-zfc there is a finite list of axioms in $M$ that gives them. Let $\Lambda_0$ be the finite list of all these axioms. Then ZFC proves: for each countable transitive model $M$ of $\Lambda_0$ there are $\mathbb{P} \in M$ and $G$ such that $\neg$CH is true in $M[G]$. This is the hypothesis of @thm:fnam-consistency.

*Part 2.* Let ZF be consistent. By @thm:gchl-consistency, ZFC with GCH is consistent. CH is a part of GCH, so ZFC does not prove $\neg$CH. Also ZFC is consistent, and by part 1 ZFC with $\neg$CH is consistent. So ZFC does not prove CH.
:::

This is the milestone of the volume: the **independence of the continuum hypothesis**. The hypothesis cannot be left out. If ZF is inconsistent, then it proves every sentence, and also CH and $\neg$CH.

@fig:cnch-milestone shows the three models of the story. In $\mathbf{L}$ the continuum is $\aleph_1$, since each real of $\mathbf{L}$ appears at a countable stage. From $M$ we go up to $M[G]$ and add reals that $M$ does not have.

::: figure fig:cnch-milestone {fig=f9-cnch-milestone width=0.95}
Three transitive models with the same ordinals: $\mathbf{L}$ read in $M$, the model $M$, and its extension $M[G]$ by $\operatorname{Fn}(\omega_2^M \times \omega, 2)$. CH is true in the smallest one and false in the largest one. In $M$ it can be true or false. The two arrows are the constructions of Chapter 3 and of this chapter.
:::

## What the proof needs

Here is the full chain, from the start of the volume to the theorem. Read the list from the end if you want to see why a chapter is there.

1. A finite list of axioms has a countable transitive model (Section 1.7). So we need no model of all of ZFC.
2. $\mathbf{L}$ is a model of ZFC and GCH (Chapters 2 and 3). This gives one half of the theorem.
3. A countable model has generic filters (Section 4.3).
4. $M[G]$ is a model of ZFC, and whatever is true in it is forced by a condition (Chapter 5).
5. Antichains of $\operatorname{Fn}(\omega_2 \times \omega, 2)$ are countable, by the Δ-system lemma (Section 6.2).
6. So cardinals stay cardinals (Section 6.3), and $\aleph_2$ different reals are $\aleph_2$ different reals.

Items 1, 3 and 4 are the general method. Items 5 and 6 belong to this poset. For another statement we need another poset and new work at this place.

## What independence does not say

The theorem is easy to misread, so we list what it does *not* say.

- It does not say that CH is "neither true nor false". It says that certain proofs do not exist. In each model of ZFC the statement is true or it is false.
- It does not say that CH cannot be decided by *new* axioms. If you add $\mathbf{V} = \mathbf{L}$ to ZFC, then CH is a theorem. Other axioms refute it, and Section 9.8 names two of them.
- It does not say that ZFC is consistent. This is a hypothesis.
- It does not say that every open problem of mathematics can be independent in this way. A statement in which all quantifiers run over the natural numbers has the same truth value in $M$ and in $M[G]$. So no forcing argument of our kind can show that Goldbach's conjecture is independent.

::: pitfall
"CH is independent" is a statement with two halves, and they have two different proofs. The model $M[G]$ gives nothing for the half "ZFC does not prove $\neg$CH". In turn, the method of Chapter 2 cannot give the other half. There we defined a class that is a model. If $\mathbf{V} = \mathbf{L}$, then the only transitive class that contains all ordinals and is a model of ZFC is $\mathbf{L}$, and CH is true in it.
:::

::: check chk:cnch-theorem
1. In @thm:cnch-not-ch let $M$ be a model in which $2^{\aleph_0} = \aleph_7$. What does the theorem say about $M[G]$ for $\kappa = \omega_2^M$?
2. Which sections of this volume does part 1 of @thm:cnch-independence need, and which does it not need?
3. A student says: "$M[G]$ has only countably many reals, so $2^{\aleph_0} \ge \aleph_2$ cannot be true in it." Answer in two sentences.
4. Is the sentence "ZFC proves CH or ZFC proves $\neg$CH" the same as "ZFC proves (CH or $\neg$CH)"? Which of the two is true?
:::
