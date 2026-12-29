---
title: "Tóm tắt"
source: content/D9-boolean-functions/08-sharp-thresholds/summary.md
source_hash: "b23a0ce3"
translator: agent
reviewed_by: ""
---

- Một tập trên không tầm thường $A$ có $\mu_p(A)$ tăng ngặt từ $0$ đến $1$. Các điểm $p_t$ của nó, xác suất tới hạn $p_c = p_{1/2}$ của nó và cửa sổ $W(\varepsilon) = p_{1 - \varepsilon} - p_\varepsilon$ của nó được so sánh với $\lambda_c = \min(p_c, 1 - p_c)$ (@def:shth-window).
- Các hàm $\varphi_S$ tạo thành một cơ sở trực chuẩn theo $\mu_p$ (@prop:shth-basis). Với $f = 1_A$, $\sum_{S \ni i} \hat{f}(S)^2 = \sigma^2 \operatorname{Inf}_i^{(p)}[A]$ (@cor:shth-influence-fourier). Các tài liệu chuẩn hóa độ ảnh hưởng theo bốn cách (@pit:shth-normalization).
- Công thức Margulis-Russo: với một tập trên, $\frac{d}{dp} \mu_p(A) = \mathbf{I}^{(p)}[A]$ (@thm:shth-margulis-russo). Cùng với bất đẳng thức Poincaré, công thức này chỉ ra rằng $\operatorname{logit}(\mu_p) - \operatorname{logit}(p)$ không bao giờ giảm (@cor:shth-window).
- Với một tập bắc cầu, $p(1 - p) \mathbf{I}^{(p)}[A] \ge \mu(1 - \mu) \ln n/(40 \ln(1/\lambda))$ (@thm:shth-kkl). Các hàm bộ lạc cho thấy cỡ này là đúng.
- Định lý Friedgut-Kalai: một tập trên bắc cầu không tầm thường có $W(\varepsilon) \le 320 \ln(1/\varepsilon) \lambda_c \ln(1/\lambda_c)/\ln n$ (@thm:shth-friedgut-kalai). Vậy các tập trên bắc cầu và các tính chất đồ thị tăng với $\ln(1/\lambda_c) = o(\ln n)$ có một ngưỡng sắc (@cor:shth-sharp, @cor:shth-graphs).
- Tam giác có $n p_t \to (6 \ln(1/(1 - t)))^{1/3}$ và một ngưỡng thô, với $W(0.1)/p_c \to 0.9584$ (@prop:shth-triangle). Tính liên thông có một ngưỡng sắc, với $W(\varepsilon) \ln n/p_c \to d_{1 - \varepsilon} - d_\varepsilon$.
- Một cửa sổ rộng chứa một điểm tại đó $p \mathbf{I}^{(p)}[A]$ bị chặn (@lem:shth-coarse-point). Theo định lý Friedgut, một tính chất đồ thị tăng có độ ảnh hưởng bị chặn theo nghĩa này thì gần một DNF đơn điệu có độ rộng bị chặn (@thm:shth-friedgut).
- Không chứng minh ở đây: các định lý của Bourgain và Hatami, tính siêu co toàn cục (global hypercontractivity), và một bản thảo tuyên bố chứng minh giả thuyết Friedgut.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_p(A)$ | xác suất của $A$ khi mỗi bit bằng $1$ với xác suất $p$ | @sec:shth-opening |
| $p_t(A)$ | số $p$ duy nhất với $\mu_p(A) = t$, cho một tập trên không tầm thường | @sec:shth-opening |
| $\lambda_c$ | $\min(p_c, 1 - p_c)$ | @sec:shth-opening |
| $W_A(\varepsilon)$ | cửa sổ $p_{1 - \varepsilon}(A) - p_\varepsilon(A)$ | @sec:shth-opening |
| $\varphi_S$ | đặc trưng lệch $p$, tích của các $(x_i - p)/\sigma$ theo $i \in S$ | @sec:shth-basis |
| $\hat{f}(S)$ | hệ số lệch $p$ $\mathbb{E}_{\mu_p}[f \varphi_S]$ | @sec:shth-basis |
| $\operatorname{Inf}_i^{(p)}[A]$ | xác suất theo $\mu_p$ để $i$ là tọa độ then chốt đối với $A$ | @sec:shth-basis |
| $\mathbf{I}^{(p)}[A]$ | tổng của các $\operatorname{Inf}_i^{(p)}[A]$ | @sec:shth-basis |
| $\operatorname{logit}(u)$ | $\ln(u/(1 - u))$ với $0 < u < 1$ | @sec:shth-russo |
| $\lambda$ | $\min(p, 1 - p)$, xác suất nhỏ hơn của một bit | @sec:shth-kkl |
