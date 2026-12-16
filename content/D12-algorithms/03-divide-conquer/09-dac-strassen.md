---
title: Strassen's algorithm
---

## Link: Strassen's algorithm {#sec:dac-link-strassen link=A1}

This section links the chapter to A1, and the rest of the book does not depend on it. The [[matrix-product|product]] $C = AB$ of two $n \times n$ matrices (@def:matrix-product) has the entries $c_{ij} = \sum_k a_{ik} b_{kj}$, and the usual method (@alg:matrix-product) makes $n^3$ multiplications. Let $n$ be even, and cut each matrix into four blocks of size $n/2$:
$$
\begin{pmatrix} C_{11} & C_{12} \\ C_{21} & C_{22} \end{pmatrix} = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} \begin{pmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{pmatrix} .
$$
The blocks multiply as numbers do, with $C_{11} = A_{11} B_{11} + A_{12} B_{21}$ and so on, but in the order of the factors. These are eight products of blocks, and $T(n) = 8T(n/2) + \Theta(n^2)$ gives $\Theta(n^3)$ again. V. Strassen found seven products in 1969 [@strassen1969]:
$$
\begin{aligned} M_1 &= (A_{11} + A_{22})(B_{11} + B_{22}) , & M_2 &= (A_{21} + A_{22}) B_{11} , \\ M_3 &= A_{11} (B_{12} - B_{22}) , & M_4 &= A_{22} (B_{21} - B_{11}) , \\ M_5 &= (A_{11} + A_{12}) B_{22} , & M_6 &= (A_{21} - A_{11})(B_{11} + B_{12}) , \\ M_7 &= (A_{12} - A_{22})(B_{21} + B_{22}) . \end{aligned}
$$
Then
$$
C_{11} = M_1 + M_4 - M_5 + M_7 , \quad C_{12} = M_3 + M_5 , \quad C_{21} = M_2 + M_4 , \quad C_{22} = M_1 - M_2 + M_3 + M_6 .
$$
To check $C_{11}$, expand the four products. The terms $A_{11} B_{22}$, $A_{22} B_{11}$, $A_{22} B_{22}$, $A_{12} B_{22}$ and $A_{22} B_{21}$ cancel, and $A_{11} B_{11} + A_{12} B_{21}$ remains. The other three blocks are checked in the same way, and no step exchanges the two factors of a product. So the formulas hold for blocks, and the seven products can be computed by calls. The method makes 18 additions and subtractions of blocks, so
$$
T(n) = 7T(n/2) + \Theta(n^2) ,
$$
and $T(n) = \Theta(n^{\log_2 7})$ by @thm:master-theorem, with $\log_2 7 \approx 2.807$. For $n$ not a power of 2, pad the matrices with zeros. As with Karatsuba's method, the usual method is faster below some size, and programs switch to it there [@cormen2022, Chapter 4].
