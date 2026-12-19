---
title: Lời giải
source: content/C3-numerical-linear-algebra/11-gmres/solutions.md
source_hash: "991d1c69"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gmr-opening
1. $A_\beta$ là ma trận tam giác trên với đường chéo $d_1, \dots, d_{100}$, và các trị riêng của một ma trận tam giác là các phần tử chéo của nó.
2. Chuẩn $\lVert b - A x \rVert$ trên $x \in \mathcal{K}_k(A, b)$, từ $x_0 = 0$.
3. Tính đối xứng, hay tổng quát hơn là tính chuẩn tắc: các vectơ riêng trực chuẩn, nên $\kappa(X) = 1$.
:::

::: answer chk:gmr-algorithm
1. Theo @eq:gmr-residual, $b - A x = V_{k + 1} (\beta e_1 - \tilde{H}_k y)$, và $V_{k + 1}$ có các cột trực chuẩn.
2. Khi đó $c_k = 0$ và $\lVert r_k \rVert = \lvert s_k \rvert \lVert r_{k - 1} \rVert = \lVert r_{k - 1} \rVert$: bước đó không tiến chút nào.
3. Khi đó $\mathcal{K}_k$ bất biến, $A V_k = V_k H_k$ với $H_k$ khả nghịch, và $s_k = 0$ (@prop:gmr-breakdown).
:::

::: answer chk:gmr-polynomial
1. $x - x_0 = q(A) r_0$ với $\deg q < k$, nên $b - A x = r_0 - A q(A) r_0 = p(A) r_0$ với $p(z) = 1 - z q(z)$.
2. Theo nguyên lý cực đại, $\max \lvert p \rvert$ trên một đĩa chứa 0 ít nhất là $\lvert p(0) \rvert = 1$.
3. Hằng số $L / (2 \pi \varepsilon)$ tăng không giới hạn, trong khi $\Gamma$ co lại thành các đường cong nhỏ quanh các trị riêng.
:::

::: answer chk:gmr-any-curve
1. $A x$ chạy trên bao tuyến tính của $w_1, \dots, w_k$, nên $r_k$ tốt nhất là $b$ trừ đi hình chiếu của nó, $\sum_{j > k} g_j w_j$, có chuẩn $f_k$.
2. $b = \sum_j g_j w_j$ với $g_n = f_{n - 1} \ne 0$, nên $w_n$ nằm trong bao tuyến tính của $b, w_1, \dots, w_{n - 1}$.
3. Không có chặn nào chỉ dùng các trị riêng mà đúng với mọi ma trận. Một chặn phải dùng thêm các vectơ riêng hoặc tính không chuẩn tắc.
:::

::: answer chk:gmr-restart
1. Mỗi chu kỳ kết thúc với $x_m = 0$ (@prop:gmr-stagnation), nên chu kỳ tiếp theo bắt đầu từ cùng một điểm.
2. $c_k = 0$, $H_k$ suy biến và FOM không có bước lặp.
3. Trong tích trong Euclid, $A^{\mathsf T} = q(A)$ buộc $A$ phải chuẩn tắc. Vậy với một ma trận không chuẩn tắc, không phương pháp nào cực tiểu hóa chuẩn Euclid của sai số mà có hệ thức truy hồi $s + 2$ số hạng, trừ khi $d(A) \le s + 2$.
:::

::: answer chk:gmr-minres
1. $H_k = V_k^{\mathsf T} A V_k$ vừa đối xứng vừa là ma trận Hessenberg trên.
2. Các vectơ Lanczos và các vectơ $d_j$ thỏa mãn các hệ thức truy hồi ba số hạng, và $x_k = x_{k - 1} + g_k d_k$.
3. Đa thức phải bằng 1 tại 0 và nhỏ ở cả hai phía của 0. Qua $x \mapsto x^2$, điều này tốn ngang với số điều kiện $\kappa^2$.
:::

