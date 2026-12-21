---
title: "Các đặc trưng của A5"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/08-chor-link-a5.md
source_hash: "598959c8"
translator: agent
reviewed_by: ""
---

## Các đặc trưng của A5 {#sec:chor-a5-link link=A5}

Mục này nối chương với A5, và phần còn lại của cuốn sách không phụ thuộc vào nó.

A5, Chương 6, gọi một đồng cấu $\lambda: G \to F^{\times}$ từ một nhóm vào các phần tử khác không của một trường là một đặc trưng của $G$. Với một nhóm hữu hạn và $F = \mathbb{C}$, đó là các đặc trưng tuyến tính của @def:rgal-linear-character, tức là các đặc trưng bậc $1$ theo nghĩa của chương này. Theo @thm:rgal-abelian-degree-one, chúng là các đặc trưng bất khả quy của các nhóm abel. Các đặc trưng có bậc cao hơn không phải là đồng cấu, và Frobenius giữ tên cũ cho các hàm mới này.

A5 chứng minh tính độc lập của các đặc trưng (Dedekind, Artin): các đồng cấu phân biệt $\lambda_1, \dots, \lambda_k: G \to F^{\times}$ độc lập tuyến tính khi xem như các hàm trên $G$. Đây là chứng minh. Giả sử chúng phụ thuộc tuyến tính. Trong các hệ thức không tầm thường, chọn một hệ thức có ít hệ số khác không nhất, và đánh số các $\lambda_i$ sao cho hệ thức đó là $\sum_{i \le r} c_i\lambda_i = 0$, trong đó các hệ số đều thỏa mãn $c_i \ne 0$. Khi đó $r \ge 2$, vì $\lambda_1(1) = 1$. Chọn $h$ với $\lambda_1(h) \ne \lambda_2(h)$. Tính giá trị của hệ thức tại $hg$, rồi trừ đi $\lambda_1(h)$ nhân với hệ thức tại $g$. Ta được $\sum_{2 \le i \le r}c_i(\lambda_i(h) - \lambda_1(h))\lambda_i(g) = 0$ với mọi $g$. Đây là một hệ thức ngắn hơn, và hệ số của nó tại $\lambda_2$ khác $0$, mâu thuẫn.

Với một nhóm hữu hạn trên $\mathbb{C}$, @thm:chor-orthogonality cho một chứng minh thứ hai: các đặc trưng tuyến tính phân biệt là các đặc trưng bất khả quy phân biệt, nên chúng trực chuẩn. Chứng minh thứ nhất không cần tính hữu hạn và đúng trên mọi trường, điều mà A5 cần cho các tự đẳng cấu của trường. Chứng minh thứ hai cho nhiều hơn: nó mở rộng tới các đặc trưng có bậc cao hơn, vốn không phải là đồng cấu.

Các đặc trưng ra đời từ một định thức. Dedekind lấy một biến $x_g$ cho mỗi $g \in G$ và lập định thức nhóm $\det(x_{gh^{-1}})_{g, h}$. Với một nhóm abel, nó là tích của các dạng tuyến tính $\sum_g \lambda(g)x_g$ trên các đặc trưng tuyến tính $\lambda$. Với $S_3$, ông tìm thấy các nhân tử không tách được thành các dạng tuyến tính, và năm 1896 ông chuyển bài toán cho Frobenius. @exr:chor-group-determinant đi theo lời giải của Frobenius: mỗi biểu diễn bất khả quy cho một nhân tử, được nâng lên lũy thừa bằng bậc của nó.

Với $C_2 = \{1, s\}$, định thức nhóm là
$$ \det\begin{pmatrix} x_1 & x_s \\ x_s & x_1 \end{pmatrix} = x_1^2 - x_s^2 = (x_1 + x_s)(x_1 - x_s), $$
mỗi đặc trưng tuyến tính cho một nhân tử. Với $C_3 = \{1, r, r^2\}$, ma trận là một ma trận vòng, và định thức $x_1^3 + x_r^3 + x_{r^2}^3 - 3x_1x_rx_{r^2}$ là tích của ba dạng $x_1 + \lambda(r)x_r + \lambda(r)^2x_{r^2}$ với $\lambda(r) = 1, \omega, \omega^2$. Với $S_3$, định thức có bậc $6$. Theo @exr:chor-group-determinant, nó là tích của hai dạng tuyến tính, từ $1$ và $\operatorname{sgn}$, và bình phương của một dạng bậc $2$, từ mặt phẳng.
