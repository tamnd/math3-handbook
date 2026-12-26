---
title: "Tóm tắt"
source: content/D7-extremal-combinatorics/11-graph-limits/summary.md
source_hash: "6733d757"
translator: agent
reviewed_by: ""
---

- Một graphon là một hàm Borel đối xứng $W \colon [0, 1]^2 \to [0, 1]$ (@def:glim-graphon). Mỗi đồ thị $G$ là một graphon $W_G$ có cùng các mật độ đồng cấu (@def:glim-hom-density, @prop:glim-step-density).
- Chuẩn lát cắt là tích phân lớn nhất trên một tích của hai tập, về giá trị tuyệt đối (@def:glim-cut-norm). Với các hàm bậc thang, chuẩn này là giá trị lớn nhất của hữu hạn số (@lem:glim-cut-functions). Khoảng cách lát cắt lấy phép sắp xếp lại tốt nhất của các điểm (@def:glim-cut-distance).
- Bổ đề đếm: $\lvert t(H, U) - t(H, W) \rvert \le e(H) \, \delta_\square(U, W)$ (@thm:glim-counting).
- Mọi dãy graphon đều có một dãy con hội tụ theo khoảng cách lát cắt (@thm:glim-compactness). Chứng minh dùng bổ đề chính quy yếu (@lem:glim-weak) và một martingale gồm các hàm bậc thang.
- Các đồ thị W-ngẫu nhiên $\mathbb{G}(n, W)$ hầu chắc chắn hội tụ đến $W$ (@thm:glim-sampling). Do đó mọi graphon đều là giới hạn của các đồ thị.
- Tất cả các mật độ đều hội tụ khi và chỉ khi dãy hội tụ theo khoảng cách lát cắt. Hai graphon có cùng các mật độ thì có khoảng cách lát cắt 0 (@thm:glim-equivalence).
- Một định lý về đồ thị với một $\varepsilon$ và một $\delta$ có thể được chứng minh trên một giới hạn của các phản ví dụ. Các ví dụ là bổ đề xóa bỏ (@thm:glim-removal) và tính ổn định cho các đồ thị không chứa tam giác (@prop:glim-stability). Các đồ thị tựa ngẫu nhiên là các đồ thị có giới hạn là một hằng số (@prop:glim-quasirandom).
- Một đồ thị $H$ có tính chất Sidorenko nếu $t(H, W) \ge t(K_2, W)^{e(H)}$ với mọi graphon $W$ (@def:glim-sidorenko). Rừng, chu trình chẵn và đồ thị hai phía đầy đủ có tính chất này (@prop:glim-sidorenko-basic), và mọi đồ thị hai phía có một đỉnh kề với toàn bộ phía bên kia cũng vậy (@thm:glim-cfs).
- Giả thuyết Sidorenko nói rằng mọi đồ thị hai phía đều có tính chất này. Giả thuyết cưỡng bức nói rằng với một đồ thị hai phía có chứa chu trình, đẳng thức chỉ xảy ra với các hằng số (@def:glim-forcing, @prop:glim-forcing). Một bản thảo tháng 9 năm 2026, chưa được bình duyệt, tuyên bố rằng cả hai giả thuyết đều sai (@sec:glim-status). Với chu trình độ dài 4, đẳng thức đúng là chỉ xảy ra với các hằng số (@exr:glim-c4-equality).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W_G$ | graphon của đồ thị $G$ | @sec:glim-graphons |
| $t(H, W)$, $t(H, G)$ | mật độ đồng cấu của $H$ trong $W$ hoặc trong $G$ | @sec:glim-graphons |
| $d_W(x)$ | bậc của điểm $x$ trong $W$ | @sec:glim-graphons |
| $\lVert U \rVert_\square$ | chuẩn lát cắt của $U$ | @sec:glim-cut-distance |
| $W^\varphi$ | graphon $W$ sau phép sắp xếp lại $\varphi$ | @sec:glim-cut-distance |
| $\delta_\square(U, W)$ | khoảng cách lát cắt giữa $U$ và $W$ | @sec:glim-cut-distance |
| $W_{\mathcal{P}}$ | các trung bình của $W$ trên các khối của phân hoạch $\mathcal{P}$ | @sec:glim-compactness |
| $\mathbb{G}(n, W)$ | đồ thị W-ngẫu nhiên có $n$ đỉnh | @sec:glim-sampling |
| $m(x)$, $\kappa(y \mid x)$ | mật độ của một đầu mút của một cạnh ngẫu nhiên, và của đầu mút kia khi biết $x$ | @sec:glim-sidorenko |