::: answer chk:gmr-bicg
1. $w_i^{\mathsf T} A v_j = (A^{\mathsf T} w_i)^{\mathsf T} v_j$, và $A^{\mathsf T} w_i$ nằm trong bao tuyến tính của $w_1, \dots, w_{i + 1}$, bao này song trực giao với $v_j$ khi $i + 1 < j$.
2. $\tilde{r}_k^{\mathsf T} r_k = 0$, một đổ vỡ của phép song trực giao hóa, và $\tilde{p}_k^{\mathsf T} A p_k = 0$, khi $T_{k + 1}$ suy biến và bước lặp Galerkin $x_{k + 1}$ không tồn tại.
3. Phần dư $\psi_k(A) \varphi_k(A) r_0$ của nó chỉ dùng $A$. Các hệ số đến từ các tích trong với vectơ cố định $\hat{r}$.
:::

## Bài tập

::: solution exr:gmr-2x2
1. $v_1 = b$, $A v_1 = (2, 1)^{\mathsf T}$, $h_{11} = 1$, $A v_1 - v_1 = (2, 0)^{\mathsf T}$, $h_{21} = 2$, $v_2 = e_1$. Vậy $\tilde{H}_1 = (1, 2)^{\mathsf T}$.
2. $c_1 = 1 / \sqrt{5}$, $s_1 = 2 / \sqrt{5}$, $\lVert r_1 \rVert = 2 / \sqrt{5} \approx 0.894$. $R_1 = \sqrt{5}$ và $g_1 = 1 / \sqrt{5}$, nên $y = 1/5$ và $x_1 = (0, 1/5)^{\mathsf T}$. Khi đó $r_1 = (-2/5, 4/5)^{\mathsf T}$, có chuẩn $2 / \sqrt{5}$.
3. $p_1(z) = 1 - z / 5$ và $p_1(1) = 0.8$. Nhưng $b$ không phải là vectơ riêng: $p_1(A) = \begin{pmatrix} 0.8 & -0.4 \\ 0 & 0.8 \end{pmatrix}$, và phần tử $-0.4$ đến từ phần không chuẩn tắc.
:::

::: solution exr:gmr-rotation-update
1. Một phép quay trên hai phần tử tốn 4 phép nhân và 2 phép cộng, nên $G_1, \dots, G_{k - 1}$ tốn $6 (k - 1)$ flop. $G_k$ cần $\rho^2 + h_{k + 1, k}^2$, một phép khai căn và hai phép chia, và $g_k$, $\gamma_{k + 1}$ tốn thêm 2.
2. $\lVert r_k \rVert = \lvert s_k \rvert \lVert r_{k - 1} \rVert$ và $c_k^2 + s_k^2 = 1$, nên $c_k = 0$ khi và chỉ khi $\lvert s_k \rvert = 1$.
3. Tại $k = 1$ không có phép quay nào trước đó, nên $\rho = h_{11}$ và $s_1 = h_{21} / (h_{11}^2 + h_{21}^2)^{1/2}$. Dùng @eq:gmr-sines.
:::

::: solution exr:gmr-shift
1. $v_j = e_j$, và $\tilde{H}_k$ có các số một tại các vị trí $(j + 1, j)$ và số không ở chỗ khác với $k \le 3$. Tại $k = 4$, $S e_4 = e_1$ cho $h_{14} = 1$ và $h_{54} = 0$, nên $H_4 = S$.
2. Với $k \le 3$ phần tử $\rho$ bằng 0, nên $c_k = 0$, $s_k = 1$, và $\gamma_k = (-1)^{k - 1}$. Tại $k = 4$, cột sau các phép quay có $\rho = -1$ ở hàng 4 và 0 ở hàng 5, nên $c_4 = -1$, $s_4 = 0$ và $\gamma_5 = 0$.
3. Các trị riêng là $1, i, -1, -i$. Vì $S^4 = I$, đa thức phần dư của bước 4 là $1 - z^4$.
:::

::: solution exr:gmr-disc
1. Với $p(z) = (1 - z / c)^k$, $\lvert p(\lambda_i) \rvert = (\lvert c - \lambda_i \rvert / \lvert c \rvert)^k \le (\rho / \lvert c \rvert)^k$. Dùng @eq:gmr-eigbound. Nếu $c$ không thực, lấy $\operatorname{Re} p$, đa thức có các hệ số là phần thực của các hệ số của $p$. Nó nằm trong $\mathcal{P}_k^0$, và vì $A$ và $r_0$ thực, $(\operatorname{Re} p)(A) r_0 = \operatorname{Re} \bigl( p(A) r_0 \bigr)$, có chuẩn không quá $\lVert p(A) r_0 \rVert$.
2. Đặt $u(z) = p(z) \bigl( \rho / (z - c) \bigr)^k$. Vì $\deg p \le k$, $u$ giải tích với $\lvert z - c \rvert > \rho$ và bị chặn tại vô cùng, và $\lvert u \rvert = \lvert p \rvert$ trên đường tròn. Điểm 0 nằm ngoài đĩa, nên theo nguyên lý cực đại $(\rho / \lvert c \rvert)^k = \lvert u(0) \rvert \le \max_{\lvert z - c \rvert = \rho} \lvert p(z) \rvert$.
:::

