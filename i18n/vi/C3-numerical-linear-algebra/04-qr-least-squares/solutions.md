---
title: Lời giải
source: content/C3-numerical-linear-algebra/04-qr-least-squares/solutions.md
source_hash: "a078ef93"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qrl-opening
1. Phần tử $(i, j)$ của $\hat{Q}^{\mathsf T} \hat{Q}$ là $\hat{q}_i^{\mathsf T} \hat{q}_j$. Các cột trực chuẩn khi và chỉ khi các số này bằng 1 với $i = j$ và bằng 0 trong các trường hợp khác, tức là khi $\hat{Q}^{\mathsf T} \hat{Q} = I$. Một ma trận có chuẩn 2 bằng 0 chỉ khi nó là ma trận không.
2. Tỉ số là $7.8 \cdot 10^{-11} / 9.5 \cdot 10^{-16} \approx 8 \cdot 10^{4}$. Các dự đoán là $u \kappa$ và $u$, với tỉ số $\kappa = 10^{6}$. Tỉ số đo được nhỏ hơn khoảng 12 lần, vì QR Householder mất nhiều hơn $u$ và Gram-Schmidt cải biên mất ít hơn $u \kappa$ một chút.
3. Trước khi trừ $q_i$, $w = a_j - \sum_{l < i} r_{lj} q_l$. Các vectơ $q_l$ với $l < i$ trực giao với $q_i$, nên $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j$.
:::

::: answer chk:qrl-householder
1. $\lVert x \rVert_2 = 5$ và $x_1 < 0$, nên $\alpha = 5$. Khi đó $v_1 = -3 - 5 = -8$, và $v = (-8, 4)/(-8) = (1, -\tfrac12)$. Cuối cùng $\beta = 1 + \lvert x_1 \rvert / \lVert x \rVert_2 = \tfrac85$.
2. Theo @eq:qrl-beta, $\beta = 1 + \lvert x_1 \rvert / \lVert x \rVert_2$, và $0 \le \lvert x_1 \rvert \le \lVert x \rVert_2$.
3. Với $m = n = 1000$, @prop:qrl-householder-cost cho $2 n^{3} - \tfrac23 n^{3} = \tfrac43 n^{3} \approx 1.33 \cdot 10^{9}$ flop. LU tốn $\tfrac23 n^{3} \approx 6.7 \cdot 10^{8}$, bằng một nửa.
:::

::: answer chk:qrl-givens
1. Vì $\lvert b \rvert = \lvert a \rvert$, nhánh cuối chạy: $t = b/a = -1$, $\tau = -\sqrt{2}$, $c = 1/\tau = -1/\sqrt{2}$, $s = t/\tau = 1/\sqrt{2}$ và $r = a \tau = \sqrt{2}$. Kiểm tra: $c a + s b = 1/\sqrt{2} + 1/\sqrt{2} = \sqrt{2}$ và $-s a + c b = 1/\sqrt{2} - 1/\sqrt{2} = 0$.
2. Tích này chỉ thay đổi các hàng $i$ và $k$. Trong mỗi cột, nó tính hai phần tử mới từ hai phần tử cũ, với 4 phép nhân và 2 phép cộng.
3. Phép phản xạ có định thức $-1$, và phép quay có định thức $c^{2} + s^{2} = 1$.
:::

::: answer chk:qrl-stability
1. Ma trận $\hat{P}$ không trực giao, vì nói chung $\hat{\beta} \ne 2/(\hat{v}^{\mathsf T} \hat{v})$. Chứng minh cần một ánh xạ trực giao chính xác, để một dãy các bước có thể được hoàn tác mà sai số không tăng. $P$ chính xác cho $x$ là một ánh xạ như vậy, và kết quả được tính khác $P b$ một lượng $f$ nhỏ.
2. Các phép phản xạ $P_k$ được xác định bởi các cột $k$ được tính của ma trận làm việc, mỗi bước một phép, và mọi cột $j$ đều đi qua cùng các bước đó. Chúng không phụ thuộc vào $j$.
3. Không. Nó nói rằng $\hat{R}$ là thừa số chính xác của một ma trận ở gần. Sai số thuận $\hat{R} - R$ còn phụ thuộc vào điều kiện của ánh xạ từ $A$ tới $R$.
:::

