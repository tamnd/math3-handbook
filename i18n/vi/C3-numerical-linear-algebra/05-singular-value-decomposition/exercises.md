---
title: Bài tập
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/exercises.md
source_hash: "50f31dee"
translator: agent
reviewed_by: ""
---

::: exercise exr:svdc-running {level=1}
Cho $A = \begin{pmatrix} 3 & 0 \\ 4 & 5 \end{pmatrix}$.

1. Tính $A^{\mathsf T} A$ và các trị riêng của nó, và chứng minh rằng các giá trị kỳ dị là $3 \sqrt 5$ và $\sqrt 5$.
2. Kiểm tra rằng $\sigma_1 \sigma_2 = \lvert \det A \rvert$ và $\sigma_1^{2} + \sigma_2^{2} = \lVert A \rVert_F^{2}$.
3. Theo @thm:svdc-perturbation, $\lVert E \rVert_2$ phải lớn tới đâu để $A + E$ suy biến?
:::

::: exercise exr:svdc-rank-diag {level=1}
Cho $A = \operatorname{diag}(1, 10^{-3}, 10^{-12})$. Tìm $\operatorname{rank}_\tau(A)$ với $\tau = 10^{-8}$, và ma trận gần nhất có hạng đó theo chuẩn 2. Với những $\eta$ nào thì @eq:svdc-rank-gap bảo đảm cùng một hạng số cho mọi $A + E$ với $\lVert E \rVert_2 \le \eta$?
:::

::: exercise exr:svdc-tik-half {level=1}
Chứng minh rằng hệ số Tikhonov @eq:svdc-tik-filter bằng $\tfrac12$ tại $\sigma = \lambda$. Tìm $\sigma$ tại đó nó bằng $0.99$ và tại đó nó bằng $0.01$, và so sánh với @fig:svdc-filter.
:::

::: exercise exr:svdc-jordan-wielandt {level=2}
Chứng minh @prop:svdc-jordan-wielandt. Tìm các trị riêng của $J(A)$ với một ma trận cỡ $3 \times 2$ có các giá trị kỳ dị 2 và 1.
:::

::: exercise exr:svdc-bidiag-cost {level=2}
Đếm số flop của @alg:svdc-bidiagonalize. Chứng minh rằng bước $k$ tốn $4(m - k + 1)(n - k) + 4(m - k)(n - k)$ flop, tính tới bậc dẫn đầu, và tổng là $4 m n^{2} - \tfrac43 n^{3}$.
:::

::: exercise exr:svdc-distance {level=2}
Cho $A$ vuông và không suy biến. Chứng minh rằng $\sigma_n = \min \{ \lVert E \rVert_2 : A + E \text{ suy biến} \}$, và tìm một $E$ hạng một đạt giá trị này. Suy ra rằng $\lVert A^{-1} \rVert_2^{-1}$ là khoảng cách tới ma trận suy biến gần nhất.
:::

::: exercise exr:svdc-stacked {level=2}
Chứng minh rằng ma trận xếp chồng trong @eq:svdc-stacked có các giá trị kỳ dị $(\sigma_i^{2} + \lambda^{2})^{1/2}$, và tìm số điều kiện của nó. Vì sao QR Householder của ma trận xếp chồng tốt hơn một phân tích Cholesky của $A^{\mathsf T} A + \lambda^{2} I$ khi $\lambda$ nhỏ?
:::

::: exercise exr:svdc-tsvd-min {level=2}
Cho $x_k = \sum_{i \le k} (u_i^{\mathsf T} b / \sigma_i) v_i$ với $\sigma_k > 0$. Chứng minh rằng $x_k$ cực tiểu hóa $\lVert A_k x - b \rVert$, và mọi điểm cực tiểu khác có dạng $x_k + w$ với $w \perp x_k$, nên $x_k$ có chuẩn nhỏ nhất.
:::

::: exercise exr:svdc-chan {level=2}
Chứng minh rằng QR rồi đưa $R$ về dạng hai đường chéo tốn $2 m n^{2} + 2 n^{3}$ flop, và cách này rẻ hơn @alg:svdc-bidiagonalize khi $m > \tfrac53 n$. Khoản tiết kiệm là bao nhiêu khi $m / n \to \infty$?
:::

::: exercise exr:svdc-perturbation {level=3}
Đưa ra một chứng minh thứ hai của @thm:svdc-perturbation từ bất đẳng thức Weyl @lem:weyl-singular. Sau đó chỉ ra bằng một ví dụ cấp 2 rằng cùng cận đó không đúng cho các trị riêng của một ma trận không đối xứng.
:::

::: exercise exr:svdc-filter {level=3}
Đưa ra một chứng minh thứ hai của công thức cho $x_\lambda$ trong @thm:svdc-filter từ các phương trình của @prop:svdc-tikhonov-stacked. Chứng minh rằng $x_\lambda \to x_{\mathrm{LS}}$ khi $\lambda \to 0$ nếu $A$ có hạng cột đầy đủ, và $x_\lambda \to A^{+} b$ trong trường hợp tổng quát.
:::

