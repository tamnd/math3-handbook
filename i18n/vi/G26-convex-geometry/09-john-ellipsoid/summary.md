---
title: "Tóm tắt"
source: content/G26-convex-geometry/09-john-ellipsoid/summary.md
source_hash: "44fee6a5"
translator: agent
reviewed_by: ""
---

- Mỗi vật thể lồi có điểm trong chứa đúng một ellipsoid có thể tích lớn nhất, và nằm trong đúng một ellipsoid có thể tích nhỏ nhất (@thm:jhne-ellipsoid, @cor:jhne-lowner).
- Hình cầu $B \subseteq K$ là ellipsoid lớn nhất trong $K$ khi và chỉ khi có các điểm tiếp xúc và các trọng số cho $\sum_i c_i u_i = 0$ và $\sum_i c_i u_i u_i^T = I$ (@thm:jhne-john).
- Ở vị trí này $K \subseteq nB$, và $K \subseteq \sqrt{n} B$ nếu $K = -K$. Vậy với các vật thể đối xứng, khoảng cách Banach-Mazur đến hình cầu không quá $\sqrt{n}$ (@thm:jhne-bounds, @prop:jhne-banach-mazur).
- Các trọng số của một phân tích cho bất đẳng thức Brascamp-Lieb hình học, và dấu bằng xảy ra khi mọi $f_i$ là cùng một hàm Gauss có tâm tại $0$ (@thm:jhne-brascamp-lieb).
- Trong các vật thể đối xứng, hình lập phương có tỉ số thể tích lớn nhất, và trong mọi vật thể, đơn hình đều có tỉ số thể tích lớn nhất (@thm:jhne-ball-symmetric, @thm:jhne-ball-general). Điều này cho bất đẳng thức đẳng chu ngược (@cor:jhne-reverse).
- Phương pháp Khachiyan tìm một ellipsoid gần với ellipsoid nhỏ nhất bao quanh $m$ điểm sau không quá $8(n+1) \log m + 64(n+1)/\varepsilon$ bước (@thm:jhne-khachiyan).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{E}_K$ | ellipsoid John của $K$ | @sec:jhne-ellipsoid |
| $u u^T$ | ma trận của ánh xạ $x \mapsto \langle x, u \rangle u$ | @sec:jhne-opening |
| $d(K, L)$ | khoảng cách Banach-Mazur | @sec:jhne-distance |
| $\operatorname{vr}(K)$ | tỉ số thể tích | @sec:jhne-ratio |
| $\mathcal{L}$ | ellipsoid Löwner của các điểm | @sec:jhne-algorithm |