::: answer chk:qrl-gram-schmidt
1. Chúng khác nhau ở dòng 3: Gram-Schmidt cổ điển tính $q_i^{\mathsf T} a_j$, còn Gram-Schmidt cải biên tính $q_i^{\mathsf T} w$. Gram-Schmidt cổ điển cần $a_j$ cho tới cuối vòng lặp, ngoài $w$.
2. Pháp tuyến là $v_k = (e_k, q_k)$, với $v_k^{\mathsf T} v_k = 1 + \lVert q_k \rVert_2^{2} = 2$, và $\beta_k = 2/(v_k^{\mathsf T} v_k)$.
3. Nó tăng từ $1.7 \cdot 10^{-14}$ tới $5.6 \cdot 10^{-9}$, một thừa số khoảng $3 \cdot 10^{5}$, trong khi $\kappa$ tăng $10^{6}$ lần.
:::

::: answer chk:qrl-ls-condition
1. Khi đó $r = 0$, nên $\theta = 0$, $\cos \theta = 1$ và $\tan \theta = 0$. Cận là $2 \kappa \varepsilon$: bài toán nhạy như một hệ tuyến tính vuông.
2. Lập luận cần một ma trận trực giao $Q$ duy nhất với $A + \Delta A = Q [\hat{R}; 0]$ và $b + \Delta b = Q \hat{c}$, để $\hat{x}$ cực tiểu hóa $\lVert Q^{\mathsf T} ((b + \Delta b) - (A + \Delta A) y) \rVert_2$. Với hai ma trận trực giao khác nhau, hai sai số ngược sẽ không thuộc về cùng một bài toán bình phương tối thiểu.
3. $\lambda_n^{-} = \tfrac12 - \sqrt{\tfrac14 + 10^{-6}} \approx -10^{-6}$, với hai chữ số là $-1.0 \cdot 10^{-6}$.
:::

::: answer chk:qrl-pivoting
1. Ở bước $k$, chương trình lấy cột có chuẩn lớn nhất trên các hàng $k$ tới $m$, và các phép phản xạ sau đó không thay đổi chuẩn của các cột trên các hàng $k$ tới $m$. Cột $k + 1$ của $R$ cuối cùng có chuẩn $\sqrt{r_{k, k + 1}^{2} + r_{k + 1, k + 1}^{2}}$ trên các hàng này, không quá $\lvert r_{kk} \rvert$. Vậy $\lvert r_{k + 1, k + 1} \rvert \le \lvert r_{kk} \rvert$.
2. $U^{-1} = \begin{pmatrix} 1 & c & c + c^{2} \\ 0 & 1 & c \\ 0 & 0 & 1 \end{pmatrix}$, và $c + c^{2} = c (1 + c)$. Nhân với $U$ để kiểm tra: hàng 1 của $U$ nhân cột 3 của $U^{-1}$ là $(c + c^{2}) - c \cdot c - c \cdot 1 = 0$.
3. Các nghiệm là các $x$ với $T y_{1 : k} = c_{1 : k}$, và $y_{k + 1 : n}$ tự do. Vì $x = \Pi Z y$ và $\Pi Z$ trực giao, $\lVert x \rVert_2^{2} = \lVert y_{1 : k} \rVert_2^{2} + \lVert y_{k + 1 : n} \rVert_2^{2}$, đạt nhỏ nhất khi $y_{k + 1 : n} = 0$.
:::

## Bài tập

::: solution exr:qrl-house-34
1. $\alpha = -5$, $v_1 = 3 + 5 = 8$, $v = (1, \tfrac12)$, và $\beta = 2/(1 + \tfrac14) = \tfrac85$. Khi đó $v^{\mathsf T} x = 3 + 2 = 5$, và $x - \tfrac85 \cdot 5 \, v = (3, 4) - 8 (1, \tfrac12) = (-5, 0)$.
2. $\alpha = 5$, $v_1 = -3 - 5 = -8$, $v = (1, -\tfrac12)$, và $\beta = \tfrac85$. Khi đó $v^{\mathsf T} x = -3 - 2 = -5$, và $x + 8 v = (-3, 4) + (8, -4) = (5, 0)$.
:::

