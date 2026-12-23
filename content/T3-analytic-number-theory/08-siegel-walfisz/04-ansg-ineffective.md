---
title: A constant that nobody can compute
---

## What the proof knows

Siegel's theorem says that a number $C(\varepsilon)$ exists. For $\varepsilon > \frac12$ we can write one down, because $L(1, \chi) \ge \frac{c}{\sqrt q \log q}$ has a known $c$. For $\varepsilon < \frac12$, say $\varepsilon = \frac14$, nobody knows a value of $C(\varepsilon)$ today. Where did the proof lose it?

@fig:ansg-two-cases shows the plan of the proof. In case 1 the constant is explicit. In case 2 it contains $q_1$ and $\beta_1$, and the proof gives no way to find them. Also, the proof does not say which case is true. Without an answer we do not know which formula for $C(\varepsilon)$ to use.

::: figure fig:ansg-two-cases {fig=t3-ansg-two-cases width=0.95}
The plan of the proof of Siegel's theorem. The left branch ends with a constant that one can compute. The right branch ends with a constant that contains the unknown numbers $q_1$ and $\beta_1$.
:::

::: definition def:ansg-ineffective (Effective and ineffective constants)
Suppose that a theorem says: there is a constant $C$ with a certain property. A proof of it is *effective* if it also gives a method that computes such a $C$ in finitely many steps. If the proof shows only that $C$ exists, and gives no such method, we call $C$ an **ineffective constant**.
:::

So the word speaks about a proof, and not about the number. The same constant becomes effective when someone finds a better proof. Nothing here shows that such a proof is impossible. The title of this section is a statement about what we know today.

## A small model

::: example ex:ansg-odd-perfect (A constant from a yes or no)
A number is perfect if it is the sum of its proper divisors, like $6 = 1 + 2 + 3$. It is not known whether there is an odd perfect number.

*Claim.* There is a constant $C$ with this property: if there is an odd perfect number, then there is one that is at most $C$.

*Proof.* If there is no odd perfect number, let $C = 1$. If there is one, let $C$ be the least one.

The proof is correct, and it gives no number. It uses that a statement is true or false, and nobody can say which. A computer that has searched up to some bound cannot tell you $C$ either.
:::

Siegel's proof has this form, and @exr:ansg-lean writes its logical part in Lean. What would make the constant effective?

- *A proof that there are no zeros.* If one could show that no L-function has a zero in $[1 - \delta, 1)$, then we would be in case 1. Under the generalized Riemann hypothesis even $L(1, \chi) \ge \frac{c}{\log q}$ holds with a known $c$ (@exr:ansg-grh-class-number).
- *A zero that is there.* If one could find one character $\chi_1$ with a zero $\beta_1$ in $[1 - \delta, 1)$, then case 2 would give explicit bounds for all other characters. An enemy that shows itself is useful.

The bad case is the enemy that may exist and that nobody can see.

## One exception at most

How bad can the unknown be? If two characters violated a bound with a good constant, then the first would show itself to the second. This idea of Tatuzawa makes the constant explicit, at the price of one exception.

::: theorem thm:ansg-tatuzawa (Tatuzawa)
Let $0 < \varepsilon \le 1$. Then for all real primitive characters $\chi$ with moduli $q > 1$, with at most one exception,
$$ L(1, \chi) \ge \frac{\varepsilon^3}{7776} \, q^{-\varepsilon} . $$ {#eq:ansg-tatuzawa}
:::

The proof is @exr:ansg-tatuzawa, with full details in the solutions. The idea is this. Suppose that $\chi_1$ and $\chi_2$ with $q_1 \le q_2$ both violate the bound. By case 1 each has a zero near $1$. Now $\chi_1$ is in the role of the fixed character, and we have to divide by $L(1, \chi_1)$ and multiply by $1 - \beta_1$. By the mean value theorem $L(1, \chi_1)$ is at most $1 - \beta_1$ times a power of $\log q_1$. So the unknown $\beta_1$ cancels, and $q_1 \le q_2$ removes $q_1$.

Tatuzawa's own bound is better. He proves $L(1, \chi) > \frac{\varepsilon}{10} q^{-\varepsilon}$ for all $\varepsilon > 0$ with one possible exception [@tatuzawa1951, Theorem 1]. For $0 < \varepsilon < \frac12$ and $q \ge \max(e^{1/\varepsilon}, e^{11.2})$ he has the factor $0.655 \, \varepsilon$ in place of $\frac{\varepsilon}{10}$ [@tatuzawa1951, Theorem 2]. For $q = 10^6$ and $\varepsilon = \frac{1}{11.2}$ his second bound is $L(1, \chi) > 0.0170$. The exceptional character may depend on $\varepsilon$, and no one can name it. Most people expect that there is none.

::: check chk:ansg-ineffective
1. A proof shows: "there is an $n_0$ such that every $n \ge n_0$ has the property". Give an example where such an $n_0$ is effective, and say how one gets it.
2. Suppose that someone finds a zero of an $L(s, \chi_1)$ in $[1 - \delta, 1)$ for $\delta = \frac{1}{96}$. For which $\varepsilon$ does Siegel's constant become effective?
3. Does @thm:ansg-tatuzawa give an effective bound for the character $\chi_{-163}$?
:::
