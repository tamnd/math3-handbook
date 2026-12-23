---
title: "Link: the polynomial method in N36"
---

This section shows how N36 uses a theorem of this chapter. Nothing later depends on it.

## Polynomials and tubes {#sec:hkk-n36-link link=N36}

In @exr:hkk-finite-fields a polynomial of low degree that vanishes on a Kakeya set must be $0$. N36 carries this method to $\mathbb{R}^n$. Given $N$ points or tubes, there is a polynomial $P \ne 0$ of degree at most $C N^{1/n}$ whose zero set cuts all of them into equal parts. A tube of a line can cross the zero set only in $\deg P$ places, unless the line lies in it. So either the tubes separate into cells with fewer tubes, or many of them are near a surface of low degree. Induction handles the first case. In the second one the problem has one dimension less, and in $\mathbb{R}^3$ the bound @eq:hkk-cordoba for the plane is the model for it. In this way Guth improved the restriction bound of Chapter 11 in $\mathbb{R}^3$. N36 also treats decoupling, which takes the place of Khinchin's inequality in the proof of @prop:hkk-restriction-kakeya.
