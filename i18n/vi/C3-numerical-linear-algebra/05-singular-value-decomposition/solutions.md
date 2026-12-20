---
title: Lời giải
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/solutions.md
source_hash: "79eb653c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:svdc-opening
1. Nó đối xứng, và $x^{\mathsf T} A x$ là một tích phân của $\lvert \sum_j x_j e^{\mathrm i j \omega} \rvert^{2}$ với trọng là biến đổi Fourier của hàm Gauss, vốn dương. Vậy $A$ xác định dương.
2. 44. Trong phạm vi sai số cỡ $10^{-8}$, không thể phân biệt ma trận này với một ma trận hạng 44.
3. $64 \varepsilon_{\mathrm{mach}} = 128 u$.
:::

::: answer chk:svdc-perturbation
1. Sai số tuyệt đối không quá $10^{-15}$, tức sai số tương đối $10^{-5}$, nên khoảng 5 chữ số.
2. $J(A)$ có các trị riêng $\pm 3 \sqrt 5$ và $\pm \sqrt 5$, theo @prop:svdc-jordan-wielandt và @exr:svdc-running.
3. Giá trị dịch đi không quá $\lVert E \rVert_2$. Vectơ dịch đi khoảng $\lVert E \rVert_2$ chia cho khoảng cách tới giá trị kỳ dị khác gần nhất, mà khoảng cách này có thể nhỏ.
:::

::: answer chk:svdc-bidiagonal
1. Bốn từ bên trái và hai từ bên phải, như trong @fig:svdc-bidiagonal-steps.
2. $B^{\mathsf T} B = \begin{pmatrix} 1 & 3 \\ 3 & 13 \end{pmatrix}$.
3. Không. Nó tốn $4 n^{3}$, so với $\tfrac83 n^{3}$.
:::

::: answer chk:svdc-golub-reinsch
1. Vào $d_{lo}$, $f_{lo}$ và phép dịch, mà phép dịch phụ thuộc vào hai cột cuối của khối.
2. Một phép thử so với $\lVert B \rVert_2$ sẽ đặt bằng không những phần tử lớn so với một giá trị kỳ dị nhỏ, và sẽ phá hủy giá trị đó. Phép thử so với các phần tử lân cận an toàn hơn, nhưng đặt $f_i$ bằng 0 không phải là một phép điều chỉnh tỉ lệ, nên @thm:svdc-demmel-kahan không bao hàm nó. Demmel và Kahan dùng một phép thử chặt hơn để có đầy đủ độ chính xác tương đối.
3. Mọi phần tử mới là tích hoặc thương của các phần tử cũ, mỗi phần tử có sai số tương đối nhỏ, nên @thm:svdc-demmel-kahan áp dụng được. Bước có dịch trừ đi $\mu$ và có thể gây triệt tiêu.
:::

::: answer chk:svdc-rank
1. Ba. Vì $10^{-3} > 10^{-6} + 10^{-7}$ và $10^{-9} < 10^{-6} - 10^{-7}$, @eq:svdc-rank-gap đúng và hạng không thay đổi.
2. $10 (1000 + 800 + 1) = 18010$, so với $8 \cdot 10^{5}$.
3. $\sigma_6$, theo @prop:svdc-truncated-error.
:::

::: answer chk:svdc-regularization
1. Chúng bằng $u_i^{\mathsf T} b_{\mathrm{ex}} + u_i^{\mathsf T} e$. Phần đầu giảm theo $\sigma_i$, còn phần thứ hai có độ lớn $\lVert e \rVert / 8$ với mọi $i$.
2. $9 / 10$.
3. Một SVD: nó tốn $O(n^{3})$ một lần rồi $O(n)$ cho mỗi $\lambda$, trong khi mỗi QR tốn $O(n^{3})$.
:::

::: answer chk:svdc-tls
1. Nếu $A$ có hạng cột đầy đủ, thì $\sigma_{n + 1}(C) = 0 < \sigma_n(A)$, và $x_{\mathrm{TLS}}$ là nghiệm chính xác của $A x = b$, cũng chính là $x_{\mathrm{LS}}$.
2. Các sai số trong $t$ làm các điểm trải ra theo phương ngang, và bình phương tối thiểu, vốn chỉ hiệu chỉnh $y$, làm đường thẳng thoải đi. Bình phương tối thiểu toàn phần hiệu chỉnh cả hai.
3. Khi đó $\sigma_n(A) = 0 \le \sigma_{n + 1}(C)$, và nó dừng ở dòng 3.
:::

