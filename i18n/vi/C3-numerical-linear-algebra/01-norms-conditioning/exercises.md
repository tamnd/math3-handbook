---
title: Bài tập
source: content/C3-numerical-linear-algebra/01-norms-conditioning/exercises.md
source_hash: "fc5ebe63"
translator: agent
reviewed_by: ""
---

::: exercise exr:cond-norms-by-hand {level=1}
Cho $x = (2, -6, 3)$.

1. Tính $\lVert x \rVert_1$, $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$.
2. Tìm một vectơ đối ngẫu của $x$ cho mỗi chuẩn trong ba chuẩn, và kiểm tra rằng $\lVert y \rVert_D = 1$ và $y^* x = \lVert x \rVert$ với mỗi vectơ.
3. Chứng minh rằng mỗi vectơ đối ngẫu trong ba vectơ là duy nhất với $x$ này. Thay đổi một phần tử của $x$ để vectơ đối ngẫu theo chuẩn 1 không duy nhất, và một phần tử để vectơ đối ngẫu theo chuẩn $\infty$ không duy nhất.
:::

::: exercise exr:cond-kappa-by-hand {level=1}
Cho $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$.

1. Tìm $A^{-1}$, và tính $\kappa_1(A)$ và $\kappa_\infty(A)$.
2. $A$ đối xứng và xác định dương. Tìm các trị riêng của nó, và chứng minh rằng $\kappa_2(A) = (7 + 3\sqrt5)/2 \approx 6.854$.
3. Kiểm tra thứ tự $\kappa_2(A) \le \kappa_\infty(A)$ với @eq:cond-two-norm-bound.
:::

::: exercise exr:cond-skeel-by-hand {level=1}
Cho $A$ là ma trận của @exr:cond-kappa-by-hand.

1. Tính $|A^{-1}| \, |A|$ và $\operatorname{cond}(A)$, và so sánh với $\kappa_\infty(A)$.
2. Tính $\operatorname{cond}(A, x)$ với $x = (1, 0)$ và với $x = (1, -1)$.
3. Tìm phép co giãn $D$ của @thm:cond-bauer-scaling, và kiểm tra rằng $\kappa_\infty(DA) = \operatorname{cond}(A)$.
:::

::: exercise exr:cond-distance-by-hand {level=1}
Cho $A$ là ma trận của @exr:cond-kappa-by-hand.

1. Tính $\operatorname{dist}(A)$ theo chuẩn $\infty$ bằng @thm:cond-gastinel-kahan.
2. Theo chứng minh của định lý để tìm một ma trận suy biến $A + \Delta A$ với $\lVert \Delta A \rVert_\infty = \operatorname{dist}(A)$. Kiểm tra rằng định thức của nó bằng 0.
3. Tính khoảng cách theo chuẩn 2, và so sánh nó với khoảng cách theo chuẩn $\infty$.
:::

::: exercise exr:cond-norm-equivalence {level=2}
1. Chứng minh rằng $\lVert x \rVert_2 \le \lVert x \rVert_1 \le \sqrt n \, \lVert x \rVert_2$ với $x \in F^n$, và tìm mọi $x$ làm cho mỗi bất đẳng thức là một đẳng thức.
2. Suy ra rằng $\lVert A \rVert_2 / \sqrt n \le \lVert A \rVert_1 \le \sqrt n \, \lVert A \rVert_2$ với mọi ma trận $A$ cỡ $n \times n$.
3. Chứng minh rằng $\kappa_1(A)$ và $\kappa_2(A)$ khác nhau nhiều nhất một hệ số $n$, và $\kappa_2(A)$ và $\kappa_\infty(A)$ cũng vậy. Bạn được hệ số nào cho $\kappa_1(A)$ và $\kappa_\infty(A)$? Vậy một ma trận có điều kiện xấu theo một trong các chuẩn này thì có điều kiện xấu theo tất cả các chuẩn đó.
:::

