---
title: "Tóm tắt"
source: content/G26-convex-geometry/08-isoperimetric/summary.md
source_hash: "8278932f"
translator: agent
reviewed_by: ""
---

- Diện tích mặt của một vật thể lồi là $S(K) = nV(K[n-1], B)$ (@def:isym-surface-area). Nó liên tục và đơn điệu, và với một đa diện lồi, nó là tổng diện tích của các mặt tối đa. Nó bằng dung lượng Minkowski, và nó bằng độ đo Hausdorff của biên, sai khác hằng số $c_{n-1}$ (@prop:isym-surface-area).
- Bất đẳng thức đẳng chu $S(K)^n \ge n^n \kappa_n \operatorname{vol}(K)^{n-1}$ suy ra từ bất đẳng thức thứ nhất của Minkowski, và chỉ các hình cầu cho dấu bằng (@thm:isym-isoperimetric). Cùng cận đó đúng cho dung lượng Minkowski của các tập compact (@cor:isym-content). Độ hụt $\delta(K)$ đo khoảng cách giữa hai vế (@def:isym-deficit).
- Ảnh đối xứng hóa Steiner giữ nguyên thể tích, đơn điệu, và không làm tăng diện tích mặt, đường kính hay bán kính ngoại tiếp (@prop:isym-steiner). Một dãy phép đối xứng hóa thích hợp dần tới hình cầu có cùng thể tích (@thm:isym-convergence), và điều này cho một chứng minh thứ hai của bất đẳng thức.
- Thể tích của một tập compact có đường kính $d$ không vượt quá thể tích của một hình cầu có đường kính $d$ (@thm:isym-isodiametric). Thể tích của một vật thể lồi có bề rộng trung bình $w$ không vượt quá thể tích của một hình cầu có đường kính $w$ (@thm:isym-urysohn).
- Mọi vật thể lồi trong mặt phẳng thỏa $L^2 - 4\pi A \ge \pi^2 (R - r)^2$ (@thm:isym-bonnesen). Chứng minh đếm các điểm mà tại đó các đường tròn cắt biên.
- Trong các đa diện lồi có các pháp tuyến của mặt tối đa cho trước, các đa diện lồi ngoại tiếp một hình cầu có diện tích mặt nhỏ nhất so với thể tích của chúng (@thm:isym-lindelof).
- Với các tập có thể tích hữu hạn, độ hụt của chu vi chặn bình phương của độ bất đối xứng Fraenkel (@thm:isym-stability, phát biểu không chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S(K)$ | diện tích mặt $nV(K[n-1], B)$ của một vật thể lồi | @sec:isym-surface |
| $c_{n-1}$ | hằng số thỏa $\mathcal{H}^{n-1}(\partial K) = c_{n-1} S(K)$ | @sec:isym-surface |
| $B_K$ | hình cầu có cùng thể tích với $K$ | @sec:isym-theorem |
| $\delta(K)$ | độ hụt đẳng chu của $K$ | @sec:isym-theorem |
| $\operatorname{St}_u K$ | ảnh đối xứng hóa Steiner của $K$ theo hướng $u$ | @sec:isym-steiner |
| $r(K)$, $R(K)$ | bán kính nội tiếp và bán kính ngoại tiếp của $K$ | @sec:isym-steiner |
| $\rho(K)$ | chuẩn lớn nhất $\max_{x \in K} \lvert x \rvert$ của một điểm của $K$ | @sec:isym-steiner |
| $\alpha(E)$ | độ bất đối xứng Fraenkel của một tập $E$ | @sec:isym-stability |
| $P(E)$, $\delta_P(E)$ | chu vi của một tập $E$ và độ hụt của nó | @sec:isym-stability |
