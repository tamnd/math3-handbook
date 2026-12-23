---
title: "Hausdorff measure and covering theorems"
---

Cut a sheet of paper into small pieces of any shape. Measure the diameter of each piece, which is the largest distance between two of its points, and add the squares of these numbers. The sum depends on the shape of the pieces. Which shape makes it small?

::: figure fig:hcov-opening {fig=n20-hcov-opening width=0.95}
A disc of area $1$, covered in three ways. For squares the sum of the squared diameters tends to $2$ as the squares get smaller, and for regular hexagons it tends to $1.540$. The discs on the right leave gaps. If smaller and smaller discs fill the gaps up to a null set, then the sum is $1.273$.
:::

This is the question behind Hausdorff measure, which measures a set by its cheapest covers with small sets. N6 built this measure and left one gap: how is it related to volume? This chapter closes the gap, and the answer is a theorem on the largest volume of a set with a given diameter.

The second half of the chapter compares measures. Take a measure $\mu$ in $\mathbb{R}^n$, and look at the mass of small balls around a point. If the mass is about $c \, r^s$, what does this say about the set on which $\mu$ lives? The tool for such questions is a covering theorem that never enlarges a ball. Every later chapter uses it.

## Goals

After this chapter you can:

- compute with the constant that turns Hausdorff measure into length, area and volume;
- symmetrize a set, and prove the isodiametric inequality with it;
- fill an open set with disjoint balls, for Lebesgue measure and for any Radon measure;
- find the derivative of one Radon measure by another, and split off the singular part;
- compare a measure with Hausdorff measure by its densities;
- take a weak-star limit of vector measures, and say what can get lost.

## Prerequisites

From N6: outer measures and their Borel sets (@thm:haus-metric-borel), Hausdorff measure (@def:haus-measure, @thm:haus-properties), and Vitali's covering lemma (@thm:ldiff-vitali-lemma). Also Radon measures (@def:rmk-radon, @thm:rmk-regular), the representation theorem (@thm:rmk-riesz), and the theorems of Radon and Nikodym (@thm:radn-radon-nikodym) and of Lebesgue (@thm:radn-lebesgue-decomposition). From N7: weak-star convergence (@def:wtop-weak-star, @prop:wtop-sequential).

In this chapter $B(x, r)$ is the open ball and $\overline{B}(x, r)$ the closed ball in $\mathbb{R}^n$ with the radius $r > 0$. All families of balls or sets in a cover are countable, that is, finite or infinite sequences. $|A|$ is the Lebesgue measure of $A \subset \mathbb{R}^n$, and the outer measure if $A$ is not measurable. A *Radon measure* on an open set $\Omega \subset \mathbb{R}^n$ is a Borel measure that is finite on compact sets. By @thm:rmk-regular this agrees with N6, and such a measure is regular. For any set $A \subset \Omega$ we write $\mu(A)$ for the infimum of $\mu(U)$ over the open sets $U$ with $A \subset U \subset \Omega$. This is an outer measure. It has the old values on Borel sets, and $\mu(A) = \mu(A \cap B) + \mu(A \setminus B)$ for every $A$ and every Borel set $B$.
