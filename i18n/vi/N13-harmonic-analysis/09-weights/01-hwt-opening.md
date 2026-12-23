---
title: "Những độ đo nào?"
source: content/N13-harmonic-analysis/09-weights/01-hwt-opening.md
source_hash: "94e0aeaf"
translator: agent
reviewed_by: ""
---

Cho $w > 0$ là một hàm đo được trên $\mathbb{R}^n$, và cho $1 < p < \infty$. Ta hỏi có hay không một hằng số $C$ với
$$ \int (Mf)^p \, w \, dx \le C \int |f|^p \, w \, dx \qquad \text{với mọi hàm đo được } f . $$ {#eq:hwt-question}

## Hai hàm thử

Cho $n = 1$, $p = 2$ và $w(x) = |x|^a$.

::: example ex:hwt-test (Cả hai giới hạn với $p = 2$ trên đường thẳng)
*Quá kỳ dị tại $0$.* Cho $a \le -1$ và $f = 1_{[1, 2]}$. Với $|x| < 1$ hình cầu $(x - 3, x + 3)$ chứa $[1, 2]$, nên $Mf(x) \ge \frac16$. Vế phải của @eq:hwt-question không quá $C$, vì $|x|^a \le 1$ trên $[1, 2]$. Vế trái ít nhất là $\frac{1}{36} \int_{-1}^1 |x|^a \, dx = \infty$.

*Quá nhỏ tại $0$.* Cho $a \ge 1$, và cho $f(x) = \frac{1}{|x| \log (1/|x|)}$ với $|x| < \frac12$ và $f = 0$ ở nơi khác. Vì ở đó $|x|^{a - 2} \le |x|^{-1}$,
$$ \int |f|^2 \, |x|^a \, dx \le 2 \int_0^{1/2} \frac{dx}{x \log^2 (1/x)} = \frac{2}{\log 2} . $$
Nhưng $\int_0^{1/2} f \, dx = \infty$, vì $-\log \log \frac1x$ là một nguyên hàm của $f$ trên $(0, \frac12)$. Vậy $Mf(x) = \infty$ với mỗi $x$, và $Mf$ không thuộc $L^2(|x|^a \, dx)$. Do đó một hàm trong $L^2(|x|^a \, dx)$ không nhất thiết khả tích địa phương.
:::

Với $p$ và $n$ tổng quát câu trả lời có cùng dạng.

::: proposition prop:hwt-power (Các hàm trọng lũy thừa) {lean="none: Mathlib has the integral of a power of the norm, but no weighted bound of a maximal function"}
Cho $1 < p < \infty$ và $a \in \mathbb{R}$. Toán tử $M$ bị chặn trên $L^p(\mathbb{R}^n)$ với độ đo $|x|^a \, dx$ khi và chỉ khi $-n < a < n(p - 1)$.
:::

Ví dụ trên là điều kiện cần với $p = 2$ và $n = 1$. Phần còn lại nằm trong @exr:hwt-power, cùng với @thm:hwt-muckenhoupt.

## Điều chung của các hàm thử

Giả sử @eq:hwt-question đúng với một $w$ nào đó. Cho $Q$ là một hình lập phương và cho $f \ge 0$ triệt tiêu ở ngoài $Q$. Với $x \in Q$ hình cầu có tâm $x$ và bán kính $\sqrt n \, \ell(Q)$ chứa $Q$, sai khác một tập có độ đo không. Vậy
$$ Mf(x) \ge \frac{1}{\omega_n n^{n/2}} \, f_Q \qquad (x \in Q) . $$ {#eq:hwt-lower}
Đặt $w(E) = \int_E w \, dx$, là độ đo của một tập $E$. Theo @eq:hwt-question
$$ (f_Q)^p \, w(Q) \le C \, (\omega_n n^{n/2})^p \int_Q f^p \, w \, dx . $$ {#eq:hwt-test-cube}
Bất đẳng thức này khó đúng nhất nếu $f$ lớn ở nơi $w$ nhỏ. Ta chọn $f$ sao cho $f^p w = f$ trên $Q$, tức là $f = w^{-1/(p - 1)}$. Khi đó tích phân ở vế phải là $|Q| f_Q$. Nếu $f_Q$ hữu hạn, ta chia và được
$$ \Big( \frac{1}{|Q|} \int_Q w \, dx \Big) \Big( \frac{1}{|Q|} \int_Q w^{-1/(p - 1)} \, dx \Big)^{p - 1} \le C \, (\omega_n n^{n/2})^p . $$ {#eq:hwt-necessary}
Vậy một cận cho $M$ cho một cận chung cho các tích này trên mọi hình lập phương. Với $w = |x|^a$ trên $[0, 1]$ thừa số thứ nhất vô hạn khi $a \le -1$, và thừa số thứ hai vô hạn khi $a \ge p - 1$. Đây là hai giới hạn của mệnh đề.

::: definition def:hwt-weight (Hàm trọng) {lean="none: Mathlib uses measures with a density and has no name for these functions"}
Một **hàm trọng** là một hàm $w$ khả tích địa phương trên $\mathbb{R}^n$ với $0 < w(x) < \infty$ với hầu hết mọi $x$. Không gian $L^p(w)$ là không gian $L^p$ của độ đo $w \, dx$, với $\lVert f \rVert_{L^p(w)} = \big( \int |f|^p \, w \, dx \big)^{1/p}$.
:::

Độ đo $w \, dx$ là một độ đo Radon, và nó có cùng các tập có độ đo không như $dx$. Trong Chương 1 một hàm trọng có thể bằng $0$ trên một tập. Từ đây trở đi nó dương hầu khắp nơi. Nói riêng $L^\infty(w) = L^\infty$, và “hầu khắp nơi” chỉ có một nghĩa.

::: check chk:hwt-opening
1. Với những $a$ nào $M$ bị chặn trên $L^3(\mathbb{R}^2)$ với độ đo $|x|^a \, dx$?
2. Cho $w = 1$ trên $[0, 1]$ và $w = 0$ ở nơi khác. Vì sao @eq:hwt-question không đúng với $w$ này?
3. Trong @eq:hwt-necessary việc $f_Q$ hữu hạn được dùng ở đâu, và ta có thể làm gì nếu chưa biết điều đó?
:::