::: solution exr:gmr-fom-singular
1. $v_1 = e_1$ và $A e_1 = e_2$, nên $h_{11} = 0$ và $H_1 = (0)$. $A \mathcal{K}_1$ được sinh bởi $e_2$, trực giao với $b$, nên $\lVert r_1 \rVert = 1$. Khi đó $r_2 = 0$, vì $A$ khả nghịch cấp 2.
2. $G_1, \dots, G_{k - 1}$ chỉ tác động lên các hàng 1 đến $k$, nên chúng đưa $H_k$ về một ma trận tam giác trên với đường chéo $r_{11}, \dots, r_{k - 1, k - 1}, \rho$. Ở đây $r_{jj} = (\rho_j^2 + h_{j + 1, j}^2)^{1/2} \ne 0$ với $j < k$. Vậy $H_k$ suy biến khi và chỉ khi $\rho = 0$, tức là khi $c_k = 0$. Trong @eq:gmr-fom đây là trường hợp $\lVert r_k^{\mathrm{G}} \rVert = \lVert r_{k - 1}^{\mathrm{G}} \rVert$, khi FOM không có bước lặp.
:::

::: solution exr:gmr-minres-gmres
$H_k = V_k^{\mathsf T} A V_k$ vừa đối xứng vừa Hessenberg, nên $h_{ik} = 0$ với $i < k - 1$, và bước Arnoldi $h_{k + 1, k} v_{k + 1} = A v_k - h_{kk} v_k - h_{k - 1, k} v_{k - 1}$ là bước Lanczos với $\alpha_k = h_{kk}$ và $\beta_{k - 1} = h_{k - 1, k}$. Bằng quy nạp, cả hai cho cùng $V_{k + 1}$, nên $\tilde{H}_k = \tilde{T}_k$. Các bài toán bình phương tối thiểu bằng nhau, nên các bước lặp bằng nhau. Cột $j$ của $D_k R_k = V_k$ là @eq:gmr-minres-d, vì cột $j$ của $R_k$ chỉ có các phần tử khác không ở các hàng $j - 2$, $j - 1$, $j$. Khi đó $x_k = x_0 + V_k R_k^{-1} g = x_0 + D_k g$.
:::

::: solution exr:gmr-bicg-bump
1. $r_0 = p_0 = (1, 1)^{\mathsf T}$, $A p_0 = (1, -2)^{\mathsf T}$, $\alpha_0 = 2 / (-1) = -2$. Vậy $x_1 = (-2, -2)^{\mathsf T}$ và $r_1 = (3, -3)^{\mathsf T}$, với $\lVert r_1 \rVert = 3 \sqrt{2} = 3 \lVert r_0 \rVert$. Vì $A$ đối xứng, $\tilde{r}_1 = r_1$, nên $\beta_0 = 18 / 2 = 9$, $p_1 = (12, 6)^{\mathsf T}$, $A p_1 = (12, -12)^{\mathsf T}$, $\alpha_1 = 18 / 72 = 1/4$ và $r_2 = 0$, $x_2 = (1, -1/2)^{\mathsf T}$.
2. $\alpha$ tốt nhất trong $b - \alpha A b$ là $b^{\mathsf T} A b / \lVert A b \rVert^2 = -1/5$, cho $r_1 = (6/5, 3/5)^{\mathsf T}$ có chuẩn $3 / \sqrt{5} \approx 1.34$.
3. $H_1 = r_0^{\mathsf T} A r_0 / \lVert r_0 \rVert^2 = -1/2$, nên FOM lấy $x_1 = (\lVert r_0 \rVert^2 / r_0^{\mathsf T} A r_0) \, r_0 = -2 r_0$, bước lặp BiCG.
:::

