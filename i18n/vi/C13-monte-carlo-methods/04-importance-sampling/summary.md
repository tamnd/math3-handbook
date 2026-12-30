---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/04-importance-sampling/summary.md
source_hash: "871aed59"
translator: agent
reviewed_by: ""
---

- Ước lượng lấy mẫu quan trọng $\hat{\theta}_n = \frac{1}{n}\sum_i w(X_i) f(X_i)$ với $w = \pi/q$ không chệch khi $q > 0$ ở mọi nơi mà $f\pi \ne 0$, và phương sai của nó là $\sigma_q^2/n$ (@prop:imps-unbiased). Với $f \ge 0$, mật độ $q^* = f\pi/\pi(f)$ cho phương sai 0 (@prop:imps-zero-variance).
- Với các trọng số chưa chuẩn hóa, ước lượng tự chuẩn hóa là vững, và $\sqrt{n}(\tilde{\theta}_n - \theta)$ dần tới $\mathcal{N}(0, \tau^2)$ (@thm:imps-self-normalized). Độ chệch của nó có cấp $1/n$ (@prop:imps-bias).
- Cỡ mẫu phải vào khoảng $e^L$, với $L = H(\pi \mid q)$: nhiều mẫu hơn thì đủ, và ít mẫu hơn thì thất bại khi $\log w(Y)$ luôn gần kỳ vọng của nó (@thm:imps-chatterjee-diaconis).
- Cỡ mẫu hiệu dụng thỏa $\mathrm{ESS}_n/n \to 1/(1 + \chi^2(\pi \| q))$ (@prop:imps-ess-limit). Nó không thể nhìn thấy một vùng mà $q$ không bao giờ đến.
- Phép nghiêng với kỳ vọng $a$ có hiệu quả lôgarit cho $\mathbb{P}(S_n \ge na)$ (@thm:imps-log-efficiency). Ước lượng Siegmund $e^{-\gamma S_\tau}$ của một xác suất phá sản có phương sai tương đối không quá $e^{2\gamma b} - 1$ với mọi $u$ (@thm:imps-siegmund).
- Một hỗn hợp phòng vệ chặn các trọng số bởi $1/a$ (@prop:imps-defensive). Lấy mẫu quan trọng nhiều đề xuất không chệch (@prop:imps-mis-unbiased), và quy tắc kinh nghiệm cân bằng gần với cách gán trọng số tốt nhất (@thm:imps-balance-heuristic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q$ | mật độ đề xuất | @sec:imps-estimator |
| $w = \pi/q$ | trọng số quan trọng | @sec:imps-estimator |
| $w_u$ | trọng số sai khác một hằng số | @sec:imps-self-normalized |
| $\sigma_q^2$ | phương sai của một số hạng $w(X)f(X)$ dưới $q$ | @sec:imps-estimator |
| $\tilde{\theta}_n$ | ước lượng tự chuẩn hóa | @sec:imps-self-normalized |
| $\tau^2$ | phương sai giới hạn của ước lượng tự chuẩn hóa | @sec:imps-self-normalized |
| $L$ | entropy tương đối $H(\pi \mid q)$ | @sec:imps-sample-size |
| $\mathrm{ESS}_n$ | cỡ mẫu hiệu dụng | @sec:imps-ess |
| $\chi^2(\pi \| q)$ | khoảng cách khi bình phương | @sec:imps-ess |
| $\lambda$ | phép nghiêng, chỉ trong @sec:imps-tilting; ở những chỗ khác, $d\lambda$ là độ đo Lebesgue | @sec:imps-tilting |
| $R_n$ | giá trị ghi lại của một lần chạy cho một biến cố hiếm | @sec:imps-tilting |
| $\gamma$ | nghiệm Cramér | @sec:imps-siegmund |
| $\psi(u)$ | xác suất phá sản | @sec:imps-siegmund |
| $q_a$ | hỗn hợp phòng vệ $a\pi + (1 - a)q$ | @sec:imps-mixtures |
