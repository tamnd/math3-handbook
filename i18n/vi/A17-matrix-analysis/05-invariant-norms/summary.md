---
title: Tóm tắt
source: content/A17-matrix-analysis/05-invariant-norms/summary.md
source_hash: "96c0bea4"
translator: agent
reviewed_by: ""
---

- Một chuẩn trên $M_n$ là bất biến unita khi $\lVert UAV \rVert = \lVert A \rVert$ với mọi ma trận unita $U$ và $V$. Theo von Neumann, các chuẩn này chính là các hàm $\lVert A \rVert_\Phi = \Phi(\sigma(A))$, trong đó $\Phi$ là một hàm cỡ đối xứng. Chuẩn toán tử, chuẩn Frobenius, chuẩn vết, các chuẩn Ky Fan và các chuẩn Schatten là các ví dụ.
- Một hàm cỡ đối xứng là đơn điệu theo các giá trị tuyệt đối, và $\Phi(x) \le \Phi(y)$ khi $|x| \prec_w |y|$. Nếu $\Phi(e_1) = 1$, thì $\lVert A \rVert \le \lVert A \rVert_\Phi \le \lVert A \rVert_1$.
- Định lý so sánh chuẩn của Fan: $\lVert A \rVert \le \lVert B \rVert$ trong mọi chuẩn bất biến unita khi và chỉ khi $\lVert A \rVert_{(k)} \le \lVert B \rVert_{(k)}$ với $k = 1, \dots, n$, nghĩa là $\sigma(A) \prec_w \sigma(B)$.
- Bất đẳng thức vết von Neumann: $|\operatorname{tr} A^*B| \le \sum_i \sigma_i(A)\sigma_i(B)$. Do đó chuẩn đối ngẫu của $\lVert \cdot \rVert_\Phi$ là $\lVert \cdot \rVert_{\Phi'}$ với hàm cỡ đối ngẫu $\Phi'$, và bất đẳng thức Hölder đúng cho các chuẩn Schatten. Ngoài ra $\lVert XAY \rVert_\Phi \le \lVert X \rVert \lVert A \rVert_\Phi \lVert Y \rVert$.
- Mirsky: $|\sigma(A) - \sigma(B)| \prec_w \sigma(A - B)$. Vậy phân tích giá trị kỳ dị cắt cụt $A_k$ là một xấp xỉ tốt nhất có hạng không quá $k$ trong mọi chuẩn bất biến unita. Với $A$ và $B$ Hermite, ta cũng có $\Phi(\lambda(A) - \lambda(B)) \le \lVert A - B \rVert_\Phi$.
- Trong mọi chuẩn bất biến unita, nhân tử cực $U$ của $A = UP$ là một ma trận unita gần nhất với $A$. Phần Hermite $(A + A^*)/2$ là một ma trận Hermite gần nhất.
- Ma trận phức hợp $C_k(A)$, gồm các định thức con cỡ $k$, có tính nhân. Các trị riêng của nó là các tích của $k$ trị riêng của $A$, và các giá trị kỳ dị của nó là các tích của $k$ giá trị kỳ dị. Điều này cho định lý trội Weyl $|\lambda(A)| \prec_{\log} \sigma(A)$ và định lý Horn $\sigma(AB) \prec_{\log} \sigma(A)\sigma(B)$.
- Bất đẳng thức giữa trung bình cộng và trung bình nhân cho ma trận: $2\sigma_j(A^*B) \le \lambda_j(AA^* + BB^*)$, nên $2\lVert A^*B \rVert_\Phi \le \lVert AA^* + BB^* \rVert_\Phi$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi(x)$ | một hàm cỡ đối xứng của $x \in \mathbb{R}^n$ | @sec:uinv-gauge |
| $\lVert A \rVert_\Phi$ | chuẩn bất biến unita $\Phi(\sigma(A))$ | @sec:uinv-gauge |
| $\lVert A \rVert_{(k)}$ | chuẩn Ky Fan $\sigma_1(A) + \dots + \sigma_k(A)$ | @sec:uinv-gauge |
| $\lVert A \rVert_p$ | chuẩn Schatten $(\sum_i \sigma_i(A)^p)^{1/p}$, và $\sigma_1(A)$ khi $p = \infty$ | @sec:uinv-gauge |
| $\lvert x \rvert$ | danh sách $(\lvert x_1 \rvert, \dots, \lvert x_n \rvert)$ | @sec:uinv-gauge |
| $\Phi'$ | hàm cỡ đối ngẫu của $\Phi$ | @sec:uinv-duality |
| $A_k$ | phân tích giá trị kỳ dị cắt cụt hạng $k$ của $A$ | @sec:uinv-mirsky |
| $\mathbf{1}$ | vectơ có mọi phần tử bằng $1$ | @sec:uinv-nearest |
| $C_k(A)$ | ma trận phức hợp gồm các định thức con cỡ $k$ của $A$ | @sec:uinv-compound |
| $A[S, T]$ | ma trận con của $A$ gồm các hàng trong $S$ và các cột trong $T$ | @sec:uinv-compound |
