---
title: "Phương trình tích phân và luật Weyl"
source: content/N7-functional-analysis/10-compact-spectral-theorem/07-cst-integral-equations.md
source_hash: "d1f61e34"
translator: agent
reviewed_by: ""
---

Chương 9 đã giải $f - \lambda T f = g$ với $T$ compact bằng định lý luân phiên Fredholm, nhưng không có công thức cho $f$. Với $T$ tự liên hợp, các hàm riêng cho ta công thức đó.

## Định lý Hilbert-Schmidt

::: theorem thm:cst-hilbert-schmidt-solution (Định lý Hilbert-Schmidt) {lean="none: Mathlib has no integral operators with a kernel on L2 and no uniform expansion of their values in eigenfunctions"}
Cho $k$ liên tục trên $[a, b]^2$ với $k(y, x) = \overline{k(x, y)}$, cho $T = T_k$ trên $L^2[a, b]$, và cho $\mu_n$ và $e_n$ như trong @thm:cst-spectral, với $e_n$ liên tục.

1. Với mỗi $f \in L^2[a, b]$, chuỗi $T f = \sum_n \mu_n \langle e_n, f \rangle e_n$ hội tụ tuyệt đối và đều trên $[a, b]$.
2. Cho $\lambda \in \mathbb{C}$ với $\lambda \mu_n \ne 1$ với mọi $n$. Khi đó với mỗi $g \in L^2[a, b]$, phương trình $f - \lambda T f = g$ có đúng một nghiệm,
$$ f = g + \lambda \sum_n \frac{\mu_n}{1 - \lambda \mu_n} \, \langle e_n, g \rangle \, e_n . $$ {#eq:cst-solution}
3. Nếu $\lambda \mu_n = 1$ với một $n$ nào đó thì phương trình có nghiệm khi và chỉ khi $\langle e_n, g \rangle = 0$ với mỗi $n$ như thế. Khi đó các nghiệm được cho bởi @eq:cst-solution, trong đó các số hạng ứng với các $n$ này được thay bằng các bội tùy ý của $e_n$.
:::

::: proof
Với phần 1, đặt $M = \max |k|$, cố định $x$, và đặt $k_x(y) = \overline{k(x, y)}$. Khi đó $\langle e_n, k_x \rangle = \overline{T e_n(x)} = \mu_n \overline{e_n(x)}$, và bất đẳng thức Bessel cho $\sum_n \mu_n^2 |e_n(x)|^2 \le \lVert k_x \rVert^2 \le M^2 (b - a)$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \sum_{n > N} |\mu_n \langle e_n, f \rangle e_n(x)| \le M \sqrt{b - a} \, \Big( \sum_{n > N} |\langle e_n, f \rangle|^2 \Big)^{1/2} , $$
và đại lượng này dần tới $0$ đều theo $x$. Giới hạn đều là liên tục, và nó bằng $T f$ trong $L^2$ theo @eq:cst-expansion. Cả hai đều liên tục, nên chúng bằng nhau tại mọi điểm.

Với phần 2 và 3, viết $g = \sum_n \langle e_n, g \rangle e_n + g_0$ với $g_0 \in \ker T$, theo phần 3 của @thm:cst-spectral, và viết $f$ tương tự. Vì $T e_n = \mu_n e_n$ và $T f_0 = 0$, phương trình $f - \lambda T f = g$ đúng khi và chỉ khi $f_0 = g_0$ và
$$ (1 - \lambda \mu_n) \langle e_n, f \rangle = \langle e_n, g \rangle \quad \text{với mỗi } n . $$
Nếu không có thừa số $1 - \lambda \mu_n$ nào bằng $0$ thì điều này xác định mỗi $\langle e_n, f \rangle$. Các số $1/(1 - \lambda \mu_n)$ dần tới $1$, nên chúng bị chặn, và chuỗi cho $f$ hội tụ. Khi đó $1/(1 - \lambda \mu_n) = 1 + \lambda \mu_n / (1 - \lambda \mu_n)$ cho @eq:cst-solution. Nếu $1 - \lambda \mu_n = 0$ thì phương trình ứng với $n$ này đòi hỏi $\langle e_n, g \rangle = 0$, và nó để $\langle e_n, f \rangle$ tự do.
:::

Đây là **định lý Hilbert-Schmidt**. Nó là định lý luân phiên Fredholm của Chương 9 (@thm:fred-alternative), với các trị riêng hiện rõ. Nếu $1/\lambda$ là một trị riêng thì $g$ phải trực giao với không gian riêng của nó, như trong @prop:fred-solvability. Theo phần 1, $f - g = \lambda T f$ liên tục.

Với $K$ và $g(x) = x$, nghiệm có dạng hiển. Nếu $f - \lambda K f = x$ thì $f = x + \lambda K f$ liên tục, nên $-f'' = \lambda f$ với $f(0) = 0$ và $f(1) = 1$. Vậy $f = \sin(\sqrt\lambda \, x)/\sin\sqrt\lambda$ khi $\sin\sqrt\lambda \ne 0$. Mặt khác, $\langle e_n, x \rangle = \sqrt2 (-1)^{n+1}/(n \pi)$, và @eq:cst-solution cho
$$ \frac{\sin(\sqrt\lambda \, x)}{\sin\sqrt\lambda} = x + \sum_{n=1}^{\infty} \frac{2 \lambda (-1)^{n+1} \sin(n \pi x)}{n \pi (n^2 \pi^2 - \lambda)} . $$
Tại $\lambda = n^2 \pi^2$, hệ số $\langle e_n, x \rangle$ khác $0$, nên không có nghiệm, và quả thật $\sin\sqrt\lambda = 0$ tại đó.

## Luật Weyl cho sợi dây

Cho $N(t)$ là số các $\lambda \le t$ sao cho $-u'' = \lambda u$, $u(0) = u(1) = 0$ có một nghiệm $u \ne 0$. Theo @prop:cst-string, $N(t)$ là số các trị riêng $\mu_n$ của $K$ với $\mu_n \ge 1/t$.

::: proposition prop:cst-weyl-string (Luật Weyl cho sợi dây)
Với $t \ge 0$, $N(t) = \lfloor \sqrt{t} / \pi \rfloor$. Nói riêng, $N(t) / \sqrt{t} \to 1/\pi$ khi $t \to \infty$.
:::

::: proof
Các trị riêng là $n^2 \pi^2$ với $n \ge 1$, và $n^2 \pi^2 \le t$ khi và chỉ khi $n \le \sqrt{t}/\pi$. Khi đó $\sqrt t/\pi - 1 < N(t) \le \sqrt t/\pi$.
:::

::: lean prop:cst-weyl-string
:::

@fig:cst-weyl vẽ hàm đếm như một bậc thang nằm dưới đường $\sqrt t/\pi$.

::: figure fig:cst-weyl {fig=n7-cst-weyl width=0.6}
Hàm đếm $N(t)$ các trị riêng của sợi dây với $0 \le t \le 400$ (bậc thang), có một bậc tại mỗi $n^2 \pi^2$, so với đường cong $\sqrt{t}/\pi$ (nét đứt). Bậc thang luôn nằm dưới đường cong một khoảng nhỏ hơn $1$.
:::

Weyl đã chứng minh cùng định luật đó cho một màng rung. Cho $\Omega$ là một miền bị chặn trong mặt phẳng có diện tích $|\Omega|$, và cho $N(t)$ đếm các trị riêng $\lambda \le t$ của $-\Delta u = \lambda u$ với $u = 0$ trên biên. Khi đó
$$ N(t) \sim \frac{|\Omega|}{4 \pi} \, t \quad \text{khi } t \to \infty . $$ {#eq:cst-weyl}
Ta phát biểu nó mà không chứng minh [@weyl1912]. Weyl đã so sánh $\Omega$ với các hợp của những hình vuông nhỏ bằng nguyên lý min-max, và @exr:cst-weyl-square kiểm tra định luật này trên một hình vuông.

::: check chk:cst-integral-equations
1. Với những $\lambda$ nào thì $f - \lambda K f = \sin(2 \pi x)$ có nghiệm? Tìm nghiệm đó.
2. Tìm $N(100)$ cho sợi dây.
3. Trong @eq:cst-solution, điều gì xảy ra với nghiệm khi $\lambda$ dần tới $\pi^2$, với $g(x) = x$?
:::
