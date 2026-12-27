---
title: "Ước lượng chính quy"
source: content/P7-mathematical-statistics/12-convolution-theorem/02-cvlm-regular.md
source_hash: "b1d56357"
translator: agent
reviewed_by: ""
---

Phân phối giới hạn của một ước lượng tốt không nên thay đổi khi tham số dịch chuyển một chút.

## Bối cảnh

Trong các mục từ 12.2 đến 12.8, các dữ liệu $X_1, X_2, \ldots$ độc lập và có phân phối $P_\theta$, $\theta \in \Theta \subseteq \mathbb{R}^k$, và $\theta_0$ là một điểm trong của $\Theta$. Mô hình khả vi theo trung bình bình phương tại $\theta_0$ (@def:cgla-dqm) với hàm điểm $s = s_{\theta_0}$ và thông tin $I = E_{\theta_0} [s \, s^{\mathsf T}]$. Theo @thm:cgla-lan, mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$, với
$$ \Delta_n = \frac{1}{\sqrt n} \sum_{i=1}^n s(X_i) \Rightarrow N(0, I) \quad \text{dưới } \theta_0 . $$

Cụm từ “dưới $\theta_0 + h/\sqrt n$” có nghĩa là: dưới phân phối $P^n_{\theta_0 + h/\sqrt n}$ của $n$ dữ liệu. Phân phối này tồn tại với $n$ lớn. Ta viết $E_{n,h}$ cho kỳ vọng dưới phân phối này.

