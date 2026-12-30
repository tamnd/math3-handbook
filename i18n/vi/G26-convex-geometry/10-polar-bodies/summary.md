---
title: "Tóm tắt"
source: content/G26-convex-geometry/10-polar-bodies/summary.md
source_hash: "4af18c80"
translator: agent
reviewed_by: ""
---

- Đa giác đều $m$ cạnh có tích thể tích $m^2 \sin^2(\pi/m)$, nhỏ hơn $\pi^2$ và dần tới $\pi^2$ (@eq:plbd-polygons). Tích của hình vuông phụ thuộc vào tâm của phép lấy tập cực (@eq:plbd-square).
- Phép lấy tập cực đảo ngược các bao hàm thức và biến $TA$ thành $(T^{\mathsf T})^{-1} A^\circ$ (@prop:plbd-polar-rules). Nếu $0 \in \operatorname{int} K$, thì $K^{\circ\circ} = K$ (@thm:plbd-bipolar), $h_K$ là phiếm hàm Minkowski của $K^\circ$, và $\operatorname{vol}(K^\circ) = \frac1n \int h_K^{-n} \, d\sigma$ (@prop:plbd-radial). Trong một không gian con, phép lấy tập cực biến thiết diện thành hình chiếu (@prop:plbd-sections).
- Hàm $\Phi_K(z) = \operatorname{vol}((K - z)^\circ)$ lồi ngặt trên $\operatorname{int} K$ và dần tới $\infty$ tại biên. Điểm cực tiểu của nó, điểm Santaló $s(K)$, là điểm duy nhất mà tại đó vật thể cực có trọng tâm tại $0$ (@thm:plbd-santalo-point). Tích thể tích $\mathcal{P}(K)$ không thay đổi qua các ánh xạ afin khả nghịch.
- Một phép đối xứng hóa Steiner không làm giảm $M(K)$ (@prop:plbd-steiner-step), theo @lem:plbd-one-dimensional và bất đẳng thức Brunn-Minkowski. Giới hạn trong Chương 8 cho $\mathcal{P}(K) \le \kappa_n^2$ (@thm:plbd-blaschke-santalo), và dấu bằng chỉ xảy ra với các ellipsoid (@thm:plbd-equality).
- Các vật thể không điều kiện có $\mathcal{P}(K) \ge 4^n/n!$ (@thm:plbd-unconditional). Các đa diện Hanner đạt đến giá trị này (@prop:plbd-hanner), nên trong số chiều tổng quát có nhiều vật thể đạt đến nó.
- Trong mặt phẳng, $\mathcal{P}(K) \ge 27/4$, và $\mathcal{P}(K) \ge 8$ nếu $K = -K$ (@thm:plbd-plane). Mỗi bước của chứng minh di chuyển một đỉnh của một đa giác (@lem:plbd-vertex). Các zonoid có $\mathcal{P}(K) \ge 4^n/n!$ (@thm:plbd-zonoids), theo @lem:plbd-moment và phép quy nạp.
- Trong số chiều tổng quát, $\operatorname{vol}(K) \operatorname{vol}(K^\circ) > 2^{-n} \kappa_n^2$ với $K = -K$ (@thm:plbd-bourgain-milman), và giả thuyết đối xứng đúng trong $\mathbb{R}^3$ (@thm:plbd-dimension-three). Cả hai kết quả được phát biểu mà không chứng minh.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\kappa_n$ | thể tích của hình cầu đơn vị $B$ trong $\mathbb{R}^n$ | @sec:plbd-opening |
| $K^\circ$ | tập cực của một tập $K$, gồm các $y$ có $\langle x, y \rangle \le 1$ với mọi $x \in K$ | @sec:plbd-polar |
| $\lVert x \rVert_K$ | phiếm hàm Minkowski của một vật thể lồi $K$ với $0 \in \operatorname{int} K$ | @sec:plbd-polar |
| $\rho_K$ | hàm bán kính $1/\lVert u \rVert_K$ của $K$ | @sec:plbd-polar |
| $\Phi_K(z)$ | thể tích của $(K - z)^\circ$ với $z \in \operatorname{int} K$ | @sec:plbd-santalo-point |
| $s(K)$ | điểm Santaló của $K$, là điểm cực tiểu của $\Phi_K$ | @sec:plbd-santalo-point |
| $M(K)$ | giá trị nhỏ nhất của $\Phi_K$ | @sec:plbd-santalo-point |
| $\mathcal{P}(K)$ | tích thể tích $\operatorname{vol}(K) M(K)$ | @sec:plbd-santalo-point |
| $\operatorname{St}_u K$ | ảnh đối xứng hóa Steiner của $K$ theo hướng $u$ | @sec:plbd-inequality |
| $K_+$ | phần của $K$ nằm trong góc tọa độ không âm (đóng) | @sec:plbd-mahler |
| $K \oplus L$ | bao lồi của $(K \times \{ 0 \}) \cup (\{ 0 \} \times L)$ | @sec:plbd-mahler |
