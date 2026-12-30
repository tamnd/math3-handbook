---
title: "Cần bao nhiêu mẫu"
source: content/C13-monte-carlo-methods/04-importance-sampling/04-imps-sample-size.md
source_hash: "86e0609e"
translator: agent
reviewed_by: ""
---

Phương sai @eq:imps-variance cho biết sai số giảm nhanh thế nào khi $n$ đã lớn. Phương sai này có thể vô hạn, hoặc lớn đến mức nó không cho biết điều gì có ích tại những $n$ mà ta có thể chi trả. Chatterjee và Diaconis đã tìm ra một câu trả lời chặt hơn: cỡ mẫu phải vào khoảng $e^L$, trong đó $L$ là entropy tương đối của phân phối mục tiêu đối với phân phối đề xuất [@chatterjee2018, Theorem 1.1]. Mục này chứng minh hai cận của họ.

## Entropy tương đối

Giả sử $q > 0$ ở mọi nơi mà $\pi > 0$, và cho $Y$ có mật độ $\pi$. Khi đó $\pi$ có mật độ $w$ đối với $q$, và [[relative-entropy|entropy tương đối]] của $\pi$ đối với $q$ là

$$ L = H(\pi \mid q) = \int \pi \log \frac{\pi}{q} \, d\lambda = \mathbb{E} \log w(Y) , $$

như trong @def:ldev-relative-entropy. Ta giả sử $L$ hữu hạn. Theo bất đẳng thức Jensen cho hàm lôgarit lõm, $L \le \log \mathbb{E} w(Y) = \log \mathbb{E}_q w^2$. Vậy $e^L \le \mathbb{E}_q w^2$, và phương sai $\operatorname{Var}_q w = \mathbb{E}_q w^2 - 1$ có thể lớn hơn $e^L$ rất nhiều.

Chatterjee và Diaconis viết $\mu$ cho phân phối đề xuất, $\nu$ cho phân phối mục tiêu và $\rho = d\nu/d\mu$ cho trọng số. Dưới đây, $I_n(f) = \hat{\theta}_n$ là ước lượng của @def:imps-estimator, $I_n(1) = \frac{1}{n}\sum_i w(X_i)$ ước lượng $\pi(1) = 1$, và $\lVert f \rVert = \pi(f^2)^{1/2}$.

::: theorem thm:imps-chatterjee-diaconis (Cỡ mẫu của Chatterjee và Diaconis) {lean="none: the relative entropy is InformationTheory.klDiv; the theorem is not in Mathlib"}
Giả sử $q > 0$ ở mọi nơi mà $\pi > 0$, $L = H(\pi \mid q)$ hữu hạn, $n \ge 1$, và đặt $t = \log n - L$.

1. Nếu $t \ge 0$ và $\pi(f^2) < \infty$, thì

   $$ \mathbb{E} \lvert I_n(f) - \pi(f) \rvert \le \lVert f \rVert \Big( e^{-t/4} + 2 \sqrt{\mathbb{P}\big(\log w(Y) > L + t/2\big)} \Big) . $$

2. Nếu $s = -t \ge 0$, thì với mọi $\delta \in (0, 1)$,

   $$ \mathbb{P}\big( I_n(1) \ge 1 - \delta \big) \le e^{-s/2} + \frac{\mathbb{P}\big(\log w(Y) \le L - s/2\big)}{1 - \delta} . $$
:::

Vậy $n = e^{L + t}$. Cận thứ nhất nói rằng $e^{L + t}$ mẫu là đủ khi $\log w(Y)$ hiếm khi vượt quá $L + t/2$. Cận thứ hai nói rằng $e^{L - s}$ mẫu là quá ít khi $\log w(Y)$ hiếm khi nhỏ hơn $L - s/2$: khi đó, với xác suất cao, $I_n(1)$ nhỏ hơn 1 rất nhiều, và vì vậy giá trị ước lượng của mọi kỳ vọng đều sai. Cả hai cận đều cần $\log w(Y)$ tập trung gần kỳ vọng $L$ của nó.

::: proof
*Kế hoạch.* Với cận trên, ta cắt $f$ ở nơi trọng số lớn. Phần đã cắt có phương sai nhỏ, và phần còn lại có kỳ vọng nhỏ. Với cận dưới, bất đẳng thức Markov chỉ ra rằng không có trọng số lớn nào xuất hiện, và tổng các trọng số nhỏ thì nhỏ.