::: solution exr:qrl-givens-34
1. $c \cdot 3 + s \cdot 4 = \tfrac{9 + 16}{5} = 5$ và $-s \cdot 3 + c \cdot 4 = \tfrac{-12 + 12}{5} = 0$.
2. Với $(3, 4)$, $\lvert b \rvert > \lvert a \rvert$: $t = \tfrac34$, $\tau = \tfrac54$, $s = \tfrac45$, $c = \tfrac35$, $r = 5$. Với $(4, 3)$, nhánh cuối chạy: $t = \tfrac34$, $\tau = \tfrac54$, $c = \tfrac45$, $s = \tfrac35$, $r = 5$.
3. Ta cần $3 c + 4 s = 0$ và $-3 s + 4 c = 5$. Phương trình đầu cho $(c, s) = \lambda (4, -3)$, và phương trình thứ hai cho $25 \lambda = 5$. Vậy $c = \tfrac45$ và $s = -\tfrac35$.
:::

::: solution exr:qrl-cost-2n
1. Chỉ tính $R$ tốn $2 (2n) n^{2} - \tfrac23 n^{3} = \tfrac{10}{3} n^{3}$ flop, và tính $R$ cùng $Q(:, 1{:}n)$ tốn $\tfrac{20}{3} n^{3}$.
2. $A^{\mathsf T} A$ tốn $m n^{2} = 2 n^{3}$ khi dùng tính đối xứng, $A^{\mathsf T} b$ tốn $2 m n = 4 n^{2}$, và Cholesky tốn $\tfrac13 n^{3}$. Tổng cộng là $\tfrac73 n^{3}$ tới bậc cao nhất, ít hơn $\tfrac{10}{3} n^{3}$ của QR Householder khi chỉ tính $R$.
:::

::: solution exr:qrl-pivot-hand
1. $\lVert a_1 \rVert_2 = 1$ và $\lVert a_2 \rVert_2 = 3$, nên $a_2$ được lấy trước.
2. $r_{11} = 3$ và $q_1 = (2, 2, 1)/3$. Khi đó $r_{12} = q_1^{\mathsf T} a_1 = \tfrac23$, $w = a_1 - \tfrac23 q_1 = (\tfrac59, -\tfrac49, -\tfrac29)$ và $r_{22} = \lVert w \rVert_2 = \sqrt{45}/9 = \sqrt{5}/3 \approx 0.745$. QR Householder cho cùng các số này, sai khác về dấu.
3. $3 \ge 0.745$. Diện tích là $\lVert a_1 \times a_2 \rVert_2 = \lVert (0, -1, 2) \rVert_2 = \sqrt{5}$, và $r_{11} r_{22} = 3 \cdot \sqrt{5}/3 = \sqrt{5}$.
:::

::: solution exr:qrl-reflection-product
1. $H v = v - 2 v = -v$, và $H w = w$ với mọi $w$ trực giao với $v$. Đây là $1 + (m - 1)$ vectơ riêng độc lập, và định thức là tích các giá trị riêng, bằng $-1$.
2. Một tích các ma trận trực giao là ma trận trực giao, vì $(H_1 H_2)^{\mathsf T} H_1 H_2 = H_2^{\mathsf T} H_2 = I$. Định thức có tính nhân, nên tích của $k$ phép phản xạ có định thức $(-1)^{k}$.
3. $A = Q R$ với $Q$ là tích của $k$ phép phản xạ đã dùng, nên $\det A = (-1)^{k} r_{11} \cdots r_{nn}$. Một bước với $x = 0$, khi `House` trả về $\beta = 0$, không dùng phép phản xạ nào và không được tính.
:::

::: solution exr:qrl-cgs-mgs-same
Giả sử cả hai phương pháp cho cùng các $q_1, \dots, q_{j - 1}$, và chúng trực chuẩn. Trong Gram-Schmidt cải biên, trước khi trừ $q_i$, $w = a_j - \sum_{l < i} r_{lj} q_l$, theo quy nạp theo $i$. Vậy $q_i^{\mathsf T} w = q_i^{\mathsf T} a_j - \sum_{l < i} r_{lj} q_i^{\mathsf T} q_l = q_i^{\mathsf T} a_j$, chính là hệ số của Gram-Schmidt cổ điển. Các hệ số trùng nhau, nên $w = a_j - \sum_{i < j} r_{ij} q_i$ cuối cùng trùng nhau, và $r_{jj}$ và $q_j$ cũng vậy.
:::

