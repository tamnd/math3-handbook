---
title: "Các phương pháp gần kề"
source: content/C4-optimization/10-proximal-methods/index.md
source_hash: "25b84db9"
translator: agent
reviewed_by: ""
---

Cho $f(x) = \frac12 (x - c)^{\mathsf T} Q (x - c)$ với $Q$ là ma trận cỡ $2 \times 2$ có các hàng $(1, \frac12)$ và $(\frac12, 1)$, và $c = (2, \frac12)$. Cực tiểu hóa $f$ trên quả cầu $\lVert x \rVert_2 \le 1$, ta được điểm cực tiểu $(0.8858, 0.4640)$, với cả hai thành phần khác không. Cực tiểu hóa $f$ trên quả cầu $\lVert x \rVert_1 \le 1$, ta được điểm cực tiểu là góc $(1, 0)$: thành phần thứ hai bằng đúng không. Chuẩn 1 có các góc, và điểm cực tiểu của các bài toán có chuẩn 1 hay nằm ở các góc đó. @fig:prox-opening cho thấy hai bài toán.

::: figure fig:prox-opening {fig=c4-prox-opening width=1}
Các đường mức của $f(x) = \frac12 (x - c)^{\mathsf T} Q (x - c)$ quanh $c = (2, \frac12)$, tại $f^*$, $f^*/2$ và $f^*/5$, trong đó $f^*$ là giá trị cực tiểu trên quả cầu. (a) Quả cầu $\lvert x_1 \rvert + \lvert x_2 \rvert \le 1$. Đường mức nhỏ nhất gặp nó chạm vào góc $x^* = (1, 0)$, với $f^* = 7/8$. Tại đó $-\nabla f(x^*) = (\frac54, 1)$ nằm trong nón pháp tuyến của quả cầu. (b) Quả cầu $x_1^2 + x_2^2 \le 1$. Đường mức chạm vào nó tại $x^* = (0.8858, 0.4640)$, với $f^* = 0.6414$, nơi biên trơn.
:::

Một nghiệm thưa, với nhiều thành phần bằng không, thường là điều ta muốn. Cái giá là một hàm không có gradient tại đúng những điểm ta quan tâm, trong khi phương pháp hạ gradient của Chương 6 cần một gradient.

Chương này lấy một bước gradient trên phần trơn và xử lý chính xác phần không trơn, bằng một bài toán cực tiểu nhỏ ở mỗi bước: toán tử gần kề. Với chuẩn 1 nó là ngưỡng mềm, và các phương pháp xây dựng trên nó nhanh như các phương pháp của Chương 6 và Chương 7.

@sec:prox-subgradient trình bày phương pháp dưới gradient chậm. @sec:prox-operator và @sec:prox-moreau định nghĩa toán tử gần kề và bao Moreau. @sec:prox-gradient và @sec:prox-fista trình bày phương pháp gradient gần kề và FISTA, với các tốc độ $O(1/k)$ và $O(1/k^2)$. @sec:prox-admm trình bày ADMM, và @sec:prox-link-p2 so sánh lasso với hồi quy ridge của P2.

Các chương trình nằm trong `examples/C4/proximal/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- chạy phương pháp dưới gradient, và chứng minh tốc độ $RG/\sqrt{k}$ của nó với cách chọn bước đúng;
- tính toán tử gần kề của một hàm chỉ thị, của chuẩn 1 và của một hàm bậc hai, và kiểm tra một ứng viên bằng điều kiện dưới gradient;
- chứng minh rằng một toán tử gần kề là không giãn chặt, và tính bao Moreau của một hàm;
- giải bài toán lasso bằng phương pháp gradient gần kề và bằng FISTA, chọn bước bằng tìm kiếm quay lui, và đi theo đường đi lasso;
- tách một bài toán cho ADMM, viết dạng co giãn của nó, và dừng nó bằng phần dư gốc và phần dư đối ngẫu;
- chọn giữa các phương pháp này cho một bài toán có một phần trơn và một phần không trơn.

## Kiến thức cần có

Bạn cần Chương 1: phép chiếu lên một tập lồi đóng (@thm:cvxs-projection) và tính không giãn của nó (@prop:cvxs-nonexpansive). Bạn cần Chương 2: hàm chỉ thị (@def:cvxf-indicator), các hàm L-trơn và lồi mạnh (@def:cvxf-l-smooth, @def:cvxf-strongly-convex) với bổ đề giảm (@thm:cvxf-descent-lemma), các dưới gradient (@def:cvxf-subgradient) với các quy tắc của chúng (@prop:cvxf-subdifferential-rules), và hàm liên hợp (@def:cvxf-conjugate). Bạn cần Chương 4: bài toán đối ngẫu của lasso (@eq:ldual-lasso-dual) và đối ngẫu Fenchel (@thm:ldual-fenchel). Bạn cần Chương 6: phương pháp gradient chiếu (@def:gdes-projected-gradient) và tốc độ của nó (@thm:gdes-projected-rate). Bạn cần Chương 7: phương pháp Nesterov (@def:nest-accelerated) và năng lượng của nó (@prop:nest-lyapunov). Chương 9 trình bày hàm Lagrange tăng cường và phương pháp nhân tử, mà @sec:prox-admm dùng đến; mục đó nhắc lại những gì nó cần. Từ A1 bạn cần [[cholesky-factorization|phân tích Cholesky]].
