---
title: Lời giải
source: content/C3-numerical-linear-algebra/10-arnoldi-lanczos/solutions.md
source_hash: "2b63e708"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:arn-opening
1. Mỗi phép nhân tốn khoảng $2 \cdot 49{,}600$ flop, nên 30 phép nhân tốn $2{,}976{,}000$ flop, khoảng $3 \cdot 10^{6}$. Con số này nhỏ hơn $1.3 \cdot 10^{12}$ khoảng $4.4 \cdot 10^{5}$ lần.
2. Theo @thm:man-courant-fischer, $\lambda_{\max}$ là giá trị lớn nhất của $x^{\mathsf T} A x / x^{\mathsf T} x$ trên $x \ne 0$.
3. Thương Rayleigh tốt nhất trên $\mathcal{K}_{30}$ là một giá trị lớn nhất trên một tập chứa $x_{29}$.
:::

::: answer chk:arn-arnoldi
1. $A e_1 = e_2$, nên $h_{11} = 0$, $w = e_2$, $h_{21} = 1$ và $v_2 = e_2$.
2. $A v_j$ nằm trong $\mathcal{K}_{j + 1}$, không gian sinh bởi $v_1, \dots, v_{j + 1}$, và $v_i$ trực giao với các vectơ này khi $i > j + 1$.
3. 51 vectơ của $V_{51}$ chiếm $51 \cdot 8 \cdot 10^{6}$ byte, tức 408 megabyte.
:::

::: answer chk:arn-ritz
1. Các phần dư là $9 \cdot 10^{-4}$, $10^{-4}$ và $10^{-9}$. Chỉ cặp thứ ba có phần dư nhỏ.
2. Mỗi giá trị Ritz là $y^{\mathsf T} A y$ với một vectơ đơn vị $y$, và các số như vậy nằm trong $[\lambda_{\min}, \lambda_{\max}]$ theo @thm:man-courant-fischer.
3. Theo @thm:arn-minimal, $\lVert p_4(A) v_1 \rVert$ không vượt quá $\lVert p(A) v_1 \rVert$ với đa thức monic $p$ có các nghiệm tại các điểm Chebyshev của $[1, 20]$, và giá trị này là 751.1.
:::

::: answer chk:arn-lanczos
1. $v_1 = (1, 1)^{\mathsf T} / \sqrt{2}$ cho $\alpha_1 = 2$, $w = (-1, 1)^{\mathsf T} / \sqrt{2}$, $\beta_1 = 1$ và $\alpha_2 = 2$. Các giá trị Ritz của $T_2 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ là 1 và 3, chính là các trị riêng của $A$.
2. Với $i \le j - 2$, $v_i^{\mathsf T} A v_j = (A v_i)^{\mathsf T} v_j = 0$, vì $A v_i \in \mathcal{K}_{i + 1} \subseteq \mathcal{K}_{j - 1}$ và $v_j \perp \mathcal{K}_{j - 1}$.
3. Bậc $2 \cdot 10 - 1 = 19$.
:::

::: answer chk:arn-convergence
1. Trị riêng nhỏ nhất của $A$ là trị riêng lớn nhất của $-A$, với khoảng cách 1 và độ trải $98$, nên $\gamma = 1/98$ và $\rho = 0.668$, như với $\lambda_1$.
2. $v_1 \in \mathcal{K}_k$, nên theo @eq:arn-theta-max $\theta_1 \ge v_1^{\mathsf T} A v_1$.
3. Trong số học chính xác, $\mathcal{K}_k$ luôn trực giao với $u_1$, nên $\theta_1$ tiến tới trị riêng lớn nhất $\lambda_j$ có $u_j^{\mathsf T} v_1 \ne 0$, tức là $\lambda_2$ khi $u_2^{\mathsf T} v_1 \ne 0$. Trong dấu phẩy động, sai số làm tròn đưa $u_1$ vào sau một số bước.
:::