::: solution exr:qrl-augmented-nonsingular
Cho $K_\alpha (y, z) = 0$, tức là $\alpha y + A z = 0$ và $A^{\mathsf T} y = 0$. Khi đó $0 = y^{\mathsf T} (\alpha y + A z) = \alpha \lVert y \rVert_2^{2} + (A^{\mathsf T} y)^{\mathsf T} z = \alpha \lVert y \rVert_2^{2}$, nên $y = 0$, và do đó $A z = 0$. Nếu $A$ có hạng cột đầy đủ thì $z = 0$, và $K_\alpha$ khả nghịch. Nếu $A z = 0$ với một $z \ne 0$ nào đó thì $K_\alpha (0, z) = 0$, và $K_\alpha$ suy biến.
:::

::: solution exr:qrl-padded-two
1. $r_{11} = 5$ và $q_1 = (0.6, 0.8)$. Khi đó $r_{12} = q_1^{\mathsf T} a_2 = 1.2 + 0.8 = 2$, $w = (2, 1) - 2 (0.6, 0.8) = (0.8, -0.6)$, $r_{22} = 1$ và $q_2 = (0.8, -0.6)$.
2. Ma trận được độn có các cột $(0, 0, 3, 4)$ và $(0, 0, 2, 1)$. Bước 1: $x = (0, 0, 3, 4)$, $\alpha = -5$, $x - \alpha e_1 = (5, 0, 3, 4)$, nên $v_1 = (1, 0, 0.6, 0.8) = (e_1, q_1)$ và $\beta_1 = 2/2 = 1$. Với cột 2, $v_1^{\mathsf T} (0, 0, 2, 1) = 2$, và cột mới là $(0, 0, 2, 1) - 2 v_1 = (-2, 0, 0.8, -0.6)$. Bước 2 làm việc trên các hàng 2 tới 4: $x = (0, 0.8, -0.6)$, $\alpha = -1$, $x - \alpha e_1 = (1, 0.8, -0.6)$, nên $v_2 = (0, 1, 0.8, -0.6) = (e_2, q_2)$ trong tọa độ đầy đủ, và $\beta_2 = 1$. Thừa số tam giác là $\begin{pmatrix} -5 & -2 \\ 0 & -1 \end{pmatrix} = -R$.
:::

::: solution exr:qrl-hessenberg-rq
1. $G_1^{\mathsf T}$ tác động từ bên phải thay các cột 1 và 2 của $R$ bằng các tổ hợp của chúng. Cột 2 của $R$ khác 0 ở các hàng 1 và 2, còn cột 1 chỉ ở hàng 1. Vậy các cột 1 và 2 mới khác 0 nhiều nhất ở các hàng 1 và 2, và chỉ $(2, 1)$ nằm dưới đường chéo.
2. Giả sử $R G_1^{\mathsf T} \cdots G_{k - 1}^{\mathsf T}$ là tam giác trên, trừ các phần tử $(i + 1, i)$ với $i < k$. Phép quay $G_k^{\mathsf T}$ tổ hợp các cột $k$ và $k + 1$. Cột $k + 1$ chưa bị chạm tới, nên nó bằng 0 dưới hàng $k + 1$. Cột $k$ bằng 0 dưới hàng $k$, vì các phép quay trước chỉ tạo các phần tử khác 0 tại $(i + 1, i)$ với $i < k$. Vậy các cột mới bằng 0 dưới hàng $k + 1$, và phần tử khác 0 mới dưới đường chéo nhiều nhất là $(k + 1, k)$.
3. $R = Q^{\mathsf T} H$, nên $R Q = Q^{\mathsf T} H Q$, đồng dạng với $H$.
:::

::: solution exr:qrl-lean-rotation
Sau `Matrix.mem_orthogonalGroup_iff`, mục tiêu là $A \cdot \operatorname{star} A = 1$. Các tactic `ext` và `fin_cases` tách nó thành bốn phần tử, và `simp` với `Matrix.mul_apply` và `Fin.sum_univ_two` viết mỗi phần tử thành tổng của hai tích; trên $\mathbb{R}$, star của một số là chính số đó. Các phần tử là $c^{2} + s^{2} = 1$, $c s - s c = 0$, $s c - c s = 0$ và $s^{2} + c^{2} = 1$. Các phần tử trên đường chéo suy ra từ giả thiết bằng `linear_combination h`, và các phần tử ngoài đường chéo bằng `ring`.

