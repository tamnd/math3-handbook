---
title: "Tóm tắt"
source: content/C5-data-analysis/07-k-means/summary.md
source_hash: "e0a102c8"
translator: agent
reviewed_by: ""
---

- Bài toán k-means tìm tổng bình phương trong cụm $W_k$ nhỏ nhất trên các phân hoạch thành nhiều nhất $k$ cụm (@def:kmc-objective). Trung bình là tâm tốt nhất (@prop:kmc-mean), và $T = W + B$ (@eq:kmc-total).
- Với các tâm cho trước, phân hoạch Voronoi là tốt nhất, và $\min_M \varphi(M) = W_k$ (@prop:kmc-voronoi). Bài toán này là NP-khó.
- Thuật toán Lloyd không bao giờ làm tăng chi phí, và nó dừng. Khi không có trường hợp hòa, nó dừng tại một cực tiểu địa phương của $\varphi$ (@alg:kmc-lloyd, @thm:kmc-lloyd-terminates). Cực tiểu địa phương đó có thể kém.
- k-means++ khởi tạo bằng cách lấy mẫu $D^2$, với $E \, \varphi(M) \le 8 (\ln k + 2) W_k$ (@alg:kmc-plusplus, @thm:kmc-plusplus).
- Phân cụm gộp nối hai cụm gần nhau nhất theo một tiêu chí liên kết, với công thức cập nhật Lance-Williams (@def:kmc-linkage, @thm:kmc-lance-williams, @prop:kmc-ward). Liên kết đơn là phép cắt của cây khung nhỏ nhất (@thm:kmc-single-mst).
- Silhouette và thống kê khoảng cách dùng để chọn $k$, còn chỉ số Rand hiệu chỉnh so sánh hai phân hoạch (@def:kmc-silhouette, @eq:kmc-gap, @def:kmc-ari).
- Không có hàm phân cụm nào vừa bất biến theo thang đo, vừa phong phú, vừa nhất quán (@thm:kmc-kleinberg). k-means ưa các cụm tròn có độ phân tán tương tự nhau.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W(\mathcal{C})$ | tổng bình phương trong cụm của một phân hoạch hoặc của một cụm | @sec:kmc-problem |
| $W_k$ | tổng bình phương trong cụm nhỏ nhất trên các phân hoạch thành nhiều nhất $k$ cụm | @sec:kmc-problem |
| $V_j$ | ô Voronoi của tâm $m_j$, gồm các điểm không có tâm nào gần hơn | @sec:kmc-problem |
| $\varphi(M)$ | chi phí k-means của các tâm $M$, tổng các bình phương khoảng cách từ các điểm đến tâm gần nhất của chúng | @sec:kmc-problem |
| $D(x)$ | khoảng cách từ một điểm $x$ đến tâm gần nhất đã chọn đến lúc đó | @sec:kmc-plusplus |
| $d(A, B)$ | độ bất tương đồng liên kết của hai cụm rời nhau $A$ và $B$ | @sec:kmc-hierarchical |
| $s(i)$ | silhouette của điểm $x_i$ trong một phân hoạch | @sec:kmc-validity |
| $\operatorname{Gap}(k)$ | thống kê khoảng cách, bằng trung bình của $\log W_k$ trên các tập tham chiếu đều trừ đi $\log W_k$ của dữ liệu | @sec:kmc-validity |
| $\operatorname{ARI}(\mathcal{U}, \mathcal{V})$ | chỉ số Rand hiệu chỉnh của hai phân hoạch trên cùng các điểm | @sec:kmc-validity |
