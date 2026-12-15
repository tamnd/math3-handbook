---
title: The half-life
---

A quantity that shows [[exponential-decay]] has a [[decay-factor]] $b$ between 0 and 1. It does not double. It halves, and by the same argument as in @sec:hlf-doubling-time, it halves in the same time from every start.

## Halving from every start

::: theorem thm:hlf-half-life (The half-life)
Let $Q(t) = a \cdot b^t$ with $a > 0$ and $0 < b < 1$. There is exactly one number $H > 0$ such that $Q(t + H) = \frac12 Q(t)$ for every real number $t$. It is
$$ H = \log_b \tfrac12 = \frac{\log 2}{\log \frac1b} = \frac{\ln 2}{\ln \frac1b}, \qquad \text{and} \qquad Q(t) = a \left(\tfrac12\right)^{t/H}. $$
:::

::: proof
As in the proof of @thm:hlf-doubling, $Q(t + s) = Q(t) \, b^s$ and $Q(t) > 0$. So $Q(t + s) = \frac12 Q(t)$ exactly when $b^s = \frac12$, a condition without $t$. Its one solution is $s = \log_b \frac12$, because $x \mapsto b^x$ is decreasing for $0 < b < 1$. Since $\frac12 < 1 = b^0$ and the function decreases, $s > 0$. By the change of base and the law of the reciprocal, $\log_b \frac12 = \frac{\log \frac12}{\log b} = \frac{-\log 2}{-\log \frac1b} = \frac{\log 2}{\log \frac1b}$. Last, $b^H = \frac12$ gives $b = \left(\frac12\right)^{1/H}$, so $b^t = \left(\frac12\right)^{t/H}$.
:::

::: definition def:hlf-half-life (Half-life)
The **half-life** of a decaying exponential model $Q(t) = a \cdot b^t$ is the number $H = \log_b \frac12$. In each time of length $H$, the quantity falls to one half.
:::

After one half-life, one half of the start is left. After two half-lives, one quarter is left, after three, one eighth, and after $n$, the fraction $\frac{1}{2^n}$. @fig:hlf-halves shows the halving steps of iodine-131, an atom that doctors use to treat diseases of the thyroid gland. Its half-life is about 8.02 days.

::: figure fig:hlf-halves {fig=s18-hlf-halves width=0.85}
The mass of 80 mg of iodine-131, with the half-life 8.02 days. After 8.02, 16.04, 24.06 and 32.08 days, the masses 40, 20, 10 and 5 mg are left. The graph comes close to 0 but never reaches it.
:::

::: pitfall pit:hlf-twice (Two half-lives do not remove everything)
"The half-life is 8 days, so after 16 days nothing is left." This is false. In the first 8 days one half goes. In the next 8 days, one half of the rest goes, and that is one quarter of the start. After 16 days one quarter is left. An exponential model never reaches 0, because $b^t > 0$ for every $t$.
:::

## Medicine in the body

In Chapter 1, a patient had 200 mg of a medicine in the blood, and the body removed 30 % each hour (@ex:dbl-medicine). The amount after $t$ hours is $200 \cdot 0.7^t$. Its half-life is
$$ H = \frac{\log 2}{\log \frac{1}{0.7}} \approx \frac{0.30103}{0.15490} \approx 1.94 \text{ hours}. $$

::: pitfall pit:hlf-linear (The half-life is not a division)
"30 % goes each hour, so 50 % goes in $\frac{50}{30} \approx 1.67$ hours." This reasoning treats the decay as linear. The body removes 30 % of what is left, and what is left gets smaller. After 1.67 hours, $0.7^{1.67} \approx 0.55$ of the medicine remains, more than one half. The correct half-life, 1.94 hours, is longer.
:::

A doctor gives a medicine again and again, so that the amount in the body stays high enough. What happens when each dose comes one half-life after the last one?

::: proposition prop:hlf-doses (Doses at each half-life)
A patient takes a dose $D$ of a medicine at the times $0, H, 2H, \ldots$, where $H$ is its half-life. Directly after the $n$th dose, the amount in the body is
$$ A_n = D\left(2 - \frac{1}{2^{n-1}}\right) < 2D. $$
:::

::: proof
We use induction on $n$. Directly after the first dose, $A_1 = D = D(2 - 1)$. Suppose that the formula holds for $n$. During one half-life the amount $A_n$ falls to $\frac12 A_n$, and then the next dose adds $D$:
$$ A_{n+1} = \frac12 D\left(2 - \frac{1}{2^{n-1}}\right) + D = D - \frac{D}{2^n} + D = D\left(2 - \frac{1}{2^n}\right). $$
This is the formula for $n + 1$. Since $\frac{1}{2^{n-1}} > 0$, every $A_n$ is less than $2D$.
:::

So the amount rises toward $2D$ but never reaches it, and directly before each dose it is a little less than $D$ (@fig:hlf-doses). Doctors use this pattern to plan the doses. A loading dose of $2D$ at the start puts the patient at the high level at once.

::: figure fig:hlf-doses {fig=s18-hlf-doses width=0.9}
Doses of 100 mg every 6 hours of a medicine with the half-life 6 hours. Directly after the doses, the amounts are 100, 150, 175, 187.5 and 193.75 mg. They come close to the dashed level 200 mg.
:::

## Radioactive atoms

The nucleus of a radioactive atom can break up at any moment and become an atom of another element. We cannot say when one atom will break up. But in a large sample, the same fraction of the atoms breaks up in each second, so the number of atoms follows an exponential model. The half-life is the time in which one half of the atoms break up. @fig:hlf-atoms shows a sample of 64 atoms over three half-lives.

::: figure fig:hlf-atoms {fig=s18-hlf-atoms width=1}
A sample of 64 radioactive atoms. After each half-life, one half of the remaining atoms (white) has changed into atoms of another element (grey): 64, 32, 16 and 8 remain. In a real sample the counts are close to these numbers, not exactly equal.
:::

Half-lives of radioactive atoms go from less than a thousandth of a second to thousands of millions of years. Caesium-137, from the accident at Chernobyl in 1986, has the half-life 30.1 years. In 2026, after 40 years, the fraction $\left(\frac12\right)^{40/30.1} \approx 0.40$ of it is still there.

A model can also use the base $e$: $Q(t) = a\,e^{-kt}$ with a rate $k > 0$. This is $a \cdot b^t$ with $b = e^{-k}$, so $\ln \frac1b = k$ and the half-life is $H = \frac{\ln 2}{k} \approx \frac{0.693}{k}$. Physicists call $k$ the decay constant.

::: check chk:hlf-half-life
1. Find the half-life of $Q(t) = 50 \cdot 0.9^t$, with $t$ in hours.
2. A sample of 80 mg of iodine-131 stays in a store for 40 days. How much iodine-131 is left?
3. A medicine has the half-life 4 hours. What fraction of a dose is left after 1 day?
4. With the doses of @prop:hlf-doses, how many doses are necessary before the amount is more than $1.99\,D$?
:::