```lean
import Mathlib

theorem rotation_mem_orthogonalGroup (c s : ℝ) (h : c ^ 2 + s ^ 2 = 1) :
    !![c, -s; s, c] ∈ Matrix.orthogonalGroup (Fin 2) ℝ := by
  rw [Matrix.mem_orthogonalGroup_iff]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two] <;>
    first | linear_combination h | ring
```
:::

::: solution exr:qrl-wy-two
1. $H_1 H_2 = I - \beta_1 v_1 v_1^{\mathsf T} - \beta_2 v_2 v_2^{\mathsf T} + \beta_1 \beta_2 (v_1^{\mathsf T} v_2) v_1 v_2^{\mathsf T}$. Đây là $I - Y T Y^{\mathsf T}$ với
$$ T = \begin{pmatrix} \beta_1 & -\beta_1 \beta_2 v_1^{\mathsf T} v_2 \\ 0 & \beta_2 \end{pmatrix} , $$
chính là @eq:qrl-wy với $k = 2$.
2. $v_1^{\mathsf T} v_2 = 1$, nên $T = \begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix}$. Tính trực tiếp, $H_2 e_1 = e_1$ và $H_1 e_1 = e_1 - v_1 = (0, -1, 0)$. Theo công thức, $Y^{\mathsf T} e_1 = (1, 0)$, $T (1, 0) = (1, 0)$, $Y (1, 0) = v_1$, và $e_1 - v_1 = (0, -1, 0)$.
:::

::: solution exr:qrl-rotation-error
1. $\hat{y}_1 = (c x_1 (1 + \delta_1) + s x_2 (1 + \delta_2))(1 + \delta_3)$ với $\lvert \delta_i \rvert \le u$. Vậy $\hat{y}_1 - y_1 = c x_1 \theta_2 + s x_2 \theta_2'$ với $\lvert \theta_2 \rvert, \lvert \theta_2' \rvert \le \gamma_2$, theo @lem:bks-gamma-rules. Điều tương tự đúng với $\hat{y}_2$.
2. Theo bất đẳng thức Cauchy-Schwarz, $\lvert c \rvert \lvert x_1 \rvert + \lvert s \rvert \lvert x_2 \rvert \le \sqrt{c^{2} + s^{2}} \lVert x \rVert_2 = \lVert x \rVert_2$, nên mỗi $\lvert f_i \rvert \le \gamma_2 \lVert x \rVert_2$ và $\lVert f \rVert_2 \le \sqrt{2} \gamma_2 \lVert x \rVert_2$.
3. Viết các giá trị được tính $\hat{c} = c (1 + \epsilon_1)$ và $\hat{s} = s (1 + \epsilon_2)$ với $c^{2} + s^{2} = 1$ chính xác và $\lvert \epsilon_i \rvert$ là một bội nhỏ của $u$. Các sai số tương đối của $\hat{c}$ và $\hat{s}$ gộp vào các $\delta_i$, và cận trở thành $\tilde{\gamma}_1 \lVert x \rVert_2$ với một hằng số lớn hơn.
:::

::: solution exr:qrl-padded-q
1. $v^{\mathsf T} v = 1 + \lVert q \rVert_2^{2} = 2$, nên $P = I - 2 v v^{\mathsf T}/(v^{\mathsf T} v)$.
2. $v^{\mathsf T} e_1 = 1$, nên $P e_1 = e_1 - v = (0, -q)$. Với $(0, z)$, $v^{\mathsf T} (0, z) = q^{\mathsf T} z$, nên $P (0, z) = (0, z) - (q^{\mathsf T} z)(1, q) = (-q^{\mathsf T} z, z - q q^{\mathsf T} z)$.
3. Trong số học chính xác $\tilde{A} = \tilde{Q} [-R; 0]$, nên $n$ cột đầu của $\tilde{Q}$ là $\tilde{A} (-R)^{-1} = (0, -A R^{-1}) = (0, -Q)$. Với $n = 1$, đây là phần 2: $\tilde{Q} e_1 = P e_1 = (0, -q)$.
:::