*Phần 1, phép cắt.* Đặt $a = e^{L + t/2}$ và $h = f \mathbf{1}\{w \le a\}$. Khi đó

$$ \mathbb{E} \lvert I_n(f) - \pi(f) \rvert \le \mathbb{E} \lvert I_n(f) - I_n(h) \rvert + \mathbb{E} \lvert I_n(h) - \pi(h) \rvert + \lvert \pi(h) - \pi(f) \rvert . $$

Đặt $\varepsilon = \mathbb{P}(w(Y) > a) = \mathbb{P}(\log w(Y) > L + t/2)$.

*Các trọng số lớn.* Theo bất đẳng thức Cauchy-Schwarz dưới $\pi$, $\lvert \pi(f) - \pi(h) \rvert = \lvert \pi(f \mathbf{1}\{w > a\}) \rvert \le \lVert f \rVert \sqrt{\varepsilon}$. Với số hạng thứ nhất, áp dụng @prop:imps-unbiased cho $\lvert f \rvert \mathbf{1}\{w > a\}$:

$$ \mathbb{E} \lvert I_n(f) - I_n(h) \rvert \le \mathbb{E}\big[ w(X_1) \lvert f(X_1) \rvert \mathbf{1}\{w(X_1) > a\} \big] = \pi\big( \lvert f \rvert \mathbf{1}\{w > a\} \big) \le \lVert f \rVert \sqrt{\varepsilon} . $$

*Phần đã cắt.* $I_n(h)$ là ước lượng không chệch của $\pi(h)$, nên sai số tuyệt đối trung bình không quá độ lệch chuẩn. Vì $w \le a$ ở những nơi $h \ne 0$,

$$ \mathbb{E} \lvert I_n(h) - \pi(h) \rvert \le \Big( \frac{\mathbb{E}_q[w^2 h^2]}{n} \Big)^{1/2} \le \Big( \frac{a \, \mathbb{E}_q[w f^2]}{n} \Big)^{1/2} = \lVert f \rVert \sqrt{a/n} . $$

Ở đây $\mathbb{E}_q[w f^2] = \pi(f^2)$ theo @prop:imps-unbiased. Cuối cùng $a/n = e^{L + t/2 - L - t} = e^{-t/2}$. Cộng ba số hạng lại ta được phần 1.

*Phần 2.* Đặt $a = e^{L - s/2}$. Nếu $I_n(1) \ge 1 - \delta$, thì hoặc có một $w(X_i) > a$, hoặc mọi $w(X_i) \le a$ và $\frac{1}{n}\sum_i w(X_i)\mathbf{1}\{w(X_i) \le a\} \ge 1 - \delta$. Theo bất đẳng thức Markov và $\mathbb{E}_q w = 1$, mỗi $\mathbb{P}(w(X_i) > a) \le 1/a$, nên biến cố thứ nhất có xác suất không quá $n/a = e^{-s/2}$. Lại theo bất đẳng thức Markov, biến cố thứ hai có xác suất không quá

$$ \frac{\mathbb{E}_q[w \mathbf{1}\{w \le a\}]}{1 - \delta} = \frac{\mathbb{P}(w(Y) \le a)}{1 - \delta} = \frac{\mathbb{P}(\log w(Y) \le L - s/2)}{1 - \delta} . $$
:::

Chứng minh này theo [@chatterjee2018, Section 4]. Phép cắt tại $a = e^{L + t/2}$ là bước chính: nó đổi một phương sai có thể vô hạn lấy một xác suất đuôi của $\log w(Y)$.

## Một phép dịch Gauss

Cho phân phối mục tiêu là $\mathcal{N}(a, 1)$ và phân phối đề xuất là $\mathcal{N}(0, 1)$, với $a > 0$. Khi đó $w(x) = e^{ax - a^2/2}$. Với $Y \sim \mathcal{N}(a, 1)$, $\log w(Y) = aY - a^2/2$ có phân phối $\mathcal{N}(a^2/2, a^2)$, nên $L = a^2/2$. Trong $\mathbb{R}^d$ với vectơ dịch $a$, cùng phép tính đó cho $L = \lvert a \rvert^2/2$. Phương sai lớn hơn rất nhiều: $\mathbb{E}_q w^2 = e^{a^2} = (e^L)^2$.

