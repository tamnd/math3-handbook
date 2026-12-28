---
title: "Bài tập"
source: content/P7-mathematical-statistics/12-convolution-theorem/exercises.md
source_hash: "d325b7f1"
translator: agent
reviewed_by: ""
---

::: exercise exr:cvlm-median {level=1}
Cho $P_\theta = N(\theta, 1)$. Dùng @prop:sdist-quantile-asymptotic để chỉ ra rằng trung vị mẫu là ước lượng chính quy của $\theta$ tại mọi $\theta_0$.
:::

::: exercise exr:cvlm-constant {level=1}
Cho $T_n = \psi(\theta_0)$ với mọi $n$. Tìm phân phối giới hạn của sai số đã nhân với $\sqrt n$ dưới $\theta_0 + h/\sqrt n$. Khi nào $T_n$ chính quy tại $\theta_0$?
:::

::: exercise exr:cvlm-square {level=1}
Cho $P_\theta = N(\theta, 1)$ và $\psi(\theta) = \theta^2$. Tìm $\Sigma$ tại $\theta_0 = 0$. Tìm phân phối giới hạn của $\sqrt n \, (\bar X^2 - \theta^2)$ và của $n (\bar X^2 - \theta^2)$ dưới $h/\sqrt n$.
:::

::: exercise exr:cvlm-poisson {level=1}
Tính cận của @thm:cvlm-minimax cho kỳ vọng $\theta$ của một phân phối Poisson và hàm tổn thất $\lvert x \rvert$. Cận này là bao nhiêu với $\theta_0 = 2$?
:::

::: exercise exr:cvlm-weights {level=2}
Cho $\bar X$ hiệu quả tiệm cận đối với $\theta$ tại $\theta_0$. Chỉ ra rằng tổng $T_n$ của mọi dữ liệu với các trọng số $\frac1n + \frac{1}{n^2}$ cũng hiệu quả tiệm cận. Điều gì xảy ra với các trọng số $\frac1n + n^{-3/2}$?
:::

::: exercise exr:cvlm-half {level=2}
Cho $P_\theta = N(\theta, 1)$, cho $n$ chẵn, và cho $T_n$ là trung bình của $\frac n2$ dữ liệu đầu tiên. Tìm $L$ và $M$ trong @eq:cvlm-convolution. Viết nhiễu $R$ qua các trung bình của hai nửa, và kiểm tra rằng $R$ độc lập với $\Delta_n$.
:::

::: exercise exr:cvlm-log-concave {level=2}
Cho $Z$ có mật độ $p$ trên $\mathbb{R}^m$ với $p(-x) = p(x)$ và $p(\frac{x + y}{2}) \ge \sqrt{p(x) p(y)}$.

1. Chỉ ra rằng @eq:cvlm-anderson đúng với $Z$.
2. Tính $P(\lvert Z + \theta \rvert \le 1)$ với mật độ $\frac12 e^{-\lvert x \rvert}$ và $\theta = 0, 1, 2$.
3. Tìm một mật độ đối xứng trên $\mathbb{R}$ mà đối với nó @eq:cvlm-anderson sai.
:::

::: exercise exr:cvlm-losses {level=2}
Những hàm nào có hình bát, và trong các hàm đó, những hàm nào lồi?

1. Hàm $\min \{x^2, 1\}$ trên $\mathbb{R}$;
2. Hàm $\sqrt{\lvert x \rvert}$ trên $\mathbb{R}$;
3. Hàm $\sqrt{\lvert x_1 \rvert} + \sqrt{\lvert x_2 \rvert}$ trên $\mathbb{R}^2$;
4. Hàm $\lvert x - 1 \rvert$ trên $\mathbb{R}$.
:::

::: exercise exr:cvlm-cut-zero {level=2}
Cho $P_\theta = N(\theta, 1)$ và $T_n = \max \{\bar X, 0\}$.

