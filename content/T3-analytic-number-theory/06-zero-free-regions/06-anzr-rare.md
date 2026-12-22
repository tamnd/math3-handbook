---
title: Exceptional zeros are rare
---

For one modulus there is at most one exceptional zero. Can there be one for every modulus? The proof with two real characters did not need that the moduli are equal.

## Two moduli

::: theorem thm:anzr-landau (Landau)
Let $\chi_1$ modulo $q_1$ and $\chi_2$ modulo $q_2$ be different real primitive characters with $q_1, q_2 > 1$. Let $\beta_1$ be a real zero of $L(s, \chi_1)$ and $\beta_2$ a real zero of $L(s, \chi_2)$. Then, with the constant $c$ of @def:anzr-exceptional,
$$ \min(\beta_1, \beta_2) \le 1 - \frac{c}{\log(q_1 q_2)} . $$ {#eq:anzr-landau}
:::

::: proof
Let $l = \log(q_1 q_2)$ and $\delta = \frac{1}{24 C_1 l}$, and suppose that both zeros are greater than $1 - \frac{\delta}{20} = 1 - \frac cl$. By @lem:anzr-two-characters the character $\chi_1 \chi_2$ modulo $q_1 q_2$ is not principal, since the primitive characters $\chi_1$ and $\chi_2$ are different. Use @eq:anzr-pole for $\zeta$, and @eq:anzr-one-sided-l at the point $1 + \delta$ for the three characters. Keep $\beta_1$ and $\beta_2$. The three errors together are
$$ C_1 \big( \log 2q_1 + \log 2q_2 + \log 2 q_1 q_2 \big) = C_1 (2l + 3 \log 2) \le 3 C_1 l = \frac{1}{8\delta} , $$
because $q_1 q_2 \ge 3 \cdot 4$ gives $l > 3 \log 2$. So @eq:anzr-two-characters says $0 \le \frac1\delta \big( 1 - \frac{2}{1.05} + \frac18 \big)$. This is false, since $\frac{2}{1.05} > 1.9$.
:::

::: example ex:anzr-landau (The moduli 67 and 163)
Take $\chi_{-67}$ and $\chi_{-163}$. Their product is $\chi_D$ with $D = 67 \cdot 163 = 10921$. The table has $-\frac{\zeta'}{\zeta}(\sigma)$, the three numbers $-\frac{L'}{L}(\sigma, \chi)$ and the sum of all four.

| $\sigma$ | $\zeta$ | $\chi_{-67}$ | $\chi_{-163}$ | $\chi_{10921}$ | sum |
|---|---|---|---|---|---|
| $1.5$ | $1.505$ | $-0.580$ | $-0.853$ | $0.867$ | $0.940$ |
| $1.1$ | $9.441$ | $-0.701$ | $-1.765$ | $1.372$ | $8.347$ |
| $1.02$ | $49.427$ | $-0.672$ | $-2.080$ | $1.491$ | $48.166$ |
| $1.01$ | $99.425$ | $-0.665$ | $-2.124$ | $1.505$ | $98.141$ |

The sum is positive, as it must be. A zero of $L(s, \chi_{-67})$ at $0.999$ would add $-\frac{1}{0.011} = -91$ to the last row. Zeros of both functions at $0.999$ would add $-182$, and the other positive terms are far too small to make up for this.
:::

::: figure fig:anzr-repulsion {fig=t3-anzr-repulsion width=0.6}
Two real zeros and Landau's bound. The axes show $1 - \beta_1$ and $1 - \beta_2$ in units of $\frac{c}{\log(q_1 q_2)}$. The theorem forbids the shaded square: one of the two zeros can be near $1$, but not both.
:::

If one zero is very near $1$, it pushes all others away. This effect is called *repulsion*. It is the main tool of Section 8.4.

## All moduli up to Q

::: theorem thm:anzr-page (Page)
Let $Q \ge 3$. Among all primitive characters $\chi$ with moduli $q \le Q$ there is at most one whose function $L(s, \chi)$ has a real zero
$$ \beta > 1 - \frac{c}{2 \log Q} . $$ {#eq:anzr-page}
If there is one, then $\chi$ is real, the zero is simple, and no other real zero of $L(s, \chi)$ satisfies @eq:anzr-page. Here $c$ is the constant of @def:anzr-exceptional, so Page's constant is $\frac c2$.
:::

::: proof
Let $1 < q \le Q$. Since $2q \le 2Q < Q^2$, we have $\frac{c}{2 \log Q} < \frac{c}{\log 2q}$. So a zero as in @eq:anzr-page is in the region of @thm:anzr-characters for the modulus $q$. Hence $\chi$ is real, and the zero is simple and the only one of $L(s, \chi)$. For $q = 1$ the function is $\zeta(s)$, which has no real zero in the region. Suppose that two different characters modulo $q_1$ and $q_2$ had such zeros. By @thm:anzr-landau one of them is at most $1 - \frac{c}{\log(q_1 q_2)} \le 1 - \frac{c}{2 \log Q}$, because $q_1 q_2 \le Q^2$. This is a contradiction.
:::

So a theorem about all moduli up to $Q$ has at most one bad primitive character. The bad moduli are then the multiples of its modulus $q_1$. With a smaller constant, the exceptional moduli grow faster than any fixed power (@exr:anzr-powers).

The theorem does not say that $q_1$ is large. That needs a bound for one single zero, and this is the subject of the next section.

::: check chk:anzr-rare
1. Can two different moduli $q_1$ and $q_2$ both be exceptional because of the same primitive character?
2. Why does Page's theorem need a smaller constant than $c$?
:::
