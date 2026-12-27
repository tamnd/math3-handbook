---
title: Tóm tắt
source: content/P6-stochastic-calculus/07-girsanov/summary.md
source_hash: "262511c3"
translator: agent
reviewed_by: ""
---

- Một độ trôi là một sự thay đổi trọng số trên các quỹ đạo: $B_t - t/2$ đạt tới $1$ với xác suất $e^{-1} = 0.3679$, và đó là trung bình của trọng số $e^{-1/2 - T_1/8}$ của thời điểm chạm mức $T_1$ của $B$ (@eq:girs-opening). Các trọng số ước lượng xác suất này từ $10000$ thời điểm chạm mức với sai số chuẩn $0.0022$, so với $0.0048$ của các quỹ đạo mô phỏng trực tiếp (@ex:girs-opening-weights).
- Với $\mathbb{Q} \ll \mathbb{P}$, quá trình mật độ $Z_t = \mathbb{E}[d\mathbb{Q}/d\mathbb{P} \mid \mathcal{F}_t]$ là một martingale khả tích đều (@def:girs-density-process), các trung bình có điều kiện dưới $\mathbb{Q}$ tuân theo công thức Bayes (@prop:girs-bayes), và một quá trình mật độ dương liên tục có dạng $\mathcal{E}(L)$ với $L = \int dZ/Z$ (@prop:girs-exponential-form).
- Định lý Girsanov: dưới $\mathbb{Q} = \mathcal{E}(L)_T \cdot \mathbb{P}$, mỗi martingale địa phương liên tục $M$ trở thành $\langle M, L \rangle^T$ cộng với một $\mathbb{Q}$-martingale địa phương, với cùng các móc (@thm:girs-girsanov). Vậy $B - \int \theta \, ds$ là một chuyển động Brown dưới $\mathbb{Q}$ (@cor:girs-brownian).
- Tiêu chuẩn Novikov: $\mathbb{E} \exp(\frac12 \langle L \rangle_T) < \infty$ làm cho $\mathcal{E}(L)^T$ là một martingale khả tích đều (@thm:girs-novikov). Không có điều kiện này, trung bình có thể giảm: $1/\lvert B \rvert$ trong $\mathbb{R}^3$ là một hàm mũ ngẫu nhiên có trung bình $0.6827$ tại $t = 1$ (@ex:girs-strict).
- Định lý Cameron-Martin: với $h$ thuộc không gian Cameron-Martin $H$, phân phối của $B + h$ có mật độ $\exp(I_h - \frac12 \lVert h \rVert_H^2)$ đối với độ đo Wiener (@thm:girs-cameron-martin). Một phép đổi độ đo sang quá trình Ornstein-Uhlenbeck cho $\mathbb{E} \exp(-\frac12 \int_0^1 B_s^2 \, ds) = (\cosh 1)^{-1/2} = 0.8050$ (@prop:girs-quadratic-functional).
- Với một độ trôi Borel bị chặn, $dX = b(X) \, dt + dB$ có một nghiệm yếu, duy nhất theo phân phối, và phân phối của nó trên $[0, n]$ có mật độ tường minh đối với chuyển động Brown (@thm:girs-weak-existence).
- Với độ trôi $\mu$, thời điểm chạm mức $a$ có mật độ $a (2 \pi t^3)^{-1/2} e^{-(a - \mu t)^2/(2t)}$, tức phân phối Gauss nghịch đảo khi $\mu > 0$ (@prop:girs-inverse-gaussian). Với $\mu < 0$, mức được đạt tới với xác suất $e^{-2 \lvert \mu \rvert a}$ (@prop:girs-negative-drift).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{Q}$ | một độ đo xác suất thứ hai trên cùng một không gian, thường tương đương với $\mathbb{P}$ | @sec:girs-density |
| $Z_t$ | quá trình mật độ $\mathbb{E}[d\mathbb{Q}/d\mathbb{P} \mid \mathcal{F}_t]$ | @sec:girs-density |
| $\theta$ | độ trôi mà định lý Girsanov khử đi | @sec:girs-girsanov |
| $H$ | không gian Cameron-Martin gồm các hàm $h$ liên tục tuyệt đối với $h(0) = 0$ và $h'$ thuộc $L^2[0, 1]$ | @sec:girs-cameron-martin |
| $\mathbb{W}_h$ | phân phối của $B + h$ trên $C[0, 1]$ với một hàm $h$ thuộc không gian Cameron-Martin | @sec:girs-cameron-martin |
| $I_h$ | tích phân Wiener $\int_0^1 h'(s) \, dB_s$ như một hàm Borel của quỹ đạo | @sec:girs-cameron-martin |
