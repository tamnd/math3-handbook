---
title: Exercises
---

::: exercise exr:zfc-union-power {level=1}
Let $A = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ and $B = \{\{\emptyset\}, \{\{\emptyset\}\}\}$. Compute each set, and name the axioms that make it a set.

1. $\bigcup A$, $\bigcup B$ and $\bigcup \bigcup B$.
2. $A \cap B$, $A \cup B$ and $A \setminus B$.
3. $\mathcal{P}(B)$ and $\mathcal{P}(\bigcup B)$.
:::

::: exercise exr:zfc-which-sets {level=1}
Which of these classes are sets? For each set, name the axioms that give it. For each proper class, give a reason, with @thm:zfc-no-universal-set or the argument of its proof.

1. $\{x : x \subseteq \omega\}$.
2. $\{x : x = x\}$.
3. $\{x \in \omega : x \notin x\}$.
4. $\{x : \emptyset \in x\}$.
5. $\{x : x \in a \text{ or } x \in b\}$, for sets $a$ and $b$.
:::

::: exercise exr:zfc-formulas {level=1}
Write each statement as a formula in $\in$ and $=$ only, as in @ex:zfc-abbreviations.

1. $x \subseteq y$.
2. $z = \{x, y\}$.
3. $z = \bigcup x$.
4. $z = \mathcal{P}(x)$.
:::

::: exercise exr:zfc-codes-small {level=1}
Use @thm:zfc-ackermann.

1. Find the codes of $\{\{\emptyset\}, \{\{\emptyset\}\}\}$, of $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ and of $\{\{\emptyset, \{\emptyset\}\}\}$.
2. Write $d(20)$ and $d(100)$ as sets, with $\emptyset$ and braces only.
3. Which of the sets $d(0), \dots, d(15)$ have exactly two elements?
:::

::: exercise exr:zfc-no-universal {level=2}
Let $A$ be a set, and let $r_A = \{x \in A : x \notin x\}$.

1. Show that $r_A \notin A$, with the argument of Russell's paradox.
2. Deduce that $\mathcal{P}(A) \not\subseteq A$ for each set $A$, without Cantor's theorem.
3. Deduce @thm:zfc-no-universal-set again from part 2.
:::

::: exercise exr:zfc-separation-replacement {level=2}
This exercise looks at the proof of @prop:zfc-replacement-separation.

1. Let $A = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ and $\varphi(x) = (x \ne \emptyset)$. Choose $a$, write the formula $\psi(x, y)$ of the proof, and compute $F(x)$ for each $x \in A$ and the image $F[A]$.
2. The proof chooses a value $a$ that satisfies $\varphi$. Why can it not use the same fixed set, such as $\emptyset$, for each formula $\varphi$?
3. Use the same method to show that $A \setminus B$ is a set when $A \setminus B \ne \emptyset$, with replacement in place of separation.
:::

::: exercise exr:zfc-pairing-replacement {level=2}
This exercise follows @prop:zfc-pairing-from-replacement.

1. Show that $\mathcal{P}(\emptyset) = \{\emptyset\}$ and $\mathcal{P}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$, with extensionality.
2. Use replacement on $\{\emptyset\}$ to show that $\{a\}$ is a set for each set $a$, without pairing.
3. In the proof of the proposition, what is the image when $a = b$?
4. Which axiom gives the existence of $\emptyset$ in this proof? Can you name a second axiom that would do the same job?
:::

::: exercise exr:zfc-no-loops {level=2}
Use the axiom of foundation.

1. Show that there are no sets $a, b, c$ with $a \in b$, $b \in c$ and $c \in a$.
2. Show that there are no sets $a_1, \dots, a_n$ with $a_1 \in a_2 \in \dots \in a_n \in a_1$, for each $n \ge 1$.
3. Show that $x \ne \{x\}$ and $x \ne \{\{x\}\}$ for each set $x$.
:::

::: exercise exr:zfc-intersection {level=2}
This exercise follows @prop:zfc-intersection-set.

1. Show that $\bigcap \{A, B\} = A \cap B$.
2. Show that $\bigcap \mathcal{F} \subseteq X$ for each $X \in \mathcal{F}$, and that $\bigcap \mathcal{F} \subseteq \bigcup \mathcal{F}$ for each nonempty $\mathcal{F}$.
3. The defining formula of $\bigcap \mathcal{F}$ is $\forall y \, (y \in \mathcal{F} \to x \in y)$. Which class does it define when $\mathcal{F} = \emptyset$? Is this class a set?
:::

::: exercise exr:zfc-hf-power-code {level=2}
Let $x \in \mathrm{HF}$ have the code $n = c(x)$. Call $m$ a *submask* of $n$ if each 1-bit of $m$ is a 1-bit of $n$.

1. Show that $y \subseteq x$ exactly when $c(y)$ is a submask of $n$.
2. Deduce that $c(\mathcal{P}(x)) = \sum 2^m$, where the sum is over the submasks $m$ of $n$.
3. Compute the codes of $\mathcal{P}(d(3))$ and $\mathcal{P}(d(5))$, and check the first against @ex:zfc-codes.
:::

::: exercise exr:zfc-rank-codes {level=2 compute=true}
The sets of $H_5$ have the codes $0$ to $65535$, by @thm:zfc-ackermann. Chapter 10 shows that they are the sets of rank at most 4. A set $x$ is *transitive* if each element of $x$ is a subset of $x$.

