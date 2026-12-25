---
title: A measure on all subsets
---

The Lebesgue measure gives a number to many sets of reals, but not to all of them. If we want all subsets of $[0, 1]$ to be measurable, then we must give up one of its properties. The usual choice is the invariance under translations. What happens if we go further and also let the set be free? Stefan Banach asked this question, and Stanisław Ulam studied it in a paper of 1930 [@ulam1930].

## Ulam's question

Is there a set $S$ with a function $m : \mathcal{P}(S) \to [0, 1]$ that has these three properties?

1. $m(S) = 1$.
2. $m(\{s\}) = 0$ for each point $s \in S$.
3. $m(\bigcup_n A_n) = \sum_n m(A_n)$ for each sequence $(A_n)_{n \in \omega}$ of pairwise disjoint subsets of $S$.

Property 2 is there to exclude the cheap answer. Without it we could choose a point $a$ and let $m(A) = 1$ if $a \in A$, and $m(A) = 0$ if not. Properties 2 and 3 together say that each countable set has measure $0$. So $S$ must be uncountable. By @thm:club-ulam it cannot be $\omega_1$ if $m$ takes only the values $0$ and $1$.

There are two cases. Call a set $A$ an *atom* of $m$ if $m(A) > 0$ and each $B \subseteq A$ has $m(B) = 0$ or $m(B) = m(A)$.

- *There is an atom* $A$. Then $m'(B) = m(B \cap A) / m(A)$ is again such a function, and it takes only the values $0$ and $1$.
- *There is no atom.* Then we can cut $S$ into two halves of equal measure, then into four quarters, and so on. This gives a measure on all subsets of $[0, 1]$ that extends the Lebesgue measure. So then $[0, 1]$ is itself a set as in Ulam's question. @exr:msbl-real-valued proves this and says what it means for CH.

This chapter treats the first case. A function $m$ with two values is known if we know the family $U = \{A \subseteq S : m(A) = 1\}$. As in Section 9.7 of F3, the three properties of $m$ say that $U$ is a nonprincipal [[set-ultrafilter|ultrafilter]] on $S$ that is closed under countable intersections. So Ulam's question becomes this one:

*Is there a set with a nonprincipal ultrafilter that is closed under countable intersections?*

## The first infinite set is too small

On $\omega$ there are many nonprincipal ultrafilters (@thm:club-ultrafilter-exists). None of them is closed under countable intersections. Let $U$ be one of them. The set $A_n = \{k \in \omega : k > n\}$ has a finite complement, so it is in $U$ (@prop:club-finite-principal). But $\bigcap_n A_n = \emptyset$, and $\emptyset \notin U$.

This little failure has a consequence that we need later, in the opposite direction. Let $f_n : \omega \to \omega$ be the function
$$ f_n(k) = \max(k - n, 0) . $$ {#eq:msbl-descending}
For all $k > n$ we have $f_{n + 1}(k) < f_n(k)$. So $\{k : f_{n + 1}(k) < f_n(k)\} \in U$ for each $n$.

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | $\dots$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $f_0(k)$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | $\dots$ |
| $f_1(k)$ | 0 | 0 | 1 | 2 | 3 | 4 | 5 | $\dots$ |
| $f_2(k)$ | 0 | 0 | 0 | 1 | 2 | 3 | 4 | $\dots$ |
| $f_3(k)$ | 0 | 0 | 0 | 0 | 1 | 2 | 3 | $\dots$ |

Compare two functions by what they do on a set in $U$. Then $f_0 > f_1 > f_2 > \dots$ is an infinite decreasing sequence of functions, although each column of the table can decrease only finitely many times. In the language of ultrapowers: the ultrapower $(\omega, <)^\omega / U$ satisfies the same sentences as $(\omega, <)$, but it is not a well-order.

Now suppose that $U$ is closed under countable intersections, on some set $S$. Let $f_0, f_1, \dots$ be functions from $S$ to the ordinals with $B_n = \{s : f_{n + 1}(s) < f_n(s)\} \in U$ for each $n$. The set $\bigcap_n B_n$ is in $U$, so it is not empty. Take a point $s$ in it. Then $f_0(s) > f_1(s) > f_2(s) > \dots$ is an infinite decreasing sequence of ordinals, which is impossible.

So on such a set there are no infinite decreasing sequences of functions. This is the main property for us, and we shall use it twice. In Section 10.3 it gives a least function. In Section 10.4 it shows that the ultrapower of the universe is well founded.

::: check chk:msbl-opening
1. Let $m$ be a function with properties 1 to 3 on $S$, and let $f : S \to T$ be a map such that $m(f^{-1}(\{t\})) = 0$ for each $t \in T$. Find such a function on $T$.
2. Where does the argument for $\omega$ fail if $U$ is the principal ultrafilter $\langle \{5\} \rangle$? Which of the functions in @eq:msbl-descending are equal on a set in this $U$?
3. Let $U$ be an ultrafilter on $S$ that is closed under countable intersections, and let $g : S \to \mathbb{N}$ be a function. Show that $g$ is constant on a set in $U$.
:::
