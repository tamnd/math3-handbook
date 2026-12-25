---
title: Adaptive steps and momentum
---

SGD uses one step for all coordinates. When the coordinates have different scales, a step that is safe for the steepest one is too short for the flattest one, as for gradient descent in Chapter 6. The methods of this section give each coordinate its own step, computed from the gradients seen so far.

## AdaGrad

::: definition def:sgd-adagrad (AdaGrad)
Let $g_0, g_1, \dots$ be the stochastic gradients of a run, with the entries $g_{k,j}$. The method **AdaGrad** with the step $\eta > 0$ and a small $\epsilon > 0$ updates each coordinate $j$ by
$$ x_{k+1,j} = x_{k,j} - \frac{\eta}{\sqrt{G_{k,j}} + \epsilon}\, g_{k,j} , \qquad G_{k,j} = \sum_{s=0}^{k} g_{s,j}^2 . $$ {#eq:sgd-adagrad}
:::

::: lean def:sgd-adagrad
:::

::: algorithm alg:sgd-adagrad (AdaGrad) {lean="none: the routine uses random gradients and floating point numbers, so its output has no exact value to prove"}
Input: a rule for stochastic gradients, a start $x_0$, the step $\eta$, the number $\epsilon$, and a count $K$ of steps.
1. set $G_{-1,j} = 0$ for $j = 1, \dots, d$
2. for $k = 0, \dots, K - 1$:
3. | compute a stochastic gradient $g_k$ at $x_k$
4. | for $j = 1, \dots, d$, set $G_{k,j} = G_{k-1,j} + g_{k,j}^2$ and $x_{k+1,j} = x_{k,j} - \eta\, g_{k,j} / (\sqrt{G_{k,j}} + \epsilon)$
5. return $x_K$
:::

The function `AdaGrad` in `examples/C4/stochastic/` follows these steps.

The step of the coordinate $j$ is about $\eta / \sqrt{G_{k,j}}$. A coordinate with large gradients gets a short step, and a coordinate with small gradients gets a long one. If the entries $g_{s,j}$ have about the same size for all $s$, then $G_{k,j}$ grows like $k$ and the step decreases like $1/\sqrt{k}$, close to the order $1/\sqrt{K}$ of the step of @thm:sgd-convex-rate. A coordinate that is rarely nonzero, such as a rare word in a model of text, keeps a long step.

The bound of [@duchi2011] holds for online learning, where the function can change at each step. We state it for a fixed convex function. The bound uses the projected version of the method. After each step it moves the iterate to the nearest point of a set $X$ in the weighted norm with the square $\sum_j \sqrt{G_{k,j}}\, z_j^2$, not in the Euclidean norm. On a box this is clipping, coordinate by coordinate.

::: theorem thm:sgd-adagrad-rate (Rate of AdaGrad) {lean="none: Mathlib has no convergence rates for adaptive methods"}
Let $f$ be convex, let $X$ be a closed convex set that contains a minimizer $x^*$, and let $D_\infty$ bound $\lVert x - y \rVert_\infty$ for $x, y \in X$. Run AdaGrad, projected onto $X$ in this weighted norm, with $\eta = D_\infty / \sqrt{2}$ for $T$ steps with unbiased stochastic gradients, and let $\bar x_T$ be the mean of $x_0, \dots, x_{T-1}$. Then
$$ \mathbb{E} f(\bar x_T) - f^* \le \frac{\sqrt{2}\, D_\infty}{T}\, \mathbb{E} \sum_{j=1}^d \Big( \sum_{k=0}^{T-1} g_{k,j}^2 \Big)^{1/2} . $$ {#eq:sgd-adagrad-rate}
:::

If all $\lVert g_k \rVert^2 \le G^2$, the Cauchy-Schwarz inequality bounds the sum by $\sqrt{d T}\, G$, and the rate is $O(1/\sqrt{T})$, as for SGD. The bound can be much smaller than this when most entries of the gradients are zero. The step $\eta$ uses $D_\infty$ but no bound on the gradients.

The sum $G_{k,j}$ only grows, so the steps of AdaGrad only decrease. For a nonconvex function, such as the loss of a neural network, this can stop the method too early. RMSProp, proposed by T. Tieleman and G. Hinton in a course lecture of 2012, replaces the sum by a mean with exponential weights, $v_{k,j} = \beta v_{k-1,j} + (1 - \beta) g_{k,j}^2$, so that old gradients are forgotten.

## Adam

::: definition def:sgd-adam (Adam)
Let $\alpha > 0$, $0 \le \beta_1 < 1$, $0 \le \beta_2 < 1$ and $\epsilon > 0$. The method **Adam** starts at $m_0 = v_0 = 0$ and, at the step $k = 1, 2, \dots$ with the stochastic gradient $g_k$ at $x_{k-1}$, sets for each coordinate $j$
$$ m_{k,j} = \beta_1 m_{k-1,j} + (1 - \beta_1) g_{k,j} , \qquad v_{k,j} = \beta_2 v_{k-1,j} + (1 - \beta_2) g_{k,j}^2 , $$ {#eq:sgd-adam-moments}
$$ x_{k,j} = x_{k-1,j} - \alpha\, \frac{m_{k,j} / (1 - \beta_1^k)}{\sqrt{v_{k,j} / (1 - \beta_2^k)} + \epsilon} . $$ {#eq:sgd-adam-step}
:::

::: lean def:sgd-adam
:::

Most programs use the values $\beta_1 = 0.9$, $\beta_2 = 0.999$ and $\epsilon = 10^{-8}$ of [@kingma2015]. The number $m_k$ is a mean of past gradients with exponential weights, so it gives momentum. The number $v_k$ is the mean of squares of RMSProp. The divisors $1 - \beta_1^k$ and $1 - \beta_2^k$ correct the start at zero: if all $g_k$ are equal to $g$, then $m_k = (1 - \beta_1^k) g$, so the corrected mean is $g$.

::: algorithm alg:sgd-adam (Adam) {lean="none: the routine uses random gradients and floating point numbers, so its output has no exact value to prove"}
Input: a rule for stochastic gradients, a start $x_0$, the step $\alpha$, the weights $\beta_1$ and $\beta_2$, the number $\epsilon$, and a count $K$ of steps.
1. set $m = 0$ and $v = 0$
2. for $k = 1, \dots, K$:
3. | compute a stochastic gradient $g$ at $x_{k-1}$
4. | set $m = \beta_1 m + (1 - \beta_1) g$ and $v = \beta_2 v + (1 - \beta_2) g^2$, entry by entry
5. | set $\hat m = m / (1 - \beta_1^k)$ and $\hat v = v / (1 - \beta_2^k)$
6. | set $x_k = x_{k-1} - \alpha\, \hat m / (\sqrt{\hat v} + \epsilon)$, entry by entry
7. return $x_K$
:::

The function `Adam` in `examples/C4/stochastic/` counts the steps from $0$, so its corrections use the power $k + 1$.

@fig:sgd-adaptive compares the three methods on a least squares problem in two variables, where the second column of the data is twenty times smaller than the first. The Hessian has the eigenvalues $0.000819$ and $0.344$, a condition number of about $420$. SGD with the step $0.5$ takes about $1000$ steps before it starts on the flat direction. AdaGrad gives the flat coordinate a longer step and is about $600$ times closer after $1000$ steps. Adam is fast at the start too. Its step $\alpha$ does not decrease, so its gap then rises to a floor, as for SGD with a constant step.

::: figure fig:sgd-adaptive {fig=c4-sgd-adaptive width=1}
The mean gap $f(x_k) - f^*$ over $50$ runs on least squares with $n = 1000$ rows in $\mathbb{R}^2$, the column scales $1$ and $0.05$ and the condition number $420$, from $x_0 = 0$, on logarithmic scales. SGD with the step $0.5$ is at $2.0 \cdot 10^{-2}$ after $1000$ steps and reaches its floor $4.4 \cdot 10^{-5}$ near $k = 10^4$. AdaGrad with $\eta = 0.5$ is at $3.2 \cdot 10^{-5}$ after $1000$ steps. Adam with $\alpha = 0.05$, $\beta_1 = 0.9$ and $\beta_2 = 0.999$ is at $6.7 \cdot 10^{-5}$ after $1000$ steps and then rises to $3.3 \cdot 10^{-4}$ at $k = 20000$.
:::

## What is known

Adam with fixed weights has no bound of this kind for all convex problems. S. Reddi, S. Kale and S. Kumar gave a convex problem in one variable on which it fails [@reddi2018]. The set is $X = [-1, 1]$, and the loss at the step $t$ is $Cx$ when $t$ is $1$ more than a multiple of $3$ and $-x$ otherwise, with $C > 2$. Over three steps the losses sum to $(C - 2)x$, so the best point is $x = -1$. With $\beta_1 = 0$ and $\beta_2 = 1/(1 + C^2)$, the scaling divides the rare large gradient $C$ by a quantity of the same size. Each step then moves $x$ by an amount of the same order, and the two steps to the right in each three win. Adam goes to $x = 1$, the worst point of $X$, even with the decreasing steps $\alpha/\sqrt{t}$. The same authors proposed AMSGrad, which divides by the largest $v$ so far, so that the steps can only decrease.

In practice the methods are used on nonconvex problems, where the theorems of this chapter do not apply. There, Adam with the default weights and SGD with momentum are the two common choices. The stochastic form of the heavy ball method of @def:nest-heavy-ball steps by
$$ x_{k+1} = x_k - \alpha g_k + \beta (x_k - x_{k-1}) , $$ {#eq:sgd-heavy-ball}
with a stochastic gradient $g_k$ at $x_k$. With noise, momentum does not in general keep the speedup of @thm:nest-heavy-ball-quadratic. In the phase where noise dominates, the method behaves roughly like SGD with the step $\alpha / (1 - \beta)$, since a constant gradient moves $x$ by $\alpha g / (1 - \beta)$ for each step in the limit. The steps and the weights are tuned by trial, often with a step that decreases after some epochs, as in @sec:sgd-minibatch [@bottou2018].

::: check chk:sgd-adaptive
Take $\epsilon = 0$. Show that the first step of AdaGrad moves each coordinate with $g_{0,j} \neq 0$ by $-\eta\, \operatorname{sign}(g_{0,j})$, and that the first step of Adam moves it by $-\alpha\, \operatorname{sign}(g_{1,j})$, whatever the size of the gradient.
:::