::: solution exr:qrl-kappa-squared
1. $A^{\mathsf T} b = (1, 0)$ và $A^{\mathsf T} A = \operatorname{diag}(1, \varepsilon^{2})$, nên $x = (1, 0)$, $A x = (1, 0, 0)$ và $r = (0, 0, 1)$. Các giá trị kỳ dị là 1 và $\varepsilon$, nên $\kappa_2(A) = 1/\varepsilon$, và $\tan \theta = \lVert r \rVert_2 / \lVert A x \rVert_2 = 1$.
2. Các cột của $A + E$ là $(1, 0, 0)$ và $(0, \varepsilon, \delta)$, và chúng trực giao. Vậy $x_1 = 1$ và $x_2 = (0, \varepsilon, \delta)^{\mathsf T} b / (\varepsilon^{2} + \delta^{2}) = \delta / (\varepsilon^{2} + \delta^{2})$.
3. $\lVert \delta x \rVert_2 / \lVert x \rVert_2 = \delta / (\varepsilon^{2} + \delta^{2}) = \delta / \varepsilon^{2} + O(\delta^{3})$. Với $\lVert E \rVert_2 / \lVert A \rVert_2 = \delta$ và $\kappa^{2} \tan \theta = 1/\varepsilon^{2}$, đây là điều cần chứng minh. Trong @eq:qrl-ls-first-order, $E x = 0$ và $E^{\mathsf T} r = (0, \delta)$, nên $\delta x = (A^{\mathsf T} A)^{-1} (0, \delta) = (0, \delta/\varepsilon^{2})$: chỉ có số hạng chứa $r$.
:::

::: solution exr:qrl-augmented-scaling
1. Các giá trị riêng là $\alpha$ và $\lambda_i^{\pm}$. Vì $\lambda_i^{+} \lambda_i^{-} = -\sigma_i^{2}$ và $\lambda_i^{+} + \lambda_i^{-} = \alpha$, $\lvert \lambda_i^{-} \rvert = \sqrt{\alpha^{2}/4 + \sigma_i^{2}} - \alpha/2$ tăng theo $\sigma_i$, và $\lambda_i^{+} > \alpha$. Vậy độ lớn nhỏ nhất là $\min(\alpha, \lvert \lambda_n^{-} \rvert)$, và độ lớn lớn nhất là $\lambda_1^{+}$, vượt $\lvert \lambda_1^{-} \rvert = \lambda_1^{+} - \alpha$.
2. Với $\alpha = \sigma_n/\sqrt{2}$, $\sigma_n^{2} = 2 \alpha^{2}$ và $\lvert \lambda_n^{-} \rvert = \sqrt{\alpha^{2}/4 + 2 \alpha^{2}} - \alpha/2 = \tfrac32 \alpha - \tfrac12 \alpha = \alpha$. Vậy $\kappa_2(K_\alpha) = \lambda_1^{+}/\alpha = \tfrac12 + \sqrt{\tfrac14 + \sigma_1^{2}/\alpha^{2}} = \tfrac12 + \sqrt{\tfrac14 + 2 \kappa^{2}}$. Vì $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$, giá trị này không quá $1 + \sqrt{2} \kappa$.
3. $\lambda_1^{+} = \tfrac12 + \sqrt{\tfrac54} \approx 1.618$, và $\lvert \lambda_n^{-} \rvert = \sigma_n^{2} / (\sqrt{\tfrac14 + \sigma_n^{2}} + \tfrac12) \le \sigma_n^{2} \le 1 = \alpha$. Vậy $\kappa_2(K_1) \ge 1.618/\sigma_n^{2} = 1.618 \kappa^{2}$.
:::

::: solution exr:qrl-kahan-singular
1. Đây là phép tính trong chứng minh của @prop:qrl-kahan, với $n$ được thay bằng $j$: cột $j$ của $U^{-1}$ là nghiệm của $U w = e_j$, chỉ liên quan tới $j$ hàng và cột đầu tiên.
2. Phần tử $(i, j)$ của $K^{-1} = U^{-1} D^{-1}$ là $(U^{-1})_{ij} s^{1 - j}$. Với $j = i$, nó là $s^{1 - i} \le s^{1 - n}$, và với $j > i$, nó là $c (1 + c)^{j - i - 1} s^{1 - j} \le (1 + c)^{n - 1} s^{1 - n}$. Vậy $\lVert K^{-1} \rVert_2 \le \lVert K^{-1} \rVert_F \le n (1 + c)^{n - 1} s^{1 - n}$, và $\sigma_n = 1/\lVert K^{-1} \rVert_2 \ge s^{n - 1}/(n (1 + c)^{n - 1})$.
3. Với $\lvert r_{nn} \rvert = s^{n - 1}$, phần 2 cho cận trên và phần 3 của @prop:qrl-kahan cho cận dưới. Với $\theta = 1.2$, $c = 0.3624$, và các cận là $c (1 + c)^{48} = 1.0 \cdot 10^{6}$ và $50 (1 + c)^{49} = 1.9 \cdot 10^{8}$. Giá trị $2.0 \cdot 10^{6}$ nằm gần cận dưới.
:::

