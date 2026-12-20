---
title: "Tóm tắt"
source: content/C4-optimization/08-newton-quasi-newton/summary.md
source_hash: "d5ed3a1b"
translator: agent
reviewed_by: ""
---

- Bước Newton cực tiểu hóa mô hình bậc hai $f(x_k) + \nabla f(x_k)^{\mathsf T} p + \frac12 p^{\mathsf T} \nabla^2 f(x_k) p$. Phương pháp Newton bất biến dưới các phép đổi biến affine, nên phép co giãn làm chậm phương pháp hạ gradient không ảnh hưởng đến nó. Gần một điểm cực tiểu có ma trận Hesse xác định dương và Lipschitz, sai số được bình phương sau mỗi bước (@def:qnwt-newton-step, @prop:qnwt-affine-invariance, @thm:qnwt-local-quadratic).
- Xa điểm cực tiểu, phương pháp thuần có thể đi lên, đi về phía một điểm cực đại hay một điểm yên ngựa, hoặc phân kỳ. Với ma trận Hesse xác định dương, bước Newton là một hướng giảm, và tìm kiếm quay lui làm phương pháp hội tụ. Độ giảm Newton $\lambda(x)$ đo khoảng cách tới điểm cực tiểu trong metric của ma trận Hesse, và $\lambda(x)^2/2$ là mức giảm mà mô hình dự đoán. Với các hàm lồi mạnh có ma trận Hesse Lipschitz, phương pháp Newton tắt dần có một pha tắt dần với mức giảm cố định mỗi bước và một pha thuần với hội tụ bậc hai. Tổng cộng nó cần khoảng một hằng số cộng $\log_2 \log_2 (1/\varepsilon)$ bước (@prop:qnwt-descent, @def:qnwt-decrement, @alg:qnwt-damped-newton, @thm:qnwt-damped).
- Một ma trận Hesse không xác định có thể được dịch bằng một bội của ma trận đơn vị hoặc được sửa ở các trị riêng của nó. Một phương pháp vùng tin cậy cực tiểu hóa mô hình trong một hình cầu và thay đổi bán kính theo tỉ số giữa mức giảm thực và mức giảm dự đoán. Điểm Cauchy cho một mức giảm được bảo đảm của mô hình, và dogleg cải thiện nó (@def:qnwt-trust-region, @prop:qnwt-cauchy-point, @alg:qnwt-trust-region).
- Một phương pháp tựa Newton thay ma trận Hesse bằng một ma trận $B_k$ thỏa mãn phương trình cát tuyến $B_{k+1} s_k = y_k$. Cập nhật BFGS thay đổi $B_k$ bằng một ma trận hạng hai, dạng nghịch đảo của nó tốn $O(n^2)$ mỗi bước, và nó giữ tính xác định dương khi $s_k^{\mathsf T} y_k > 0$. Điều kiện Wolfe bảo đảm điều này, và các bước thỏa mãn chúng tồn tại. Gần một điểm cực tiểu có ma trận Hesse xác định dương và Lipschitz, BFGS hội tụ siêu tuyến tính; chứng minh kiểm tra điều kiện của Dennis và Moré (@def:qnwt-secant-equation, @def:qnwt-bfgs, @prop:qnwt-bfgs-inverse, @prop:qnwt-bfgs-positive, @def:qnwt-wolfe, @thm:qnwt-wolfe-exists, @prop:qnwt-dennis-more, @thm:qnwt-bfgs-superlinear).
- L-BFGS giữ $m$ cặp cuối $(s_i, y_i)$ và áp dụng ma trận nghịch đảo vào một vectơ bằng phép đệ quy hai vòng trong $O(mn)$ phép toán. Nó chỉ cần các giá trị và gradient, và nó là phương pháp thường dùng cho các bài toán trơn cỡ vừa và lớn (@def:qnwt-lbfgs, @prop:qnwt-two-loop, @alg:qnwt-lbfgs).
- Với $f = \frac12 \lVert r(x) \rVert^2$, phương pháp Gauss-Newton bỏ các đạo hàm cấp hai của $r$ và giải một bài toán bình phương tối thiểu tuyến tính với ma trận Jacobi $J(x)$ ở mỗi bước. Nó hội tụ nhanh khi phần dư tại nghiệm nhỏ, và hội tụ bậc hai khi phần dư bằng không. Levenberg-Marquardt cộng $\lambda I$ vào $J^{\mathsf T} J$, tức là Gauss-Newton với một vùng tin cậy (@def:qnwt-gauss-newton, @thm:qnwt-gauss-newton, @prop:qnwt-levenberg-marquardt, @alg:qnwt-gauss-newton).
- Phương pháp Newton cho bài toán cực tiểu là phương pháp Newton cho hệ $\nabla f = 0$, và các phương pháp tựa Newton tiếp nối phương pháp cát tuyến. Một bước Newton bằng Cholesky tốn khoảng $n^3/3$ phép toán, một bước BFGS tốn $O(n^2)$ và một bước L-BFGS tốn $O(mn)$. Phương pháp Newton không chính xác giải hệ Newton một cách gần đúng bằng gradient liên hợp.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $m_k$ | mô hình bậc hai $m_k(p)$ của $f$ quanh điểm $x_k$ | @sec:qnwt-newton |
| $\lambda(x)$ | độ giảm Newton của $f$ tại $x$, căn bậc hai của $\nabla f(x)^{\mathsf T} \nabla^2 f(x)^{-1} \nabla f(x)$ | @sec:qnwt-damped |
| $\Delta_k$ | bán kính của vùng tin cậy ở bước $k$ | @sec:qnwt-modified |
| $\rho_k$ | tỉ số giữa mức giảm thực của $f$ và mức giảm mà mô hình dự đoán ở bước $k$ | @sec:qnwt-modified |
| $B_k$ | xấp xỉ tựa Newton của ma trận Hesse ở bước $k$ | @sec:qnwt-bfgs |
| $H_k$ | xấp xỉ tựa Newton của nghịch đảo ma trận Hesse ở bước $k$ | @sec:qnwt-bfgs |
| $s_k$ | bước $s_k = x_{k+1} - x_k$ của một phương pháp tựa Newton | @sec:qnwt-bfgs |
| $y_k$ | thay đổi $y_k = \nabla f(x_{k+1}) - \nabla f(x_k)$ của gradient qua bước $s_k$ | @sec:qnwt-bfgs |
| $J(x)$ | ma trận Jacobi của ánh xạ phần dư $r$ tại $x$ trong một bài toán bình phương tối thiểu | @sec:qnwt-gauss-newton |
