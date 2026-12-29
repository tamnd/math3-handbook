---
title: "Tóm tắt"
source: content/C17-convex-analysis/08-conic-programs/summary.md
source_hash: "693a26b9"
translator: agent
reviewed_by: ""
---

- Một quy hoạch nón cực tiểu hóa $\langle c, x \rangle$ với $A x = b$, $x \in K$, trong đó $K$ là một nón lồi đóng; bài toán đối ngẫu của nó cực đại hóa $\langle b, y \rangle$ với $c - A^* y \in K^*$ (@def:cprg-conic-program). Mỗi điểm chấp nhận được của bài toán đối ngẫu cho một cận dưới, và hai giá trị bằng nhau chứng minh rằng cả hai điểm đều tối ưu (@prop:cprg-weak-duality). Bài toán ba thị trấn cho một cặp như vậy với hai giá trị bằng nhau (@sec:cprg-opening).
- Nón Lorentz $\mathbb{L}^{n+1}$ và $\mathbb{S}^n_+$ là các nón chính thường và tự đối ngẫu. Nón mũ có nón đối ngẫu @eq:cprg-exp-dual, một ảnh tuyến tính của $K_{\exp}$ (@prop:cprg-dual-exponential). Nón lũy thừa có nón đối ngẫu @eq:cprg-pow-dual, và nó tự đối ngẫu đối với tích trong có các trọng số $\alpha, 1 - \alpha, 1$ (@prop:cprg-dual-power). Đối với tích trong chuẩn, không nón nào trong hai nón này tự đối ngẫu.
- Các tập biểu diễn được đóng đối với phép giao, tích, tổng, ảnh afin và nghịch ảnh afin. Nếu họ nón chứa một ảnh tuyến tính của mỗi nón đối ngẫu và biểu diễn có một điểm trong $\operatorname{int} K$, thì tập cực biểu diễn được theo @eq:cprg-polar (@prop:cprg-calculus). Các nón Lorentz cho các hàm bậc hai lồi, các trung bình nhân và các lũy thừa hữu tỉ. Các nón nửa xác định cho $\lambda_1$, $s_k$, $\sigma_1$ và $\det^{1/n}$ trên $\mathbb{S}^n_+$ (@prop:cprg-eigenvalue-sums). Nón mũ cho hàm entropy và log-sum-exp, và cùng với các nón nửa xác định, nó cho $\log \det$.
- Một hệ $k$ phép gấp, với $k + 2$ biến và $2 k + 6$ bất đẳng thức, mô tả đa giác đều có $2^{k+1}$ cạnh (@lem:cprg-folds). Với $n \ge 2$ và $0 < \varepsilon \le 1$, bóng của một nón đa diện với ít hơn $n (7 + \beta/2)$ biến phụ và $n (14 + \beta)$ bất đẳng thức, $\beta = \log_2(1/\varepsilon)$, nằm giữa $\mathbb{L}^{n+1}$ và nón đó nới rộng theo hệ số $(1 + \varepsilon)$ (@thm:cprg-ben-tal-nemirovski). Một đa giác trong mặt phẳng nằm giữa hình tròn đơn vị và hình tròn bán kính $1 + \varepsilon$ cần ít nhất $\pi/\sqrt{3 \varepsilon}$ cạnh (@eq:cprg-polygon-bound).
- Mọi mặt của một phổ diện đều là mặt lộ (@prop:cprg-faces-exposed). Tập $x_1^4 + x_2^4 \le 1$ là một bóng của phổ diện nhưng không phải là phổ diện (@ex:cprg-tv-screen).
- Với $A, B \in \mathbb{S}^n$, tập $\{ (x^{\mathsf T} A x, x^{\mathsf T} B x) \}$ là một nón lồi (@thm:cprg-dines). Với các hàm bậc hai $f, g$ có $g(\bar x) > 0$ tại một $\bar x$ nào đó, phép kéo theo $g \ge 0 \Rightarrow f \ge 0$ đúng khi và chỉ khi $f - \lambda g \ge 0$ trên $\mathbb{R}^n$ với một $\lambda \ge 0$ nào đó (@thm:cprg-s-lemma). Vậy bài toán vùng tin cậy không có khe đối ngẫu, với mọi $A \in \mathbb{S}^n$ (@eq:cprg-trust-region). Một ràng buộc tuyến tính bền vững với dữ liệu trong $\{ \bar a + P u : \lVert u \rVert \le 1 \}$ chính là ràng buộc Lorentz $\bar a^{\mathsf T} x + \lVert P^{\mathsf T} x \rVert \le \beta$ (@prop:cprg-robust-lp).
- Nếu $F = \{ X \succeq 0 : \langle A_i, X \rangle = b_i , \ i = 1, \dots, m \}$ khác rỗng, thì nó chứa một ma trận có hạng $r$ với $r (r + 1)/2 \le m$, và một hàm chi phí tuyến tính đạt giá trị nhỏ nhất trên $F$ có một điểm cực tiểu như vậy (@thm:cprg-barvinok-pataki). Vậy với một phương trình bậc hai, phép nới lỏng Shor là chính xác mỗi khi nó đạt giá trị nhỏ nhất, chẳng hạn trên mặt cầu đơn vị.
- Một nón chính thường là nón đối xứng khi nó thuần nhất và tự đối ngẫu (@def:cprg-symmetric-cone). Trong một đại số Jordan Euclid, mỗi $x$ có duy nhất một phân tích $x = \sum_j \lambda_j c_j$ với các $\lambda_j$ phân biệt và một hệ đầy đủ các phần tử lũy đẳng trực giao (@thm:cprg-jordan-spectral). Nón các bình phương là tập các điểm có mọi trị riêng $\ge 0$; nó tự đối ngẫu và chính thường, và các ánh xạ $e^{L(a)}$ tác động bắc cầu trên phần trong của nó, nên nó là nón đối xứng (@thm:cprg-cone-of-squares). Mọi nón đối xứng đều là tổng trực tiếp trực giao của các nón bất khả quy, và sai khác một đẳng cấu Jordan, các nón này thuộc năm họ (@thm:cprg-classification, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $K^*$ | nón đối ngẫu của $K$ | @sec:cprg-cones |
| $\mathbb{L}^{n+1}$ | nón Lorentz, $\lVert x \rVert \le t$ | @sec:cprg-cones |
| $K_{\exp}$ | nón mũ | @sec:cprg-cones |
| $K_\alpha$ | nón lũy thừa, $\lvert z \rvert \le x^\alpha y^{1 - \alpha}$ | @sec:cprg-cones |
| $\lambda_1(X) \ge \dots \ge \lambda_n(X)$ | các trị riêng của $X \in \mathbb{S}^n$ | @sec:cprg-representable |
| $s_k(X)$ | tổng của $k$ trị riêng lớn nhất | @sec:cprg-representable |
| $\operatorname{Aut}(K)$ | các song ánh tuyến tính với $g K = K$ | @sec:cprg-symmetric |
| $x \circ y$ | phép nhân Jordan | @sec:cprg-symmetric |
| $L(x)$ | ánh xạ $y \mapsto x \circ y$ | @sec:cprg-symmetric |
