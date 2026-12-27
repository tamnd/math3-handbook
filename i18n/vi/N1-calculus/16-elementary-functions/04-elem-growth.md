---
title: Tốc độ tăng
source: content/N1-calculus/16-elementary-functions/04-elem-growth.md
source_hash: "89db561a"
translator: agent
reviewed_by: ""
---

Khi $x$ lớn, số nào lớn hơn, $e^x$ hay $x^{10}$? Tại $x = 10$, lũy thừa thắng xa: $e^{10} = 22026$, trong khi $10^{10}$ là mười tỉ. Tại $x = 20$, nó vẫn thắng, $e^{20}/20^{10} = 4.7 \times 10^{-5}$. Nhưng cuối cùng hàm mũ thắng, và thắng mọi lũy thừa. Mục này chứng minh điều đó, cùng với sự kiện tương ứng: $\ln x$ thua mọi lũy thừa dương của $x$.

::: proposition prop:exp-dominates-polynomials (exp thắng mọi lũy thừa)
Với mọi số nguyên $n \ge 0$,
$$ \lim_{x \to \infty} \frac{x^n}{e^x} = 0 . $$
:::

::: proof
Với $x > 0$, mọi số hạng của chuỗi @eq:elem-exp-series đều dương, nên $e^x$ lớn hơn từng số hạng một. Dùng số hạng bậc $n + 1$,
$$ 0 < \frac{x^n}{e^x} < \frac{x^n (n + 1)!}{x^{n+1}} = \frac{(n + 1)!}{x} , $$
và vế phải dần tới 0 khi $x \to \infty$.
:::

::: lean prop:exp-dominates-polynomials
:::

Chứng minh thì ngắn, nhưng cận của nó thô. Với $n = 10$, nó cho $x^{10}/e^x < 11!/x = 39916800/x$, và số này chỉ nhỏ hơn 1 khi $x > 39916800$. Thực tế điều đó đến sớm hơn nhiều. @fig:elem-exp-growth vẽ hai hàm trên thang lôgarit, trong đó $e^x$ là một đường thẳng. Hai đường cong cắt nhau tại $x = 1.1183$ và tại $x = 35.7715$, và sau giao điểm thứ hai, $e^x$ luôn dẫn trước: $e^{35}/35^{10} = 0.575$ và $e^{40}/40^{10} = 22.4$.

::: figure fig:elem-exp-growth {fig=n1-exp-growth width=0.8}
Các hàm $e^x$ (tô màu) và $x^{10}$ (nét đứt) với $0 < x \le 50$, với thang lôgarit trên trục đứng, nên $e^x$ là một đường thẳng. Lũy thừa lớn hơn khi $x$ nằm giữa $1.12$ và $35.77$; sau đó hàm mũ lớn hơn, và khoảng cách tăng không bị chặn.
:::

Một đa thức $p$ bậc $n$ là tổng của các bội của $1, x, \dots, x^n$, nên từ @prop:exp-dominates-polynomials và @thm:limit-algebra ta cũng có $p(x)/e^x \to 0$. Chương 2 đã chứng minh sự kiện tương tự cho dãy, $n^k/b^n \to 0$ với $b > 1$ (@prop:seq-power-over-exp).

## Lôgarit thua mọi lũy thừa

::: proposition prop:elem-log-slow (ln thua mọi lũy thừa)
Với mọi số thực $a > 0$,
$$ \lim_{x \to \infty} \frac{\ln x}{x^a} = 0 \qquad\text{và}\qquad \lim_{x \to 0^+} x^a \ln x = 0 . $$
:::

::: proof
Với $x > 1$, đặt $t = a \ln x$, khi đó $t > 0$, $x^a = e^t$, và $t \to \infty$ khi $x \to \infty$. Ta có
$$ \frac{\ln x}{x^a} = \frac{t}{a e^t} , $$
và biểu thức này dần tới 0 theo @prop:exp-dominates-polynomials với $n = 1$. Với giới hạn thứ hai, đặt $x = 1/y$. Khi đó $x^a \ln x = -(\ln y)/y^a$, và $y \to \infty$ khi $x \to 0^+$.
:::

::: lean prop:elem-log-slow
:::

Vậy $\ln x$ tăng chậm hơn $\sqrt x$, và chậm hơn cả $x^{0.01}$. Một lần nữa, giới hạn đến muộn. Tại $x = 10^{100}$, ta có $\ln x = 230.3$, trong khi $x^{0.01} = 10$. Hai hàm gặp nhau gần $x = 1.3 \times 10^{281}$, tại đó $\ln x = 647.3$. Giới hạn $x \ln x \to 0$ khi $x \to 0^+$ cho $x^x = e^{x \ln x}$ một giá trị tại $0^+$: nó dần tới $e^0 = 1$.

## Một giới hạn cho exp

Chương 3 đã gặp $e$ là giới hạn của $(1 + 1/n)^n$, giá trị của một đơn vị tiền sau một năm với lãi suất 100 phần trăm, được trả lãi $n$ lần trong năm. Với lãi suất $x$, sau một năm tài khoản có $(1 + x/n)^n$.

::: proposition prop:elem-exp-limit (exp là một giới hạn)
Với mọi số thực $x$,
$$ \lim_{n \to \infty} \Bigl( 1 + \frac{x}{n} \Bigr)^n = e^x . $$
:::

::: proof
Với $x = 0$, cả hai vế đều bằng 1. Cho $x \ne 0$ và $n > |x|$, để $1 + x/n > 0$. Khi đó
$$ \Bigl( 1 + \frac{x}{n} \Bigr)^n = \exp\Bigl( n \ln\Bigl(1 + \frac xn\Bigr) \Bigr) , \qquad n \ln\Bigl(1 + \frac xn\Bigr) = x \cdot \frac{\ln(1 + h_n) - \ln 1}{h_n} , $$
với $h_n = x/n \to 0$ và $h_n \ne 0$. Theo @thm:elem-log-derivative, thương dần tới $\ln' 1 = 1$, nên số mũ dần tới $x$. Vì $\exp$ liên tục, @cor:cont-sequential cho giới hạn $e^x$.
:::

::: lean prop:elem-exp-limit
:::

Với $x = 1$, đây là một chứng minh mới của @prop:elem-exp-one, khi ta đã biết $\ln$ khả vi. Với $x = -1$, nó nói rằng $(1 - 1/n)^n \to 1/e = 0.367879$. Sự hội tụ này chậm: với $n = 100$, giá trị là $0.366032$.

::: check chk:elem-growth
1. Tìm $\lim_{x \to \infty} x^3 e^{-x/2}$. Đặt $x = 2t$.
2. Tìm $\lim_{x \to \infty} (\ln x)^2/\sqrt x$.
3. Tìm $\lim_{n \to \infty} (1 + 2/n)^{3n}$.
:::
