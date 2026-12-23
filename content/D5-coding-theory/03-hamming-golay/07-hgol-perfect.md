---
title: There are no other perfect codes
---

We have two families and two exceptions. When the size of the alphabet is a prime power, the search for more is complete.

::: theorem thm:hgol-perfect-classification (Parameters of perfect codes) {lean="none: the theorem of Tietavainen and van Lint is not in Mathlib; the proof is long"}
Let $q$ be a prime power, and let $C$ be a perfect code of length $n$ over an alphabet with $q$ letters. Suppose that $C$ is not trivial: it has at least two words, it is not the whole space, and it is not a binary repetition code of odd length up to equivalence. Then its length, number of words and minimum distance $(n, M, d)$ are those of

1. a Hamming code: $n = (q^r - 1)/(q - 1)$ with $r \ge 2$, $M = q^{n-r}$ and $d = 3$;
2. the binary Golay code: $q = 2$ and $(23, 2^{12}, 7)$; or
3. the ternary Golay code: $q = 3$ and $(11, 3^6, 5)$.
:::

The code $C$ need not be linear here. We do not prove the theorem. A. Tietäväinen completed the proof in 1973 [@tietavainen1973]. The notes at the end of the chapter name others who worked on it. @fig:hgol-perfect draws the list.

::: figure fig:hgol-perfect {fig=d5-hgol-perfect width=1}
The parameters of the perfect codes with $2 \le n \le 100$ and at least two words, over the alphabets with $q = 2, 3, 4, 5, 7, 8, 9$ letters, without the whole spaces. The horizontal scale is logarithmic. The trivial repetition codes lie on the curve $d = n$, and the Hamming codes lie on the line $d = 3$. The two Golay codes are the only other points.
:::

## What the count leaves

For a linear code @eq:hgol-perfect-count needs $V_q(n, t)$ to be a power of $q$. A short program looks for binary lengths $n < 5000$ with this property, with $n > 2t + 1$ to skip the trivial codes. For $t = 3$ it finds only $n = 23$. For $t = 2$ it finds only $n = 90$, where $V_2(90, 2) = 1 + 90 + 4005 = 2^{12}$. So the count allows a $[90, 78, 5]$ code. It does not exist. Golay saw both facts in 1949, and @exr:hgol-golay-note follows his argument.

The main tool for the theorem is a second condition, found by S. P. Lloyd in 1957. If a perfect code with radius $t$ and length $n$ over $q$ letters exists, then a certain polynomial of degree $t$ has $t$ different integer zeros between 1 and $n$. The polynomial depends only on $n$, $t$ and $q$. For $t = 1$ it is $1 + n(q - 1) - q x$. For a Hamming code $1 + n(q - 1) = q^r$, so the zero is $x = q^{r-1}$, the weight of the simplex code. For $\mathcal{G}_{23}$ the zeros are 8, 12 and 16, and for $\mathcal{G}_{11}$ they are 6 and 9. For $n = 90$, $t = 2$ and $q = 2$ the zeros are those of $x^2 - 91x + 2048$. Its discriminant is $91^2 - 4 \cdot 2048 = 89$, which is not a square. So there is no perfect code with these numbers, linear or not. Chapter 10 defines these polynomials.

## What the theorem does not say

- A linear code with the parameters of a Hamming code is a Hamming code. It has $d = 3$, so the columns of its check matrix lie in different classes (@thm:lcod-columns). Their number is the number of classes, so there is one from each.
- A code that is not linear can have the same parameters. For $q = 2$ and $n = 7$ every such code is equivalent to the Hamming code if we also allow adding a fixed word. For $n = 15$ there are many others. P. Östergård and O. Pottonen counted 5983 inequivalent perfect binary codes of length 15 with a computer, and only one of them is the Hamming code.
- The Golay codes are unique. V. Pless proved in 1968 that a linear code with the parameters of a Golay code is equivalent to it [@pless1968]. P. Delsarte and J.-M. Goethals removed the word "linear" in 1975.
- For alphabets whose size is not a prime power, such as $q = 6$, no nontrivial perfect code is known. For $t = 1$ and $t = 2$ the question is open in general.

## The words of weight 8

Take five of the 24 positions. If two words of weight 8 both had 1s at these five positions, their sum would have weight at most $3 + 3 = 6$. The minimum distance is 8, so this cannot happen. So each set of five positions lies in the 1s of at most one word of weight 8. The 759 words cover
$$ 759 \binom{8}{5} = 759 \cdot 56 = 42504 = \binom{24}{5} $$ {#eq:hgol-octads}
sets of five, which are all of them. So the word is always there, and there is exactly one. The seven triples of @fig:hgol-lines do the same for pairs of points: each pair lies in exactly one triple. Chapter 11 studies such systems of sets.

## In use

The two Voyager probes used the code $\mathcal{G}_{24}$ at Jupiter and Saturn, in the years 1979 to 1981. It protected the data of the instruments other than the cameras, together with a second, inner code. The Golay code adds one check bit for each data bit. For Uranus and Neptune a Reed-Solomon code took its place, which adds about one for every seven data bits. Reed-Solomon codes are the subject of Chapter 7.

## What this chapter did not cover

We decoded the Golay codes with a table of leaders. Other decoders use the symmetry of the code. The automorphism group of $\mathcal{G}_{24}$ is a simple group that Chapter 6 names when it finds $\mathcal{G}_{23}$ again as a cyclic code. We did not prove the weight distributions, @thm:hgol-perfect-classification or the uniqueness of the Golay codes.

## The plane of seven points {#sec:hgol-link-g2 link=G2}

The seven vectors of $\mathbb{F}_2^3$ and the seven triples of @fig:hgol-lines are the points and lines of the [[fano-plane|Fano plane]]. In G2 this is the smallest [[finite-projective-plane|finite projective plane]]. The columns of the check matrix of $\operatorname{Ham}(3, q)$ are the points of the projective plane over $\mathbb{F}_q$, and the zeros of a word of the simplex code are the points of a line.

## Squares modulo a prime {#sec:hgol-link-t1 link=T1}

The sets of squares modulo 11 and modulo 5 are the [[quadratic-residue|quadratic residues]] of T1. The proof of @prop:hgol-golay-self-dual uses that $-1$ is not a square modulo 11, and the symmetry of $S$ uses that $-1$ is a square modulo 5. T1 proves the general rule: for an odd prime $p$, the number $-1$ is a square modulo $p$ exactly when $p$ leaves the remainder 1 after division by 4.

::: check chk:hgol-perfect
1. Which of the parameters $(13, 3^{10}, 3)$, $(8, 2^4, 4)$, $(5, 2, 5)$ and $(12, 3^6, 6)$ over $q = 3, 2, 2, 3$ letters belong to perfect codes?
2. For which $r$ is $\operatorname{Ham}(r, 2)$ a trivial perfect code?
3. How many words of weight 8 of $\mathcal{G}_{24}$ have a 1 at position 1? Use that every position lies in the same number of them.
:::