::: answer chk:arn-finite
1. Thành phần đó nhiều nhất vào khoảng $\varepsilon_{\mathrm{mach}} \lVert A \rVert / 10^{-10} = 2.2 \cdot 10^{-16} \cdot 8 / 10^{-10} \approx 1.8 \cdot 10^{-5}$.
2. Trong số học chính xác, $\mathcal{K}_k$ chỉ chứa một hướng của mỗi không gian riêng, nên theo tính đan xen, một trị riêng không thể được tìm thấy hai lần.
3. Theo @eq:arn-paige, vectơ mới chỉ có thêm các thành phần theo các vectơ Ritz đã hội tụ, và các vectơ này ít.
:::

::: answer chk:arn-restart
1. Lần khởi động lại để lại một phân tích có độ dài 5, và thêm $p = 10$ bước Lanczos đưa nó trở lại độ dài 15, nên cần 10 phép nhân.
2. Với $\sigma$ bên trong phổ, $A - \sigma I$ có cả trị riêng dương và âm, còn phân tích Cholesky cần một ma trận xác định dương.
3. Các bước QR có dịch tác động lên ma trận nhỏ $H_m$, và $V_m Q$ tổ hợp các vectơ đã lưu. Các phép nhân với $A$ chỉ xuất hiện trong $p$ bước Arnoldi mới.
:::

## Bài tập

::: solution exr:arn-ritz-2x2
1. $A v_1 = (2, 1)^{\mathsf T}$ cho $\alpha_1 = 2$, $w = e_2$, $\beta_1 = 1$ và $v_2 = e_2$. Khi đó $A v_2 - \beta_1 v_1 = (0, 2)^{\mathsf T}$, $\alpha_2 = 2$, $w = 0$ và $\beta_2 = 0$.
2. $T_1 = (2)$ có giá trị Ritz 2 với $s = 1$, nên phần dư là $\beta_1 \cdot 1 = 1$. Có một trị riêng nằm trong $[1, 3]$, và cả 1 lẫn 3 đều nằm trong đó.
3. $T_2 = A$, và các trị riêng của nó là 1 và 3.
:::

::: solution exr:arn-arnoldi-cost
1. Các phép nhân: $300 \cdot 10^{7} = 3 \cdot 10^{9}$ flop. Gram-Schmidt: $2 n k (k + 1) = 1.806 \cdot 10^{11}$ flop. Bộ nhớ: 301 vectơ, mỗi vectơ 8 megabyte, tức 2408 megabyte.
2. Mỗi bước tốn $10 n + 9 n$ flop, nên $300 \cdot 1.9 \cdot 10^{7} = 5.7 \cdot 10^{9}$ flop. Quá trình giữ ba vectơ, 24 megabyte.
3. 30 vectơ của $V_{30}$ và phần dư, tổng cộng 31 vectơ, chiếm khoảng 248 megabyte.
:::

::: solution exr:arn-breakdown
Theo cách xây dựng, $h_{j + 1, j} v_{j + 1} = A v_j - \sum_{i \le j} h_{ij} v_i$, phần của $A v_j$ trực giao với $\mathcal{K}_j$. Vậy $h_{j + 1, j} = 0$ khi và chỉ khi $A v_j \in \mathcal{K}_j$. Vì $A v_i \in \mathcal{K}_{i + 1} \subseteq \mathcal{K}_j$ với $i < j$, điều này đúng khi và chỉ khi $A \mathcal{K}_j \subseteq \mathcal{K}_j$. Vectơ $v_j$ là $A^{j - 1} v$ chia cho một số khác không, cộng với một vectơ của $\mathcal{K}_{j - 1}$, nên $A v_j \in \mathcal{K}_j$ khi và chỉ khi $A^{j} v \in \mathcal{K}_j$. Nghĩa là có một đa thức monic $p$ bậc $j$ với $p(A) v = 0$. Không có đa thức monic bậc thấp hơn nào như vậy, vì quá trình đã chạy $j - 1$ bước và $v, \dots, A^{j - 1} v$ độc lập. Vậy $j$ là bậc của đa thức tối tiểu của $v$. Khi đó $A V_j = V_j H_j$, và $H_j s = \theta s$ cho $A (V_j s) = \theta V_j s$ với $V_j s \ne 0$.
:::