Ta ước lượng $\psi(\theta)$, trong đó $\psi \colon \Theta \to \mathbb{R}^m$ khả vi tại $\theta_0$. Đạo hàm của $\psi$ là ma trận $\dot\psi$ cỡ $m \times k$. Vậy với mỗi $h \in \mathbb{R}^k$
$$ \sqrt n \, \big( \psi(\theta_0 + h/\sqrt n) - \psi(\theta_0) \big) \to \dot\psi h . $$ {#eq:cvlm-target}
Một ước lượng $T_n$ là một hàm đo được của $X_1, \ldots, X_n$ với giá trị trong $\mathbb{R}^m$. Ước lượng cũng có thể dùng một số ngẫu nhiên độc lập với dữ liệu và có cùng một phân phối với mọi $\theta$. Việc này không làm thay đổi các tỉ số hợp lý, nên các chứng minh vẫn như cũ.

## Định nghĩa

::: definition def:cvlm-regular (Ước lượng chính quy)
Các $T_n$ là **ước lượng chính quy** của $\psi$ tại $\theta_0$ nếu có một phân phối chung $L$ trên $\mathbb{R}^m$ sao cho với mọi $h \in \mathbb{R}^k$
$$ \sqrt n \, \big( T_n - \psi(\theta_0 + h/\sqrt n) \big) \Rightarrow L \quad \text{dưới } \theta_0 + h/\sqrt n . $$ {#eq:cvlm-regular}
:::

Phân phối $L$ có thể phụ thuộc vào $\theta_0$, nhưng không phụ thuộc vào $h$. Gọi $S_n = \sqrt n \, (T_n - \psi(\theta_0))$ là sai số so với đích cũ. Theo @eq:cvlm-target, hai sai số khác nhau một lượng $\dot\psi h + o(1)$. Vậy $T_n$ chính quy với phân phối giới hạn $L$ khi và chỉ khi với mọi $h$
$$ S_n \Rightarrow S + \dot\psi h \quad \text{dưới } \theta_0 + h/\sqrt n , \qquad S \sim L . $$ {#eq:cvlm-shift}

::: example ex:cvlm-regular (Trung bình mẫu, trung vị và ước lượng Hodges)
Lấy $P_\theta = N(\theta, 1)$ và $\psi(\theta) = \theta$. Sai số $\sqrt n \, (\bar X - \theta)$ có phân phối $N(0, 1)$ với mọi $\theta$ và mọi $n$. Vậy trung bình mẫu chính quy tại mỗi $\theta_0$ với $L = N(0, 1)$. Phân phối của sai số của trung vị cũng không phụ thuộc vào $\theta$. Phân phối này có giới hạn $N(0, \frac\pi2)$, nên trung vị chính quy (@exr:cvlm-median).

Cho $T_n$ là ước lượng Hodges và $\theta_0 = 0$. Dưới $h/\sqrt n$, biến $\sqrt n \bar X$ có phân phối $N(h, 1)$. Vậy xác suất của $\lvert \sqrt n \bar X \rvert \ge n^{1/4}$ tiến tới $0$, và $T_n = 0$ với xác suất tiến tới $1$. Do đó
$$ \sqrt n \, ( T_n - h/\sqrt n ) \to - h \quad \text{theo xác suất dưới } h/\sqrt n . $$ {#eq:cvlm-hodges-limit}
Giới hạn phụ thuộc vào $h$, nên $T_n$ không chính quy tại $0$ (@fig:cvlm-regular). Tại mỗi $\theta_0 \ne 0$, ước lượng này chính quy: dưới $\theta_0 + h/\sqrt n$, xác suất của $T_n \ne \bar X$ tiến tới $0$.
:::

::: figure fig:cvlm-regular {fig=p7-cvlm-regular width=0.98 panels=2}
Hàm phân phối của $\sqrt n \, (T_n - h/\sqrt n)$, tức sai số đã nhân với $\sqrt n$, dưới $h/\sqrt n$ với $n = 100$ giá trị từ $N(h/\sqrt n, 1)$. (a) Trung bình mẫu: một đường cong chung cho mọi $h$. (b) Ước lượng Hodges với $h = 0$ (nét liền), $h = 1$ (nét đứt) và $h = 2$ (nét chấm). Phần lớn khối lượng nằm tại điểm $-h$.
:::

## Các ước lượng gần như là tổng

Nhiều ước lượng là các tổng, sai khác một sai số nhỏ (@def:dlth-asymptotically-linear). Với chúng, bổ đề thứ ba của Le Cam cho ta câu trả lời.

::: proposition prop:cvlm-linear-regular (Ước lượng tuyến tính tiệm cận) {lean="none: Mathlib không có mô hình thống kê"}
Cho $a \colon \mathcal{X} \to \mathbb{R}^m$ với $E_{\theta_0} a = 0$ và $E_{\theta_0} \lvert a \rvert^2 < \infty$, và giả sử
$$ \sqrt n \, (T_n - \psi(\theta_0)) = \frac{1}{\sqrt n} \sum_{i=1}^n a(X_i) + o_P(1) \quad \text{dưới } \theta_0 . $$ {#eq:cvlm-linear}
Khi đó $T_n$ là ước lượng chính quy của $\psi$ tại $\theta_0$ khi và chỉ khi
$$ E_{\theta_0} [ a \, s^{\mathsf T} ] = \dot\psi . $$ {#eq:cvlm-condition}
Trong trường hợp này, $L = N(0, E_{\theta_0} [a \, a^{\mathsf T}])$.
:::

::: proof
Đặt $C = E_{\theta_0} [a \, s^{\mathsf T}]$. Theo phần 2 của @cor:cgla-linear, dưới $\theta_0 + h/\sqrt n$, vế trái của @eq:cvlm-linear hội tụ tới $N(C h, E_{\theta_0} [a \, a^{\mathsf T}])$. Kết hợp với @eq:cvlm-target, sai số so với đích mới hội tụ tới
$$ N \big( (C - \dot\psi) h , \; E_{\theta_0} [a \, a^{\mathsf T}] \big) . $$
Các phân phối chuẩn có kỳ vọng khác nhau là khác nhau. Vậy giới hạn là như nhau với mọi $h \in \mathbb{R}^k$ khi và chỉ khi $(C - \dot\psi) h = 0$ với mọi $h$.
:::

Hàm $a$ là [[influence-function|hàm ảnh hưởng]] của ước lượng. Đối với các ước lượng không chệch, điều kiện @eq:cvlm-condition là bước đầu tiên để đi đến cận thông tin (@lem:unbi-interchange).

::: example ex:cvlm-mean-sum (Hai tổng trong mô hình chuẩn)
Cho $P_\theta = N(\theta, 1)$ và $\theta_0 = 0$, nên $s(x) = x$. Trung bình mẫu có $a(x) = x$ và $E_0 [a s] = 1 = \dot\psi$. Ước lượng $\frac12 \bar X$ có $a(x) = \frac12 x$ và $E_0 [a s] = \frac12$. Ước lượng này không chính quy tại $0$. Dưới $h/\sqrt n$, sai số đã nhân với $\sqrt n$ của ước lượng này có phân phối $N(-\frac12 h, \frac14)$.
:::

::: check chk:cvlm-regular
1. Cho $T_n$ là ước lượng chính quy của $\psi$ tại $\theta_0$ với phân phối giới hạn $L$. Ước lượng $T_n + 1/\sqrt n$ có chính quy không? Phân phối giới hạn của nó là gì? Ước lượng $T_n + 1/n$ có chính quy không?
2. Với $P_\theta = N(\theta, 1)$, $\theta_0 = 0$ và $\psi(\theta) = \theta$, đặt $a(x) = b x^3$. Với $b$ nào thì @eq:cvlm-condition đúng? Phương sai của $L$ là bao nhiêu?
3. Cho $\dot\psi = 0$. Chỉ ra rằng $T_n = \psi(\theta_0)$ chính quy.
:::
