---
title: All regular cardinals at one time
---

In @thm:east-easton the domain of $E$ is a set of $M$. Can we also have $2^\kappa = \kappa^{++}$ for all regular cardinals $\kappa$ of $M$? The plan is then a proper class for $M$, and so is the Easton product. To force with a class of conditions is called **class forcing**. This section explains the idea. The proof of its theorem is a sketch, and later chapters do not use it.

## What can go wrong

Let $M$ be a countable transitive model of ZFC. Let $\mathbb{P} \subseteq M$ be a class with an order such that both are definable in $M$ with parameters. The definition of a generic filter is as before, but now $G$ must meet each dense subclass of $\mathbb{P}$ that is definable in $M$ with parameters. There are countably many of them, so generic filters exist. Names are still elements of $M$, and $M[G]$ is the set of all values of names. How much of Chapter 5 is still true?

::: example ex:east-class-collapse (A class that destroys the axioms)
Let $\mathbb{P} = \operatorname{Fn}(\omega, \mathrm{Ord}^M)$, the class of all finite partial functions from $\omega$ to the ordinals of $M$. Let $g = \bigcup G$. For each ordinal $\alpha$ of $M$ the conditions with $\alpha$ in their range are dense. So $g$ is a map from $\omega$ onto $\mathrm{Ord}^M$.

*Each ordinal is countable.* Let $\alpha \in M$ be an infinite ordinal, and let
$$ e_\alpha = \{(n, g(n)) : n \in \omega, \ g(n) < \alpha\} . $$
This set has a name in $M$, since only the conditions $\{(n, \beta)\}$ with $\beta < \alpha$ are needed for it. So $e_\alpha \in M[G]$. It is a function from a subset of $\omega$ onto $\alpha$. So $M[G]$ satisfies "each ordinal is countable". ZFC proves that there is an uncountable ordinal. Hence $M[G]$ is not a model of ZFC.

*Replacement for $g$.* The class $g$ is a function on $\omega$, and its range is not bounded in the ordinals of $M[G]$. So replacement is false for formulas that can use $G$ as a predicate.
:::

A set of conditions in $M$ can never do this, by @thm:fnam-zfc. What was used there and is missing here? In the proof of the power set axiom, one collects all nice names for subsets of a set. If $\mathbb{P}$ is a proper class, the nice names can form a proper class too. In the proof of replacement, one collects one name for each condition, and again there can be too many.

There is a more basic difficulty. The definition of forcing by recursion runs through all conditions. For a proper class of conditions the recursion on names for $\sigma = \tau$ is a recursion on classes, and ZFC does not give a solution for each such recursion. In fact there are class posets for which the forcing relation is not definable, and for which the forcing theorem fails [@holyetal2016]. So for each class poset one has to prove the facts of Chapter 5 again, or find a reason why they hold.

## Why the Easton product is good

Let GCH be true in $M$. Let $E$ be a class function, definable in $M$ with parameters, from a class of infinite regular cardinals of $M$ to the cardinals of $M$. Let $E$ not decrease, and let $\operatorname{cf}(E(\kappa)) > \kappa$ in $M$. We define $\mathbb{P}_E$ as in @def:east-product, where each condition is an element of $M$. So the support of a condition is a set.

For each regular $\lambda$ of $M$ the cut gives $\mathbb{P}_E^{\le \lambda} \times \mathbb{P}_E^{> \lambda}$. The lower part is a *set* in $M$. The upper part is a proper class, but it is $\lambda^+$-closed. The proof of @lem:east-split does not change. So each question about subsets of $\lambda$ becomes a question about forcing with a set.

::: theorem thm:east-class (Easton's theorem for classes)
Let $M$, $E$ and $\mathbb{P}_E$ be as above, and let $G$ be generic on $\mathbb{P}_E$ over $M$. Then $M[G]$ is a model of ZFC with the same cardinals and cofinalities as $M$, and $2^\kappa = E(\kappa)$ is true in $M[G]$ for each $\kappa$ in the domain of $E$.
:::

::: proof
*This is a sketch. The theorem is in [@easton1970], and [@jech2003, Theorem 15.18] has a proof.*

*Step 1, small names.* A name is a set, so the conditions that occur in it have their supports below some regular $\lambda$. So it is a name for the set poset $\mathbb{P}_E^{\le \lambda}$. The filter $G^{\le \lambda}$ is generic on this poset over $M$, and $M[G]$ is the union of the increasing models $M[G^{\le \lambda}]$. Each of them is a model of ZFC by @thm:fnam-zfc.

*Step 2, forcing is definable.* Let $\sigma$ and $\tau$ be names for $\mathbb{P}_E^{\le \lambda}$. Whether $p$ forces $\sigma = \tau$ or $\sigma \in \tau$ depends only on the lower part of $p$ at $\lambda$. So for atomic formulas the relation is definable by the set case. For other formulas the usual recursion on the formula gives the definition and the forcing theorem.

*Step 3, Easton's lemma.* The proof of @lem:east-easton chooses at each step conditions of the upper part. This is possible for a class too, if we choose among the conditions of least rank. So each function in $M[G]$ from $\lambda$ to the ordinals is in $M[G^{\le \lambda}]$.

*Step 4, the axioms.* Extensionality, foundation, pairing, union, infinity and choice hold because $M[G]$ is an increasing union of transitive models of ZFC. For the power set of $\lambda$ we use step 3: all subsets of $\lambda$ are in $M[G^{\le \lambda}]$. Each set of $M[G]$ has a bijection to a cardinal, so all power sets exist. For replacement let $F$ be a definable class function on $\lambda$ in $M[G]$. As in the proof of Easton's lemma, there is a condition in the upper part of $G$ after which the lower part decides a name for each value $F(\xi)$. So all these names are in one set of $M$. This bounds the range of $F$, and replacement and separation follow.

*Step 5, the cardinals and the powers.* The proof of @thm:east-easton uses only the lower parts and step 3. So it does not change.
:::

For a class $E$ that a formula defines in $\mathbf{L}$ there is again a consistency form, as in @cor:east-consistency. This is the statement of @rem:cof-easton. For example, if ZFC is consistent, then it is consistent that $2^\kappa = \kappa^{++}$ for all regular cardinals $\kappa$. In such a model GCH fails at each regular cardinal. What does it say at the singular ones? The set case shows the answer already.

::: check chk:east-class
1. In @ex:east-class-collapse, why is $g$ not an element of $M[G]$?
2. Which step of the sketch fails for $\operatorname{Fn}(\omega, \mathrm{Ord}^M)$?
3. Let $E(\kappa) = \kappa^{++}$ for all regular $\kappa$. Why must a condition of $\mathbb{P}_E$ have a set as its support?
:::