::: solution exr:arn-field-of-values
1. Một giá trị Ritz là $\theta = s^{*} H_k s$ với $\lVert s \rVert = 1$, và $s^{*} H_k s = y^{*} A y$ với vectơ đơn vị $y = V_k s$.
2. $v_1 = (1, 1)^{\mathsf T} / \sqrt{2}$ và $A v_1 = (5, 1)^{\mathsf T} / \sqrt{2}$, nên $h_{11} = 3$, $w = (2, -2)^{\mathsf T} / \sqrt{2}$ và $h_{21} = 2$.
3. $x^{*} A x = 1 + 4 \bar{x}_1 x_2$, và $\bar{x}_1 x_2$ nhận mọi giá trị có môđun nhiều nhất là $\lvert x_1 \rvert \lvert x_2 \rvert \le 1/2$. Vậy $W(A)$ là hình tròn $\lvert z - 1 \rvert \le 2$. Giá trị Ritz 3 nằm trên biên của nó, cách trị riêng kép 1 một khoảng 2.
:::

::: solution exr:arn-ritz-interlace
$T_k$ là khối $k \times k$ đầu của ma trận đối xứng $T_{k + 1}$, nên @cor:man-interlacing cho các bất đẳng thức. Giả sử mọi $\beta_j > 0$ và $\theta$ là trị riêng của cả hai. Các đa thức đặc trưng thỏa mãn @eq:arn-pi-recurrence, nên $\pi_{k + 1}(\theta) = \pi_k(\theta) = 0$ cho $\pi_{k - 1}(\theta) = 0$. Đi xuống dần, ta đến $\pi_0(\theta) = 0$, nhưng $\pi_0 = 1$. Vậy các bất đẳng thức là ngặt.
:::

::: solution exr:arn-gauss-degree
1. $\pi_k(A) v_1 = \beta_1 \cdots \beta_k \, v_{k + 1}$ theo lập luận sau @eq:arn-pi-recurrence, nên vế trái là $\lVert \pi_k(A) v_1 \rVert^{2} = (\beta_1 \cdots \beta_k)^{2}$. Ở vế phải, $\pi_k(\theta_i) = 0$ với mỗi giá trị Ritz.
2. $\alpha_1 = 2$ và $\pi_1(t) = t - 2$. Vế trái là $\frac{1}{3}(1 + 0 + 1) = 2/3 = \beta_1^{2}$, và vế phải là $\pi_1(2)^{2} = 0$.
:::

::: solution exr:arn-kaniel-paige-vector
1. $\tan^{2} \angle(y, u_1) = \sum_{i \ge 2} c_i^{2} p(\lambda_i)^{2} / (c_1^{2} p(\lambda_1)^{2}) \le \tan^{2} \phi_1 / C_{k - 1}(1 + 2 \gamma)^{2}$, vì $\lvert p(\lambda_i) \rvert \le 1$ với $i \ge 2$.
2. $\tan \phi_1 = \sqrt{99}$ và $C_{29}(1 + 2/98) = 173.44$, nên cận là $0.0574$.
3. Đây là phép tính trong chứng minh của @thm:arn-kaniel-paige. Cùng với phần 1, nó cho cận $99 \cdot 0.0574^{2} = 0.33$ cho ví dụ.
:::

::: solution exr:arn-restart-exact-shift
1. $H_m - \mu I$ suy biến, và $m - 1$ cột đầu của nó độc lập vì $H_m$ không rút gọn. Vậy $r_{mm} = 0$, hàng cuối của $R Q$ bằng 0, và hàng cuối của $R Q + \mu I$ là $\mu e_m^{\mathsf T}$.
2. Sau bước đầu tiên, $H$ có dạng khối với khối đầu $(m - 1) \times (m - 1)$ là $H'$ và hàng cuối $\mu_1 e_m^{\mathsf T}$, và các trị riêng của $H'$ là các trị riêng còn lại của $H_m$. Trong bước QR tiếp theo, phần tử $(m, m - 1)$ đã bằng không, nên phép quay cuối của nó là phép đồng nhất. Bước đó tác động lên $H'$ như một bước QR với một phép dịch chính xác. Bằng quy nạp, sau $p$ bước, các phần tử $h^{+}_{j + 1, j}$ với $j = k, \dots, m - 1$ bằng không.
3. $H^{+}$ là ma trận tam giác trên theo khối với $H_k^{+}$ ở khối đầu và các phép dịch trên đường chéo của khối cuối. Các trị riêng của nó là các trị riêng của $H_m$, nên các trị riêng của $H_k^{+}$ là các trị riêng không phải là phép dịch.
:::