1. Show that $d(n)$ is transitive exactly when, for each 1-bit $i$ of $n$, each 1-bit of $i$ is a 1-bit of $n$.
2. With the package `examples/F3/hfset`, or with your own program, list the codes below 64 of the transitive sets.
3. Count the transitive sets in $H_4$ and in $H_5$.
:::

::: exercise exr:zfc-singletons-proper {level=3}
Let $\mathbf{S} = \{x : \exists y \; x = \{y\}\}$ be the class of all singletons.

1. Show that if $\mathbf{S}$ were a set, then $\bigcup \mathbf{S}$ would be a set that contains each set.
2. Deduce that $\mathbf{S}$ is a proper class.
3. Show in the same way that the class of all sets with exactly two elements is proper.
:::

::: exercise exr:zfc-successors-differ {level=3}
Let $s_0 = \emptyset$ and $s_{n+1} = S(s_n) = s_n \cup \{s_n\}$. Do not use the axiom of foundation.

1. Show by strong induction on $n$ that $s_n = \{s_0, \dots, s_{n-1}\}$ and that $s_n$ has exactly $n$ elements.
2. Deduce that $s_m \ne s_n$ for $m \ne n$.
3. Deduce that each inductive set is infinite.
:::

::: exercise exr:zfc-hf-finite {level=3}
Call a set $x$ *hereditarily finite in the second sense* if each set $y$ on a finite chain $x = y_0 \ni y_1 \ni \dots \ni y_k = y$ is finite. You may use a fact from Chapter 2: the sets on such chains form a set $T(x)$, and $T(x)$ contains each element of each of its elements.

1. Show that each $x \in \mathrm{HF}$ is hereditarily finite in the second sense.
2. Use the axiom of foundation on the set $\{y \in T(x) : y \notin \mathrm{HF}\}$ to prove the converse.
3. Where does part 2 use foundation? Can you see a set, in a theory without foundation, for which the converse fails?
:::

::: exercise exr:zfc-hf-arith {level=3}
Let $x, y \in \mathrm{HF}$ with codes $m = c(x)$ and $n = c(y)$. Write $\mathbin{|}$, $\mathbin{\&}$ for the bitwise or and the bitwise and.

1. Show that $c(x \cup y) = m \mathbin{|} n$ and $c(x \cap y) = m \mathbin{\&} n$.
2. Show that $c(\{x, y\}) = 2^m \mathbin{|} 2^n$, and that $c(\bigcup x)$ is the bitwise or of the codes of the elements of $x$.
3. Show that $c(S(x)) = m + 2^m$. Which fact about $x$ does this use?
4. Compute the codes of $S(d(3))$ and of $\bigcup d(11)$.
:::

::: exercise exr:zfc-hf-foundation {level=3}
This exercise gives a second proof that foundation holds in $\mathrm{HF}$, with the stages $H_n$ in place of the codes.

1. Let $x \in \mathrm{HF}$ be nonempty, and let $n$ be the least number with $x \cap H_n \ne \emptyset$. Take $y \in x \cap H_n$. Show that $y \cap x = \emptyset$.
2. Show that the proof does not use the axiom of foundation for all sets. So $\mathrm{HF}$ satisfies foundation even in a theory in which some set is a member of itself.
3. Show that there is no infinite sequence $x_0 \ni x_1 \ni x_2 \ni \dots$ with $x_0 \in \mathrm{HF}$.
:::

::: exercise exr:zfc-fraenkel {level=4 source=fraenkel1922}
Fraenkel observed in 1922 that the axioms of Zermelo of 1908 give each of the sets $\omega, \mathcal{P}(\omega), \mathcal{P}(\mathcal{P}(\omega)), \dots$ but no set that contains all of them. Let $W_0 = \omega$, $W_{n+1} = W_n \cup \mathcal{P}(W_n)$, and let $\mathbf{M}$ be the class of the sets in some $W_n$. Work in ZFC.

1. Show that each $W_n$ is transitive: each element of $W_n$ is a subset of $W_n$.
2. Show that $\mathbf{M}$ contains $\omega$, and that it contains $\{a, b\}$, $\bigcup x$, $\mathcal{P}(x)$ and each subset of $x$ when it contains $a$, $b$ and $x$. So separation, pairing, union, power set and infinity hold in $\mathbf{M}$. Extensionality, foundation and choice hold there too, and you may take this on trust.
3. Show by induction that $\mathcal{P}^n(\omega) \notin W_n$.
4. Deduce that the set $\{\mathcal{P}^n(\omega) : n \in \omega\}$ is not in $\mathbf{M}$, so replacement fails in $\mathbf{M}$.
:::

::: exercise exr:zfc-mirimanoff {level=4 source=mirimanoff1917}
Mirimanoff called a set *ordinary* if each descending chain $x = x_0 \ni x_1 \ni x_2 \ni \dots$ is finite, and *extraordinary* if some such chain is infinite.

1. Show that each element of an ordinary set is ordinary, and that a set whose elements are all ordinary is ordinary.
2. Suppose that the ordinary sets form a set $\Omega$. Show that $\Omega$ is ordinary, and derive a contradiction from $\Omega \in \Omega$. This is Mirimanoff's paradox.
3. Show that under foundation each set is ordinary, so that $\Omega$ would be the class $\mathbf{V}$. Which theorem of this chapter does part 2 then prove again?
:::
