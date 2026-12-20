---
title: Tóm tắt
source: content/P3-probability-theory/08-large-deviations/summary.md
source_hash: "1598567b"
translator: agent
reviewed_by: ""
---

- Xác suất để một đồng xu cân đối cho ít nhất $xn$ lần ngửa trong $n$ lần tung, với $x > \frac12$, giảm như $e^{-nI(x)}$ với $I(x) = x \log(2x) + (1 - x)\log(2(1 - x))$ (@eq:ldev-coin-bounds). Xấp xỉ chuẩn cho số mũ sai ở xa kỳ vọng (@pit:ldev-clt-tails).
- Hàm sinh tích lũy $\Lambda(\theta) = \log \mathbb{E}[e^{\theta X}]$ là lồi (@def:ldev-cumulant, @prop:ldev-convex). Biến đổi Legendre $I(x) = \sup_\theta (\theta x - \Lambda(\theta))$ của nó là hàm tốc độ (@def:ldev-rate). Hàm này lồi, nửa liên tục dưới, và chỉ bằng $0$ tại kỳ vọng (@prop:ldev-rate-properties). @prop:ldev-rate-table liệt kê nó cho các phân phối Bernoulli, Poisson, chuẩn và mũ, và @alg:ldev-rate tính nó.
- Cận trên Cramér (@thm:ldev-upper): $\mathbb{P}(S_n \ge nx) \le e^{-nI(x)}$ với $x \ge m$, với mọi $n$. Bất đẳng thức Hoeffding là cùng cận đó với hàm tốc độ nhỏ hơn @eq:ldev-hoeffding-rate.
- Phân phối nghiêng $\mu_\theta(dy) = e^{\theta y - \Lambda(\theta)} \mu(dy)$ có kỳ vọng $\Lambda'(\theta)$ và phương sai $\Lambda''(\theta)$ (@def:ldev-tilted, @prop:ldev-tilted-mean). Nó làm cho một biến cố hiếm trở thành điển hình, và trọng số $e^{-\theta S_n + n\Lambda(\theta)}$ bù lại cho phép đổi này.
- Định lý Cramér (@thm:ldev-cramer): các phân phối của $S_n/n$ thỏa mãn nguyên lý độ lệch lớn với hàm tốc độ $I$ (@def:ldev-ldp), và $\frac1n \log \mathbb{P}(S_n \ge nx) \to -I(x)$. Cận dưới nghiêng tới kỳ vọng $x$ rồi áp dụng luật yếu.
- Entropy tương đối $H(\nu \mid \mu) = \sum_a \nu_a \log(\nu_a/\mu_a)$ ít nhất là $0$, và dấu bằng chỉ xảy ra khi $\nu = \mu$ (@def:ldev-relative-entropy, @prop:ldev-gibbs). Phương pháp kiểu chặn xác suất của mỗi phân phối thực nghiệm bởi $e^{-nH(\nu \mid \mu)}$, sai khác một thừa số $(n + 1)^k$ (@prop:ldev-types-count).
- Định lý Sanov (@thm:ldev-sanov): phân phối thực nghiệm trên một bảng chữ cái hữu hạn thỏa mãn nguyên lý độ lệch lớn với hàm tốc độ $H(\cdot \mid \mu)$. Theo nguyên lý co, hàm tốc độ Cramér là entropy tương đối nhỏ nhất của một phân phối có kỳ vọng $x$, đạt được tại phân phối nghiêng (@thm:ldev-contraction).
- Ước lượng nghiêng của một xác suất hiếm có phương sai tương đối không quá $e^{-nI(x)}/p - 1$, với đồng xu thì đại lượng này tăng không nhanh hơn $n + 1$ (@prop:ldev-importance, @alg:ldev-tilted). Bất đẳng thức Lundberg chặn xác suất phá sản bởi $e^{-Ru}$ (@prop:ldev-lundberg). Thông tin Chernoff @eq:ldev-chernoff-information là số mũ sai số của kiểm định tỉ số hợp lý giữa hai phân phối.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Lambda(\theta)$ | hàm sinh tích lũy $\log \mathbb{E}[e^{\theta X}]$ | @sec:ldev-legendre |
| $D_\Lambda$ | tập các $\theta$ với $\Lambda(\theta) < \infty$ | @sec:ldev-legendre |
| $I(x)$ | hàm tốc độ, biến đổi Legendre của $\Lambda$ | @sec:ldev-rare |
| $\mu_\theta$, $\mathbb{P}_\theta$ | phân phối nghiêng và xác suất nghiêng | @sec:ldev-tilting |
| $W$ | trọng số $e^{-\theta S_n + n\Lambda(\theta)}$ | @sec:ldev-tilting |
| $r$ | cận dưới cốt yếu của $X_1$ | @sec:ldev-cramer |
| $s$ | cận trên cốt yếu của $X_1$ | @sec:ldev-cramer |
| $H(\nu \mid \mu)$ | entropy tương đối của $\nu$ đối với $\mu$ | @sec:ldev-sanov |
| $h(\nu)$ | entropy $-\sum_a \nu_a \log \nu_a$ | @sec:ldev-sanov |
| $L_n$, $T_n(\nu)$ | phân phối thực nghiệm và lớp kiểu của $\nu$ | @sec:ldev-sanov |
| $\Delta$ | đơn hình các phân phối trên một bảng chữ cái hữu hạn | @sec:ldev-sanov |
| $\psi(u)$, $R$ | xác suất phá sản và số mũ Lundberg | @sec:ldev-uses |
| $C$ | thông tin Chernoff của hai phân phối | @sec:ldev-uses |
