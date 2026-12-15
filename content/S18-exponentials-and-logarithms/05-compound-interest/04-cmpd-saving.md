---
title: "Saving and borrowing in equal payments"
---

Few people save one sum and wait. Most save a little each year or each month. Mai puts 1000 into an account at the end of each year, at 5 % a year. How much does she have after 10 years? Each deposit earns interest for a different number of years, so we need the sum of many powers.

## Many deposits

@fig:cmpd-deposits shows four deposits of 1000 on a time line. The deposit at the end of year 1 earns interest for 3 years and grows to $1000 \cdot 1.05^3$. The deposit of year 2 grows to $1000 \cdot 1.05^2$, the deposit of year 3 grows to $1000 \cdot 1.05$, and the last deposit has no time to earn interest.

::: figure fig:cmpd-deposits {fig=s18-cmpd-deposits width=0.95}
Four deposits of 1000 at the ends of years 1 to 4, at 5 % a year. Each arrow carries a deposit to the end of year 4, where it is worth $1000 \cdot 1.05^k$ with $k$ the number of years left. The four values add up to 4310.13.
:::

So the amount after 4 years is $1000\left(1 + 1.05 + 1.05^2 + 1.05^3\right)$. In Chapter 1 you summed the powers of 2 by doubling the sum (@prop:dbl-sum). The same idea works for any factor.

::: proposition prop:cmpd-sum (The sum of powers)
Let $m \ne 1$ and let $n \ge 1$ be a whole number. Then
$$ 1 + m + m^2 + \dots + m^{n-1} = \frac{m^n - 1}{m - 1}. $$
:::

::: proof
Call the sum $S$. Then $mS = m + m^2 + \dots + m^{n-1} + m^n$. The two sums share the terms $m, m^2, \dots, m^{n-1}$, so they cancel when we subtract:
$$ mS - S = m^n - 1. $$
So $(m - 1)S = m^n - 1$. Since $m \ne 1$, we may divide by $m - 1$.
:::

For $m = 2$ this is the doubling sum $1 + 2 + \dots + 2^{n-1} = 2^n - 1$ of Chapter 1.

::: proposition prop:cmpd-savings (A savings plan)
A deposit $D$ is made at the end of each year for $n$ years, at the rate $r > 0$ a year. Right after the last deposit the account holds
$$ S = D \cdot \frac{(1 + r)^n - 1}{r}. $$
:::

::: proof
The deposit of year $k$ earns interest for $n - k$ years, so at the end it is worth $D(1 + r)^{n-k}$, by @prop:cmpd-yearly. As $k$ runs from $n$ down to 1, the exponent runs from 0 to $n - 1$. So $S = D\left(1 + m + \dots + m^{n-1}\right)$ with $m = 1 + r$. By @prop:cmpd-sum, $S = D \cdot \frac{m^n - 1}{m - 1}$, and $m - 1 = r$.
:::

For Mai, $S = 1000 \cdot \frac{1.05^{10} - 1}{0.05} \approx 12\,577.89$. She paid in 10 000, so 2577.89 is interest. After 20 years she has paid in 20 000 and she has about 33 065.95. @fig:cmpd-savings shows how the interest takes a larger share each year.

::: figure fig:cmpd-savings {fig=s18-cmpd-savings width=0.9}
Mai's account at the end of each year for 20 years, with 1000 paid in each year at 5 %. The light part of each bar is the sum of the deposits, and the dark part is the interest. After 20 years the interest is 13 065.95, almost two thirds of the deposits.
:::

## Paying back a loan

A loan runs the other way. Leo borrows 10 000 at 8 % a year. He pays back the same amount $R$ at the end of each year for 5 years. Each year the debt first grows by 8 %, and then his payment lowers it. Which payment $R$ clears the debt after the fifth payment?

::: proposition prop:cmpd-loan (The balance of a loan)
A loan $L$ at the rate $r > 0$ a year is paid back by $R$ at the end of each year. Let $m = 1 + r$. Right after the $k$-th payment the debt is
$$ B_k = L m^k - R \cdot \frac{m^k - 1}{m - 1}. $$
The debt is zero after $n$ payments when $R = \dfrac{L r m^n}{m^n - 1}$.
:::

::: proof
In year $k + 1$ the debt grows to $m B_k$, and then the payment takes $R$ away, so $B_{k+1} = m B_k - R$. The formula is true for $k = 0$, since $B_0 = L$ and the fraction is 0. Suppose that it is true for some $k$. Then
$$ B_{k+1} = m\left(L m^k - R \cdot \frac{m^k - 1}{m - 1}\right) - R = L m^{k+1} - R \cdot \frac{m^{k+1} - m + (m - 1)}{m - 1}, $$
which is the formula for $k + 1$. So it is true for every $k$. Finally, $B_n = 0$ means $L m^n = R \cdot \frac{m^n - 1}{r}$, and we solve for $R$.
:::

For Leo, $R = \frac{10\,000 \cdot 0.08 \cdot 1.08^5}{1.08^5 - 1} \approx 2504.56$. In 5 years he pays $5 \cdot 2504.56 = 12\,522.80$, so the loan costs him 2522.80 in interest. @fig:cmpd-loan shows the debt. It goes up with the interest and down with each payment, and the payments win.

::: figure fig:cmpd-loan {fig=s18-cmpd-loan width=0.9}
The debt of Leo during 5 years. Each year the interest lifts the debt by 8 %, and the payment of 2504.56 lowers it. Right after the payments the debt is 8295.44, 6454.51, 4466.30, 2319.04 and 0.
:::

::: example ex:cmpd-target (Saving for a goal)
Kim wants 20 000 in 8 years. She can save the same amount at the end of each year at 4 %. How much must she save each year?

By @prop:cmpd-savings, $D \cdot \frac{1.04^8 - 1}{0.04} = 20\,000$. The fraction is about 9.2142, so $D \approx \frac{20\,000}{9.2142} \approx 2170.56$.
:::

::: check chk:cmpd-saving
1. Compute $1 + 3 + 9 + \dots + 3^7$ with @prop:cmpd-sum.
2. Find the value of a plan of 500 at the end of each year for 6 years, at 3 % a year.
3. A loan of 4000 at 6 % a year is paid back in 3 equal yearly payments. Find the payment.
4. In @fig:cmpd-loan, why does the debt fall by more each year, although the payment stays the same?
:::
