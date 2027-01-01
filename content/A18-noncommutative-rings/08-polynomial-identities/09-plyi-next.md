---
title: What comes next
---

The identities of one algebra form a large structured set. Two theorems describe it: a finite basis in characteristic $0$, and the growth of its multilinear part.

## All identities at once

Let $A$ be a $k$-algebra, and let $\operatorname{Id}(A)$ be the set of $f \in k\langle X \rangle$ with $f(a_1, \dots, a_n) = 0$ for all $a_i \in A$, together with $0$. It is an ideal of $k\langle X \rangle$. It is also closed under substitutions: if $f \in \operatorname{Id}(A)$, then replacing each variable $x_i$ of $f$ by a polynomial $g_i$ gives an element of $\operatorname{Id}(A)$. We call an ideal with this property a T-ideal. A set $\mathcal{B} \subseteq \operatorname{Id}(A)$ is a basis of the identities of $A$ if $\operatorname{Id}(A)$ is the least T-ideal that contains $\mathcal{B}$. In the language of [@drensky2026, Definitions 1.3 and 1.5], the algebras that satisfy all identities in $\mathcal{B}$ form a variety, and $\mathcal{B}$ is a basis of it.

For $M_2(k)$ we met the identities $s_4$ and @eq:plyi-wagner. The question whether every T-ideal has a finite basis is the Specht problem. Kemer answered it for associative algebras over a field of characteristic $0$: every variety of associative algebras has a finite basis of its polynomial identities [@drensky2026, Theorem 4.15]. In positive characteristic this is false: there are varieties of associative algebras with no finite basis [@drensky2026, Section 9].

## Growth

Let $k$ have characteristic $0$. The multilinear polynomials of degree $n$ in $x_1, \dots, x_n$ form a space $P_n$ of dimension $n!$, with the basis $x_{\sigma(1)} \cdots x_{\sigma(n)}$. The codimension $c_n(A)$ is the dimension of $P_n / (P_n \cap \operatorname{Id}(A))$. For a PI-algebra an exponential function of $n$ bounds the sequence $c_n(A)$ [@repovszaicev2020]. Amitsur conjectured that for an associative PI-algebra the limit of $\sqrt[n]{c_n(A)}$ exists and is a nonnegative integer. Giambruno and Zaicev proved this conjecture. This integer is the PI-exponent of $A$ [@repovszaicev2020].

For $A = M_2(\mathbb{Q})$ and $n = 4$, the space $P_4 \cap \operatorname{Id}(A)$ is spanned by $s_4$ (@exr:plyi-compute). So $c_4(M_2(\mathbb{Q})) = 24 - 1 = 23$.

## The next chapter

By @thm:plyi-kaplansky, a primitive PI-algebra is a matrix algebra over a division ring of finite dimension over its center. Chapter 9 finds polynomials whose values on $M_n(k)$ lie in the center, and it uses them to prove Posner's theorem on prime PI-algebras.

## Open questions

The Specht problem for Lie algebras is open. Over a field of characteristic $0$, does every variety of Lie algebras have a finite basis of its identities? A survey, posted as a preprint in February 2026 and revised in September 2026, lists this question as open [@drensky2026]; it is not refereed. No answer is known to us (December 2026).

For general $n$, the least degree of a central polynomial of $M_n(k)$ is not known. A central polynomial of $M_n(k)$ is a polynomial with constant term $0$ whose values are scalar matrices and that is not an identity of $M_n(k)$. @thm:plyi-amitsur-levitzki gives the least degree $2n$ of an identity. For central polynomials, Procesi writes that even the polynomials of minimum degree are not known in general [@procesi2014b]. No answer is known to us (December 2026).

::: check chk:plyi-next

1. Show that $\operatorname{Id}(A)$ is an ideal of $k\langle X \rangle$.
2. Why is $c_n(A) = n!$ for the free algebra $A = k\langle x_1, x_2, \dots \rangle$ and $c_n(A) = 1$ for a nonzero commutative algebra $A$ with $1$?
3. Show that $c_n(A) = 0$ for all $n \geq 1$ if and only if $A$ satisfies $x_1$, that is, $A = 0$.
:::