::: solution exr:qrl-lauchli
1. $A^{\mathsf T} A = \mathbf{1} \mathbf{1}^{\mathsf T} + \varepsilon^{2} I$, với $\mathbf{1} = (1, 1, 1)$. Các giá trị riêng của nó là $3 + \varepsilon^{2}$, ứng với $\mathbf{1}$, và $\varepsilon^{2}$ hai lần, ứng với các vectơ trực giao với $\mathbf{1}$. Các giá trị kỳ dị của $A$ là căn bậc hai của chúng, nên $\kappa_2(A) = \sqrt{3 + \varepsilon^{2}}/\varepsilon$.
2. Các phần tử đường chéo $1 + \varepsilon^{2}$ được làm tròn thành 1, và các phần tử khác bằng 1. Ma trận được tính là $\mathbf{1} \mathbf{1}^{\mathsf T}$, có hạng 1.
3. Cả hai phương pháp cho $r_{11} = 1$ và $\hat{q}_1 = (1, \varepsilon, 0, 0)$, rồi $r_{12} = 1$, $w = (0, -\varepsilon, \varepsilon, 0)$ và $\hat{q}_2 = (0, -1, 1, 0)/\sqrt{2}$. Vậy $\hat{q}_1^{\mathsf T} \hat{q}_2 = -\varepsilon/\sqrt{2}$ cho cả hai. Với cột 3, cả hai đều tính $r_{13} = 1$. Gram-Schmidt cổ điển tính $r_{23} = \hat{q}_2^{\mathsf T} a_3 = 0$, nên $w = (0, -\varepsilon, 0, \varepsilon)$ và $\hat{q}_3 = (0, -1, 0, 1)/\sqrt{2}$, với $\hat{q}_2^{\mathsf T} \hat{q}_3 = \tfrac12$. Gram-Schmidt cải biên tính $r_{23}$ từ $w = a_3 - \hat{q}_1 = (0, -\varepsilon, 0, \varepsilon)$, nên $r_{23} = \varepsilon/\sqrt{2}$, $w = (0, -\tfrac{\varepsilon}{2}, -\tfrac{\varepsilon}{2}, \varepsilon)$ và $\hat{q}_3 = (0, -1, -1, 2)/\sqrt{6}$, với $\hat{q}_2^{\mathsf T} \hat{q}_3 = 0$. Đường chéo của $\hat{R}$ là $1$, $\sqrt{2} \varepsilon$, $\sqrt{2} \varepsilon$ với phương pháp cổ điển và $1$, $\sqrt{2} \varepsilon$, $\sqrt{3/2} \, \varepsilon$ với phương pháp cải biên.
:::

::: solution exr:qrl-orthogonality-compute
Phép kiểm thử `TestOrthogonality` của gói `qr` làm phần 1. Chẳng hạn, nó in ra $8.7 \cdot 10^{-7}$, $1.7 \cdot 10^{-11}$, $6.9 \cdot 10^{-16}$ và $7.2 \cdot 10^{-16}$ với $\kappa = 10^{6}$. Các giá trị này khác với bảng của mục mở đầu, vì phép kiểm thử sinh các ma trận ngẫu nhiên $U$ và $V$ với hạt giống là số mũ của $\kappa$, còn `TestOpening` dùng một hạt giống khác.

1. Phương pháp cổ điển đi theo $u \kappa^{2}$ cho tới $\kappa = 10^{7}$ và có cỡ 1 từ $10^{9}$ trở đi. Phương pháp cải biên đi theo $u \kappa$ trên toàn khoảng. Hai phương pháp còn lại giữ dưới $10^{-15}$.
2. Khớp $\log_{10}$ của độ mất theo $\log_{10} \kappa$ trên $\kappa \le 10^{7}$ cho độ dốc gần 2 với phương pháp cổ điển. Trên toàn khoảng, phương pháp cải biên cho độ dốc gần 1, với độ phân tán từ ma trận này sang ma trận khác.
:::