::: solution exr:gmr-elman-restart
1. $\lVert r - \alpha A r \rVert^2 = \lVert r \rVert^2 - 2 \alpha \, r^{\mathsf T} A r + \alpha^2 \lVert A r \rVert^2$ nhỏ nhất tại $\alpha = r^{\mathsf T} A r / \lVert A r \rVert^2$, với giá trị đã nêu.
2. Trong một chu kỳ bắt đầu tại $x_s$, cho $x$ là bước lặp sau $j - 1$ bước. Khi đó $x \in x_s + \mathcal{K}_{j - 1}$ và $r \in \mathcal{K}_j(A, r_s)$, nên $x + \alpha r \in x_s + \mathcal{K}_j$. Bước đầu tiên của một chu kỳ là trường hợp $j = 1$. Vậy mỗi phép nhân giảm $\lVert r \rVert^2$ ít nhất theo thừa số $1 - (r^{\mathsf T} A r)^2 / (\lVert r \rVert^2 \lVert A r \rVert^2) \le 1 - \mu^2 / \lVert A \rVert^2$.
:::

::: solution exr:gmr-qmr-bound
1. $\lVert V \rVert \le \lVert V \rVert_F = \sqrt{k + 1}$.
2. $r_0 = \beta v_1$ và @eq:gmr-two-sided cho $r_k = V_{k + 1} (\beta e_1 - \tilde{T}_k y_k)$, nên $\lVert r_k \rVert \le \lVert V_{k + 1} \rVert \lVert \beta e_1 - \tilde{T}_k y_k \rVert$.
3. Nếu các cột trực chuẩn thì $\lVert V_{k + 1} z \rVert = \lVert z \rVert$ với mọi $z$.
:::

::: solution exr:gmr-chebyshev-interval
1. Lấy $p(z) = C_k \bigl( (b + a - 2 z) / (b - a) \bigr) / C_k(t_0)$ với $t_0 = (\kappa + 1) / (\kappa - 1)$. Trên $[a, b]$, $\lvert p \rvert \le 1 / C_k(t_0)$, và $t_0 + \sqrt{t_0^2 - 1} = (\sqrt{\kappa} + 1) / (\sqrt{\kappa} - 1)$, nên @eq:bap-chebyshev-outside cho chặn cùng với @eq:gmr-eigbound.
2. Các trị riêng nằm trong $[0.4, 3.6]$, nên $\kappa = 9$ và tốc độ là $1/2$. Với $\kappa(X) \approx 6 \cdot 10^{11}$, chặn $2 \kappa(X) \, 2^{-k}$ chỉ xuống dưới 1 tại $k = 41$, sau khi GMRES đã kết thúc tại $k = 40$.
:::

::: solution exr:gmr-any-curve-2x2
$g = (0, 1)^{\mathsf T}$, $b = e_2$, $w_1 = e_1$. $\chi(z) = z^2 - 3 z + 2$, nên $a_0 = 2$ và $a_1 = -3$. Khi đó $A e_2 = e_1$ và $A e_1 = -2 e_2 + 3 e_1$, nên $A = \begin{pmatrix} 3 & 1 \\ -2 & 0 \end{pmatrix}$, có vết 3 và định thức 2. $A b = e_1$ trực giao với $b$, nên $r_1 = b$.
:::

::: solution exr:gmr-pseudo-disc
1. $L = 2 \pi \rho$ và $\max_\Gamma \lvert 1 - z / 2 \rvert^k = (\rho / 2)^k$.
2. Chặn là $193 \cdot 0.965^k$: khoảng 66 tại $k = 30$, và xuống dưới 1 lần đầu tại $k = 148$.
3. Chặn dùng một họ đa thức và chuẩn của $p(A)$ lấy từ chu tuyến. Đa thức tối tiểu cho $p(A) = 0$, nhưng nó lớn trên $\Gamma$, nên chặn không thể thấy điểm kết thúc ở bước $n$.
:::

