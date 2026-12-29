---
title: "Đối ngẫu Fenchel-Rockafellar"
source: content/C17-convex-analysis/04-fenchel-rockafellar/index.md
source_hash: "f9ca75b1"
translator: agent
reviewed_by: ""
---

Vẽ parabol $f(x) = \frac12 (x - 2)^2$ và hình chữ V lộn ngược của $-g(x) = -\lvert x \rvert$. Khoảng cách nhỏ nhất theo phương thẳng đứng giữa hai đồ thị là $\frac32$, tại $x = 1$. Một đường thẳng có độ dốc $y$ nằm dưới $f$ và một đường thẳng song song nằm trên $-g$ cách nhau không quá $\frac32$, và với độ dốc $-1$ thì cách nhau đúng $\frac32$ (@fig:frdl-fenchel). Viết theo các hàm liên hợp,
$$ \min_{x \in \mathbb{R}} \big( f(x) + g(x) \big) = \max_{y \in \mathbb{R}} \big( -f^*(y) - g^*(-y) \big) = \frac32 . $$

::: figure fig:frdl-fenchel {fig=c17-frdl-fenchel width=0.95}
Parabol $f(x) = \frac12 (x - 2)^2$ và hình chữ V cho bởi $-g(x) = -\lvert x \rvert$. (a) Tiếp tuyến có độ dốc $-1$ nằm dưới $f$ và đường thẳng song song nằm trên $-g$ cách nhau $\frac32$, đúng bằng khoảng cách nhỏ nhất giữa hai đồ thị. (b) Với độ dốc $-\frac12$, hai đường thẳng chỉ cách nhau $\frac78$.
:::

Chương này chứng minh đẳng thức đó cho các bài toán lồi trong vô hạn chiều, với một giả thiết bảo đảm rằng giá trị lớn nhất tồn tại. Chỉ một cách dựng cho ra mọi bài toán đối ngẫu: làm nhiễu bài toán, rồi lấy liên hợp của hàm giá trị. Nó cũng cho các nhân tử Lagrange, định lý minimax Sion, bài toán đối ngẫu của vận tải tối ưu và một cận sai số cho một phương trình elliptic.

Các chương trình nằm trong `examples/C17/tvdual/`.

## Mục tiêu

Sau chương này bạn có thể:

- dựng bài toán đối ngẫu của một bài toán lồi từ một phép nhiễu, và chứng minh đối ngẫu yếu;
- dựa vào tính nửa liên tục dưới của hàm giá trị để xác định xem có khe đối ngẫu hay không, và đọc các nghiệm đối ngẫu dưới dạng các dưới gradient của hàm đó;
- phát biểu và chứng minh định lý Fenchel-Rockafellar, và dùng nó cho khoảng cách, tổng và hàm hợp;
- chứng minh định lý Robinson-Ursescu và dùng nó để thu được điều kiện Attouch-Brezis;
- thu được các nhân tử Lagrange trong một không gian có thứ tự từ một điểm Slater, và thấy vì sao chúng có thể không tồn tại khi thiếu điểm đó;
- chứng minh định lý minimax Sion;
- tính bài toán đối ngẫu của phép khử nhiễu bằng biến phân toàn phần, của vận tải tối ưu và của bài toán Dirichlet, và kiểm tra một nghiệm bằng khe đối ngẫu của nó;
- phát biểu và chứng minh đối ngẫu Toland cho hiệu của hai hàm lồi.

## Kiến thức cần có

Từ Chương 1, bạn cần các cặp đối ngẫu (@def:csep-dual-pair), phần trong đại số (@def:csep-core, @thm:csep-core) và định lý Mazur (@cor:csep-mazur). Từ Chương 2, bạn cần bao đóng của một hàm (@prop:lcvf-closure, @prop:lcvf-improper), tính liên tục (@thm:lcvf-lipschitz), hàm liên hợp (@def:lcvf-conjugate), định lý Fenchel-Moreau (@thm:lcvf-fenchel-moreau, @cor:lcvf-closed-hull) và hàm liên hợp của một tổng (@cor:lcvf-sum-conjugate). Từ Chương 3, bạn cần dưới vi phân (@def:cvsd-subdifferential, @thm:cvsd-max-formula, @prop:cvsd-inverse).

Từ C4, bạn cần đối ngẫu của quy hoạch tuyến tính (@thm:lpsx-duality) và đối ngẫu Lagrange (@thm:kkt-convex-slater). Từ N7, bạn cần định lý Hahn-Banach (@thm:hahn-dominated, @thm:hahn-norming), định lý Riesz-Fréchet (@thm:hilb-riesz-frechet), không gian $H^1_0$ (@prop:hilb-h01), không gian đối ngẫu của $L^1$ (@thm:refl-l1-dual) và định lý Banach-Alaoglu (@thm:wtop-alaoglu). Từ N6, bạn cần định lý biểu diễn Riesz (@thm:rmk-riesz) và tính liên tục tuyệt đối (@thm:ldiff-ftc).
