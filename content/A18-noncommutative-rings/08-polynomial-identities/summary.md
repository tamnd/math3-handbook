---
title: Summary
---

- The $2 \times 2$ matrices over a commutative ring satisfy @eq:plyi-wagner, since the square of a matrix with trace $0$ is a scalar matrix (@sec:plyi-opening).
- A polynomial identity of a $k$-algebra $A$ is a nonzero $f \in k\langle X \rangle$ whose values on $A$ are all $0$; a PI-algebra is an algebra with such an $f$ (@def:plyi-identity). If $A \neq 0$ satisfies an identity of degree $d$, it satisfies a multilinear identity of degree at most $d$ in which $x_1 \cdots x_m$ has coefficient $1$ (@prop:plyi-linearization).
- A multilinear identity of an algebra $A$ with $1$ passes to $A \otimes_k C$ for every commutative $k$-algebra $C$ (@prop:plyi-extension). Identities pass to subalgebras, quotients and products. An algebra of dimension less than $m$ satisfies the standard identity $s_m$ (@prop:plyi-standard).
- The free algebra $k\langle x, y \rangle$ satisfies no identity, and in characteristic $0$ neither does the Weyl algebra $A_1(k)$ (@prop:plyi-no-identity).
- The staircase of matrix units shows that $M_n(k)$ satisfies no identity of degree less than $2n$ (@prop:plyi-staircase). So an algebra with an identity of degree $d$ contains no copy of $M_m(k)$ with $2m > d$, even in a quotient of a subalgebra (@cor:plyi-staircase-bound).
- The trace of $\operatorname{adj}(xI - b)$ is $\chi'(x)$ (@lem:plyi-trace-adjugate). Over a commutative $\mathbb{Q}$-algebra, a matrix $b$ with $\operatorname{Tr}(b^j) = 0$ for $1 \leq j \leq n$ has $b^n = 0$ (@lem:plyi-nilpotent-trace).
- Amitsur and Levitzki: $M_n(C)$ satisfies $s_{2n}$ for every commutative ring $C$ (@thm:plyi-amitsur-levitzki). The proof puts $a = \sum_i a_i e_i$ in an exterior algebra, where $a^{2n} = s_{2n}(a_1, \dots, a_{2n}) \, e_1 \cdots e_{2n}$ (@eq:plyi-rosset).
- A left primitive PI-algebra is $M_m(D)$ with $2m \leq d$, and $D$ satisfies the same identities (@lem:plyi-primitive-bound). The division ring $D$ has a subfield $K$ that contains the center $F$ with $C_D(K) = K$. Then $D \otimes_F K \cong M_r(K)$, and $\dim_F D = r^2$ with $2r \leq d$ (@lem:plyi-maximal-subfield, @lem:plyi-split).
- Kaplansky: a left primitive PI-algebra $A$ over a field is simple, its center $F$ is a field, and $\dim_F A = n^2$ with $2n \leq d$ (@thm:plyi-kaplansky). Then $A$ satisfies $s_{2n}$ (@cor:plyi-kaplansky-standard).
- Words over a finite alphabet carry the degree-lexicographic order (@lem:plyi-deglex). An $m$-divisible word contains $m$ factors whose product is larger than the product in every other order (@def:plyi-divisible).
- Every infinite set of words that is closed under factors contains the factors of a uniformly recurrent word (@lem:plyi-recurrent). A uniformly recurrent word with $P(n) \leq n$ is periodic (@lem:plyi-periodic).
- Shirshov: a finitely generated PI-algebra with $1$, in which the values $w(y)$ of all words of length less than $d$ are algebraic, has finite dimension (@thm:plyi-shirshov).
- In a PI-algebra, a nonzero nil left ideal gives a nonzero nilpotent left ideal and a nonzero nilpotent ideal (@lem:plyi-nil). In a PI-algebra with $1$, every nil one-sided ideal lies in $\operatorname{Nil}_*(A)$ (@prop:plyi-semiprime).
- Kurosh's problem has a positive answer for PI-algebras: a finitely generated algebraic PI-algebra has finite dimension, and a finitely generated nil PI-algebra is nilpotent (@prop:plyi-kurosh). Golod built finitely generated nil algebras of infinite dimension (@thm:plyi-golod, stated).
- The identities of $A$ form a T-ideal $\operatorname{Id}(A)$. Kemer proved that in characteristic $0$ each T-ideal has a finite basis; this fails in positive characteristic. In characteristic $0$ the codimensions $c_n(A)$ of a PI-algebra grow at most exponentially, and $\sqrt[n]{c_n(A)}$ has an integer limit (@sec:plyi-next, stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $k\langle X \rangle$ | the free algebra on the countable set $X = \{x_1, x_2, \dots\}$ of variables | @sec:plyi-identities |
| $s_m$ | the standard polynomial $\sum_{\sigma \in S_m} \operatorname{sgn}(\sigma) \, x_{\sigma(1)} \cdots x_{\sigma(m)}$ | @sec:plyi-identities |
| $E_{ij}$ | the matrix unit with entry $1$ in place $(i, j)$ and $0$ elsewhere | @sec:plyi-lower-bound |
| $\operatorname{Tr}(b)$ | the trace of a square matrix $b$ | @sec:plyi-amitsur-levitzki |
| $\chi(x)$ | the characteristic polynomial $\det(xI - b)$ of $b \in M_n(R)$ | @sec:plyi-amitsur-levitzki |
| $\operatorname{adj}(c)$ | the adjugate of a square matrix $c$ | @sec:plyi-amitsur-levitzki |
| $\omega[i, j)$ | the factor $\omega_i \cdots \omega_{j-1}$ of an infinite word $\omega$ | @sec:plyi-shirshov |
| $P(n)$ | the number of distinct factors of length $n$ of an infinite word | @sec:plyi-shirshov |
| $L(u)$ | a length such that each factor of that length contains the factor $u$ | @sec:plyi-shirshov |
| $w(y)$ | the value $y_{i_1} \cdots y_{i_l}$ of the word $w = x_{i_1} \cdots x_{i_l}$ | @sec:plyi-shirshov |
| $f^{\mathrm{op}}$ | the polynomial $f$ with each word read backwards | @sec:plyi-nil |
| $N^1$ | the algebra $k \oplus N$ with a $1$ attached to an algebra $N$ | @sec:plyi-kurosh |
| $\operatorname{Id}(A)$ | the T-ideal of all identities of $A$, together with $0$ | @sec:plyi-next |
| $P_n$ | the space of multilinear polynomials of degree $n$ in $x_1, \dots, x_n$ | @sec:plyi-next |
| $c_n(A)$ | the codimension $\dim P_n / (P_n \cap \operatorname{Id}(A))$ | @sec:plyi-next |
