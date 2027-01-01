---
title: Tóm tắt
source: content/A17-matrix-analysis/06-spectral-perturbation/summary.md
source_hash: "e1807f27"
translator: agent
reviewed_by: ""
---

- Một thay đổi có chuẩn $\varepsilon$ có thể làm các trị riêng của một ma trận không chuẩn tắc dịch chuyển một khoảng $\varepsilon^{1/n}$. Ma trận $N$ cỡ $n \times n$ có các số 1 ngay trên đường chéo và thay đổi $\varepsilon e_ne_1^{\mathsf T}$ cho độ dịch chuyển này. Với các ma trận Hermite, độ dịch chuyển nhiều nhất là $\varepsilon$.
- Khoảng cách ghép cặp $d(\alpha, \beta)$ là giá trị nhỏ nhất, trên mọi cách ghép cặp hai danh sách gồm $n$ số phức, của khoảng cách lớn nhất. Nó là một khoảng cách trên các danh sách không có thứ tự. Các nghiệm của một đa thức monic phụ thuộc liên tục vào các hệ số của nó theo khoảng cách này, nên các trị riêng của một ma trận phụ thuộc liên tục vào các phần tử của nó.
- Bauer và Fike: nếu $A = XDX^{-1}$ với $D$ là ma trận đường chéo, thì mỗi trị riêng của $A + E$ cách một trị riêng của $A$ không quá $\kappa(X)\lVert E \rVert$. Với $A$ chuẩn tắc, cận là $\lVert E \rVert$.
- Hoffman và Wielandt: với $A$ và $B$ chuẩn tắc, có một cách ghép cặp các trị riêng với $\sum_i |\alpha_i - \beta_{\pi(i)}|^2 \le \lVert A - B \rVert_F^2$. Chứng minh dùng một ma trận ngẫu nhiên kép và định lý Birkhoff.
- Elsner: với mọi $A, B \in M_n$, mỗi trị riêng của $B$ cách một trị riêng của $A$ không quá $(\lVert A \rVert + \lVert B \rVert)^{1 - 1/n}\lVert A - B \rVert^{1/n}$. Dọc theo đoạn thẳng từ $A$ đến $B$, điều này cho $d(\Lambda(A), \Lambda(B)) \le (2n - 1)(2M)^{1 - 1/n}\lVert A - B \rVert^{1/n}$ với $M = \max(\lVert A \rVert, \lVert B \rVert)$.
- Nếu $\lVert A^{-1} \rVert \le 1/(r + \delta)$ và $\lVert B \rVert \le r$, thì $AX - XB = Y$ có đúng một nghiệm, và $\delta\lVert X \rVert_\Phi \le \lVert Y \rVert_\Phi$ trong mỗi chuẩn bất biến unita. Điều này đúng với $A$ và $B$ Hermite trong trường hợp các trị riêng của $B$ nằm trong $[a, b]$ và các trị riêng của $A$ nằm ngoài $(a - \delta, b + \delta)$. Với $A$ và $B$ chuẩn tắc có các trị riêng cách nhau $\delta$, cùng cận đó đúng trong chuẩn Frobenius.
- Các góc chính giữa hai không gian con có cùng số chiều đến từ các giá trị kỳ dị của $Q_1^*P_1$. Với các phép chiếu trực giao $P$ và $Q$ cùng hạng, các giá trị kỳ dị của $Q'P$ là sin của các góc này, và $\lVert P - Q \rVert$ là sin của góc lớn nhất.
- Davis và Kahan: nếu $P$ ứng với các trị riêng của $A$ trong $[a, b]$ và $Q'$ ứng với các trị riêng của $A + H$ nằm ngoài $(a - \delta, b + \delta)$, thì $\delta\lVert Q'P \rVert_\Phi \le \lVert H \rVert_\Phi$. Với một trị riêng đơn cách các trị riêng khác một khoảng $\delta$, vectơ riêng quay một góc $\theta$ với $\sin\theta \le 2\lVert H \rVert/\delta$.
- Một trị riêng đơn $\lambda$ của $A$ và một vectơ riêng được chuẩn hóa thích hợp là các hàm lớp $C^1$ của ma trận, và $D\lambda(A)E = y^*Ex/y^*x$ với các vectơ riêng phải và trái $x$ và $y$. Trên một đường cong Hermite, $\lambda_k' = u_k^*A'u_k$, và vectơ riêng $x$ với $u_k^*x = 1$ có đạo hàm $\sum_{j \ne k} (u_j^*A'u_k/(\lambda_k - \lambda_j))u_j$.
- Rellich: trên một đường cong giải tích thực gồm các ma trận Hermite, các trị riêng và một cơ sở trực chuẩn gồm các vectơ riêng có thể được chọn giải tích thực. Với hai tham số thực điều này không đúng, như các ma trận có các hàng $(s, t)$ và $(t, -s)$ cho thấy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Lambda(A)$ | danh sách $n$ trị riêng của $A \in M_n$, mỗi trị riêng được lặp lại theo bội đại số của nó, theo một thứ tự bất kỳ | @sec:pert-opening |
| $\kappa(X)$ | số điều kiện $\lVert X \rVert \, \lVert X^{-1} \rVert$ của một ma trận khả nghịch $X$, tỉ số giữa giá trị kỳ dị lớn nhất và giá trị kỳ dị nhỏ nhất của nó | @sec:pert-opening |
| $d(\alpha, \beta)$ | khoảng cách ghép cặp của hai danh sách $\alpha$ và $\beta$ gồm $n$ số phức, giá trị nhỏ nhất trên các cách ghép cặp của khoảng cách lớn nhất của một cặp | @sec:pert-continuity |
| $P'$ | phép chiếu bù $I - P$ của một phép chiếu trực giao $P$ | @sec:pert-davis-kahan |
| $\lVert \sin\Theta \rVert_\Phi$ | chuẩn $\lVert Q'P \rVert_\Phi$ với các phép chiếu trực giao $P$ và $Q$ cùng hạng, một hàm cỡ đối xứng của sin các góc chính | @sec:pert-davis-kahan |
