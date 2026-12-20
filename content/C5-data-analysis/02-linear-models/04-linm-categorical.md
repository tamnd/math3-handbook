---
title: Categorical predictors and interactions
---

The origin of a car is a code: 1 for 245 cars, 2 for 68 cars and 3 for 79 cars. The file does not name the codes, but the names of the cars do. Code 1 holds the Chevrolets and the Fords, code 2 the Volkswagens and the Peugeots, and code 3 the Toyotas and the Datsuns. So the codes are the USA, Europe and Japan. On average the Japanese cars get 30.45 miles per gallon, the European cars 27.60 and the American cars 20.03. But the American cars are also heavier, with a mean weight of 3372 pounds against 2433 and 2221. How much of the gap is weight?

## Indicators

A code is not a number to put in a column, since Japan is not three times the USA. P2 entered a categorical predictor by [[indicator-regressor|indicator regressors]] (@ex:ols-indicator). Chapter 1 showed that with an intercept, a full set of $G$ indicators is one too many (@prop:dmx-one-hot-rank, @pit:ols-dummy-trap). So let $d_{\mathrm E}$ and $d_{\mathrm J}$ be the indicators of Europe and Japan, and let the USA be the reference level. With the weight $x$ in 1000 pounds, the additive model fits
$$ \hat y = 43.732 + 0.971\, d_{\mathrm E} + 2.327\, d_{\mathrm J} - 7.027\, x , \qquad \mathrm{RSS} = 7097.1 . $$ {#eq:linm-additive}
These are three parallel lines with the slope $-7.03$. At the same weight, a European car gets 0.97 miles per gallon more than an American car and a Japanese car 2.33 more. Most of the gap of 10.4 miles per gallon between Japan and the USA is weight.

## Products of columns

The model @eq:linm-additive forces the lines to be parallel. To let the slopes differ, add the columns $x d_{\mathrm E}$ and $x d_{\mathrm J}$. An **interaction term** is a column that is the product of two columns of the design. It lets the effect of one predictor depend on the value of the other. P2 used such a column for two lines (@ex:ols-interaction), and the [[interaction-effect|interaction]] of two factors in the analysis of variance is the same idea (@def:anova-interaction). The full model has six columns, $\mathbf{1}, d_{\mathrm E}, d_{\mathrm J}, x, x d_{\mathrm E}, x d_{\mathrm J}$, and fits
$$ \hat y = 43.148 + 1.125\, d_{\mathrm E} + 11.112\, d_{\mathrm J} - 6.854\, x + 0.004\, x d_{\mathrm E} - 3.865\, x d_{\mathrm J} , \qquad \mathrm{RSS} = 6982.8 . $$ {#eq:linm-full}
The line of each region follows by setting the indicators.

| region | cars | line | weight in the data |
| --- | --- | --- | --- |
| USA | 245 | $43.148 - 6.854\, x$ | 1800 to 5140 pounds |
| Europe | 68 | $44.273 - 6.850\, x$ | 1825 to 3820 pounds |
| Japan | 79 | $54.260 - 10.719\, x$ | 1613 to 2930 pounds |

::: figure fig:linm-interaction {fig=c5-linm-interaction width=0.85}
The fuel economy against the weight, with the cars of each region in their own colour (the European cars hollow) and the line of each region over its range of weight. The American and the European lines have nearly the same slope, $-6.85$ miles per gallon per 1000 pounds, and the European line lies about 1.1 higher. The Japanese line is steeper, with the slope $-10.7$, and lies highest at the light end.
:::

@fig:linm-interaction draws the three lines. The lines of the USA and of Europe are almost parallel. The Japanese cars lose fuel economy faster with weight, but they cover only 1613 to 2930 pounds, and the steep line says nothing about a heavy Japanese car. Is the difference of slopes real? The additive model is the full model with the two coefficients of the products set to 0, a linear hypothesis of P2 (@def:nlm-linear-hypothesis). The F test (@thm:nlm-f-test) gives
$$ F = \frac{(7097.1 - 6982.8)/2}{6982.8/386} = 3.16 $$
on $(2, 386)$ degrees of freedom, with the p-value 0.044. The evidence for different slopes is modest, and it rests on the light Japanese cars.

## The hierarchy of a model

The next proposition says what the full model fits, and why it keeps the indicators and $x$ when it has their products.

::: proposition prop:linm-interaction (Interactions with a categorical predictor)
Let a categorical predictor have $G$ levels with the indicators $d_1, \ldots, d_G$, and let the predictor $x$ take at least two values in each level.

1. The design $[\mathbf{1} \ d_2 \cdots d_G \ x \ x d_2 \cdots x d_G]$ has the same column space as $[d_1 \cdots d_G \ x d_1 \cdots x d_G]$. Its least squares fit is the least squares line of each level fitted to the data of that level alone.
2. The design $[\mathbf{1} \ x \ x d_2 \cdots x d_G]$, without the indicators, fits $G$ lines that take the same value at $x = 0$. If we shift $x$ to $x - c$, the lines of the fit take the same value at $x = c$ instead.
:::

::: proof
1. The columns satisfy $\mathbf{1} = \sum_g d_g$ and $x = \sum_g x d_g$, and conversely $d_1 = \mathbf{1} - \sum_{g \ge 2} d_g$ and $x d_1 = x - \sum_{g \ge 2} x d_g$. So each design has its columns in the column space of the other. In the second design, the columns $d_g$ and $x d_g$ are 0 outside the rows of level $g$. The sum of squares splits into one sum for each level, and level $g$ has its own two coefficients. So the problem splits into $G$ separate problems, each the least squares line of one level. Each has a unique solution, since $x$ takes two values in each level.
2. A function in the span is $\beta_0 + \beta_1 x + \sum_{g \ge 2} \gamma_g x d_g$. In level 1 it is $\beta_0 + \beta_1 x$, and in level $g \ge 2$ it is $\beta_0 + (\beta_1 + \gamma_g) x$. All of these lines have the value $\beta_0$ at $x = 0$. With $x - c$ in place of $x$, the lines are $\beta_0 + (\beta_1 + \gamma_g)(x - c)$, with the common value $\beta_0$ at $x = c$.
:::

Part 2 is a warning. Without the indicators, the model fits lines through one point, and the place of that point is the origin of $x$, which a weight does not have in any natural way. For the cars it gives $\mathrm{RSS} = 7157.6$, and with the weight measured from 3000 pounds it gives $\mathrm{RSS} = 7019.6$: two different fits from one choice of units. With the indicators in the model, the shift changes $x d_g$ to $x d_g - c\, d_g$, which stays in the column space, and the fit does not change.

So a model with an interaction keeps the main effects, the columns whose product it uses. This rule is the hierarchy of a model. The coefficients of the indicators in @eq:linm-full are then differences at $x = 0$, a car of no weight, and they mean little by themselves. Centring $x$ makes them differences at the mean weight. The test `TestInteraction` checks part 1 on the cars and the effect of the shift in part 2.

The same construction works for two numerical predictors. The product of the weight and the horsepower is a column, and its coefficient says how the slope of the weight changes with the horsepower. The hierarchy then asks for both main effects, and centring both before the product keeps the condition number small.

::: check chk:linm-categorical
1. How many columns has the full model of the fuel economy on the weight and the three regions, and why not seven?
2. In the additive model @eq:linm-additive, what does the coefficient 2.327 compare?
3. Why does the shift of $x$ change the fit in part 2 of @prop:linm-interaction but not in part 1?
:::