::: exercise exr:cond-weighted-dual {level=2}
Cho $W$ là một ma trận khả nghịch cỡ $n \times n$ và $1 \le p \le \infty$, với số mũ liên hợp $q$.

1. Chứng minh rằng $\lVert x \rVert_W = \lVert W x \rVert_p$ là một chuẩn trên $F^n$.
2. Chứng minh rằng chuẩn đối ngẫu của nó là $\lVert y \rVert_{W, D} = \lVert W^{-*} y \rVert_q$, trong đó $W^{-*}$ là nghịch đảo của $W^*$.
3. Tìm chuẩn đối ngẫu của $\lVert x \rVert = \max(|x_1 + x_2|, |x_1 - x_2|)$ trên $\mathbb R^2$. Giải thích đáp số bằng một công thức đơn giản hơn cho chuẩn này.
:::

::: exercise exr:cond-dual-one-inf {level=2}
Chứng minh trực tiếp từ @def:cond-dual-norm, không dùng @thm:cond-holder, rằng đối ngẫu của chuẩn 1 là chuẩn $\infty$ và đối ngẫu của chuẩn $\infty$ là chuẩn 1.

1. Với chuẩn 1, chặn $|y^* x|$ bởi $\max_i |y_i| \sum_i |x_i|$, và chọn $x = e_k$ với một $k$ thích hợp.
2. Với chuẩn $\infty$, chọn $x_i = y_i / |y_i|$ khi $y_i \ne 0$.
3. Dùng phần 1 và @lem:cond-rank-one để chứng minh rằng một ma trận $ab^*$ có $\lVert ab^* \rVert_1 = \lVert a \rVert_1 \lVert b \rVert_\infty$.
:::

::: exercise exr:cond-frobenius {level=2}
1. Chứng minh rằng chuẩn Frobenius không phải là một chuẩn toán tử với $n \ge 2$, vì $\lVert I \rVert_F = \sqrt n$.
2. Chứng minh rằng chuẩn Frobenius là tương thích. Áp dụng bất đẳng thức Cauchy-Schwarz cho từng phần tử của $AB$.
3. Chứng minh cận sắc hơn $\lVert AB \rVert_F \le \lVert A \rVert_2 \, \lVert B \rVert_F$. Làm theo từng cột.
:::

::: exercise exr:cond-kappa-two {level=2}
Cho $A$ là một ma trận khả nghịch cỡ $n \times n$ với các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_n > 0$.

1. Chứng minh rằng $\kappa_2(A) = \sigma_1 / \sigma_n$, và rằng $\kappa_2(UAV) = \kappa_2(A)$ với $U$ và $V$ unita.
2. Chứng minh rằng $\kappa_2(A^* A) = \kappa_2(A)^2$.
3. Với $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, tìm $\sigma_1$ và $\sigma_2$ từ $\sigma_1^2 + \sigma_2^2 = \lVert A \rVert_F^2$ và $\sigma_1 \sigma_2 = |\det A|$, và tính $\kappa_2(A)$ và $\kappa_2(A^* A)$. Chương 4 quay lại phép bình phương này trong bài toán bình phương tối thiểu.
:::

::: exercise exr:cond-schatten-two {level=2}
1. Chứng minh rằng chuẩn Schatten 2 là chuẩn Frobenius, chuẩn Schatten $\infty$ là chuẩn 2, và chuẩn Ky Fan $\nu$ là chuẩn Schatten 1.
2. Chứng minh rằng $\lVert A \rVert_{S_1}^2 = \lVert A \rVert_F^2 + 2 |\det A|$ với một ma trận $A$ cỡ $2 \times 2$.
3. Tính ba chuẩn Schatten của ma trận ở @exr:cond-kappa-two với $p = 1, 2, \infty$, và kiểm tra thứ tự $\lVert A \rVert_{S_\infty} \le \lVert A \rVert_{S_2} \le \lVert A \rVert_{S_1}$.
:::

