---
title: "Cái giá của tính siêu hiệu quả"
source: content/P7-mathematical-statistics/12-convolution-theorem/08-cvlm-superefficiency.md
source_hash: "b24188c9"
translator: agent
reviewed_by: ""
---

Một ước lượng phải trả giá gì cho cái lợi tại một điểm?

## Rủi ro chính xác

Cho $T_n$ là ước lượng @eq:cvlm-hodges cho phân phối $N(\theta, 1)$. Đặt $\mu = \sqrt n \, \theta$ và $c = n^{1/4}$. Biến $Y = \sqrt n \bar X$ có phân phối $N(\mu, 1)$, và $\sqrt n \, T_n$ bằng $Y$ nếu $\lvert Y \rvert \ge c$ và bằng $0$ nếu trái lại.

::: proposition prop:cvlm-hodges (Rủi ro của ước lượng Hodges) {lean="none: dựa trên eq:cvlm-hodges-risk, một bài tập giải tích"}
Đặt $p_0 = \Phi(c - \mu) - \Phi(- c - \mu)$. Khi đó $n E_\theta (T_n - \theta)^2 = r(\mu, c)$ với
$$ \begin{aligned} r(\mu, c) = 1 + (\mu^2 - 1) \, p_0 & + (c - \mu) \varphi_0(c - \mu) \\ & + (c + \mu) \varphi_0(c + \mu) . \end{aligned} $$ {#eq:cvlm-hodges-risk}
Khi $n \to \infty$, số này tiến tới $0$ nếu $\theta = 0$, và tiến tới $1$ với mỗi $\theta \ne 0$ cố định. Nhưng với mọi $n$
$$ \sup_\theta \, n E_\theta (T_n - \theta)^2 \ge \tfrac12 \big( \sqrt n + 1 \big) . $$ {#eq:cvlm-hodges-worst}
:::

::: proof
Đặt $U = Y - \mu$, nên $U \sim N(0, 1)$. Sai số đã nhân với $\sqrt n$ bằng $- \mu$ trên biến cố $- c - \mu < U < c - \mu$, có xác suất $p_0$, và bằng $U$ ở ngoài biến cố này. Đạo hàm của $- x \varphi_0(x)$ là $(x^2 - 1) \varphi_0(x)$. Vậy phần của $E U^2$ trên biến cố này là
$$ p_0 - (c - \mu) \varphi_0(c - \mu) - (c + \mu) \varphi_0(c + \mu) . $$
Lấy $E U^2 = 1$ trừ đi phần này rồi cộng $\mu^2 p_0$. Ta được @eq:cvlm-hodges-risk.

*Các giới hạn.* Với $\mu = 0$, ta có $r(0, c) = 1 - p_0 + 2 c \varphi_0(c) \to 0$ khi $c \to \infty$. Với $\theta \ne 0$, các số $\lvert \mu \rvert - c$ tăng như $\sqrt n$. Do đuôi của phân phối chuẩn, $\mu^2 p_0$ và hai số hạng cuối tiến tới $0$.

*Giá trị lớn nhất.* Lấy $\mu = c$. Khi đó $p_0 = \frac12 - \Phi(-2c)$, và
$$ r(c, c) = \tfrac12 (c^2 + 1) - (c^2 - 1) \Phi(-2c) + 2 c \varphi_0(2c) . $$
Vì $\Phi(-x) \le \varphi_0(x)/x$ với $x > 0$, số hạng ở giữa có độ lớn nhiều nhất là $\frac{c}{2} \varphi_0(2c)$, nhỏ hơn số hạng cuối. Vậy $r(c, c) \ge \frac12 (c^2 + 1)$, và $c^2 = \sqrt n$.
:::

::: example ex:cvlm-hodges-100 (Một trăm dữ liệu)
Cho $n = 100$, nên $c = 3.162$. Tại ngưỡng, $\mu = c$, giá trị là $5.50$, bằng cận dưới @eq:cvlm-hodges-worst với độ chính xác này. Giá trị lớn nhất là $5.58$ tại $\mu = 2.966$.
:::

## Một rủi ro tiến tới 0 có cái giá của nó

::: proposition prop:cvlm-price (Rủi ro tiến tới 0 phải trả giá bằng rủi ro vô hạn) {lean="none: không có trong Mathlib"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$, và cho $\psi \colon \Theta \to \mathbb{R}$ có đạo hàm $\dot\psi \ne 0$ tại $\theta_0$. Giả sử $n E_{\theta_0} (T_n - \psi(\theta_0))^2 \to 0$. Khi đó với mọi $h \in \mathbb{R}^k$
$$ \liminf_{n \to \infty} \, n E_{n,h} \big( T_n - \psi(\theta_0 + \tfrac{h}{\sqrt n}) \big)^2 \ge (\dot\psi h)^2 . $$ {#eq:cvlm-price}
Vậy supremum của $n E_\theta (T_n - \psi(\theta))^2$ trên một lân cận cố định tùy ý của $\theta_0$ tiến tới $\infty$.
:::

::: proof
Theo bất đẳng thức Chebyshev, $S_n = \sqrt n \, (T_n - \psi(\theta_0)) \to 0$ theo xác suất dưới $\theta_0$. Các phân phối dưới $\theta_0 + h/\sqrt n$ liền kề với các phân phối dưới $\theta_0$ (@cor:cgla-linear), nên $S_n \to 0$ theo xác suất cả dưới $\theta_0 + h/\sqrt n$. Theo @eq:cvlm-target, sai số so với đích mới tiến tới $- \dot\psi h$ theo xác suất. Bây giờ @eq:cvlm-lsc với $\ell(x) = x^2$ cho ta @eq:cvlm-price.

Đối với khẳng định cuối, lấy $h = t \dot\psi^{\mathsf T}$ với $t > 0$. Các điểm $\theta_0 + h/\sqrt n$ thuộc mỗi lân cận khi $n$ đủ lớn, và $(\dot\psi h)^2 = t^2 \lvert \dot\psi \rvert^4$ lớn tùy ý.
:::

*Một cái lợi từng phần.* Một ước lượng cũng có thể chỉ được lợi một phần và trả một cái giá bị chặn. Trong mô hình chuẩn, chỉ đổi $\bar X$ thành $0$ nếu $\lvert \bar X \rvert < c/\sqrt n$ với một số $c$ cố định. Rủi ro là $r(\mu, c)$ với mỗi $n$:

| $c$ | giá trị tại $\theta = 0$ | giá trị lớn nhất | tại $\mu =$ |
| --- | --- | --- | --- |
| $1$ | $0.801$ | $1.261$ | $1.73$ |
| $2$ | $0.261$ | $2.538$ | $2.19$ |

Cả hai quy tắc đều siêu hiệu quả tại $0$. Giá trị lớn nhất của chúng lớn hơn $1$. Theo @thm:cvlm-minimax, giá trị này không thể nhỏ hơn $1$.

## Quy tắc James-Stein

Cho dữ liệu có phân phối $N(\theta, \mathbf{1}_3)$, và đặt $T_n = \big( 1 - \frac{1}{n \lvert \bar X \rvert^2} \big) \bar X$. Vì $\sqrt n \bar X \sim N(h, \mathbf{1}_3)$ với $\theta = h/\sqrt n$, vectơ $\sqrt n \, T_n$ là quy tắc James-Stein cho một vectơ chuẩn. Theo @eq:dcsn-james-stein-risk, rủi ro của quy tắc này là, với mọi $n$,
$$ n E_{n,h} \Big\lvert T_n - \frac{h}{\sqrt n} \Big\rvert^2 = 3 - E_h \frac{1}{\lvert X \rvert^2} , \qquad X \sim N(h, \mathbf{1}_3) . $$ {#eq:cvlm-stein}
Từ @eq:dcsn-poisson, ta được:

| $\lvert h \rvert^2$ | $0$ | $1$ | $4$ | $9$ | $25$ | $100$ |
| --- | --- | --- | --- | --- | --- | --- |
| rủi ro | $2.000$ | $2.275$ | $2.680$ | $2.869$ | $2.958$ | $2.990$ |

Rủi ro của $\bar X$ là $3$ với mọi $h$. Vậy $T_n$ tốt hơn tại mọi $h$, mặc dù $\bar X$ hiệu quả tiệm cận. Không định lý nào bị vi phạm:

- Ước lượng $T_n$ không chính quy tại $0$, vì phân phối của sai số của nó phụ thuộc vào $h$.
- Cận minimax với hàm tổn thất $\lvert x \rvert^2$ là $E \lvert Z \rvert^2 = 3$. Supremum của @eq:cvlm-stein theo $h$ cũng là $3$.
- Với riêng một tọa độ, cận là $1$, và cận này đúng với mỗi tọa độ trong ba tọa độ.

Tại một $\theta \ne 0$ cố định, thừa số này chỉ làm $\bar X$ thay đổi một số hạng cấp $\frac1n$, nên $T_n$ chỉ được lợi tại $0$. Dưới các điều kiện của @thm:cvlm-almost-all về mô hình, nếu một ước lượng cho một tham số có phân phối giới hạn tại mọi $\theta$, thì nó siêu hiệu quả nhiều nhất là trên một tập có độ đo $0$.

::: check chk:cvlm-superefficiency
1. Cho $n = 100$. Giá trị của @eq:cvlm-hodges-risk tại $\mu = 10$ gần $1$. Vì sao?
2. Trong @prop:cvlm-price, cho $\dot\psi = 0$. Nêu một ước lượng có $n E_{\theta_0} (T_n - \psi(\theta_0))^2 = 0$ mà rủi ro vẫn bị chặn với mọi $h$.
3. Đối với một trong ba tọa độ, quy tắc James-Stein có thể có rủi ro nhỏ hơn rủi ro của $\bar X$ tại mọi $h$ không?
:::
