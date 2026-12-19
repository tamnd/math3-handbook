---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/11-gmres/summary.md
source_hash: "7262cedf"
translator: agent
reviewed_by: ""
---

- GMRES lấy vectơ của $x_0 + \mathcal{K}_k(A, r_0)$ có phần dư nhỏ nhất. Hệ thức Arnoldi biến điều này thành một bài toán bình phương tối thiểu cỡ $(k + 1) \times k$ với $\tilde{H}_k$ (@eq:gmr-residual). Các phép quay Givens giải nó từng bước một và cho $\lVert r_k \rVert = \beta \lvert s_1 \cdots s_k \rvert$ mà không cần lập $x_k$ (@prop:gmr-givens-residual).
- Phần dư là $p_k(A) r_0$ với $p_k \in \mathcal{P}_k^0$ tốt nhất (@eq:gmr-minpoly). Nó không tăng và đạt 0 muộn nhất ở bước bằng bậc của đa thức tối tiểu (@prop:gmr-finite).
- Với $A$ chéo hóa được, phần dư bị chặn bởi $\kappa(X)$ nhân với một bài toán đa thức trên các trị riêng (@thm:gmr-diagonalizable). Chặn của Elman dùng miền giá trị số (@thm:gmr-elman), và chặn bằng giả phổ dùng một chu tuyến bao quanh $\Lambda_\varepsilon(A)$ (@thm:gmr-pseudospectral).
- Mọi đường cong phần dư không tăng đều xảy ra với mọi tập trị riêng thực khác không (@thm:gmr-any-curve), nên không có chặn nào chỉ dùng các trị riêng mà đúng với mọi ma trận không chuẩn tắc.
- GMRES($m$) giữ bộ nhớ ở $m + 1$ vectơ nhưng có thể đình trệ, như trên phép dịch vòng (@prop:gmr-stagnation). FOM là phương pháp họ hàng kiểu Galerkin của GMRES (@eq:gmr-fom). Theo định lý Faber-Manteuffel, các phương pháp tối ưu có hệ thức truy hồi ngắn chỉ tồn tại cho những ma trận đặc biệt (@thm:gmr-faber-manteuffel).
- MINRES là GMRES cho các ma trận đối xứng với quá trình Lanczos và một phép cập nhật ba số hạng (@alg:gmr-minres). Trên hai khoảng ở hai phía của 0, tốc độ của nó được quyết định bởi $\kappa^2$, không phải $\kappa$ (@prop:gmr-minres-intervals).
- BiCG, QMR, CGS và BiCGSTAB dùng một không gian Krylov thứ hai hoặc các tích đa thức để giữ các hệ thức truy hồi ngắn. Chúng từ bỏ cực tiểu và có thể đổ vỡ. MGS-GMRES ổn định ngược (@thm:gmr-mgs-stable).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r_k$ | phần dư $b - A x_k$ của bước $k$ | @sec:gmr-algorithm |
| $c_k$ | côsin của phép quay Givens $G_k$ | @sec:gmr-algorithm |
| $s_k$ | sin của phép quay Givens $G_k$ | @sec:gmr-algorithm |
| $\gamma_k$ | phần tử cuối của $\beta e_1$ sau các phép quay, với $\lVert r_k \rVert = \lvert \gamma_{k + 1} \rvert$ | @sec:gmr-algorithm |
| $R_k$ | ma trận tam giác trên của $\tilde{H}_k$ sau các phép quay | @sec:gmr-algorithm |
| $\mathcal{P}_k^0$ | các đa thức bậc không quá $k$ với $p(0) = 1$ | @sec:gmr-polynomial |
| $\kappa(X)$ | số điều kiện của ma trận vectơ riêng | @sec:gmr-polynomial |
| $W(A)$ | miền giá trị số của $A$ | @sec:gmr-polynomial |
| $\Lambda_\varepsilon(A)$ | $\varepsilon$-giả phổ của $A$ | @sec:gmr-polynomial |
| $C_l$ | đa thức Chebyshev bậc $l$, được viết là $T_l$ trong C1 | @sec:gmr-minres |
| $\tilde{T}_k$ | ma trận ba đường chéo cỡ $(k + 1) \times k$ của Lanczos hoặc của phép song trực giao hóa | @sec:gmr-minres |
| $\tilde{r}_0$ | phần dư bóng, khởi đầu không gian Krylov thứ hai | @sec:gmr-bicg |