::: exercise exr:cond-column-scaling {level=2}
@eq:cond-row-scaling nói rằng một phép co giãn các hàng không làm thay đổi $\operatorname{cond}(A)$. Một phép co giãn các cột thì có. Cho $A$ là ma trận của @exr:cond-kappa-by-hand và $D_t = \operatorname{diag}(1, t)$ với $t > 0$.

1. Chứng minh rằng $\operatorname{cond}(A D_t) = \max(3 + 2t, \, 3 + 4/t)$.
2. Chứng minh rằng $\operatorname{cond}(A D_t)$ dần tới vô cùng khi $t \to 0$ và khi $t \to \infty$, và giá trị nhỏ nhất của nó là $3 + 2\sqrt2 \approx 5.83$, tại $t = \sqrt2$.
3. Một phép co giãn các cột là một phép đổi đơn vị đo của $x$. Giải thích vì sao $\operatorname{cond}(A D_t)$ đo sai số theo các đơn vị mới.
:::

::: exercise exr:cond-residual {level=2}
Cho $Ax = b$ với $b \ne 0$, cho $\hat x$ là một nghiệm xấp xỉ, và cho $r = b - A \hat x$ là phần dư của nó.

1. Chứng minh rằng $\lVert \hat x - x \rVert / \lVert x \rVert \le \kappa(A) \, \lVert r \rVert / \lVert b \rVert$.
2. Với ma trận của @eq:cond-opening-inverse, $b = (2, 2 + \delta)$ và $\hat x = (2, 0)$, tính phần dư theo chuẩn $\infty$. Chứng minh rằng nó nhỏ trong khi sai số thì không.
3. Giải thích vì sao một phần dư nhỏ tự nó không chứng tỏ rằng $\hat x$ chính xác.
:::

::: exercise exr:cond-dual-operator {level=3}
Cho một chuẩn trên $F^n$ và một chuẩn trên $F^m$, với các chuẩn đối ngẫu $\lVert \cdot \rVert_D$. Cho $A$ là một ma trận cỡ $m \times n$.

1. Chứng minh rằng $|y^* A x| \le \lVert A \rVert \, \lVert x \rVert \, \lVert y \rVert_D$ với $x \in F^n$ và $y \in F^m$.
2. Dùng @prop:cond-dual-dual để chứng minh rằng $\lVert A \rVert = \max \{ |y^* A x| : \lVert x \rVert = 1, \lVert y \rVert_D = 1 \}$.
3. Suy ra rằng chuẩn toán tử của $A^*$ từ $\lVert \cdot \rVert_D$ trên $F^m$ tới $\lVert \cdot \rVert_D$ trên $F^n$ là $\lVert A \rVert$. Vì sao điều này cho $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$?
:::

::: exercise exr:cond-unitarily-bounds {level=3}
Cho $\lVert \cdot \rVert$ là một chuẩn bất biến unita trên các ma trận $m \times n$, được chuẩn hóa sao cho $\lVert E_{11} \rVert = 1$, trong đó $E_{11}$ có một phần tử duy nhất bằng 1 ở vị trí $(1, 1)$.

1. Chứng minh rằng $\lVert A \rVert = g(\sigma_1, \dots, \sigma_\nu)$ với một chuẩn $g$ trên $\mathbb R^\nu$, và rằng $g$ là tuyệt đối và không đổi khi các đối số của nó được hoán vị.
2. Dùng @prop:cond-absolute-monotone để chứng minh rằng $\lVert A \rVert \ge \sigma_1 = \lVert A \rVert_2$.
3. Dùng bất đẳng thức tam giác để chứng minh rằng $\lVert A \rVert \le \sigma_1 + \dots + \sigma_\nu = \lVert A \rVert_{S_1}$.
:::

::: exercise exr:cond-p-monotone {level=3}
Cho $x \in F^n$ và $1 \le p \le r \le \infty$.