1. Chỉ ra rằng $T_n$ không chính quy tại $\theta_0 = 0$, và tìm phân phối giới hạn của nó tại một điểm $\theta_0 > 0$.
2. Tính $n E_{n,h} (T_n - h/\sqrt n)^2$ với $\theta_0 = 0$ dưới dạng một hàm của $h$. So sánh supremum của hàm này trên $h \ge 0$ và trên $h < 0$ với $1$.
3. Giả sử đã biết rằng $\theta \ge 0$. Có áp dụng được @thm:cvlm-minimax tại $\theta_0 = 0$ không?
:::

::: exercise exr:cvlm-correlation {level=2}
Cho $P$ là phân phối của một cặp $(X, Y)$ có các mômen bậc bốn hữu hạn, các kỳ vọng $0$, các phương sai $1$ và hệ số tương quan $\rho$. Dọc theo các đường cong $dP_{t,g} = (1 + t g) \, dP$, tìm đạo hàm của hệ số tương quan tại $t = 0$, và viết đạo hàm này dưới dạng $E_P [a g]$. Tìm cận khi không có mô hình, và cận khi $P$ là một phân phối chuẩn. Ước lượng nào chính quy và đạt cận đó?
:::

::: exercise exr:cvlm-not-symmetric {level=3}
Cho $Z \sim N(0, \Sigma)$, và cho $C \subseteq \mathbb{R}^m$ đóng và lồi, nhưng không đối xứng. Đặt $F(\theta) = P(Z + \theta \in C)$.

1. Chỉ ra rằng $F((1 - \lambda) \theta + \lambda \theta') \ge F(\theta)^{1 - \lambda} F(\theta')^\lambda$ với $0 < \lambda < 1$.
2. Cho $m = 1$, $\Sigma = 1$ và $C = [0, 2]$. Hàm $F$ lớn nhất ở đâu? So sánh với $F(0)$. Vậy điều kiện $C$ chứa $0$ không đủ cho @eq:cvlm-anderson.
3. Bây giờ cho $C$ đối xứng. Chỉ ra rằng $t \mapsto F(t \theta)$ không tăng với $t \ge 0$.
:::

::: exercise exr:cvlm-uniform {level=3}
Cho $P_\theta$ là phân phối đều trên $(0, \theta)$, và cho $\theta_0 > 0$. Ta gọi $T_n$ là chính quy với tốc độ $n$ nếu có một phân phối $L$ sao cho $n (T_n - \theta_0 + \frac hn) \Rightarrow L$ dưới $\theta_0 - \frac hn$ với mọi $h \ge 0$.

1. Cho $Y$ có phân phối mũ với kỳ vọng $\theta_0$. Dùng @prop:cgla-uniform và bổ đề thứ ba để chỉ ra rằng dọc theo một dãy con, $E \big[ e^{iuS} \mathbf{1}\{Y > h\} \big] = e^{-iuh - h/\theta_0} \varphi_L(u)$ đối với một cặp $(S, Y)$ có $S \sim L$, với mọi $h \ge 0$.
2. Chỉ ra rằng $S + Y$ và $Y$ độc lập. Vậy $L$ là tích chập của phân phối của $- Y$ với một phân phối $M$.
3. Tìm $M$ đối với giá trị lớn nhất $\max X_i$ và đối với $\frac{n + 1}{n} \max X_i$. Với ước lượng nào thì kỳ vọng của bình phương dưới $L$ nhỏ hơn?
:::

::: exercise exr:cvlm-ball {level=3}
Cho $X \sim N(h, 1)$ với $\lvert h \rvert \le c$, trong đó $c$ đã biết.

1. Chỉ ra rằng một quy tắc $b X$ với một số $b$ thích hợp có rủi ro lớn nhất đối với tổn thất bình phương là $\frac{c^2}{1 + c^2}$. Vậy rủi ro minimax trên hình cầu này không vượt quá số đó.
2. Ước lượng nào cho kỳ vọng $\theta$ của phân phối chuẩn có $n E_{n,h} (T_n - \frac{h}{\sqrt n})^2 \le \frac{c^2}{1 + c^2}$ với mọi $\lvert h \rvert \le c$ và mọi $n$? Vì sao điều này không mâu thuẫn với @thm:cvlm-minimax?
:::

