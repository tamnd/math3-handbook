---
title: "Link: the polynomial method in N36"
---

This section shows how N36 uses a theorem of this chapter. Nothing later depends on it.

## Polynomials and tubes {#sec:hkk-n36-link}

In @exr:hkk-finite-fields a polynomial of low degree that vanishes on a Kakeya set must be $0$. N36 carries this method to $\mathbb{R}^n$. Given $N$ points, there is a polynomial $P \ne 0$ of degree at most $C N^{1/n}$ that is $0$ at all of them. Given $N$ sets of finite measure, there is a polynomial $P \ne 0$ of degree at most $C N^{1/n}$ whose zero set cuts each of them into two parts of equal measure. If we use this again and again, we get a polynomial of degree at most $D$ whose zero set divides $\mathbb{R}^n$ into about $D^n$ cells. The integral of a given function $f \ge 0$ is the same over each cell. A line that is not in the zero set meets it in at most $D$ points, so it enters at most $D + 1$ cells. So either the cells separate the tubes, and each cell has fewer of them, or much of the integral is near a surface of low degree. Induction handles the first case. In the second one the problem has one dimension less, and in $\mathbb{R}^3$ the bound @eq:hkk-cordoba for the plane is the model for it. In this way Guth improved the restriction bound of Chapter 11 in $\mathbb{R}^3$. N36 also treats decoupling.
