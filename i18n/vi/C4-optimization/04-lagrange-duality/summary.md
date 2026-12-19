---
title: "Tóm tắt"
source: content/C4-optimization/04-lagrange-duality/summary.md
source_hash: "a12668de"
translator: agent
reviewed_by: ""
---

- Hàm đối ngẫu $q(\lambda, \nu)$ là infimum theo $x$ của hàm Lagrange. Nó lõm với mọi bài toán, và có công thức cho quy hoạch tuyến tính, quy hoạch toàn phương và qua liên hợp của $f$ (@def:ldual-dual-function, @prop:ldual-concave, @prop:ldual-lp-dual, @prop:ldual-conjugate-form, @alg:ldual-dual-value).
- Đối ngẫu yếu: $q(\lambda, \nu) \le p^*$ với $\lambda \ge 0$, nên $d^* \le p^*$. Một $x$ chấp nhận được và một điểm đối ngẫu có khe nhỏ chứng minh rằng $x$ gần tối ưu. Với bài toán phân hoạch, một trị riêng cho một cận (@def:ldual-dual-problem, @thm:ldual-weak, @def:ldual-gap, @cor:ldual-certificate, @prop:ldual-partition-bound).
- Bài toán gốc là $\inf_x \sup_{\lambda \ge 0, \nu} \mathcal{L}$, và bài toán đối ngẫu đổi chỗ hai phép toán. Một điểm yên ngựa của $\mathcal{L}$ cũng chính là một cặp điểm tối ưu không có khe. Với các trò chơi ma trận, hai vế bằng nhau (@prop:ldual-sup-lagrange, @prop:ldual-minimax-inequality, @def:ldual-saddle-point, @thm:ldual-saddle, @thm:ldual-von-neumann).
- Với một bài toán lồi có một điểm Slater và $p^*$ hữu hạn, $d^* = p^*$ và bài toán đối ngẫu có một điểm tối ưu. Khi không có khe, các điểm KKT và các cặp tối ưu là như nhau. Khi không có tính lồi hoặc không có điều kiện Slater, khe có thể dương (@thm:ldual-strong-duality, @prop:ldual-kkt-gap, @prop:ldual-positive-gap).
- Hàm giá trị tối ưu $p^*(u, v)$ lồi với một bài toán lồi, và $-(\lambda^*, \nu^*)$ là một dưới gradient của nó: các nhân tử là giá của các ràng buộc (@def:ldual-value-function, @prop:ldual-value-convex, @thm:ldual-sensitivity).
- Đối ngẫu Fenchel ghép $\inf_x f(x) + g(Ax)$ với $\sup_y -f^*(A^{\mathsf T} y) - g^*(-y)$, và cho bài toán đối ngẫu của xấp xỉ theo chuẩn, lasso và hồi quy ridge (@thm:ldual-fenchel).
- Máy vectơ hỗ trợ được giải qua bài toán đối ngẫu của nó, bài toán này chỉ phụ thuộc vào các vectơ hỗ trợ và chỉ qua các tích trong. Phân phối có entropy cực đại với các trung bình cho trước là một phân phối Gibbs, tìm được bằng phương pháp Newton trên một bài toán đối ngẫu có một biến cho mỗi trung bình (@def:ldual-svm, @prop:ldual-svm-dual, @prop:ldual-support-vectors, @alg:ldual-svm-coordinate, @prop:ldual-max-entropy, @alg:ldual-max-entropy).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q(\lambda, \nu)$ | hàm đối ngẫu, infimum theo $x$ của hàm Lagrange $\mathcal{L}(x, \lambda, \nu)$ | @sec:ldual-function |
| $d^*$ | giá trị tối ưu của bài toán đối ngẫu, supremum của $q$ trên $\lambda \ge 0$ | @sec:ldual-weak |
| $p^*(u, v)$ | hàm giá trị tối ưu, giá trị của bài toán với các ràng buộc $g_i(x) \le u_i$ và $h_j(x) = v_j$ | @sec:ldual-sensitivity |
| $H(p)$ | entropy của một phân phối $p$, $H(p) = -\sum_k p_k \log p_k$ | @sec:ldual-applications |
| $Z(\theta)$ | tổng chuẩn hóa $\sum_k e^{\langle \theta, f_k \rangle}$ của các phân phối Gibbs $p_\theta$ | @sec:ldual-applications |
