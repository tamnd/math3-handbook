---
title: "Dưới vi phân"
source: content/C17-convex-analysis/03-subdifferentials/index.md
source_hash: "eb2d0592"
translator: agent
reviewed_by: ""
---

Trên $\ell^2$, ta lấy lại hàm $f(x) = \sum n x_n^2$ của Chương 2 và điểm $x$ với $x_n = n^{-1.4}$. Giá trị $f(x) = \sum n^{-1.8}$ hữu hạn, và $f$ lồi và nửa liên tục dưới. Nhưng không hàm afin liên tục nào nằm dưới $f$ chạm đồ thị tại $x$. Ứng viên duy nhất cho độ dốc có các tọa độ $2 n^{-0.4}$, và các tọa độ này không bình phương khả tổng (@fig:cvsd-no-subgradient).

::: figure fig:cvsd-no-subgradient {fig=c17-cvsd-no-subgradient width=0.95}
(a) Các tọa độ $x_n = n^{-1.4}$ của điểm (màu mực) và các tọa độ $2 n x_n = 2 n^{-0.4}$ của ứng viên duy nhất cho một dưới gradient (màu nhấn). Dãy thứ hai không thuộc $\ell^2$. (b) Với điểm $z$ thu được bằng phép cắt cụt, tức là $z_n = x_n$ khi $n \le N$ và $z_n = 0$ sau đó, khoảng cách $\lVert z - x \rVert$ giảm về $0$ (màu mực), còn chuẩn của dưới gradient tại $z$ tăng không bị chặn (màu nhấn). Cả hai trục của (b) đều theo thang logarit.
:::

Trong $\mathbb{R}^n$, một hàm lồi có dưới gradient tại mỗi điểm trong của miền hữu hiệu. Trong vô hạn chiều, phần trong có thể rỗng, và dưới vi phân có thể rỗng tại một điểm mà ở đó hàm hữu hạn. Chương này tìm xem điều gì vẫn đúng. Tính liên tục tại một điểm cho các dưới gradient và một công thức cho chúng. Gần mỗi điểm của miền hữu hiệu có các điểm có dưới gradient, và mỗi dưới gradient xấp xỉ nằm gần một dưới gradient của một trong các điểm đó. Một công thức dựng một hàm lồi từ mỗi tập cặp đơn điệu tuần hoàn, và dưới vi phân cho biết hàm khả vi ở đâu.

Các chương trình nằm trong `examples/C17/subdifferential/`.

## Mục tiêu

Sau chương này bạn có thể:

- tính dưới vi phân của các chuẩn và của các hàm max, và dùng công thức max cho một hàm liên tục tại một điểm;
- cộng các dưới vi phân và hợp chúng với các ánh xạ tuyến tính bị chặn, và nói được khi nào quy tắc tổng không đúng;
- tính các $\varepsilon$-dưới vi phân, và dùng chúng thay cho quy tắc tổng khi không có điều kiện chính quy nào của ràng buộc được thỏa mãn;
- dùng nguyên lý biến phân Ekeland, và tìm một dưới gradient gần một dưới gradient xấp xỉ;
- xác định xem một tập cặp có phải là đồ thị của một dưới vi phân hay không, và dựng hàm từ các cặp đó;
- chứng minh rằng một hàm lồi khả vi trên một tập $G_\delta$ trù mật, và nói được vì sao $\ell^1$ không có tính chất này đối với đạo hàm Fréchet;
- tính ánh xạ đối ngẫu chuẩn tắc của một không gian định chuẩn, và đọc từ nó tính khả vi của chuẩn.

## Kiến thức cần có

Từ Chương 1, bạn cần các định lý tách (@thm:csep-separation), các hàm tựa (@prop:csep-support-function), định lý Bishop-Phelps và định lý James (@thm:csep-bishop-phelps, @thm:csep-james). Từ Chương 2, bạn cần lớp $\Gamma_0(X)$ (@def:lcvf-gamma-zero), tính liên tục Lipschitz địa phương (@thm:lcvf-lipschitz), hàm liên hợp và định lý Fenchel-Moreau (@def:lcvf-conjugate, @thm:lcvf-fenchel-moreau), và hàm liên hợp của một tổng (@cor:lcvf-sum-conjugate). Từ N7, bạn cần định lý Hahn-Banach (@thm:hahn-dominated, @thm:hahn-norming) và định lý Banach-Alaoglu (@thm:wtop-alaoglu). Từ N3, bạn cần định lý Baire (@thm:baire-category) và các đạo hàm Gâteaux và Fréchet (@def:bder-gateaux, @def:bder-frechet). C4 trình bày dưới gradient trong $\mathbb{R}^n$ (@def:cvxf-subgradient), và chương này chứng minh lại những gì nó cần.

Các vô hướng là số thực, và mọi không gian lồi địa phương đều Hausdorff. Với một không gian lồi địa phương $X$, ta viết $\langle x, y \rangle$ cho giá trị của $y \in X^*$ tại $x \in X$, như trong Chương 2. Tôpô yếu-sao trên $X^*$ là $\sigma(X^*, X)$, và theo @thm:csep-dual-pair các phiếm hàm tuyến tính liên tục của nó là các ánh xạ $y \mapsto \langle x, y \rangle$ với $x \in X$. Các hàm nhận giá trị trong $(-\infty, +\infty]$, và $\iota_C$ là hàm chỉ của một tập $C$: nó bằng $0$ trên $C$ và bằng $+\infty$ ngoài $C$.