::: solution exr:arn-paige-identity
1. $(T R)_{ij} = \sum_l t_{il} r_{lj}$ cần $\lvert i - l \rvert \le 1$ và $l < j$, nên $i \le j$. Với $i = j$ chỉ còn $l = j - 1$, cho $\beta_{j - 1} r_{j - 1, j}$. Tương tự, $(R T)_{ij} = \sum_l r_{il} t_{lj}$ cần $l > i$ và $\lvert l - j \rvert \le 1$, nên $i \le j$, và với $i = j$ chỉ còn $l = j + 1$, với $r_{j, j + 1} \beta_j$.
2. $T R^{\mathsf T} - R^{\mathsf T} T = (R T)^{\mathsf T} - (T R)^{\mathsf T} = -X^{\mathsf T}$, vì $T$ đối xứng.
3. $s^{\mathsf T} T R s = \theta s^{\mathsf T} R s = s^{\mathsf T} R T s$.
:::

::: solution exr:arn-compute-laplacian
1. Các trị riêng là $4 - 2 \cos(i \pi / 31) - 2 \cos(j \pi / 31)$. Mười trị riêng phân biệt lớn nhất là 7.979477, 7.948799, 7.918120, 7.898017, 7.867338, 7.827654, 7.816557, 7.796976, 7.746194 và 7.738432. Những trị riêng với $i \ne j$ là trị riêng kép.
2. Với vectơ ban đầu `lcg(900, 1)` của `krylov_test.go`, cả hai chế độ cho cùng các số đếm: 2 tại $k = 80$, 4 tại $k = 100$, 6 tại $k = 120$ và 10 tại $k = 150$. Cho đến $k = 150$, sự mất tính trực giao không làm thay đổi các giá trị Ritz quan trọng.
3. Không trực giao hóa lại, có 2 bản sao của 7.979477 và 2 bản sao của 7.948799. Với trực giao hóa lại đầy đủ, có 1 bản sao của 7.979477 và 2 bản sao của 7.948799. Trị riêng 7.979477 là đơn, nên bản sao thứ hai của nó là ma. Trị riêng 7.948799 là kép, và sai số làm tròn đưa vào vectơ riêng thứ hai của không gian riêng của nó. Không có lần chạy đầy đủ, ta không thể phân biệt hai trường hợp. Phép thử Go `TestComputeExercise` kiểm tra các số này.
:::

::: solution exr:arn-lean-det
Khai triển định thức của ma trận $2 \times 2$ và kiểm tra từng giá trị:

```lean
example (θ : ℝ) (h : θ = 1 ∨ θ = 3) :
    (!![(2 : ℝ), 1; 1, 2] - θ • (1 : Matrix (Fin 2) (Fin 2) ℝ)).det = 0 := by
  rcases h with rfl | rfl <;>
  · rw [Matrix.det_fin_two]
    simp
    norm_num
```
:::

::: hint exr:arn-kaniel-paige-vector
Viết $y$ theo các vectơ riêng của $A$ và dùng cận $\lvert p(\lambda_i) \rvert \le 1$ với $i \ge 2$.
:::

::: hint exr:arn-restart-exact-shift
Một ma trận Hessenberg trên không rút gọn trừ đi một trị riêng có hạng $m - 1$.
:::

::: hint exr:arn-paige-identity
Đếm xem những tích $t_{il} r_{lj}$ nào có thể khác không.
:::

::: hint exr:arn-lanczos-paper
Bước đầu tiên thất bại khi các vectơ phải và trái mới trực giao với nhau. Chọn vectơ ban đầu bên trái để điều này xảy ra.
:::
