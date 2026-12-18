---
title: Take the largest
---

Two facts make the method of this chapter work. A finite nonempty set of real numbers has a largest element and a least element: compare the numbers two at a time and keep the winner. A nonempty set of natural numbers has a [[least-element|least element]], by the [[well-ordering-principle|well-ordering principle]] of F1 Chapter 7, even when the set is infinite. Other sets need not have extremal elements. The set of positive real numbers has no least element, and the set of natural numbers has no largest.

## The method

::: definition def:xtr-extremal-principle (The extremal principle)
To prove that an object with a property exists, or that a configuration cannot exist, follow three steps.

1. Choose a quantity that measures the objects: a size, a length, a distance, a count.
2. Check that some object makes the quantity largest, or least. This holds when there are finitely many objects, or when the quantity takes values in the natural numbers.
3. Take such an extremal object, and show that it has the property. The usual proof is by contradiction: if the extremal object did not have the property, a small change would give an object with a larger, or a smaller, value.
:::

::: lean def:xtr-extremal-principle
:::

The method is called the **extremal principle**. Step 2 is the one that people forget. An argument that takes "the largest" of an infinite set of real numbers proves nothing, since the largest may not exist. Step 1 is where the ideas are. The same problem may yield to one choice of quantity and resist another, and much of this chapter is about which quantity to choose.

The principle is close to the monovariants of Chapter 3. There we ran a process and watched a quantity fall until it stopped. Here we jump straight to an object where the quantity is already least, and show that a step from it would lower the quantity further. Section 5 shows the same proof told in both ways.

## Numbers on a circle

::: example ex:xtr-circle (Averages on a circle)
Real numbers $x_1, \dots, x_n$ stand around a circle, with $n \ge 3$. Each of them is the average of its two neighbours. Show that all of them are equal.
:::

There are finitely many numbers, so one of them is largest. Call it $M = x_i$. Its neighbours $x_{i-1}$ and $x_{i+1}$ are at most $M$, and their average is $M$. If one of them were less than $M$, the average would be less than $M$. So both neighbours equal $M$. The same argument applies to each neighbour, since it is also a largest number, and step by step $M$ spreads around the whole circle. All the numbers equal $M$.

Here the extremal object is a largest number, and the small change of step 3 is to look at its neighbours. The argument has one more feature that comes back often: an extremal object passes its extremal property on to its neighbours, and connectedness does the rest.

## Numbers on an infinite board

::: example ex:xtr-board (Averages on a board)
Each square of an infinite chessboard holds a natural number. Each number is the average of the four numbers in the squares next to it, above, below, left and right. Show that all the numbers are equal.
:::

Now there are infinitely many numbers, and a largest one may not exist. But the numbers are natural numbers, so by the well-ordering principle one of them is least. Call it $m$, in the square $s$. The four neighbours of $s$ hold numbers at least $m$ with average $m$, so all four equal $m$. Every square of the board can be reached from $s$ by steps to neighbouring squares. Along such a path each square holds $m$, by the same argument, so every square holds $m$.

The word "natural" carries the whole proof. If the squares may hold any integers, the claim is false. Number the columns by the integers, and put in each square the number of its column. A square in column $c$ has neighbours $c$, $c$, $c - 1$ and $c + 1$, with average $c$. The numbers are not all equal, and there is no least one. Here step 2 of the method fails, and so does the result.

## A first olympiad problem

The method also proves that something is impossible. Here is a short case.

::: example ex:xtr-sums (Sums of other elements)
A finite nonempty set $A$ of positive integers has the property that each element of $A$ is the sum of two other elements of $A$, not necessarily different from each other. Show that no such set exists.
:::

Let $a$ be the least element of $A$. If $a = b + c$ with $b$ and $c$ in $A$, then $b$ and $c$ are positive, so $b < a$, and $a$ is not least. So $a$ is not such a sum, and the property fails.

The proof does not need $A$ to be finite. Every nonempty set of positive integers has a least element. If the elements may be any integers, the claim fails again: in the set $\{-2, -1, 1, 2\}$ we have $-2 = (-1) + (-1)$, $-1 = (-2) + 1$, $1 = 2 + (-1)$ and $2 = 1 + 1$. In each of the three examples the result stands or falls with step 2.

::: check chk:xtr-largest
1. Where does the proof of @ex:xtr-circle use the circle? Numbers stand in a row, and each number other than the two end numbers is the average of its two neighbours. Must they be equal?
2. Real numbers stand at the vertices of a finite connected graph, and each is the average of the numbers at its neighbours. Show that all are equal.
3. Give a set of positive real numbers in which each element is the sum of two other elements.
:::
