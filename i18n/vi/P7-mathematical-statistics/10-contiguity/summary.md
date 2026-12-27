---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/10-contiguity/summary.md
source_hash: "633cffa2"
translator: agent
reviewed_by: ""
---

- Dãy $Q_n$ liền kề với $P_n$ nếu $P_n(A_n) \to 0$ kéo theo $Q_n(A_n) \to 0$ (@def:cgla-contiguous). Với các mẫu từ những phân phối gần nhau, số $n H^2$ quyết định chúng có tách rời nhau hay không (@prop:cgla-products).
- Bổ đề thứ nhất của Le Cam: tính liền kề đúng khi và chỉ khi mỗi phân phối giới hạn của $dQ_n/dP_n$ dưới $P_n$ có kỳ vọng $1$ (@thm:cgla-first-lemma). Khi lôgarit có giới hạn $N(\mu, \sigma^2)$, điều này có nghĩa là $\mu = -\frac12 \sigma^2$ (@cor:cgla-log-normal).
- Bổ đề thứ ba của Le Cam cho phân phối giới hạn dưới $Q_n$ từ phân phối giới hạn đồng thời dưới $P_n$ (@thm:cgla-third-lemma). Trong trường hợp chuẩn, kỳ vọng dịch chuyển một đoạn bằng hiệp phương sai với lôgarit của tỉ số (@cor:cgla-shift).
- Đạo hàm bậc nhất của $\sqrt{p_\theta}$ trong $L^2$ đủ để cho ta tính chuẩn tiệm cận địa phương (@thm:cgla-lan).
- Hệ số góc của một kiểm định cho biết lực của nó ở gần giả thuyết (@thm:cgla-slope) và cỡ mẫu cần thiết (@lem:cgla-sample-sizes). Từ đó ta được hiệu quả của kiểm định dấu và của các kiểm định Wilcoxon (@thm:cgla-wilcoxon).
- Các thống kê khi bình phương có phân phối giới hạn không trung tâm (@prop:cgla-noncentral).
- Các phân phối giới hạn của một thống kê dưới mọi giả thuyết đối địa phương là các phân phối của một quy tắc ngẫu nhiên hóa chung cho một quan sát từ $N(h, I^{-1})$ (@thm:cgla-representation).
- Với một giả thuyết một phía, không kiểm định nào giữ mức $\alpha$ ở gần $\theta_0$ mà có lực giới hạn lớn hơn kiểm định Wald một phía (@thm:cgla-power-bound).
- Tại đầu mút của một phân phối đều, tốc độ là $n$, và thí nghiệm giới hạn là thí nghiệm mũ (@prop:cgla-uniform).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $z_\alpha$ | $\Phi^{-1}(1 - \alpha)$ | @sec:cgla-opening |
| $s_{\theta_0}$ | đạo hàm theo trung bình bình phương | @sec:cgla-dqm |
| $\Delta_n$ | $n^{-1/2} \sum_i s(X_i)$ | @sec:cgla-lan |
| $L_h$ | phân phối giới hạn dưới $\theta_0 + h/\sqrt n$ | @sec:cgla-representation |
| $\kappa(x, \cdot)$ | hạch của một quy tắc ngẫu nhiên hóa | @sec:cgla-representation |
