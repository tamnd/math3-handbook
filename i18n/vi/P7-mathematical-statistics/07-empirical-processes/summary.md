---
title: "Tóm tắt"
source: content/P7-mathematical-statistics/07-empirical-processes/summary.md
source_hash: "d62d19dc"
translator: agent
reviewed_by: ""
---

- Nếu với mỗi $\varepsilon$ chỉ cần hữu hạn ngoặc trong $L_1(P)$ (@thm:dnkc-gc-bracketing), hoặc nếu các số phủ đều là hữu hạn và hàm bao khả tích (@thm:dnkc-gc-vc), thì ta có một luật số lớn đều.
- Nếu các phần dưới đồ thị có số chiều VC là $d$ thì các số phủ không vượt quá $(4/\varepsilon)^{7d}$ (@prop:dnkc-vc-subgraph).
- Sự hội tụ của các vectơ cùng với tính đồng liên tục tiệm cận cho sự hội tụ yếu trong $\ell^\infty(T)$ (@thm:dnkc-criterion).
- Điều kiện entropy đều cùng với một hàm bao có bình phương khả tích làm cho một lớp là lớp Donsker (@thm:dnkc-donsker).
- Với một phân phối liên tục, $\sqrt n \, \sup_t \lvert F_n(t) - F(t) \rvert \Rightarrow \sup \lvert B \rvert$, với hàm phân phối $K$ (@thm:dnkc-kolmogorov). Với hai mẫu có cùng cỡ, ta có phân phối chính xác (@thm:dnkc-two-samples).
- Một đạo hàm Hadamard chuyển một phân phối giới hạn qua một ánh xạ (@thm:dnkc-functional-delta), chẳng hạn đến các phân vị (@thm:dnkc-quantile-process).
- Một tiêu chuẩn Lipschitz có điểm gãy cho tốc độ $\sqrt n$ và một giới hạn chuẩn (@thm:dnkc-lipschitz). Nói chung, độ lớn của quá trình trên các hình cầu nhỏ cho ta tốc độ (@thm:dnkc-rate). Với khoảng tốt nhất, tốc độ là $n^{1/3}$ (@prop:dnkc-cube-root).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert z \rVert_{\mathcal{F}}$, $\lVert f \rVert_{Q,2}$ | $\sup_f \lvert z(f) \rvert$, chuẩn trong $L_2(Q)$ | @sec:dnkc-glivenko |
| $N(\mathcal{F}, L_2(Q), \varepsilon)$, $N_{[\,]}(\mathcal{F}, L_1(P), \varepsilon)$ | số phủ và số ngoặc | @sec:dnkc-glivenko |
| $\ell^\infty(T)$, $E^*$, $P^*$ | các hàm bị chặn, kỳ vọng ngoài và xác suất ngoài | @sec:dnkc-weak |
| $G_P$ | cầu Brown theo $P$, một quá trình Gauss có hiệp phương sai $P f g - P f \, P g$ | @sec:dnkc-donsker |
| $J(a)$ | tích phân entropy đến $a$ | @sec:dnkc-donsker |
| $K(x)$ | $P(\sup \lvert B \rvert \le x)$ với một cầu Brown $B$ | @sec:dnkc-kolmogorov |
| $\varphi_\theta'$ | đạo hàm Hadamard | @sec:dnkc-functional-delta |