::: solution exr:svdc-running
1. $A^{\mathsf T} A = \begin{pmatrix} 25 & 20 \\ 20 & 25 \end{pmatrix}$, với các trị riêng $45$ và $5$ ứng với $(1, 1)$ và $(1, -1)$. Vậy $\sigma_1 = 3 \sqrt 5$ và $\sigma_2 = \sqrt 5$.
2. $\sigma_1 \sigma_2 = 15 = \lvert \det A \rvert$, và $45 + 5 = 9 + 16 + 25$.
3. Nếu $A + E$ suy biến, thì $\sigma_2(A + E) = 0$, và định lý cho $\lVert E \rVert_2 \ge \sqrt 5$. Ma trận $E = -\sqrt 5 \, u_2 v_2^{\mathsf T}$ đạt giá trị này.
:::

::: solution exr:svdc-rank-diag
Hạng là 2, và ma trận hạng 2 gần nhất là $\operatorname{diag}(1, 10^{-3}, 0)$, ở khoảng cách $10^{-12}$. Các điều kiện $10^{-3} > 10^{-8} + \eta$ và $10^{-12} < 10^{-8} - \eta$ đúng khi $\eta < 10^{-8} - 10^{-12}$.
:::

::: solution exr:svdc-tik-half
Tại $\sigma = \lambda$, hệ số bằng $\lambda^{2} / (2 \lambda^{2})$. Nó bằng $0.99$ tại $\sigma = \sqrt{99} \, \lambda \approx 9.95 \lambda$ và bằng $0.01$ tại $\sigma = \lambda / \sqrt{99} \approx 0.1005 \lambda$, gần các mốc thập phân $10 \lambda$ và $\lambda / 10$ của hình.
:::

::: solution exr:svdc-jordan-wielandt
$J(A) (u_i, \pm v_i) = (\pm A v_i, A^{\mathsf T} u_i) = (\pm \sigma_i u_i, \sigma_i v_i) = \pm \sigma_i (u_i, \pm v_i)$. Với $j > n$, $u_j$ trực giao với miền giá trị của $A$, nên $A^{\mathsf T} u_j = 0$ và $J(A)(u_j, 0) = 0$. $2n + (m - n) = m + n$ vectơ này trực chuẩn sau khi nhân $2n$ vectơ đầu với $1/\sqrt 2$, nên chúng là một hệ đầy đủ các vectơ riêng. Với ví dụ cỡ $3 \times 2$, các trị riêng là $\pm 2$, $\pm 1$ và $0$.
:::

::: solution exr:svdc-bidiag-cost
$P_k$ có độ dài $m - k + 1$ và tác động lên các cột $k + 1, \dots, n$, tốn $4(m - k + 1)(n - k)$ flop. $Q_k$ có độ dài $n - k$ và tác động lên các hàng $k + 1, \dots, m$, tốn $4(m - k)(n - k)$ flop. Tính tới bậc dẫn đầu, tổng là $8 \sum_{j = 0}^{n - 1} (m - j)(n - j) \approx 8 (\tfrac12 m n^{2} - \tfrac16 n^{3})$, như trong chứng minh của @prop:qrl-householder-cost.
:::

::: solution exr:svdc-distance
Nếu $A + E$ suy biến, thì $\sigma_n(A + E) = 0$, và @thm:svdc-perturbation cho $\lVert E \rVert_2 \ge \sigma_n$. Ma trận $E = -\sigma_n u_n v_n^{\mathsf T}$ có chuẩn $\sigma_n$, và $(A + E) v_n = 0$. Cuối cùng, $\lVert A^{-1} \rVert_2 = 1/\sigma_n$.
:::

::: solution exr:svdc-stacked
Ma trận Gram $A^{\mathsf T} A + \lambda^{2} I = V (\Sigma^{\mathsf T} \Sigma + \lambda^{2} I) V^{\mathsf T}$ có các trị riêng $\sigma_i^{2} + \lambda^{2}$. Vậy số điều kiện là $((\sigma_1^{2} + \lambda^{2}) / (\sigma_n^{2} + \lambda^{2}))^{1/2}$. QR Householder của ma trận xếp chồng là ổn định ngược (@thm:qrl-householder-stable). Việc lập ra $A^{\mathsf T} A$ bình phương số điều kiện, và với $\lambda$ nhỏ nó thêm vào các sai số làm tròn cỡ $u \sigma_1^{2}$, có thể vượt quá $\lambda^{2}$.
:::

