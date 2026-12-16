---
title: Phương pháp một bước
source: content/C1-numerical-analysis/10-one-step-methods/02-osm-one-step.md
source_hash: "334bb1fd"
translator: agent
reviewed_by: ""
---

[[euler-method|Phương pháp Euler]] (@def:euler-method) đi theo hệ số góc tại điểm hiện tại: $y_{n + 1} = y_n + h f(t_n, y_n)$. Phương pháp Heun (@alg:heun-method) trước hết thực hiện một bước Euler, rồi bước đi với trung bình của hai hệ số góc. Cả hai tính $y_{n + 1}$ chỉ từ $t_n$, $y_n$ và $h$. Đây là dạng chung của mọi phương pháp trong chương này.

## Dạng tổng quát

::: definition def:osm-one-step (Phương pháp một bước)
Cho $h > 0$ và $t_n = t_0 + nh$. Một **phương pháp một bước** cho @eq:osm-ivp tính $y_1, y_2, \dots$ từ $y_0$ theo
$$ y_{n + 1} = y_n + h \, \Phi(t_n, y_n; h) , $$ {#eq:osm-one-step}
với một [hàm số gia]{.idx} $\Phi : [t_0, T] \times \mathbb{R}^{n} \times (0, h_0] \to \mathbb{R}^{n}$ được dựng từ $f$. Giá trị $y_n$ là giá trị xấp xỉ của $y(t_n)$.
:::

Với phương pháp Euler, $\Phi(t, y; h) = f(t, y)$. Với phương pháp Heun,
$$ \Phi(t, y; h) = \tfrac{1}{2} \big( f(t, y) + f(t + h, y + h f(t, y)) \big) . $$
Chương trình thực hiện các bước với bất kỳ phương pháp nào thuộc dạng này. Nó tính $t_n$ bằng $t_0 + nh$ chứ không bằng một tổng cộng dồn, để sai số làm tròn trong $t$ không tích tụ.

```go file=examples/C1/ode/ode.go region=solve
t := t0 + float64(k)*h // t_k = t_0 + k h, not a running sum
ys = append(ys, step(f, t, ys[k], h))
```

```go file=examples/C1/ode/ode.go region=euler
return axpy(y, h, f(t, y)) // y_{n+1} = y_n + h f(t_n, y_n)
```

Cùng đoạn mã đó giải một hệ trong $\mathbb{R}^{n}$: $y$ là một slice, và $f$ trả về một slice mới.

## Sai số địa phương và sai số toàn cục

Sai số của một phương pháp có hai phần, như N1 đã thấy với phương pháp Euler. Mỗi bước tạo ra một sai số mới, vì bước đó không đi đúng theo nghiệm. Và mỗi bước mang theo các sai số trước đó, vì nó xuất phát từ $y_n$ chứ không từ $y(t_n)$. Phần thứ nhất được đo bằng cách đặt nghiệm vào phương pháp.

::: definition def:osm-local-error (Sai số chặt cụt địa phương)
Cho $y$ là nghiệm của @eq:osm-ivp. **Sai số chặt cụt địa phương** của phương pháp @eq:osm-one-step tại bước $n + 1$ là
$$ \tau_{n + 1} = y(t_{n + 1}) - y(t_n) - h \, \Phi(t_n, y(t_n); h) . $$ {#eq:osm-local-error}
**Sai số toàn cục** tại bước $n$ là $e_n = y(t_n) - y_n$.
:::

Vậy $\tau_{n + 1}$ là sai số của một bước xuất phát trên nghiệm. Một số sách chia nó cho $h$; ta không làm vậy. Với phương pháp Euler, định lý Taylor cho $\tau_{n + 1} = \frac{1}{2} h^{2} y''(\xi)$ trong trường hợp vô hướng, như trong chứng minh của @prop:euler-method-error. Với một hệ, điều tương tự đúng cho từng thành phần, mỗi thành phần với điểm $\xi$ riêng của nó, nên $\lvert \tau_{n + 1} \rvert \le \frac{1}{2} h^{2} \max \lvert y'' \rvert$ theo chuẩn max.

@fig:osm-local-global cho thấy hai phần kết hợp với nhau thế nào cho phương pháp Euler trên $y' = y$ với bốn bước $h = 0.25$. Qua mỗi điểm $(t_n, y_n)$ có một nghiệm của phương trình, $y_n e^{t - t_n}$. Bước đi từ $y_n$ lệch khỏi nghiệm này một lượng bằng sai số địa phương $y_n (e^{h} - 1 - h)$. Sau đó nghiệm qua điểm mới mang bước nhảy này đến $t = 1$, và trên đường đi bước nhảy tăng theo thừa số $e^{1 - t_{n + 1}}$. Bốn bước nhảy được mang đến là $0.072$, $0.070$, $0.068$ và $0.066$, và tổng của chúng là sai số toàn cục $e - 1.25^{4} = 0.277$.

::: figure fig:osm-local-global {fig=c1-osm-local-global width=0.8}
Phương pháp Euler cho $y' = y$, $y(0) = 1$ với $h = 0.25$. Qua mỗi điểm Euler có nghiệm của phương trình xuất phát từ điểm đó (màu xám). Tại $t_{n + 1}$, điểm Euler nằm dưới nghiệm này một lượng bằng sai số địa phương, và đường cong màu xám mang bước nhảy này đến $t = 1$. Sai số toàn cục $e - y_4 = 0.277$ là tổng của bốn bước nhảy được mang đến.
:::

::: definition def:osm-consistent (Phương pháp nhất quán)
Phương pháp @eq:osm-one-step là một **phương pháp nhất quán** cho @eq:osm-ivp nếu $\Phi(t, y; 0) = f(t, y)$ với mọi $t$ và $y$, trong đó $\Phi(t, y; 0)$ là giới hạn của $\Phi(t, y; h)$ khi $h \to 0$.
:::

::: definition def:osm-order (Bậc của phương pháp)
Phương pháp @eq:osm-one-step có bậc $p \ge 1$ nếu với mọi $f$ có đủ nhiều đạo hàm liên tục, tồn tại $C$ và $h_0 > 0$ sao cho
$$ \lvert \tau_{n + 1} \rvert \le C h^{p + 1} \quad \text{với mọi } 0 < h \le h_0 \text{ và mọi } n \text{ với } t_{n + 1} \le T . $$ {#eq:osm-order}
:::

Số $p$ lớn nhất như vậy là **bậc của phương pháp**. Sai số địa phương có lũy thừa $p + 1$, lớn hơn bậc một đơn vị. Lý do là khoảng $(T - t_0)/h$ sai số địa phương cộng lại thành sai số toàn cục, và sai số toàn cục sẽ có cỡ $h^{p}$. Phương pháp Euler có bậc 1, và phương pháp Heun có bậc 2.

::: proposition prop:osm-consistent-order-one (Tính nhất quán và bậc một)
Cho nghiệm $y$ của @eq:osm-ivp có đạo hàm cấp hai bị chặn trên $[t_0, T]$, và cho $\lvert \Phi(t, z; h) - \Phi(t, z; 0) \rvert \le M h$ với mọi $t$, $z$ và $h$. Nếu phương pháp nhất quán, nó có bậc ít nhất là 1. Ngược lại, nếu $\tau_{n + 1} / h \to 0$ khi $h \to 0$ với mọi nghiệm của mọi giá trị ban đầu, đều theo $n$, thì phương pháp nhất quán.
:::

::: proof
Theo định lý Taylor cho từng thành phần, $y(t + h) = y(t) + h f(t, y(t)) + r$ với $\lvert r \rvert \le \frac{1}{2} K h^{2}$, trong đó $K$ chặn $\lvert y'' \rvert$. Vậy
$$ \tau_{n + 1} = h \big( f(t_n, y(t_n)) - \Phi(t_n, y(t_n); 0) \big) + h \big( \Phi(t_n, y(t_n); 0) - \Phi(t_n, y(t_n); h) \big) + r . $$
Nếu phương pháp nhất quán, số hạng thứ nhất bằng không, và $\lvert \tau_{n + 1} \rvert \le (M + \frac{1}{2} K) h^{2}$. Ngược lại, hai số hạng cuối chia cho $h$ dần tới 0. Nếu $\tau_{n + 1} / h \to 0$, thì số hạng thứ nhất chia cho $h$ cũng dần tới 0. Lấy một $(t, z)$ bất kỳ và nghiệm với $y(t) = z$, xuất phát tại $t$. Khi đó số hạng thứ nhất tại $n = 0$ là $h (f(t, z) - \Phi(t, z; 0))$, nên $f(t, z) = \Phi(t, z; 0)$.
:::

## Sự hội tụ

Sai số toàn cục tuân theo một hệ thức truy hồi. Trừ @eq:osm-one-step khỏi @eq:osm-local-error:
$$ e_{n + 1} = e_n + h \big( \Phi(t_n, y(t_n); h) - \Phi(t_n, y_n; h) \big) + \tau_{n + 1} . $$ {#eq:osm-error-recursion}
Nếu $\Phi$ Lipschitz theo $y$ với hằng số $\Lambda$, thì $\lvert e_{n + 1} \rvert \le (1 + h \Lambda) \lvert e_n \rvert + \lvert \tau_{n + 1} \rvert$. Bổ đề tiếp theo giải bất đẳng thức này.

::: lemma lem:osm-discrete-gronwall (Bổ đề Gronwall rời rạc)
Cho $a_0, a_1, \dots$ là các số $\ge 0$, và cho $h, \Lambda > 0$ và $\delta \ge 0$ với $a_{n + 1} \le (1 + h \Lambda) a_n + \delta$ với mọi $n$. Khi đó
$$ a_n \le e^{n h \Lambda} a_0 + \frac{\delta}{h \Lambda} \big( e^{n h \Lambda} - 1 \big) . $$ {#eq:osm-gronwall}
:::

::: proof
Quy nạp theo $n$ cho $a_n \le (1 + h \Lambda)^{n} a_0 + \delta \sum_{j = 0}^{n - 1} (1 + h \Lambda)^{j}$. Tổng cấp số nhân bằng $((1 + h \Lambda)^{n} - 1) / (h \Lambda)$, và $1 + h \Lambda \le e^{h \Lambda}$.
:::

Đây là **bổ đề Gronwall rời rạc**, phiên bản cho dãy số của bất đẳng thức Grönwall (@thm:gronwall). Thừa số $e^{n h \Lambda} = e^{\Lambda (t_n - t_0)}$ giống như trong @eq:osm-growth.

::: theorem thm:osm-convergence (Sự hội tụ của phương pháp một bước)
Cho phương pháp @eq:osm-one-step có bậc $p$, với $\lvert \tau_{n + 1} \rvert \le C h^{p + 1}$ khi $0 < h \le h_0$. Cho $\Phi$ Lipschitz theo $y$: $\lvert \Phi(t, y; h) - \Phi(t, z; h) \rvert \le \Lambda \lvert y - z \rvert$ với mọi $t \in [t_0, T]$, $y, z \in \mathbb{R}^{n}$ và $0 < h \le h_0$. Khi đó với $t_n \le T$
$$ \lvert y(t_n) - y_n \rvert \le e^{\Lambda (t_n - t_0)} \lvert y(t_0) - y_0 \rvert + \frac{C h^{p}}{\Lambda} \big( e^{\Lambda (t_n - t_0)} - 1 \big) . $$ {#eq:osm-convergence}
:::

::: proof
Lấy chuẩn hai vế của @eq:osm-error-recursion và dùng điều kiện Lipschitz: $\lvert e_{n + 1} \rvert \le (1 + h \Lambda) \lvert e_n \rvert + C h^{p + 1}$. @lem:osm-discrete-gronwall với $\delta = C h^{p + 1}$ cho @eq:osm-convergence, vì $\delta / (h \Lambda) = C h^{p} / \Lambda$ và $n h = t_n - t_0$.
:::

Một phương pháp là một **phương pháp hội tụ** nếu $\max_{t_n \le T} \lvert y(t_n) - y_n \rvert \to 0$ khi $h \to 0$ và $y_0 \to y(t_0)$, với mọi $f$ có đủ nhiều đạo hàm liên tục. Theo @thm:osm-convergence, một phương pháp nhất quán với hàm số gia Lipschitz thì hội tụ, và sai số toàn cục của một phương pháp bậc $p$ là $O(h^{p})$. Với phương pháp Euler, $\Phi = f$, nên $\Lambda = L$, và với $C = \frac{1}{2} K$, định lý cho cận @eq:ode-euler-bound của N1. Với phương pháp Heun, $\Phi$ Lipschitz với $\Lambda = L (1 + \frac{1}{2} h L)$ (@exr:osm-heun-tableau).

Cận này thường quá lớn. @fig:osm-gronwall so sánh nó với sai số thật của phương pháp Euler cho $y' = y \cos t$, $y(0) = 1$, có nghiệm là $e^{\sin t}$. Ở đây $L = 1$ và $\lvert y'' \rvert \le e$. Sai số luôn dưới $0.05$ và bằng $0.01$ tại $t = 10$, trong khi cận tăng như $e^{t}$ đến $300$. Cận này giả sử rằng mỗi hiệu tăng như $e^{L t}$. Ở đây các hiệu giữa các nghiệm lần lượt tăng và giảm, vì $\cos t$ đổi dấu.

::: figure fig:osm-gronwall {fig=c1-osm-gronwall width=0.8}
Phương pháp Euler với $h = 0.01$ cho $y' = y \cos t$, $y(0) = 1$. Sai số thật $\lvert y(t_n) - y_n \rvert$ (màu nhấn) và cận $(K h / 2L)(e^{L t_n} - 1)$ của @thm:osm-convergence với $K = e$ và $L = 1$ (màu đen), trên thang lôgarit. Sai số luôn dưới $0.05$, và cận đạt $300$ tại $t = 10$.
:::

Định lý này vẫn là công cụ đúng. Nó cho thấy bậc của sai số địa phương quyết định bậc của sai số toàn cục, và nó không cần tính chất đặc biệt nào của $f$. Với một bài toán mà các nghiệm xích lại gần nhau, chẳng hạn $y' = -50 y$, thừa số $e^{L t}$ là một ước lượng quá lớn, và Chương 12 cho các cận tốt hơn.

## Sai số làm tròn

Trong số học dấu phẩy động, mỗi bước thêm một sai số làm tròn bằng vài lần [[unit-roundoff|đơn vị làm tròn]] $u$ nhân với $\lvert y_n \rvert$. Các sai số này được mang đi như các sai số chặt cụt địa phương. Vì vậy cận @eq:osm-convergence đúng khi thay $C h^{p + 1}$ bằng $C h^{p + 1} + c u$, và sai số tại $T$ có cỡ
$$ \frac{e^{\Lambda (T - t_0)} - 1}{\Lambda} \Big( C h^{p} + \frac{c u}{h} \Big) . $$ {#eq:osm-rounding}
Số hạng thứ nhất giảm theo $h$, và số hạng thứ hai tăng. Tổng của chúng nhỏ nhất gần $h = (c u / (p C))^{1/(p + 1)}$. Với một phương pháp bậc cao và độ chính xác kép, bước này nhỏ, khoảng $10^{-3}$ cho phương pháp Runge-Kutta cổ điển trên một bài toán trơn, và tại bước đó sai số đã gần $10^{-14}$. Vì vậy sự làm tròn ít quan trọng trong độ chính xác kép, trừ khi bước rất nhỏ vì một lý do khác.

@fig:osm-rounding xác nhận điều này. Trong độ chính xác kép, sai số của phương pháp Runge-Kutta cổ điển cho $y' = y \cos t$ giảm với hệ số góc 4 đến $10^{-14}$ tại $h = 10^{-3}$, rồi luôn dưới $5 \cdot 10^{-14}$ cho đến $h = 10^{-6}$. Các sai số làm tròn của một triệu bước triệt tiêu nhau một phần, và tổng của chúng nhỏ hơn nhiều so với $10^{6} u = 10^{-10}$. Trong độ chính xác đơn, với $u = 6 \cdot 10^{-8}$, sai số ngừng giảm gần $10^{-7}$ tại $h \approx 10^{-2}$, và tăng đến khoảng $10^{-3}$ tại $h = 10^{-6}$. Ở đó mỗi bước cộng một số gia cỡ $10^{-6}$ vào một giá trị cỡ 1, và số gia chỉ giữ lại được khoảng một chữ số của chính nó.

::: figure fig:osm-rounding {fig=c1-osm-rounding width=0.8}
Sai số tại $t = 1$ của phương pháp Runge-Kutta cổ điển cho $y' = y \cos t$, $y(0) = 1$, theo bước $h$ từ $10^{-1}$ đến $10^{-6}$, trong độ chính xác kép (màu nhấn) và trong độ chính xác đơn (màu đen). Sai số trong độ chính xác kép giảm với hệ số góc 4 đến khoảng $10^{-14}$ và giữ nguyên ở đó. Sai số trong độ chính xác đơn nhỏ nhất, khoảng $5 \cdot 10^{-8}$, gần $h = 10^{-2}$, và tăng với các bước nhỏ hơn.
:::

::: pitfall pit:osm-tiny-steps
Một bước nhỏ hơn không phải lúc nào cũng cho sai số nhỏ hơn. Dưới bước mà tại đó hai số hạng của @eq:osm-rounding gặp nhau, thêm bước chỉ thêm sai số làm tròn và chi phí. Trong độ chính xác đơn, hoặc với một phương pháp bậc thấp và một khoảng thời gian dài, bước này không nhỏ. Một phương pháp bậc cao hơn đạt cùng độ chính xác với ít bước hơn, và do đó với ít sai số làm tròn hơn.
:::

::: check chk:osm-one-step
1. Chứng minh rằng phương pháp trung điểm $y_{n + 1} = y_n + h f(t_n + \frac{1}{2} h, y_n + \frac{1}{2} h f(t_n, y_n))$ nhất quán.
2. Một phương pháp bậc 3 có sai số $10^{-4}$ tại $T$ với $h = 0.1$. Ước lượng sai số với $h = 0.05$.
3. Các số $a_n \ge 0$ thỏa $a_{n + 1} \le 1.01 a_n + 10^{-6}$ và $a_0 = 0$. Chặn $a_{100}$.
:::
