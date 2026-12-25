---
title: "Tóm tắt"
source: content/N20-geometric-measure-theory/10-varifolds-allard/summary.md
source_hash: "f88bf994"
translator: agent
reviewed_by: ""
---

- Một varifold là một độ đo Radon trên các cặp gồm một điểm và một mặt phẳng (@def:vrfd-varifold). Một mặt có số bội cho một varifold khả trường, và các giới hạn có thể có nhiều hướng tại một điểm (@ex:vrfd-zigzag).
- Biến phân bậc nhất $\int \operatorname{div}_S X \, dV$ là đạo hàm của khối lượng (@thm:vrfd-first-variation). Với một mặt trơn, nó là $- \int \vec H \cdot X$ cộng với một số hạng trên biên (@prop:vrfd-smooth).
- Với $|\vec H| \le \Lambda$, hàm $e^{\Lambda r} r^{-m} \lVert V \rVert(B(x, r))$ không giảm (@thm:vrfd-monotonicity). Vậy mật độ tồn tại và nửa liên tục trên (@cor:vrfd-density).
- Các khối lượng bị chặn cho một dãy con hội tụ, và các cận cho độ cong trung bình chuyển qua giới hạn (@thm:vrfd-compactness).
- Độ cao chặn độ nghiêng (@lem:vrfd-caccioppoli). Một varifold nguyên gần phẳng là một đồ thị Lipschitz, sai khác một tập có độ đo $C E$ (@lem:vrfd-lipschitz-approximation).
- Đồ thị này gần như điều hòa, nên độ dôi giảm theo hệ số $\theta^{2\alpha}$ (@thm:vrfd-decay). Khi lặp lại tại mỗi điểm, điều này cho một đồ thị lớp $C^{1,\alpha}$ (@thm:vrfd-allard).
- Các điểm chính quy tạo thành một tập mở và trù mật (@cor:vrfd-dense), nhưng tập kỳ dị có thể có độ đo dương (@ex:vrfd-big-singular).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbf{G}(n, m)$, $P_S$ | không gian các không gian con tuyến tính $m$ chiều của $\mathbb{R}^n$, và phép chiếu trực giao lên $S$ | @sec:vrfd-varifolds |
| $\lVert V \rVert$ | độ đo trọng lượng của một varifold $V$ | @sec:vrfd-varifolds |
| $\mathbf{v}(M, \theta)$ | varifold của một tập $M$ với số bội $\theta$ | @sec:vrfd-varifolds |
| $\operatorname{div}_S X$ | divergence của trường $X$ dọc theo mặt phẳng $S$ | @sec:vrfd-first-variation |
| $\delta V$ | biến phân bậc nhất của $V$ | @sec:vrfd-first-variation |
| $\vec{H}$ | độ cong trung bình suy rộng | @sec:vrfd-first-variation |
| $E(x, r, T)$ | độ dôi nghiêng trong $B(x, r)$ đối với mặt phẳng $T$ | @sec:vrfd-excess |