::: exercise exr:svdc-tls {level=3}
Dưới giả thiết của @thm:svdc-tls, chứng minh rằng $(A^{\mathsf T} A - \sigma_{n + 1}(C)^{2} I) x_{\mathrm{TLS}} = A^{\mathsf T} b$ và $\lVert x_{\mathrm{TLS}} \rVert \ge \lVert x_{\mathrm{LS}} \rVert$.
:::

::: exercise exr:svdc-implicit-shift {level=3}
Chứng minh @prop:svdc-implicit-shift. Trước hết chứng minh rằng $Q^{\mathsf T} T Q$ là một ma trận ba đường chéo không suy giảm được. Sau đó dùng hệ thức truy hồi Lanczos của Chương 10 (@eq:arn-lanczos), vốn xác định mỗi cột từ hai cột trước, cho hai ma trận ba đường chéo có cùng vectơ đầu tiên.
:::

::: exercise exr:svdc-lcurve {level=3}
Cho $\rho(\lambda) = \lVert A x_\lambda - b \rVert$ và $\eta(\lambda) = \lVert x_\lambda \rVert$. Từ @eq:svdc-lnorms, chứng minh rằng $\rho$ tăng và $\eta$ giảm khi $\lambda$ tăng, trừ khi $b$ trực giao với miền giá trị của $A$, và $d(\eta^{2}) / d(\rho^{2}) = -1/\lambda^{2}$.
:::

::: exercise exr:svdc-demmel-kahan {level=4 source=demmel1990}
Chứng minh @thm:svdc-demmel-kahan. Trước hết chứng minh rằng $\sigma_i(D_1 B D_2) \le \lVert D_1 \rVert_2 \lVert D_2 \rVert_2 \, \sigma_i(B)$ với $D_1$ và $D_2$ đường chéo. Sau đó viết sự thay đổi một phần tử của một ma trận hai đường chéo theo thừa số $\alpha$ dưới dạng một phép điều chỉnh tỉ lệ như vậy với $\lVert D_1 \rVert_2 \lVert D_2 \rVert_2 = \max(\lvert \alpha \rvert, 1/\lvert \alpha \rvert)$.
:::

::: exercise exr:svdc-history {level=4 source=stewart1993}
Beltrami và Jordan tìm ra SVD vào các năm 1873 và 1874 [@beltrami1873; @jordan1874]. Theo lịch sử của Stewart, hãy mô tả mỗi người đã chứng minh được gì. Giải thích vì sao định lý xấp xỉ của Schmidt và của Eckart và Young lại gắn với SVD.
:::

::: exercise exr:svdc-deblur {level=2 compute=true}
Dùng gói `examples/C3/svd` hoặc chương trình của riêng bạn. Dựng $A$ = `Blur(128, 4)` và một tín hiệu của riêng bạn có một bước nhảy và một phần trơn, rồi thêm nhiễu có độ lớn tương đối $10^{-2}$ và sau đó $10^{-4}$.

1. Vẽ đồ thị Picard và tìm chỗ mà nhiễu bắt đầu áp đảo.
2. Tìm SVD cắt cụt tốt nhất và góc của đường cong L, và so sánh sai số của chúng.
3. Lặp lại trong hai chiều: làm mờ một bức ảnh $X$ cấp 48 bằng $A X A^{\mathsf T}$, và khôi phục nó bằng SVD của $A$.
:::

::: exercise exr:svdc-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng với $A$ có các hàng $(3, 0)$ và $(4, 5)$, ma trận $A^{\mathsf T} A$ có các hàng $(25, 20)$ và $(20, 25)$ và định thức 225. Các bổ đề `Matrix.mul_fin_two` và `Matrix.det_fin_two_of` viết tích và định thức theo từng phần tử, và `norm_num` làm phần còn lại.

```lean
import Mathlib

theorem svdc_gram :
    !![(3 : ℝ), 4; 0, 5] * !![(3 : ℝ), 0; 4, 5] = !![25, 20; 20, 25] ∧
      (!![(25 : ℝ), 20; 20, 25]).det = 225 := by
  sorry
```
:::

::: lean exr:svdc-lean
:::

## Cùng trao đổi

- Hạng số phụ thuộc vào một dung sai. Ai nên chọn nó: chương trình, người dùng, hay nguồn của dữ liệu?
- Góc của đường cong L không cần biết gì về nhiễu. Khi nào bạn tin nó, và khi nào bạn thích một ước lượng của mức nhiễu hơn?
- Bình phương tối thiểu toàn phần coi mọi cột đều có nhiễu. Hãy nêu một phép khớp mà điều này đúng và một phép khớp mà điều này sai.