1. Chứng minh rằng $\lVert x \rVert_r \le \lVert x \rVert_p$. Co giãn $x$ sao cho $\lVert x \rVert_p = 1$, và so sánh $|x_i|^r$ với $|x_i|^p$.
2. Áp dụng @thm:cond-holder cho các vectơ có các phần tử $|x_i|^p$ và $1$, với số mũ $r/p$, và chứng minh rằng $\lVert x \rVert_p \le n^{1/p - 1/r} \lVert x \rVert_r$.
3. Suy ra rằng $\lVert x \rVert_p \to \lVert x \rVert_\infty$ khi $p \to \infty$, và giải thích các quả cầu đơn vị lồng nhau của @fig:cond-unit-balls.
:::

::: exercise exr:cond-componentwise-sharp {level=3}
Bài tập này chỉ ra rằng $\operatorname{cond}(A, x)$ trong @eq:cond-componentwise đạt được tới bậc nhất. Cho $A$ thực, $Ax = b$ và $\Delta b = 0$. Cho $A^{-1}$ có các phần tử $\xi_{jk}$, và cho phần tử $i$ của $|A^{-1}| \, |A| \, |x|$ là lớn nhất.

1. Cho $\Delta A = -\varepsilon D_1 |A| D_2$, với $D_1 = \operatorname{diag}(\operatorname{sign} \xi_{i1}, \dots, \operatorname{sign} \xi_{in})$ và $D_2 = \operatorname{diag}(\operatorname{sign} x_1, \dots, \operatorname{sign} x_n)$. Chứng minh rằng $|\Delta A| \le \varepsilon |A|$.
2. Chứng minh rằng $\Delta x = -A^{-1} \Delta A \, x + O(\varepsilon^2)$, và rằng phần tử $i$ của $-A^{-1} \Delta A \, x$ là $\varepsilon \big( |A^{-1}| \, |A| \, |x| \big)_i$.
3. Kết luận rằng $\lVert \Delta x \rVert_\infty / \lVert x \rVert_\infty \ge \varepsilon \operatorname{cond}(A, x) - O(\varepsilon^2)$.
:::

::: exercise exr:cond-dual-unique {level=3}
1. Cho $1 < p < \infty$. Chứng minh rằng bất đẳng thức Young @eq:cond-young là một đẳng thức chỉ khi $a^p = b^q$.
2. Suy ra rằng mỗi $x \ne 0$ có đúng một vectơ đối ngẫu theo chuẩn $p$, là vectơ trong chứng minh của @thm:cond-holder chia cho $\lVert x \rVert_p^{p - 1}$.
3. Tìm mọi vectơ đối ngẫu của $x = (1, 1)$ theo chuẩn $\infty$ và của $x = (1, 0)$ theo chuẩn 1. Liên hệ đáp số với các góc và các cạnh của các quả cầu đơn vị trong @fig:cond-unit-balls.
:::

::: exercise exr:cond-trace-inequality {level=4 source=hornjohnson2013}
Chứng minh bất đẳng thức vết von Neumann @eq:cond-trace-inequality. Một cách là đưa nó về các ma trận ngẫu nhiên kép: viết $A = U \Sigma_A V^*$ và $B = X \Sigma_B Y^*$, và chặn $|\operatorname{tr}(A^* B)|$ bởi $\sum_{i,j} |w_{ij}| \, |z_{ji}| \, \sigma_i(A) \sigma_j(B)$ với các ma trận unita $W = U^* X$ và $Z = Y^* V$. Sau đó dùng định lý Birkhoff về các ma trận ngẫu nhiên kép, như Horn và Johnson đã làm. Suy ra bất đẳng thức tam giác cho các chuẩn Schatten.
:::

::: exercise exr:cond-turing {level=4 source=turing1948}
Turing định nghĩa hai số điều kiện của một ma trận cỡ $n \times n$ có nghịch đảo $B = A^{-1}$: số điều kiện $N$ là $\lVert A \rVert_F \lVert B \rVert_F / n$ và số điều kiện $M$ là $n \max_{ij} |a_{ij}| \max_{ij} |b_{ij}|$.

