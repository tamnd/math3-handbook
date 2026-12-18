---
title: Định lý hội tụ bị chặn
source: content/N6-measure/06-convergence-theorems/04-mct-dominated.md
source_hash: "e8772ab9"
translator: agent
reviewed_by: ""
---

Cả ba dãy của @sec:mct-escape đều làm mất khối lượng, và không dãy nào có một hàm bao khả tích. @fig:mct-no-envelope vẽ hàm bao nhỏ nhất của các bệ, và @ex:mct-envelopes đã tính được rằng tích phân của nó là chuỗi điều hòa.

::: figure fig:mct-no-envelope {fig=n6-mct-no-envelope width=0.85}
Các bệ $\frac1n \mathbf{1}_{[0, n]}$ với $n = 1, \dots, 6$ (nét mảnh) và hàm bao nhỏ nhất $\sup_n \frac1n \mathbf{1}_{[0, n]}$ của chúng (nét đậm), bằng $\frac1k$ trên $(k - 1, k]$. Diện tích dưới hàm bao tới $K$ là $1 + \frac12 + \dots + \frac1K$, tăng không bị chặn.
:::

Bây giờ lấy một dãy có một hàm bao khả tích. Với $n \ge 1$ và $x > 0$ cho
$$ f_n(x) = \frac{n \sin(x/n)}{x (1 + x^2)}, \qquad g(x) = \frac{1}{1 + x^2}. $$
Vì $|\sin u| \le |u|$, ta có $|f_n| \le g$, và $\int_0^\infty g \, dm = \frac{\pi}{2}$. Vì $\frac{\sin u}{u} \to 1$ khi $u \to 0$, $f_n(x) \to g(x)$ tại mọi $x > 0$. @fig:mct-dominated cho thấy các hàm nằm dưới hàm bao của chúng.

::: figure fig:mct-dominated {fig=n6-mct-dominated width=0.85}
Các hàm $f_n(x) = \frac{n \sin(x/n)}{x(1 + x^2)}$ với $n = 1, 2, 4$ nằm dưới hàm bao $g(x) = \frac1{1 + x^2}$ (nét đứt), trên $(0, 6]$. Chúng dâng lên về phía $g$, và các tích phân của chúng trên $(0, \infty)$ xấp xỉ $0.993$, $1.236$ và $1.390$. Định lý nói rằng các tích phân này dần tới $\int_0^\infty g \, dm = \frac{\pi}{2} \approx 1.571$.
:::

## Định lý

::: theorem thm:mct-dominated (Định lý hội tụ bị chặn)
Cho $f_1, f_2, \dots$ và $f$ là các hàm đo được trên $X$ với giá trị trong $\mathbb{R}$, với $f_n \to f$ hầu khắp nơi. Cho $g$ khả tích, với $|f_n| \le g$ hầu khắp nơi với mọi $n$. Khi đó $f$ khả tích,
$$ \lim_{n \to \infty} \int |f_n - f| \, d\mu = 0 , \qquad \text{và} \qquad \lim_{n \to \infty} \int f_n \, d\mu = \int f \, d\mu . $$ {#eq:mct-dominated}
:::

Đây là **định lý hội tụ bị chặn**. Một hàm khả tích $g$ với $|f_n| \le g$ với mọi $n$ là một **hàm trội** của dãy, tức là một hàm bao khả tích theo cách nói của @sec:mct-escape.

::: proof
Chỉ có đếm được điều kiện, nên chúng cùng đúng bên ngoài một tập không $N$. Trên $N$, đặt mọi hàm bằng $0$; theo @prop:lint-zero-ae không tích phân nào thay đổi. Bây giờ $f_n \to f$ và $|f_n| \le g$ tại mọi điểm, nên $|f| \le g$, và $f$ khả tích.

Các hàm $h_n = 2g - |f_n - f|$ không nhỏ hơn $0$, vì $|f_n - f| \le |f_n| + |f| \le 2g$, và chúng dần tới $2g$. Bổ đề Fatou cho
$$ \int 2g \le \liminf_n \int \big(2g - |f_n - f|\big) = \int 2g - \limsup_n \int |f_n - f| . $$
Số $\int 2g$ hữu hạn, nên ta có thể trừ nó đi: $\limsup_n \int |f_n - f| \le 0$. Đây là giới hạn thứ nhất trong @eq:mct-dominated. Giới hạn thứ hai suy ra từ $\big|\int f_n - \int f\big| \le \int |f_n - f|$.
:::

Chứng minh dùng bổ đề Fatou một lần, cho các hàm không thể làm mất khối lượng ra vô cùng vì $2g$ giữ chúng lại. Trong ví dụ, định lý cho
$$ \lim_{n \to \infty} \int_0^\infty \frac{n \sin(x/n)}{x(1 + x^2)} \, dx = \int_0^\infty \frac{dx}{1 + x^2} = \frac{\pi}{2} . $$

::: corollary cor:mct-bounded
Cho $\mu(X) < \infty$, và cho $f_n$ và $f$ đo được, với $f_n \to f$ hầu khắp nơi và $|f_n| \le C$ với một hằng số $C$. Khi đó $\int f_n \to \int f$.
:::

::: proof
Hằng số $C$ khả tích, vì $\int C \, d\mu = C \mu(X) < \infty$.
:::

Đây là định lý hội tụ bị chặn đều. Nó cần $\mu(X) < \infty$: các bệ và các bướu bị chặn bởi $1$ trên $[0, \infty)$, và chúng làm mất khối lượng.

## Các định lý của N3

N3 đã phát biểu các định lý hội tụ đơn điệu và hội tụ bị chặn cho tích phân của nó trên $[a, b]$ và để lại phần chứng minh cho tập sách này. Theo @sec:lint-riemann, tích phân của N3 là tích phân theo độ đo Lebesgue trên $[a, b]$, nên bây giờ ta có thể chứng minh chúng.

*Chứng minh @thm:leb-dominated-convergence.* Giới hạn $f$ đo được vì độ đo Lebesgue đầy đủ (@prop:mfn-ae-change). Vậy đây là @thm:mct-dominated với $\mu = m$ trên $[a, b]$.

*Chứng minh @thm:leb-monotone-convergence.* Cho $f_1 \le f_2 \le \cdots$ hầu khắp nơi với $\int f_n \le C$. Các hàm $f_n - f_1$ không nhỏ hơn $0$ hầu khắp nơi và tăng, nên theo @thm:mct-monotone giới hạn $h$ của chúng có $\int h = \lim_n \int (f_n - f_1) \le C - \int f_1 < \infty$. Vậy $h$ khả tích và hữu hạn hầu khắp nơi (@prop:lint-finite-ae). Ở đó $f_n(x)$ hội tụ tới số hữu hạn $f(x) = f_1(x) + h(x)$, và $\int f_n \to \int f_1 + \int h = \int f$.

::: check chk:mct-dominated
1. Dùng @thm:mct-dominated để tìm $\lim_n \int_0^1 \frac{n x}{1 + n^2 x^2} \, dx$. Hàm bao là gì?
2. Vì sao chứng minh cần $\int g < \infty$ ở bước trừ đi $\int 2g$?
3. Trên $[0, 1]$, $x^n$ có thỏa các giả thiết của @cor:mct-bounded không? Tìm $\lim_n \int_0^1 x^n \, dx$.
:::
