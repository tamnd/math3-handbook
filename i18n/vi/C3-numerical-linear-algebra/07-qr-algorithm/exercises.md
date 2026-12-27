---
title: Bài tập
source: content/C3-numerical-linear-algebra/07-qr-algorithm/exercises.md
source_hash: "ba3a891b"
translator: agent
reviewed_by: ""
---

::: exercise exr:qra-unshifted-2x2 {level=1}
Cho $A$ có các hàng $(2, 1)$ và $(1, 2)$. Hãy làm bằng tay một bước QR không dịch chuyển. Phần tử $(2, 1)$ nhỏ đi bao nhiêu lần, và hệ số đó so với $\lambda_2 / \lambda_1$ thế nào?
:::

::: exercise exr:qra-hessenberg-cost {level=1}
Hãy đếm từng số hạng số flop của @alg:qra-hessenberg với $n = 4$, rồi so sánh với $10 n^{3} / 3$.
:::

::: exercise exr:qra-block-complex {level=1}
Hãy tìm các trị riêng của khối có các hàng $(a, b)$ và $(c, a)$ khi $b c < 0$. Đây là dạng chuẩn của một khối $2 \times 2$ trong LAPACK.
:::

::: exercise exr:qra-tridiagonal-kept {level=2}
Chứng minh rằng một bước QR với một dịch chuyển thực bất kỳ giữ một ma trận ba đường chéo đối xứng vẫn là ma trận ba đường chéo đối xứng.
:::

::: exercise exr:qra-rayleigh-fails {level=2}
Chứng minh @prop:qra-rayleigh-fails. Sau đó chứng minh rằng mọi ma trận đối xứng $2 \times 2$ có đường chéo bằng không đều là điểm bất động của bước với dịch chuyển Rayleigh.
:::

::: exercise exr:qra-first-column {level=2}
Chứng minh rằng cột đầu của $(H - \sigma_1 I)(H - \sigma_2 I)$ với $H$ là ma trận Hessenberg trên có nhiều nhất ba phần tử khác không, và cột đó là thực khi $H$ là thực và $\sigma_2 = \bar\sigma_1$.
:::

::: exercise exr:qra-interlace {level=2}
Cho $d_1 < d_2$, $z_1 z_2 \ne 0$ và $\rho > 0$. Hãy chứng minh trực tiếp rằng các trị riêng của $\operatorname{diag}(d_1, d_2) + \rho z z^{\mathsf T}$ thỏa mãn $d_1 < \lambda_1 < d_2 < \lambda_2$. Điều gì xảy ra khi $\rho < 0$?
:::

::: exercise exr:qra-cuppen-cost {level=2}
Hãy suy ra @eq:qra-cuppen-cost. Số phép tính thay đổi thế nào nếu mỗi lần ghép tốn $r^{2}$ thay vì $r^{3}$?
:::

::: exercise exr:qra-exact-shift {level=2}
Cho $H$ không rút gọn và $\lambda$ là một trị riêng. Chứng minh rằng một bước QR với dịch chuyển $\lambda$ cho $h'_{n, n - 1} = 0$ và $h'_{nn} = \lambda$.
:::

::: exercise exr:qra-cyclic {level=2}
Cho $H$ là ma trận dịch chuyển vòng cấp $n \ge 3$, với các số một trên đường chéo phụ và tại $(1, n)$. Chứng minh rằng bước Francis với các dịch chuyển của @eq:qra-double-shift trả lại $H$, sai khác dấu.
:::

::: exercise exr:qra-implicit-q-proof {level=3}
Chứng minh @thm:qra-implicit-q. Sau đó hãy tìm hai phép đồng dạng trực giao đưa $\operatorname{diag}(1, 1, 2)$ về dạng Hessenberg có cùng cột đầu nhưng cho kết quả khác nhau.
:::

::: exercise exr:qra-rayleigh-quadratic-proof {level=3}
Chứng minh @thm:qra-rayleigh-quadratic. Sau đó chứng minh rằng phép dịch Wilkinson cũng cho $\lvert h'_{n, n - 1} \rvert = O(\varepsilon^{2})$.
:::

::: exercise exr:qra-real-schur-proof {level=3}
Chứng minh @thm:qra-real-schur, và chứng minh rằng có thể chọn các khối $2 \times 2$ sao cho các cặp phức xuất hiện theo một thứ tự cho trước bất kỳ.
:::

::: exercise exr:qra-secular-proof {level=3}
Chứng minh @thm:qra-secular, và suy ra @eq:qra-gu-eisenstat từ định thức của $D + \rho z z^{\mathsf T} - \lambda I$.
:::

::: exercise exr:qra-francis-kublanovskaya {level=4 source=francis1961}
Hãy đọc các bài báo của Francis [@francis1961; @francis1962] và Kublanovskaya [@kublanovskaya1962]. Mỗi người đã đi đến thuật toán QR như thế nào, Francis đã thêm gì để nó dùng được trong thực hành, và Kublanovskaya đã chứng minh gì về sự hội tụ?
:::

::: exercise exr:qra-wilkinson-global {level=4 source=wilkinson1968}
Hãy đọc chứng minh của Wilkinson cho @thm:qra-wilkinson-global và cách trình bày của Parlett [@parlett1998, Chapter 8]. Đại lượng nào giảm ở mỗi bước, và vì sao lập luận không đúng cho dịch chuyển Rayleigh?
:::

::: exercise exr:qra-laplacian {level=2 compute=true}
Hãy dùng `Francis`, `SymmetricQR` và `DivideConquer` trong `examples/C3/hqr/` cho toán tử Laplace rời rạc cấp 100. So sánh các trị riêng với $2 - 2 \cos(k \pi / 101)$, và đếm số bước của hai phương pháp QR.
:::

::: exercise exr:qra-lean-trace {level=2 lean=true}
Hãy chứng minh trong Lean rằng $\operatorname{tr}(Q^{\mathsf T} A Q) = \operatorname{tr} A$ với $Q$ thuộc `Matrix.orthogonalGroup`, dùng `Matrix.trace_mul_comm` và `Matrix.mem_orthogonalGroup_iff'`. Vậy thuật toán QR giữ nguyên vết.

```lean
import Mathlib

open Matrix

theorem qra_trace {n : Type*} [Fintype n] [DecidableEq n]
    (A : Matrix n n ℝ) (Q : Matrix.orthogonalGroup n ℝ) :
    ((Q : Matrix n n ℝ)ᵀ * A * Q).trace = A.trace := by
  sorry
```
:::

::: lean exr:qra-lean-trace
:::

## Cùng trao đổi

- Thuật toán QR không có chứng minh hội tụ toàn cục cho ma trận không đối xứng, vậy mà mọi thư viện đều dựa vào nó. Bằng chứng nào làm điều đó hợp lý?
- Vì sao lại tính nghiệm của đa thức qua một phương pháp tính trị riêng tốn $O(n^{3})$ thay vì dùng phương pháp Newton cho $p$?
- Khi nào bạn sẽ chọn phép chia đôi, QR đối xứng hay chia để trị cho một ma trận ba đường chéo đối xứng?