::: exercise exr:cvlm-van-trees {level=3}
Cho $\psi \colon \Theta \to \mathbb{R}$ khả vi liên tục trên một tập mở $\Theta \subseteq \mathbb{R}^k$, giả sử mô hình thỏa mãn các điều kiện thông tin, và cho $I = I(\theta_0)$ khả nghịch.

1. Với một vectơ $v$, xét mô hình $t \mapsto P_{\theta_0 + t v}$ với một tham số. Đối với tổn thất bình phương, @cor:unbi-local cho cận dưới nào khi bán kính $c$ trong hệ quả đó tiến tới $\infty$?
2. Chỉ ra rằng $v$ tốt nhất cho ta $\dot\psi I^{-1} \dot\psi^{\mathsf T}$.
3. So sánh kết quả với @thm:cvlm-minimax: các điều kiện, các hàm tổn thất và tập các tham số.
:::

::: exercise exr:cvlm-almost-all {level=4 source=vandervaart1997}
Chứng minh @thm:cvlm-almost-all với $k = m = 1$ và $\psi(\theta) = \theta$. Cố định một khoảng compact $K \subset \Theta$ và đặt $g_n(\theta) = E_\theta \, e^{iu \sqrt n (T_n - \theta)}$ và $g(\theta) = \varphi_{L_\theta}(u)$.

1. Chỉ ra rằng $\int_K \lvert g_n(\theta + \frac{h}{\sqrt n}) - g(\theta) \rvert \, d\theta \to 0$ với mọi $u$ và $h$ thực.
2. Tìm một dãy con chung sao cho với hầu hết mọi $\theta \in K$ và mọi $u$ và $h$ hữu tỉ, hàm dưới dấu tích phân tiến tới $0$.
3. Dùng chứng minh của @thm:cvlm-convolution để kết thúc.
:::

::: exercise exr:cvlm-cut-third {level=2 compute=true}
Đổi ngưỡng của ước lượng Hodges thành $n^{-1/3}$. Tính $n E T_n^2$ tại $\theta = 0$ và giá trị lớn nhất của $n E_\theta (T_n - \theta)^2$ với $n = 100$, $10^4$ và $10^6$. So sánh giá trị lớn nhất với $n = 10^6$ ở đây với giá trị lớn nhất ứng với ngưỡng $n^{-1/4}$ và $n = 10^4$, và giải thích điều bạn thấy.
:::

::: exercise exr:cvlm-interval-lean {level=3 lean=true}
Chứng minh @eq:cvlm-anderson cho các khoảng trên đường thẳng: với $c \ge 0$, dưới $N(0, 1)$, khối lượng của khoảng $[t - c, t + c]$ không vượt quá khối lượng của $[-c, c]$.

```lean
import Mathlib

open ProbabilityTheory MeasureTheory Set

example (c t : ℝ) (hc : 0 ≤ c) :
    gaussianReal 0 1 (Icc (t - c) (t + c)) ≤ gaussianReal 0 1 (Icc (-c) c) := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy một bạn cùng lớp.** Dùng @fig:cvlm-hodges để giải thích vì sao một giới hạn với mỗi $\theta$ cố định nói được rất ít về $\theta$ xấu nhất với một $n$ cho trước.
- **Thảo luận.** Một đồng nghiệp gán giá trị $0$ cho mọi ước lượng nhỏ hơn một ngưỡng. Báo cáo nên nói gì về các sai số ở gần ngưỡng?
- **Dự án.** Chọn một mô hình có hai tham số, ví dụ các phân phối Weibull. Tính hàm điểm hiệu quả của một trong hai tham số, và kiểm tra hai ước lượng bằng @alg:cvlm-efficiency.