::: hint exr:gmr-two-sided
1. $w_i^{\mathsf T} A v_j = 0$ với $i > j + 1$ vì $A v_j$ nằm trong bao tuyến tính của $v_1, \dots, v_{j + 1}$, và với $j > i + 1$ theo lập luận chuyển vị. Nhân @eq:gmr-two-sided với $W_k^{\mathsf T}$.
2. Dùng $V_k^{\mathsf T} A^{\mathsf T} W_k = (W_k^{\mathsf T} A V_k)^{\mathsf T} = T_k^{\mathsf T} \Delta_k$.
3. $w_2$ trực giao với $v_1$ và, nếu $w_2^{\mathsf T} v_2 = 0$, với $v_2$. Nếu $v_2 \ne 0$ thì $v_1$ và $v_2$ sinh ra $\mathbb{R}^2$, vì $v_2 \perp w_1$ trong khi $w_1^{\mathsf T} v_1 \ne 0$.
:::

::: hint exr:gmr-bicgstab-poly
Với phần 2, chứng minh rằng $\hat{r}^{\mathsf T} \psi_k(A) \varphi_k(A) r_0$ bằng $(\omega_1 \cdots \omega_k / \alpha_0 \cdots \alpha_{k - 1}) \, \tilde{r}_k^{\mathsf T} r_k$: do tính song trực giao, chỉ các số hạng bậc cao nhất của $\psi_k$ và của đa thức của $\tilde{r}_k$ được tính. Vậy $\alpha$ và $\beta$ của @alg:gmr-bicgstab là của BiCG. Khi đó $s = \psi_k(A) \varphi_{k + 1}(A) r_0$, $r_{k + 1} = (I - \omega A) s$, và $p_{k + 1} = \psi_{k + 1}(A) (\varphi_{k + 1} + \beta_k \pi_k)(A) r_0$.
:::

::: hint exr:gmr-faber-manteuffel
1. $h_{ij} = \langle A v_j, v_i \rangle = \langle v_j, q(A) v_i \rangle$, và $q(A) v_i \in \mathcal{K}_{i + s}$, không gian này trực giao với $v_j$ khi $j > i + s$.
2. Liesen và Strakoš [@liesen2013] cho một chứng minh đầy đủ của chiều này.
:::

::: hint exr:gmr-mgs-stable
Chứng minh [@paige2006] dùng một kết quả của Björck và Paige: MGS trên $B$ tương đương về mặt số với phân tích QR Householder trên $\begin{pmatrix} 0 \\ B \end{pmatrix}$. Paige, Rozložník và Strakoš kết hợp điều này với một chặn của sự mất tính trực giao bằng giá trị kỳ dị nhỏ nhất của một $[r_0, A V_k]$ đã co giãn, giá trị này chỉ nhỏ sau khi phần dư bình phương tối thiểu đã nhỏ.
:::

::: solution exr:gmr-compute
1. Số phép nhân để đạt $10^{-6}$ của GMRES đầy đủ, GMRES(20) và GMRES(10) là 47, 136, 291 với $w = 0$; 75, 129, 104 với $w = 10$; 61, 119, 101 với $w = 50$; và 76, 145, 130 với $w = 200$. Một $m$ nhỏ hơn đôi khi nhanh hơn.
2. Phần đối lưu phản đối xứng, nên $M$ là ma trận 5 điểm và $\mu = 8 \sin^2 (\pi h / 2) = 0.0205$. $\lVert A \rVert$ bằng 7.98 với $w \le 50$ và 13.5 với $w = 200$, nên tốc độ của Elman lớn hơn $0.99999$ trong mọi trường hợp và không nói lên điều gì.
3. $w h / 2 > 1$ với $w = 200$, khi đó $w h / 2 = 3.2$. Các phần tử ngoài đường chéo $-1 + w h / 2$ đổi dấu, $A$ không còn là ma trận M, và nghiệm rời rạc dao động.
:::

::: solution exr:gmr-lean
```lean
example (z : ℂ) (hz : ‖z - 2‖ ≤ 1) (k : ℕ) : ‖(1 - z / 2) ^ k‖ ≤ (1 / 2 : ℝ) ^ k := by
  have h1 : (1 : ℂ) - z / 2 = (z - 2) / (-2) := by ring
  have h2 : ‖(1 : ℂ) - z / 2‖ ≤ 1 / 2 := by
    rw [h1, Complex.norm_div]
    have h3 : ‖(-2 : ℂ)‖ = 2 := by simp
    rw [h3]
    linarith
  rw [norm_pow]
  exact pow_le_pow_left₀ (norm_nonneg _) h2 k
```
:::