::: solution exr:svdc-tsvd-min
Với $y = V^{\mathsf T} x$ và $c = U^{\mathsf T} b$, ta có $\lVert A_k x - b \rVert^{2} = \sum_{i \le k} (\sigma_i y_i - c_i)^{2} + \sum_{i > k} c_i^{2}$. Các điểm cực tiểu có $y_i = c_i / \sigma_i$ với $i \le k$ và $y_i$ tùy ý với $i > k$. Vậy $x = x_k + w$ với $w$ thuộc không gian sinh bởi $v_{k + 1}, \dots, v_n$, và $\lVert x \rVert^{2} = \lVert x_k \rVert^{2} + \lVert w \rVert^{2}$.
:::

::: solution exr:svdc-chan
QR tốn $2 m n^{2} - \tfrac23 n^{3}$, và @alg:svdc-bidiagonalize trên $R$ tốn $4 n^{3} - \tfrac43 n^{3} = \tfrac83 n^{3}$, tổng cộng $2 m n^{2} + 2 n^{3}$. Tổng này nhỏ hơn $4 m n^{2} - \tfrac43 n^{3}$ khi $2 m n^{2} > \tfrac{10}{3} n^{3}$, tức là $m > \tfrac53 n$. Khi $m / n \to \infty$, tỉ số của hai chi phí tiến tới $\tfrac12$.
:::

::: solution exr:svdc-perturbation
@lem:weyl-singular với $X = A$, $Y = E$ và $j = 1$ cho $\sigma_i(A + E) \le \sigma_i(A) + \lVert E \rVert_2$. Với $X = A + E$ và $Y = -E$, nó cho $\sigma_i(A) \le \sigma_i(A + E) + \lVert E \rVert_2$. Với trị riêng, $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $E = \begin{pmatrix} 0 & 0 \\ \epsilon & 0 \end{pmatrix}$ cho các trị riêng $\pm \sqrt{\epsilon}$, dịch đi nhiều hơn $\lVert E \rVert_2 = \epsilon$ khi $\epsilon < 1$.
:::

::: solution exr:svdc-filter
Với SVD đầy đủ, $A^{\mathsf T} A + \lambda^{2} I = V (\Sigma^{\mathsf T} \Sigma + \lambda^{2} I) V^{\mathsf T}$ và $A^{\mathsf T} b = V \Sigma^{\mathsf T} c$. Vậy $V^{\mathsf T} x_\lambda$ có các phần tử $\sigma_i c_i / (\sigma_i^{2} + \lambda^{2}) = \varphi_i c_i / \sigma_i$. Khi $\lambda \to 0$, $\varphi_i \to 1$ với $\sigma_i > 0$, còn các số hạng có $\sigma_i = 0$ bằng 0. Giới hạn là $\sum_{\sigma_i > 0} (c_i / \sigma_i) v_i = A^{+} b$, và đó là $x_{\mathrm{LS}}$ khi hạng cột đầy đủ.
:::

::: solution exr:svdc-tls
Khối trên của $C^{\mathsf T} C v = \sigma^{2} v$ là $A^{\mathsf T} A w + A^{\mathsf T} b \, v_{n + 1} = \sigma^{2} w$ với $w = (v_1, \dots, v_n)$. Chia cho $-v_{n + 1}$ để được $A^{\mathsf T} A x - A^{\mathsf T} b = \sigma^{2} x$. Trong SVD của $A$, các hệ số của $x_{\mathrm{TLS}}$ là $\sigma_i c_i / (\sigma_i^{2} - \sigma^{2})$, và các hệ số của $x_{\mathrm{LS}}$ là $c_i / \sigma_i$. Vì $\sigma_i > \sigma \ge 0$, mỗi hệ số thứ nhất có độ lớn ít nhất bằng hệ số thứ hai tương ứng.
:::

::: solution exr:svdc-implicit-shift
Các phần tử ngoài đường chéo của $T$ là $d_i f_i \ne 0$, nên $T - \mu I$ không suy giảm được và không suy biến. Trong phân tích QR của nó, $R$ không suy biến, và $Q = (T - \mu I) R^{-1}$ là ma trận Hessenberg trên với $q_{k + 1, k} \ne 0$. Khi đó $Q^{\mathsf T} T Q = R Q + \mu I$ là ma trận Hessenberg trên với đường chéo dưới khác không, và nó đối xứng, nên nó là ma trận ba đường chéo không suy giảm được. Ma trận $\bar B^{\mathsf T} \bar B = \bar V^{\mathsf T} T \bar V$ là ba đường chéo với $\bar V e_1 = \pm Q e_1$. Theo hệ thức truy hồi @eq:arn-lanczos, mỗi cột của $Q$ suy ra từ hai cột trước, sai khác một dấu, vì các phần tử ngoài đường chéo khác không. Các cột của $\bar V$ tuân theo cùng hệ thức truy hồi đó. Quy nạp cho $\bar V = Q D$, và từ đó có @eq:svdc-implicit.
:::