1. Chứng minh rằng cả hai nằm giữa $\kappa_2(A)/n$ và $n \kappa_2(A)$, và rằng số điều kiện $N$ thậm chí không quá $\kappa_2(A)$.
2. Tính cả hai cho $H_2$ của @eq:cond-hilbert-two, và so sánh với $\kappa_2(H_2) \approx 19.3$.
3. Chứng minh rằng cả hai số đều ít nhất là 1, và rằng số điều kiện $N$ của $I$ bằng 1. Sau đó đọc phần trong bài báo của Turing nơi các số này và tên gọi “condition number” (số điều kiện) xuất hiện.
:::

::: exercise exr:cond-hilbert-compute {level=2 compute=true}
Dùng `Hilbert`, `HilbertKappaInf` và `KappaInf` của gói `examples/C3/norms`, và `Factor` và `Solve` của gói `examples/C3/mat`. Với $n = 2, \dots, 13$, cho $e = (1, \dots, 1)$ và $b = H_n e$, được tính ở độ chính xác kép.

1. Giải $H_n \hat x = b$ bằng LU với chọn trụ một phần, và in ra $\lVert \hat x - e \rVert_\infty$, phần dư tương đối $\lVert b - H_n \hat x \rVert_\infty / \lVert b \rVert_\infty$ và $u \kappa_\infty(H_n)$.
2. In ra sai số tương đối của `KappaInf`, hàm tính $\kappa_\infty(H_n)$ ở độ chính xác kép, so với giá trị chính xác.
3. Giải thích vì sao phần dư vẫn ở gần $u$ trong khi sai số tăng theo $\kappa_\infty(H_n)$. Với $n$ nào thì không chữ số nào của $\hat x$ đúng?
:::

::: exercise exr:cond-lean-hilbert {level=2 lean=true}
Kiểm tra @eq:cond-hilbert-two trong Lean trên $\mathbb Q$. Trước hết chứng minh $K_2 H_2 = I$ theo từng phần tử, rồi suy ra $H_2^{-1} = K_2$ bằng `Matrix.inv_eq_left_inv`. Phát biểu cuối là tích của các tổng hàng lớn nhất của $|H_2|$ và $|K_2|$.

```lean
import Mathlib

open Matrix

def H₂ : Matrix (Fin 2) (Fin 2) ℚ := !![1, 1/2; 1/2, 1/3]

def K₂ : Matrix (Fin 2) (Fin 2) ℚ := !![4, -6; -6, 12]

theorem K₂_mul_H₂ : K₂ * H₂ = 1 := by
  sorry

theorem inv_H₂ : H₂⁻¹ = K₂ := by
  sorry

theorem kappa_inf_H₂ :
    max (|(1 : ℚ)| + |1/2|) (|(1/2 : ℚ)| + |1/3|) * max (|(4 : ℚ)| + |-6|) (|(-6 : ℚ)| + |12|) = 27 := by
  sorry
```
:::

::: lean exr:cond-lean-hilbert
:::

## Cùng trao đổi

- Một đồng nghiệp nói: “Ma trận của tôi có định thức $10^{-20}$, nên nó gần suy biến.” Hãy thảo luận với $A = 10^{-1} I$ cấp 20, @thm:cond-gastinel-kahan và @eq:cond-kappa.
- $\kappa(A)$ là một tính chất của ma trận hay của bài toán? Hãy thảo luận với @prop:cond-matvec, các số theo thành phần của @sec:cond-componentwise và phép co giãn của @fig:cond-scaling.
- Quy tắc kinh nghiệm @eq:cond-rule-of-thumb nói rằng ta mất khoảng $\log_{10} \kappa(A)$ chữ số. Khi nào nó quá bi quan, và khi nào nó quá lạc quan?
- Dự án nhỏ: viết một chương trình Go ước lượng $\kappa_1(A)$ từ một phân tích LU, không lập $A^{-1}$. Giải $A z = y$ và $A^{\mathsf T} y = c$ với một vài vectơ $c$ được chọn khéo, và so sánh ước lượng của bạn với giá trị chính xác cho các ma trận Hilbert và Vandermonde của @sec:cond-pictures. Chương 3 trình bày phương pháp của Hager và Higham.
