---
title: "Tóm tắt"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/summary.md
source_hash: "b1e43a06"
translator: agent
reviewed_by: ""
---

- $M_x$ trên $L^2[0, 1]$ và $-\Delta$ trên $\ell^2(\mathbb{Z})$ không có vectơ riêng, nhưng $\langle \delta_0, p(-\Delta) \delta_0 \rangle$ là tích phân của $p$ theo luật arcsin. Các độ đo thay thế các trọng số trên trị riêng.
- Mỗi vectơ $x$ có một độ đo phổ $\mu_x$ trên $\sigma(A)$ với $\langle x, f(A) x \rangle = \int f \, d\mu_x$ khi $f$ liên tục, từ định lý biểu diễn Riesz (@def:spbd-spectral-measure, @ex:spbd-matrix-measure).
- Phép tính Borel mở rộng $f \mapsto f(A)$ tới các hàm Borel bị chặn. Nó là một $*$-ánh xạ nhân tính với $\lVert f(A) x \rVert^2 = \int |f|^2 \, d\mu_x$, và nó biến sự hội tụ từng điểm bị chặn thành hội tụ mạnh (@thm:spbd-borel-calculus).
- Một độ đo giá trị phép chiếu gán các phép chiếu trực giao cho các tập Borel, cộng tính đếm được theo nghĩa mạnh, và có thể lấy tích phân các hàm Borel bị chặn theo nó (@def:spbd-pvm, @prop:spbd-pvm-integral).
- Định lý phổ: $A = \int \lambda \, dE(\lambda)$ với đúng một độ đo giá trị phép chiếu $E$ có giá bị chặn, $E(\Omega) = \chi_\Omega(A)$ (@thm:spbd-spectral). Giá của nó là $\sigma(A)$, và $E(\{\lambda\})$ là phép chiếu lên $\ker(A - \lambda)$ (@prop:spbd-support). Với $M_x$, $E(\Omega)$ là phép nhân với $\chi_\Omega$ (@ex:spbd-position).
- Trên một không gian khả li, $\mathcal{H}$ là một tổng trực giao của các không gian con cyclic (@def:spbd-cyclic, @lem:spbd-cyclic-decomposition), và $A$ tương đương unita với một phép nhân với một hàm thực trên một không gian $L^2$ của một độ đo hữu hạn (@thm:spbd-multiplication-form). Với $-\Delta$, các vectơ chẵn và lẻ cho hai không gian con cyclic (@ex:spbd-laplacian-form).
- Phân tích Lebesgue của các độ đo phổ tách $\mathcal{H}$ thành các không gian con rút gọn $\mathcal{H}_{pp} \oplus \mathcal{H}_{ac} \oplus \mathcal{H}_{sc}$, cho các phổ điểm thuần túy, liên tục tuyệt đối và kỳ dị liên tục (@thm:spbd-spectral-subspaces, @def:spbd-spectral-types). Độ đo Cantor là kỳ dị liên tục (@ex:spbd-cantor), và một nhiễu loạn hạng một có thể tạo ra một trị riêng (@ex:spbd-rank-one).
- Một toán tử chuẩn tắc bị chặn là $\int z \, dE(z)$ với một độ đo giá trị phép chiếu trên $\sigma(T) \subseteq \mathbb{C}$ (@thm:spbd-normal). Với phép biến đổi Fourier, bốn phép chiếu phổ là các đa thức theo $\mathcal{F}$ (@ex:spbd-fourier).
- Có thể tính các mômen của $\mu_x$ từ các lũy thừa của $A$, nhưng chúng xác định độ đo một cách kém ổn định (@alg:spbd-moments). Quá trình Lanczos cho một ma trận Jacobi $J_N$ có các trị riêng và bình phương thành phần thứ nhất của các vectơ riêng là các nút và trọng số của công thức Gauss cho $\mu_x$ (@alg:spbd-lanczos, @prop:spbd-gauss-quadrature, @ex:spbd-lanczos-laplacian).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_x$ | độ đo phổ của vectơ $x$ | @sec:spbd-borel |
| $\mu_{x, y}$ | độ đo phổ phức của $x$ và $y$, theo đồng nhất thức phân cực | @sec:spbd-borel |
| $B_b(K)$ | các hàm Borel bị chặn trên $K$ | @sec:spbd-borel |
| $f(A)$ | phép tính hàm Borel của $A$ | @sec:spbd-borel |
| $\chi_\Omega$ | hàm chỉ thị của tập $\Omega$ | @sec:spbd-borel |
| $E(\Omega)$ | phép chiếu phổ của tập Borel $\Omega$ | @sec:spbd-pvm |
| $\int f \, dE$ | tích phân của $f$ theo một độ đo giá trị phép chiếu | @sec:spbd-pvm |
| $\mathcal{H}_x$ | không gian con cyclic của $x$ | @sec:spbd-multiplication |
| $\mathcal{H}_{pp}, \mathcal{H}_{ac}, \mathcal{H}_{sc}$ | các không gian con điểm thuần túy, liên tục tuyệt đối và kỳ dị liên tục | @sec:spbd-types |
| $\sigma_{pp}, \sigma_{ac}, \sigma_{sc}$ | các phổ điểm thuần túy, liên tục tuyệt đối và kỳ dị liên tục | @sec:spbd-types |
| $J_N$ | ma trận Jacobi của $N$ bước Lanczos | @sec:spbd-computing |
