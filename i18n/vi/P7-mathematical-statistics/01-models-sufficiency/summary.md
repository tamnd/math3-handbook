---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/01-models-sufficiency/summary.md
source_hash: "229a7a9b"
translator: agent
reviewed_by: ""
---

- Một mô hình bị trội có một hỗn hợp đếm được $P^*$ của các phân phối của nó với cùng các tập không đáng kể (@lem:smod-halmos-savage).
- $T$ là đủ nếu một hạch cho phân phối của $X$ khi biết $T$ với mọi $\theta$ (@def:smod-sufficient). Khi đó $T$ và một số ngẫu nhiên tạo ra một mẫu mới (@prop:smod-simulate).
- Với các mật độ, điều này có nghĩa là $p_\theta = g_\theta(T) \, h$ (@thm:smod-factorization).
- Các tỉ số của mật độ cho một thống kê đủ cực tiểu, và mỗi mô hình bị trội trên một tập Borel của $\mathbb{R}^m$ có một thống kê như vậy (@thm:smod-minimal-ratio, @prop:smod-minimal-exists).
- Trong một họ mũ, $\nabla A(\eta) = E_\eta T$ và $\nabla^2 A(\eta) = \operatorname{Cov}_\eta T$, và khi họ đủ hạng, ánh xạ trung bình là đơn ánh trên phần trong của $\Xi$ (@thm:smod-cumulants).
- Một tập mở các tham số làm cho $T$ đầy đủ (@thm:smod-full-rank-complete). Với họ tất cả các phân phối có mật độ, mẫu đã sắp xếp là đầy đủ (@thm:smod-order-complete).
- Một thống kê đủ và đầy đủ bị chặn là cực tiểu (@thm:smod-bahadur), và nó độc lập với mọi thống kê phụ trợ (@thm:smod-basu).
- Khi biết $T$, phân phối của $U$ có một tham số $\theta$ và không có $\zeta$ (@thm:smod-conditional-family).
- Ước lượng hợp lý cực đại tồn tại khi và chỉ khi $\bar t$ nằm trong phần trong của giá lồi, và nó là nghiệm của $\nabla A(\eta) = \bar t$ (@prop:smod-mle).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P^*$ | hỗn hợp $\sum_j 2^{-j} P_{\theta_j}$ | @sec:smod-models |
| $P_\theta^T$ | phân phối của $T$ dưới $P_\theta$ | @sec:smod-sufficiency |
| $\kappa(t, B)$ | phân phối của $X$ khi biết $T = t$ | @sec:smod-sufficiency |
| $\Xi$ | không gian tham số tự nhiên, với phần trong $\Xi^\circ$ | @sec:smod-exponential |
| $A(\eta)$ | lôgarit hằng số chuẩn hóa | @sec:smod-exponential |
| $K$ | giá lồi của $T$ | @sec:smod-computing |
