---
title: Tóm tắt
source: content/P3-probability-theory/10-martingales/summary.md
source_hash: "f244abd4"
translator: agent
reviewed_by: ""
---

- Không có quy tắc nào về tiền cược hay thời điểm dừng biến một trò chơi công bằng thành có lợi, trừ khi có một đại lượng nào đó không bị chặn. Chiến lược gấp đôi thắng $1$ hầu chắc chắn, nhưng chỉ với tiền cược không bị chặn.
- Một martingale là một quá trình thích nghi khả tích với $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] = X_n$ (@def:mart-martingale). Các tổng, các bình phương trừ đi phương sai, các tích của những thừa số có kỳ vọng $1$ và các kỳ vọng có điều kiện của một biến cho các martingale (@prop:mart-examples). Các hàm lồi cho các martingale dưới (@prop:mart-convex).
- Phép biến đổi bởi một quá trình khả đoán là một martingale (@thm:mart-transform), và một martingale dừng cũng vậy (@prop:mart-stopped).
- Định lý dừng tùy chọn bảo toàn kỳ vọng tại các thời điểm dừng bị chặn, và tại các thời điểm dừng không bị chặn khi $\mathbb{E}[\tau] < \infty$ với số gia bị chặn, hoặc khi $\tau < \infty$ hầu chắc chắn và quá trình dừng bị chặn (@thm:mart-optional-stopping). Nó cho các xác suất phá sản và thời gian kéo dài của trò chơi (@prop:mart-gambler-ruin) và thời gian chờ $\sum_j m^j$ của một từ (@prop:mart-abracadabra).
- Các đẳng thức Wald cho $\mathbb{E}[S_\tau] = \mathbb{E}[\xi_1] \mathbb{E}[\tau]$ và $\mathbb{E}[S_\tau^2] = \sigma^2 \mathbb{E}[\tau]$ (@thm:mart-wald), và các cận cho thời điểm thoát trung bình (@prop:mart-exit-time).
- Mỗi quá trình thích nghi khả tích bằng $X_0$ cộng một martingale cộng một quá trình khả đoán (@thm:mart-doob-decomposition). Bất đẳng thức cực đại Doob (@thm:mart-doob-maximal) và bất đẳng thức $L^p$ của Doob (@thm:mart-doob-lp) chặn cực đại bởi điểm cuối.
- Một martingale có số gia bị chặn bởi $c_k$ có đuôi Gauss $e^{-s^2/(2 \sum c_k^2)}$, và mỗi hàm của các biến độc lập có hiệu bị chặn cũng vậy (@prop:mart-azuma).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\mathcal{F}_n)$ | một bộ lọc | @sec:mart-martingales |
| $\mathcal{F}_\tau$ | σ-đại số của quá khứ tại thời điểm dừng $\tau$ | @sec:mart-stopping |
| $(H \cdot X)_n$ | phép biến đổi martingale của $X$ bởi $H$ | @sec:mart-transforms |
| $\tau \wedge n$, $\tau \vee \sigma$ | cực tiểu và cực đại | @sec:mart-stopping |
| $X_\tau$ | giá trị của $X$ tại thời điểm dừng $\tau$ | @sec:mart-stopping |
| $X^\tau$ | quá trình $X$ dừng tại $\tau$, với $X^\tau_n = X_{\tau \wedge n}$ | @sec:mart-stopping |
| $\rho$ | tỉ số $q/p$ trong bài toán phá sản của con bạc | @sec:mart-optional-stopping |
| $r_i$, $k_i$ | xác suất phá sản và thời gian kéo dài trung bình xuất phát từ $i$ | @sec:mart-optional-stopping |
| $A_n$ | quá trình bù trong phân tích Doob | @sec:mart-doob |
| $\langle M \rangle_n$ | biến phân bậc hai khả đoán | @sec:mart-doob |
| $\bar X_n$ | cực đại tích lũy $\max_{k \le n} X_k$ | @sec:mart-doob |