Lấy $a = 3$ và $f = 1$, nên $\theta = 1$, $L = 4.5$ và $e^L = 90$. Khi đó $\mathbb{P}(\log w(Y) > L + t/2) = \mathbb{P}(Z > t/6)$, và cận của phần 1 là $e^{-t/4} + 2\sqrt{\mathbb{P}(Z > t/6)}$. Chương trình đã chạy 200 bản sao của $I_n(1)$, với các hạt giống $(2026, 100 + k)$ cho $k = 0, \dots, 199$.

| $n$ | $\log n$ | trung bình của $\lvert I_n(1) - 1 \rvert$ | $\sqrt{\operatorname{Var}_q w/n}$ | cận của phần 1 |
| --- | --- | --- | --- | --- |
| $10$ | $2.30$ | $1.06$ | $28.5$ | không có, $t < 0$ |
| $10^2$ | $4.61$ | $0.696$ | $9.00$ | $2.38$ |
| $10^3$ | $6.91$ | $0.451$ | $2.85$ | $1.72$ |
| $10^4$ | $9.21$ | $0.209$ | $0.900$ | $1.24$ |
| $10^5$ | $11.51$ | $0.129$ | $0.285$ | $0.870$ |
| $10^6$ | $13.82$ | $0.044$ | $0.090$ | $0.588$ |

Độ lệch chuẩn $\sqrt{\operatorname{Var}_q w/n}$ lớn hơn sai số quan sát được tại mọi $n$ của bảng, gấp $6.3$ lần tại $n = 10^3$ và vẫn gấp $2.0$ lần tại $n = 10^6$. Ở đây $\log w(Y)$ có độ lệch chuẩn $a = 3$, so với kỳ vọng $L = 4.5$, nên nó không tập trung, và cận không chặt. Với $a$ lớn hơn, tỉ số $a/L = 2/a$ nhỏ hơn, và ngưỡng chặt hơn. @fig:imps-sample-size cho thấy điều này, và @exr:imps-cd-sharp chứng minh rằng ngưỡng là chặt khi $a \to \infty$.

::: figure fig:imps-sample-size {fig=c13-imps-sample-size width=0.85}
Trung bình của $\lvert I_n(1) - 1 \rvert$ trên 100 lần chạy, theo $\log n$, với các phép dịch Gauss $a = 2$, $3$ và $4$. Các vạch đứng ngắn đánh dấu $\log n = L = a^2/2$. Mỗi đường cong bắt đầu ở trên 1 và giảm khi $n$ tăng. Với $a = 4$, đường cong nằm giữa $0.8$ và $1.05$ từ $\log n = 2$ đến $\log n = 7$, rồi giảm xuống $0.28$ tại $n = 10^6$. Một trăm lần chạy này không phải là các lần chạy của bảng, và với các trọng số nặng như vậy, các trung bình của chúng khác nhau một chút.
:::

::: pitfall pit:imps-small-error-bar (Một mẫu nhỏ che giấu một phương sai lớn)
Dưới mức $n = e^L$, mẫu thường không chứa trọng số lớn nào. Khi đó lần chạy cho thấy một phương sai mẫu nhỏ của các số hạng, và một thanh sai số nhỏ hơn thực tế rất nhiều. Giá trị ước lượng $I_n(1)$ của 1 là phép kiểm tra tốt nhất: một giá trị nhỏ hơn 1 rất nhiều là dấu hiệu cho thấy $n$ quá nhỏ.
:::

::: check chk:imps-sample-size

1. Với phép dịch Gauss trong $\mathbb{R}^{10}$ với $a = (1, \dots, 1)$, $L$ bằng bao nhiêu, và cần khoảng bao nhiêu mẫu?
2. Vì sao $\mathbb{E} \lvert I_n(h) - \pi(h) \rvert$ không quá độ lệch chuẩn của $I_n(h)$?
3. Chỉ ra rằng $L \ge 0$, và dấu bằng chỉ xảy ra khi $\pi = q$ hầu khắp nơi.
:::