::: solution exr:svdc-lcurve
$\varphi_i' = d\varphi_i / d\lambda = -2 \lambda \sigma_i^{2} / (\sigma_i^{2} + \lambda^{2})^{2} < 0$ với $\sigma_i > 0$. Trong @eq:svdc-lnorms, các số hạng của $\rho^{2}$ tăng và các số hạng của $\eta^{2}$ giảm, một cách ngặt nếu có $c_i \ne 0$ với $\sigma_i > 0$. Tiếp theo, $d(\eta^{2}) / d\lambda = \sum 2 \varphi_i \varphi_i' c_i^{2} / \sigma_i^{2}$ và $d(\rho^{2}) / d\lambda = -\sum 2 (1 - \varphi_i) \varphi_i' c_i^{2}$. Vì $\varphi_i / \sigma_i^{2} = 1/(\sigma_i^{2} + \lambda^{2}) = (1 - \varphi_i) / \lambda^{2}$, tỉ số bằng $-1/\lambda^{2}$.
:::

::: solution exr:svdc-demmel-kahan
Theo đặc trưng min-max, $\sigma_i(X Y) \le \lVert X \rVert_2 \sigma_i(Y)$ và $\sigma_i(Y X) \le \lVert X \rVert_2 \sigma_i(Y)$, và điều này cho khẳng định đầu tiên. Để nhân $d_k$ với $\alpha$, lấy $D_1$ có $\alpha$ ở các hàng $k, \dots, n$ và $D_2$ có $1/\alpha$ ở các cột $k + 1, \dots, n$, và các số 1 ở những chỗ khác. Để nhân $f_k$ theo cùng cách, lấy $D_2$ có $\alpha$ ở các cột $k + 1, \dots, n$ và $D_1$ có $1/\alpha$ ở các hàng $k + 1, \dots, n$. Mỗi phép điều chỉnh tỉ lệ làm mọi $\sigma_i$ thay đổi không quá $\max(\lvert \alpha \rvert, 1/\lvert \alpha \rvert)$ lần theo cả hai chiều. Áp dụng lần lượt $2n - 1$ phép điều chỉnh tỉ lệ và nhân các thừa số lại.
:::

::: solution exr:svdc-history
Stewart [@stewart1993] cho biết Beltrami xét các ma trận vuông thực có các giá trị kỳ dị phân biệt, từ các vectơ riêng của $A^{\mathsf T} A$ và $A A^{\mathsf T}$. Jordan, một cách độc lập, xét trường hợp tổng quát bằng cách cực đại hóa $x^{\mathsf T} A y$ trên các vectơ đơn vị rồi hạ bậc. Schmidt chứng minh định lý xấp xỉ năm 1907 cho các toán tử tích phân. Eckart và Young tìm lại nó cho ma trận năm 1936 [@eckart1936], và tên của họ được gắn với định lý.
:::

::: solution exr:svdc-deblur
Với nhiễu $10^{-2}$, các hệ số chạm mức nhiễu sớm hơn so với nhiễu $10^{-4}$, nên ít số hạng dùng được hơn và sai số lớn hơn. Bước nhảy vẫn bị mờ, vì nó cần các vectơ kỳ dị về sau. Trong hai chiều, $B = A X A$ với $A$ đối xứng, và $\hat X = V F V^{\mathsf T}$ với $f_{ij} = \varphi_{ij} (u_i^{\mathsf T} B u_j) / (\sigma_i \sigma_j)$.
:::

::: solution exr:svdc-lean
`Matrix.mul_fin_two` biến tích thành ma trận gồm bốn phần tử $3 \cdot 3 + 4 \cdot 4$ và các phần tử tương tự, và `norm_num` tính giá trị của chúng. `Matrix.det_fin_two_of` cho $25 \cdot 25 - 20 \cdot 20 = 225$.

```lean
import Mathlib

theorem svdc_gram :
    !![(3 : ℝ), 4; 0, 5] * !![(3 : ℝ), 0; 4, 5] = !![25, 20; 20, 25] ∧
      (!![(25 : ℝ), 20; 20, 25]).det = 225 := by
  constructor
  · rw [Matrix.mul_fin_two]
    norm_num
  · rw [Matrix.det_fin_two_of]
    norm_num
```
:::
