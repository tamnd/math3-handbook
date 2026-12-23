---
title: "Phương pháp Newton và tựa Newton"
source: content/C4-optimization/08-newton-quasi-newton/index.md
source_hash: "c4c3d4d4"
translator: agent
reviewed_by: ""
---

Hàm Rosenbrock @eq:kkt-rosenbrock [@rosenbrock1960] có cực tiểu ở đáy của một thung lũng dài và cong. Phương pháp hạ gradient với tìm kiếm quay lui bắt đầu tại $(-1.2, 1)$ và cần $19435$ bước để đưa chuẩn của gradient xuống dưới $10^{-8}$. Phương pháp Newton với cùng phép tìm kiếm theo đường cần $21$ bước, và phương pháp BFGS của chương này cần $33$ (`TestRosenbrock`).

Lý do nằm ở thông tin mà mỗi bước dùng. Phương pháp hạ gradient chỉ thấy độ dốc, nên nó không phân biệt được một vách dốc với đáy của thung lũng. Phương pháp Newton còn dùng các đạo hàm cấp hai: nó khớp một hàm bậc hai với $f$ tại điểm hiện tại và nhảy tới điểm cực tiểu của hàm bậc hai đó. Gần một điểm cực tiểu, điều này nhân đôi số chữ số đúng sau mỗi bước. Các phương pháp tựa Newton thu được phần lớn lợi ích này mà không cần đạo hàm cấp hai: chúng học độ cong từ sự thay đổi của gradient giữa hai bước. @fig:qnwt-opening so sánh hai đường đi.

::: figure fig:qnwt-opening {fig=c4-qnwt-opening width=1}
Phương pháp Newton tắt dần và phương pháp hạ gradient trên hàm Rosenbrock từ $x_0 = (-1.2, 1)$. (a) Các đường mức $f = 0.5, 2, 8, 32, 128$ và hai đường đi. Phương pháp Newton đi theo thung lũng quanh chỗ uốn của nó và tới $x^* = (1, 1)$ sau $21$ bước. Phương pháp hạ gradient đi zigzag gần $(-1, 1)$ trong $30$ bước, nhảy ngang qua thung lũng ở bước $31$, rồi bò chậm dọc theo đáy về phía $(1, 1)$. (b) Chuẩn $\lVert \nabla f(x_k) \rVert$ theo $k$, cả hai trên thang lôgarit. Phương pháp Newton xuống dưới $10^{-8}$ tại $k = 21$. Phương pháp hạ gradient xuống dưới $10^{-2}$ tại $k = 2435$ và dưới $10^{-8}$ tại $k = 19435$.
:::

Cái giá là chi phí của một bước. Một bước Newton cần ma trận Hesse và nghiệm của một hệ tuyến tính, khoảng $n^3/3$ phép toán với $n$ biến. Ở xa điểm cực tiểu, bước này cũng có thể đi sai hướng. Chương này làm cho phương pháp an toàn, rồi làm cho nó rẻ.

@sec:qnwt-newton suy ra bước Newton từ mô hình bậc hai và chứng minh rằng phương pháp hội tụ bậc hai gần một điểm cực tiểu. @sec:qnwt-damped thêm một phép tìm kiếm theo đường, định nghĩa độ giảm Newton, và chứng minh hai pha của phương pháp tắt dần. @sec:qnwt-modified sửa một ma trận Hesse không xác định dương, và thay phép tìm kiếm theo đường bằng một vùng tin cậy. @sec:qnwt-bfgs xây dựng phương pháp BFGS từ phương trình cát tuyến và điều kiện Wolfe. @sec:qnwt-lbfgs chỉ giữ vài cặp vectơ, để phương pháp làm việc được với hàng triệu biến. @sec:qnwt-gauss-newton xét các bài toán bình phương tối thiểu bằng phương pháp Gauss-Newton và phương pháp Levenberg-Marquardt. @sec:qnwt-link-c1 liên hệ các phương pháp này với phương pháp Newton cho hệ phương trình trong C1.

Các chương trình nằm trong `examples/C4/newton/` và dùng lại `examples/C4/gradient/` từ Chương 6. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- suy ra bước Newton từ mô hình bậc hai, tính nó bằng phân tích Cholesky, và nói chi phí của nó;
- chứng minh sự hội tụ bậc hai địa phương của phương pháp Newton, và chỉ ra bằng ví dụ vì sao nó có thể thất bại ở xa điểm cực tiểu;
- dùng độ giảm Newton làm phép thử dừng, và giải thích pha tắt dần và pha thuần của phương pháp Newton với tìm kiếm quay lui;
- sửa một ma trận Hesse không xác định, và chạy một phương pháp vùng tin cậy với bước dogleg;
- suy ra phép cập nhật BFGS từ phương trình cát tuyến, giữ nó xác định dương bằng điều kiện Wolfe, và tính bước của L-BFGS bằng phép đệ quy hai vòng;
- giải các bài toán bình phương tối thiểu phi tuyến bằng phương pháp Gauss-Newton và phương pháp Levenberg-Marquardt;
- chọn giữa phương pháp hạ gradient, phương pháp Newton và một phương pháp tựa Newton cho một bài toán cho trước.

## Kiến thức cần có

Bạn cần Chương 2: các hàm lồi mạnh (@def:cvxf-strongly-convex), các hàm L-trơn (@def:cvxf-l-smooth) và các phép thử chúng bằng ma trận Hesse (@prop:cvxf-hessian-bounds). Bạn cần Chương 3: các điều kiện cấp hai (@prop:kkt-second-order-unconstrained) và hàm Rosenbrock @eq:kkt-rosenbrock. Bạn cần Chương 6: các hướng giảm (@def:gdes-descent-direction) và phép tìm kiếm quay lui (@alg:gdes-backtracking). Từ N1 bạn cần [[newton-method|phương pháp Newton]] cho một phương trình (@alg:newton), và từ N2 dạng của nó cho hệ (@alg:newton-rn). Từ A1 bạn cần các ma trận [[positive-definite|xác định dương]], [[cholesky-factorization|phân tích Cholesky]] (@def:cholesky-factorization) và hệ phương trình chuẩn của bình phương tối thiểu (@thm:normal-equations).
