---
title: The number systems as sets
---

F1, Chapter 11, built $\mathbb{Z}$ from $\mathbb{N}$ and $\mathbb{Q}$ from $\mathbb{Z}$, each time as a quotient of a set of pairs, and it described $\mathbb{R}$ as a set of cuts of $\mathbb{Q}$. Each step uses only products, quotients, power sets and separation. Sections 2.2 and 2.3 showed that these operations give sets. So with $\mathbb{N} = \omega$, each number system of F1 is a set of ZF. This section goes through the steps and names the axiom that each one uses. @fig:zrel-number-tower gives the plan.

::: figure fig:zrel-number-tower {fig=f3-zrel-number-tower width=1.0}
The number systems built in turn. The axiom of infinity gives $\omega$, which is $\mathbb{N}$. A quotient of $\omega \times \omega$ gives $\mathbb{Z}$, and a quotient of $\mathbb{Z} \times \mathbb{Z}^{*}$ gives $\mathbb{Q}$, where $\mathbb{Z}^{*}$ is $\mathbb{Z}$ without $0$. Separation from $\mathcal{P}(\mathbb{Q})$ gives the set $\mathbb{R}$ of the cuts. Under each arrow is the relation or the axiom of the step.
:::

## The integers

On $\omega \times \omega$ let $(a, b) \sim (c, d)$ mean $a + d = b + c$. This is an equivalence relation (F1, @def:int-pair), and it is a set: it is cut out of $(\omega \times \omega) \times (\omega \times \omega)$ by separation. The integers are the classes:
$$ \mathbb{Z} = (\omega \times \omega)/{\sim} , $$
a subset of $\mathcal{P}(\omega \times \omega)$, as in Section 2.2. The class of $(a, b)$ stands for $a - b$. Addition, multiplication and order are defined on the classes by the formulas of F1, Section 11.3 (@sec:integer-pairs), and F1 proved that they are well defined. Each operation is a set of pairs, cut out of a product of known sets.

::: example ex:zrel-minus-three (The integer -3 as a set)
The integer $-3$ is the class $[(0, 3)] = \{(0, 3), (1, 4), (2, 5), \dots\}$, the set of the pairs $(a, a + 3)$ with $a \in \omega$. It is an infinite set of Kuratowski pairs of von Neumann naturals. So $-3$ is a set of sets of sets of naturals.
:::

## The rationals

Let $\mathbb{Z}^{*}$ be the set of the integers other than $0$. On $\mathbb{Z} \times \mathbb{Z}^{*}$ let $(a, b) \sim (c, d)$ mean $ad = bc$. F1 proved that this is an equivalence relation (@def:rat-pair), and
$$ \mathbb{Q} = (\mathbb{Z} \times \mathbb{Z}^{*})/{\sim} $$
is a set by the same steps as before. The field operations and the order of F1, Section 11.4, are sets of pairs again.

## The real numbers, in outline

F1, Section 11.6 (@sec:reals-preview), described two ways to build $\mathbb{R}$ from $\mathbb{Q}$. We follow the way of cuts. A *cut* is a subset $C$ of $\mathbb{Q}$ such that:

1. $C \ne \emptyset$ and $C \ne \mathbb{Q}$;
2. if $q \in C$ and $r < q$, then $r \in C$;
3. $C$ has no greatest element.

The cut $\{q \in \mathbb{Q} : q < 0 \text{ or } q^2 < 2\}$ stands for $\sqrt{2}$. Each condition is a formula about $C$ with the parameters $\mathbb{Q}$ and its order, so separation gives
$$ \mathbb{R} = \{C \in \mathcal{P}(\mathbb{Q}) : C \text{ is a cut}\} . $$
This is the step that needs the power set axiom. It is also the step at which the size jumps. The sets $\omega$, $\mathbb{Z}$ and $\mathbb{Q}$ are countable, but $\mathbb{R}$ is not, by F1, Chapter 10.

The order on $\mathbb{R}$ is inclusion: $C \le D$ means $C \subseteq D$. The least upper bound of a bounded nonempty set $\mathcal{S}$ of cuts is its union $\bigcup \mathcal{S}$, which is a cut. So the completeness of $\mathbb{R}$ comes from the axiom of union. The sum of two cuts is $C + D = \{q + r : q \in C, r \in D\}$, and the product needs some care with signs. We do not give the proofs that $\mathbb{R}$ is a complete ordered field. They are proofs about sets of rationals, and they use no axiom beyond those named here.

## Copies, not subsets

In school $\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R}$. In the sets of this section the inclusions fail.

::: pitfall
The natural number $2$ is the set $\{0, 1\}$, and the integer $2$ is the class $[(2, 0)]$, an infinite set of pairs. These sets are different, so $\omega \not\subseteq \mathbb{Z}$. What holds is that the map $n \mapsto [(n, 0)]$ is an injection from $\omega$ into $\mathbb{Z}$ that keeps addition, multiplication and order (F1, @prop:int-from-pairs). So $\mathbb{Z}$ contains a copy of $\omega$, and in the same way $\mathbb{Q}$ contains a copy of $\mathbb{Z}$ and $\mathbb{R}$ a copy of $\mathbb{Q}$. Mathematics identifies each set with its copy, and this does no harm, since the theorems use only the operations and the order.
:::

The same point answers a question that the constructions raise: is $3 \in \pi$? With the sets of this chapter, $\pi$ is a cut, a set of classes of pairs of integers, and $3 = \{0, 1, 2\}$. Whether $3 \in \pi$ depends on the choices of pair, of quotient and of cut, and no theorem of analysis depends on it. A question of this kind has an answer in ZF, but the answer has no meaning outside the chosen coding.

The natural numbers are different. Any two Peano systems are isomorphic, as Dedekind proved [@dedekind1888], so each Peano system is $\omega$ with other names. We take the von Neumann naturals as the natural numbers of the rest of this book, and we write $\omega$ and $\mathbb{N}$ for the same set.

::: check chk:zrel-number-sets
1. Write the integer $0$ as a set of pairs of naturals, and name three of its elements.
2. Which axioms does the step from $\mathbb{Q}$ to $\mathbb{R}$ use?
3. Show that the set $\{q \in \mathbb{Q} : q < 1\}$ is a cut.
:::
