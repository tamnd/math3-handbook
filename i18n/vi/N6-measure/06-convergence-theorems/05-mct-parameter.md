---
title: Tích phân phụ thuộc tham số
source: content/N6-measure/06-convergence-theorems/05-mct-parameter.md
source_hash: "a279ae28"
translator: agent
reviewed_by: ""
---

Nhiều hàm được định nghĩa bằng tích phân, chẳng hạn hàm gamma $\Gamma(s) = \int_0^\infty x^{s - 1} e^{-x} \, dx$ của N1, hoặc
$$ F(t) = \int_0^\infty e^{-tx} \, \frac{\sin x}{x} \, dx \qquad (t > 0). $$ {#eq:mct-sinc-laplace}
@fig:mct-parameter cho thấy các hàm dưới dấu tích phân này với vài giá trị của $t$, và hàm $F$ mà chúng cho. $F$ có liên tục không? Ta có thể lấy đạo hàm dưới dấu tích phân không? Cả hai câu hỏi đều về giới hạn của các tích phân, nên hội tụ bị trội trả lời chúng.

::: figure fig:mct-parameter {fig=n6-mct-parameter width=0.95}
Trái: các hàm $x \mapsto e^{-tx} \frac{\sin x}{x}$ với $t = 0.2, 0.5, 1$ trên $(0, 12]$. Một $t$ lớn hơn làm tắt các sóng nhanh hơn. Phải: tích phân $F(t)$ của @eq:mct-sinc-laplace với $0 < t \le 4$, mà @prop:mct-sinc-laplace chỉ ra là bằng $\frac{\pi}{2} - \arctan t$.
:::

Trong mục này $T$ là một không gian mêtric, chẳng hạn một khoảng của $\mathbb{R}$, và $f : T \times X \to \mathbb{R}$ là một hàm sao cho $f(t, \cdot)$ đo được với mọi $t \in T$.

## Tính liên tục

::: theorem thm:mct-parameter-continuity (Tính liên tục của tích phân phụ thuộc tham số)
Cho $t_0 \in T$. Giả sử $t \mapsto f(t, x)$ liên tục tại $t_0$ với hầu hết $x$, và có một hàm khả tích $g$ với $|f(t, x)| \le g(x)$ với mọi $t \in T$ và hầu hết $x$. Khi đó $F(t) = \int f(t, x) \, d\mu(x)$ xác định với mọi $t$ và liên tục tại $t_0$.
:::

::: proof
Mỗi $f(t, \cdot)$ khả tích, vì $|f(t, \cdot)| \le g$. Cho $t_n \to t_0$. Khi đó $f(t_n, x) \to f(t_0, x)$ với hầu hết $x$, với hàm bao $g$, nên $F(t_n) \to F(t_0)$ theo @thm:mct-dominated. Trong một không gian mêtric, một hàm bảo toàn giới hạn của các dãy thì liên tục tại $t_0$.
:::

## Lấy đạo hàm

::: theorem thm:mct-parameter-derivative (Lấy đạo hàm dưới dấu tích phân)
Cho $T$ là một khoảng mở, và cho $f(t, \cdot)$ khả tích với mọi $t \in T$. Giả sử đạo hàm riêng $\partial_t f(t, x)$ tồn tại với mọi $t \in T$ và mọi $x$, và có một hàm khả tích $g$ với $|\partial_t f(t, x)| \le g(x)$ với mọi $t$ và $x$. Khi đó $F(t) = \int f(t, x) \, d\mu(x)$ khả vi trên $T$, và
$$ F'(t) = \int \partial_t f(t, x) \, d\mu(x) . $$ {#eq:mct-derivative}
:::

::: proof
Cố định $t \in T$ và cho $h_n \to 0$ với $h_n \ne 0$ và $t + h_n \in T$. Các tỉ sai phân
$$ q_n(x) = \frac{f(t + h_n, x) - f(t, x)}{h_n} $$
đo được và dần tới $\partial_t f(t, x)$, do đó hàm này đo được theo @thm:mfn-limits. Theo định lý giá trị trung bình (@thm:mean-value), $q_n(x) = \partial_t f(c, x)$ với một $c$ nằm giữa $t$ và $t + h_n$, nên $|q_n| \le g$. Theo @thm:mct-dominated,
$$ \frac{F(t + h_n) - F(t)}{h_n} = \int q_n \, d\mu \to \int \partial_t f(t, x) \, d\mu(x) . $$
Điều này đúng với mọi dãy $h_n \to 0$, nên $F'(t)$ tồn tại và được cho bởi @eq:mct-derivative.
:::

Hàm bao chỉ cần đúng gần mỗi điểm. Nếu mỗi $t_0 \in T$ có một khoảng mở $J \ni t_0$ trong $T$ và một hàm khả tích $g_J$ với $|\partial_t f| \le g_J$ trên $J \times X$, hãy áp dụng định lý trên mỗi $J$.

## Tích phân của $e^{-tx} \sin x / x$

::: proposition prop:mct-sinc-laplace
Với mọi $t > 0$, hàm $F$ của @eq:mct-sinc-laplace là
$$ F(t) = \frac{\pi}{2} - \arctan t . $$
:::

::: proof
Cho $f(t, x) = e^{-tx} \frac{\sin x}{x}$ với $x > 0$. Vì $|\sin x| \le x$, ta có $|f(t, x)| \le e^{-tx}$, nên $F(t)$ xác định và $|F(t)| \le \int_0^\infty e^{-tx} \, dx = \frac1t$. Đạo hàm riêng là $\partial_t f(t, x) = -e^{-tx} \sin x$. Trên khoảng $J = (\delta, \infty)$ với $\delta > 0$ nó có hàm bao $e^{-\delta x}$, hàm này khả tích. Theo @thm:mct-parameter-derivative, với $t > 0$,
$$ F'(t) = -\int_0^\infty e^{-tx} \sin x \, dx = -\frac{1}{1 + t^2} , $$
trong đó tích phân cuối có được từ hai lần tích phân từng phần. Vậy $F(t) = C - \arctan t$ với một hằng số $C$. Khi $t \to \infty$, $|F(t)| \le \frac1t \to 0$ và $\arctan t \to \frac{\pi}{2}$, nên $C = \frac{\pi}{2}$.
:::

Khi $t \to 0$, $F(t) \to \frac{\pi}{2}$. Hàm $\frac{\sin x}{x}$ không khả tích Lebesgue trên $(0, \infty)$ (@prop:lint-sinc), nên không hàm bao nào dùng được gần $t = 0$. Nhưng @exr:mct-sinc-limit chỉ ra rằng $F(t)$ dần tới tích phân Riemann suy rộng $\int_0^\infty \frac{\sin x}{x} \, dx$, do đó tích phân này bằng $\frac{\pi}{2}$.

## Hàm gamma

::: example ex:mct-gamma
Hàm gamma khả vi trên $(0, \infty)$, với
$$ \Gamma'(s) = \int_0^\infty x^{s - 1} \ln x \, e^{-x} \, dx . $$
Cho $0 < a < b$. Với $s \in (a, b)$ và $x > 0$ ta có $x^{s - 1} \le x^{a - 1} + x^{b - 1}$, vì $x^{s - 1} \le x^{a - 1}$ khi $x \le 1$ và $x^{s - 1} \le x^{b - 1}$ khi $x \ge 1$. Vậy $\partial_s (x^{s - 1} e^{-x}) = x^{s - 1} \ln x \, e^{-x}$ có hàm bao
$$ g(x) = (x^{a - 1} + x^{b - 1}) \, |\ln x| \, e^{-x} . $$
Gần $0$, $|\ln x| \le C_\varepsilon x^{-\varepsilon}$ với mỗi $\varepsilon > 0$, và với $\varepsilon = \frac{a}{2}$ hàm $g$ không vượt quá một hằng số nhân $x^{a/2 - 1}$, hàm này khả tích trên $(0, 1]$. Gần $\infty$, $e^{-x}$ thắng mọi lũy thừa và lôgarit. Vậy $g$ khả tích, và @thm:mct-parameter-derivative áp dụng được trên $(a, b)$.
:::

::: check chk:mct-parameter
1. Cho $F(t) = \int_0^1 e^{tx} \, dx$. Tìm $F'(0)$ bằng @eq:mct-derivative, và kiểm tra lại với $F(t) = \frac{e^t - 1}{t}$.
2. Trong chứng minh của @prop:mct-sinc-laplace, vì sao hàm bao $e^{-\delta x}$ không dùng được trên toàn bộ $(0, \infty)$?
3. Cho $f(t, x) = \mathbf{1}_{[0, t]}(x)$ trên $[0, 1]$. $F(t) = \int_0^1 f(t, x) \, dx$ có liên tục không? @thm:mct-parameter-continuity có áp dụng được tại $t_0 = \frac12$ không?
:::
