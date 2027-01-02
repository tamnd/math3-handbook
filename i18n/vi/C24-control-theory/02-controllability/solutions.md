---
title: Lời giải
source: content/C24-control-theory/02-controllability/solutions.md
source_hash: "318b5c43"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctrb-opening
1. Hiệu $\delta = \theta_1 - \theta_2$ và tốc độ thay đổi của nó, tức là $x_1 - x_3$ và $x_2 - x_4$. Chúng tuân theo $\delta'' = (g/\ell) \delta$ với mọi điều khiển.
2. $g^2 (\ell_1 - \ell_2)^2 / (\ell_1^4 \ell_2^4) = 96.2361 \cdot 1 / (16 \cdot 81) = 0.07425625$, theo đơn vị SI.
3. Ba độ dài phân biệt. Hai độ dài bằng nhau cho một hiệu mà điều khiển không thể tác động tới.
:::

::: answer chk:ctrb-gramian
1. $e^{As} B = 1$, nên $W_T = T$, $u^* = 1/T$, và năng lượng là $1/T$.
2. Với $U = \mathbb{R}^m$, các điều khiển tạo thành một không gian vectơ, và theo @eq:ctrb-solution với $x^0 = 0$, điểm cuối $\int_0^T e^{A(T-s)} B u(s) \, ds$ tuyến tính theo $u$. Ảnh của một ánh xạ tuyến tính là một không gian con.
3. $u^* = 6(2t - T)/T^3$ đổi dấu tại $t = T/2$. Tại đó $x_1 = 1 + \int_0^{T/2} (T/2 - s) u^*(s) \, ds = 1 - \tfrac12 = \tfrac12$.
:::

::: answer chk:ctrb-kalman
1. Với phép quay, $A e_1 = (0, -1)^{\mathsf T}$, và hạng bằng $2$. Với $A = I_2$, $A e_1 = e_1$, và hạng bằng $1$.
2. $R_1(x^0) = e^{A} x^0 + R_1(0)$, và $R_1(0)$ là mặt phẳng $x_1 = x_3$. Vì $(x_1 - x_3)' = -(x_1 - x_3)$, tập tới được là mặt phẳng $x_1 - x_3 = e^{-1}$.
3. $A = \operatorname{diag}(1, 0)$ và $B = e_1$. Khi đó $A^2 = A \ne 0$, và $u_0 = -(x_0)_1$ cho $x_1 = 0$; sau đó $u_1 = 0$ giữ trạng thái tại đó. Hạng của $[e_1, A e_1] = [e_1, e_1]$ bằng $1$.
:::

::: answer chk:ctrb-decomposition
1. Cặp này đã có dạng @eq:ctrb-decomposition với $A_{11} = 1$, $A_{12} = 0$, $A_{22} = 2$ và $B_1 = 1$. Điều khiển bỏ sót mode $x_2(t) = e^{2t} x_2(0)$.
2. Trị riêng duy nhất là $\lambda = 0$, và $[-A, e_1] = \begin{bmatrix} 0 & -1 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ có hạng $1$. Hàng $q = e_2^{\mathsf T}$ có $qA = 0$ và $q e_1 = 0$.
3. Với $K = (k_1, k_2)$, ma trận $A + bK$ có đa thức đặc trưng $s^2 - k_2 s - k_1$. Vậy $K = (-1, -2)$. Cặp mới điều khiển được theo @prop:ctrb-generic.
:::

::: answer chk:ctrb-single-input
1. $\chi_A(s) = s^2 + 3s + 2$, nên $A_c = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$ và $z_1'' + 3 z_1' + 2 z_1 = u$. Ở đây $v_2 = (1, 1)^{\mathsf T}$, $v_1 = Ab + 3b = (2, 1)^{\mathsf T}$, và $AS = S A_c$ với $S = [v_1, v_2]$.
2. Khi và chỉ khi $\lambda_1 \ne \lambda_2$. Với $\lambda_1 = \lambda_2$, ma trận là $\lambda_1 I$, và $b, Ab$ song song.
3. $A_c e_2 = (1, 3)^{\mathsf T}$, nên $\mathcal{C}(A_c, e_2) = \begin{bmatrix} 0 & 1 \\ 1 & 3 \end{bmatrix}$ với nghịch đảo $\begin{bmatrix} -3 & 1 \\ 1 & 0 \end{bmatrix}$. Khi đó $\begin{bmatrix} 0 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} -3 & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} = S$.
:::

::: answer chk:ctrb-time-varying
1. $B_0 = (1, t)^{\mathsf T}$, $B_1 = -B_0' = (0, -1)^{\mathsf T}$ và $B_2 = 0$. Ma trận $[B_0(t), B_1(t)]$ có định thức $-1$, nên hệ điều khiển được trên $[0, 1]$.
2. $B_0 = t^2$, $B_1 = -2t$ và $B_2 = 2$. Tại $\bar t = 0$, hai ma trận đầu bằng không, nên $k = 1$ cho hạng $0$, và tiêu chuẩn chỉ là điều kiện đủ. Với $k = 2$, hạng bằng $1$.
3. $U$ chứa hình cầu mở bán kính $\rho = 1$ tâm $\bar u = 0$, nên mọi $\varepsilon$ với $0 < \varepsilon \le 1$ đều được phép.
:::

::: answer chk:ctrb-bounded
1. $\mathcal{N}_T = \{ \int_0^T e^{-s} u(s) \, ds \}$ là đoạn $[-(1 - e^{-T}), 1 - e^{-T}]$, với hai đầu mút ứng với $u = \pm 1$. Vậy $\mathcal{N} = (-1, 1)$.
2. Có. Cặp này điều khiển được và cả hai trị riêng đều bằng $0$.
3. $\mathcal{N} = \{ x : |x_1| < 1 \}$. Tọa độ thứ nhất của một điểm của $\mathcal{N}_T$ là $\int_0^T e^{-s} u \, ds$, có giá trị tuyệt đối nhiều nhất là $1 - e^{-T} < 1$. Ngược lại, cặp này điều khiển được, nên theo @lem:ctrb-null-sets, $\mathcal{N}$ là lồi, mở và khác rỗng. Giả sử $|\hat x_1| < 1$ và $\hat x \notin \mathcal{N}$. Theo @prop:cvxs-disjoint-separation, có $w \ne 0$ với $w^{\mathsf T} x \le w^{\mathsf T} \hat x$ trên $\mathcal{N}$. Như trong chứng minh của @thm:ctrb-bounded, giá trị lớn nhất của $w^{\mathsf T} x$ trên $\mathcal{N}_T$ là $h_T = \int_0^T |w_1 e^{-s} + w_2 e^{s}| \, ds$. Nếu $w_2 \ne 0$, hàm dưới dấu tích phân ít nhất bằng $|w_2| e^s - |w_1|$, và $h_T \to \infty$, điều này không thể xảy ra. Vậy $w_2 = 0$, và $h_T = |w_1| (1 - e^{-T}) \to |w_1|$. Khi đó $|w_1| \le w_1 \hat x_1 < |w_1|$, mâu thuẫn.
:::

::: answer chk:ctrb-cost
1. Phép di chuyển tốn $12/2^3 = 3/2$. Tốc độ $1$ với vị trí trở lại chỗ xuất phát tốn $4/2 = 2$, vì $d = (0, 1)$.
2. $k = 0$, nên $c_1 T \le \lambda_{\min}(W_T) \le c_2 T$. Thật vậy, với $T$ nhỏ, $W_T$ gần với $T B B^{\mathsf T}$.
3. Xét từng phần tử, $(\lambda_i + \lambda_j) W_{ij} + 1 = 0$, nên $W = \begin{bmatrix} 1/2 & 1/3 \\ 1/3 & 1/4 \end{bmatrix}$. Đường chéo của nó dương và $\det W = 1/8 - 1/9 = 1/72 > 0$, nên nó xác định dương. Cặp này điều khiển được theo @exr:ctrb-diagonal.
:::

## Bài tập

::: solution exr:ctrb-four-ranks
1. $A e_1 = 0$: hạng $1$, không điều khiển được.
2. $A e_2 = e_1$: hạng $2$, điều khiển được.
3. $Ab = (1, 2)^{\mathsf T}$ và $\det [b, Ab] = 1$: hạng $2$, điều khiển được.
4. $Ab = b$: hạng $1$, không điều khiển được.
:::

::: solution exr:ctrb-reachable-space
$Ab = (1, 0, 2)^{\mathsf T}$ và $A^2 b = (1, 0, 4)^{\mathsf T}$. Cả ba vectơ đều có $x_2 = 0$, và $b$, $Ab$ độc lập tuyến tính. Theo @thm:ctrb-image, $R_T(0)$ là mặt phẳng $x_2 = 0$ với mọi $T$. Lý do: $x_2' = x_2$, và không có điều khiển nào đi vào phương trình này.
:::

::: solution exr:ctrb-scalar-gramian
$W_T = \int_0^T e^{-2s} \, ds = (1 - e^{-2T})/2$ và $W_\infty = 1/2$. Kiểm tra: $-\tfrac12 - \tfrac12 + 1 = 0$. Từ $0$ tới $1$, $d = 1$ và năng lượng là $2/(1 - e^{-2T})$, giảm dần về $2$. Từ $1$ về $0$, $d = -e^{-T}$ và năng lượng là $2/(e^{2T} - 1)$, dần tới $0$: sự giảm dần của hệ làm thay công việc đó.
:::

::: solution exr:ctrb-diagonal
Dùng @thm:ctrb-hautus. Với $\lambda$ không nằm trong các $\lambda_i$, ma trận $\lambda I - A$ khả nghịch. Nếu $b_i = 0$, thì hàng $i$ của $[\lambda_i I - A, b]$ bằng $0$. Nếu $\lambda_i = \lambda_j$ với $i \ne j$, thì các hàng $i$ và $j$ của $[\lambda_i I - A, b]$ là $b_i$ và $b_j$ nhân với cùng một hàng đơn vị. Trong cả hai trường hợp, hạng nhỏ hơn $n$. Ngược lại, giả sử các $\lambda_k$ phân biệt và mọi $b_k \ne 0$. Trong $[\lambda_i I - A, b]$, mỗi hàng $k \ne i$ có phần tử $\lambda_i - \lambda_k \ne 0$ ở cột $k$ và không có phần tử khác không nào khác trong $n$ cột đầu, còn hàng $i$ có $b_i \ne 0$ ở cột cuối. Vậy $n$ hàng này độc lập tuyến tính.
:::

::: solution exr:ctrb-two-inputs
Trên $\mathbb{C}$, $\dim \ker(\lambda I - A) \ge 2$, nên $\operatorname{rank}(\lambda I - A) \le n - 2$. Khi đó $\operatorname{rank} [\lambda I - A, B] \le n - 2 + \operatorname{rank} B$. Theo @thm:ctrb-hautus, hạng này bằng $n$, nên $\operatorname{rank} B \ge 2$.
:::

::: solution exr:ctrb-double-integrator-cost
$e^{AT}(a, b)^{\mathsf T} = (a + bT, b)^{\mathsf T}$, nên $d = -(a + bT, b)^{\mathsf T}$, và với $W_T^{-1}$ từ @sec:ctrb-cost,
$$ d^{\mathsf T} W_T^{-1} d = \frac{12 (a + bT)^2}{T^3} - \frac{12 (a + bT) b}{T^2} + \frac{4 b^2}{T} . $$
Với $(a, b) = (1, 0)$, số này bằng $12/T^3$.
:::

::: solution exr:ctrb-gramian-grows
1. $W_{T'} - W_T = \int_T^{T'} e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds$ nửa xác định dương.
2. Khai triển: $2 x^{\mathsf T} y - y^{\mathsf T} P y = x^{\mathsf T} P^{-1} x - (y - P^{-1} x)^{\mathsf T} P (y - P^{-1} x)$. Số hạng cuối ít nhất bằng $0$, và đẳng thức xảy ra tại $y = P^{-1} x$.
3. Với mọi $y$, $2 x^{\mathsf T} y - y^{\mathsf T} W_T y \ge 2 x^{\mathsf T} y - y^{\mathsf T} W_{T'} y$. Lấy giá trị lớn nhất theo $y$: $x^{\mathsf T} W_T^{-1} x \ge x^{\mathsf T} W_{T'}^{-1} x$. Cả hai chứng minh đều nói rằng năng lượng nhỏ nhất từ $0$ tới $x$ không tăng theo $T$.
:::

::: solution exr:ctrb-bbt
Vì $x^{\mathsf T} B B^{\mathsf T} x = |B^{\mathsf T} x|^2$, hạt nhân của $B B^{\mathsf T}$ và của $B^{\mathsf T}$ bằng nhau. Cả hai ảnh đều là phần bù trực giao của hạt nhân này, nên $\operatorname{im} B B^{\mathsf T} = \operatorname{im} B$. Khi đó $\operatorname{im} A^j B B^{\mathsf T} = A^j (\operatorname{im} B)$ với mọi $j$, và $\operatorname{im} \mathcal{C}(A, B B^{\mathsf T}) = \operatorname{im} \mathcal{C}(A, B)$. Áp dụng @thm:ctrb-kalman.
:::

::: solution exr:ctrb-broom-form
$A$ là ma trận chéo khối với các khối $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $\begin{bmatrix} 0 & 1 \\ g/\ell & 0 \end{bmatrix}$, và $b = (0, 1, 0, -1/\ell)^{\mathsf T}$. Vậy $\chi_A(s) = s^4 - (g/\ell) s^2$, với $a_1 = 0$, $a_2 = -g/\ell$ và $a_3 = a_4 = 0$. Công thức truy hồi $v_k = A v_{k+1} + a_{4-k} b$ cho
$$ v_4 = \big( 0, 1, 0, -\tfrac{1}{\ell} \big), \quad v_3 = \big( 1, 0, -\tfrac{1}{\ell}, 0 \big), \quad v_2 = \big( 0, -\tfrac{g}{\ell}, 0, 0 \big), \quad v_1 = \big( -\tfrac{g}{\ell}, 0, 0, 0 \big) , $$
và $A v_1 = 0$, đúng như chứng minh cần. Phương trình là $z_1'''' - (g/\ell) z_1'' = u$. Từ $x = \sum_k z_k v_k$ ta được $z_1 = -(\ell/g)(z + \ell\theta)$, một bội của vị trí của đầu trên cây chổi.
:::

::: solution exr:ctrb-triple-integrator
1. $e^{As} b = (s^2/2, s, 1)^{\mathsf T}$, nên
$$ W_T = \begin{bmatrix} T^5/20 & T^4/8 & T^3/6 \\ T^4/8 & T^3/3 & T^2/2 \\ T^3/6 & T^2/2 & T \end{bmatrix} , \qquad \det W_T = \frac{T^9}{8640} . $$
Tính bằng các phần bù đại số, đường chéo của $W_T^{-1}$ là $720/T^5$, $192/T^3$ và $9/T$.
2. Trị riêng lớn nhất của $W_T^{-1}$ ít nhất bằng $e_1^{\mathsf T} W_T^{-1} e_1 = 720/T^5$ và nhiều nhất bằng vết. Nghịch đảo của nó là $\lambda_{\min}(W_T)$.
3. Một chương trình cho $\lambda_{\min}(W_T)/T^5 = 0.0011015$, $0.0013854$ và $0.0013889$ với $T = 1, 0.1, 0.01$, gần với $1/720 = 0.0013889$. Ở đây $k = 2$, và số mũ là $2k + 1 = 5$.
:::

::: solution exr:ctrb-discrete-steps
$x_1 = A x_0 + b u_0 = (1, u_0)$ và $x_2 = A x_1 + b u_1 = (1 + u_0, u_0 + u_1)$. Vậy $u_0 = -1$ và $u_1 = 1$. Trong một bước, $x_1 = (1, u_0) \ne 0$ với mọi $u_0$.
:::

::: solution exr:ctrb-two-systems
Cặp ghép có $A = \operatorname{diag}(A_1, A_2)$ và $b = (b_1, b_2)$. Một vectơ hàng $w = (w_1, w_2)$ vi phạm tiêu chuẩn của @thm:ctrb-hautus tại $\lambda$ khi và chỉ khi $w_1 (\lambda I - A_1) = 0$, $w_2 (\lambda I - A_2) = 0$ và $w_1 b_1 + w_2 b_2 = 0$.

Nếu $(A_1, b_1)$ vi phạm tiêu chuẩn tại $\lambda$ với $w_1$, thì $w = (w_1, 0)$ vi phạm tiêu chuẩn đối với cặp ghép; điều tương tự đúng với cặp thứ hai. Nếu $\lambda$ là trị riêng của cả hai ma trận, lấy các vectơ riêng trái $w_1$ và $w_2$. Phương trình duy nhất $\alpha w_1 b_1 + \beta w_2 b_2 = 0$ có một nghiệm $(\alpha, \beta) \ne 0$, và $w = (\alpha w_1, \beta w_2) \ne 0$ vi phạm tiêu chuẩn.

Ngược lại, giả sử cả hai cặp đều điều khiển được và không có trị riêng chung, và giả sử $w$ vi phạm tiêu chuẩn tại $\lambda$. Nếu $\lambda$ không là trị riêng của $A_2$, thì $w_2 = 0$, nên $w_1 (\lambda I - A_1) = 0$ và $w_1 b_1 = 0$, và $w_1 = 0$ theo tiêu chuẩn cho cặp thứ nhất. Trường hợp $\lambda$ không là trị riêng của $A_1$ cũng vậy. Vậy $w = 0$.

Với các con lắc, $A_i = \begin{bmatrix} 0 & 1 \\ g/\ell_i & 0 \end{bmatrix}$ có các trị riêng $\pm \sqrt{g/\ell_i}$, và mỗi cặp đều điều khiển được. Vậy chiếc xe điều khiển được cả hai con lắc khi và chỉ khi $\ell_1 \ne \ell_2$.
:::

::: solution exr:ctrb-energy-ball
Nếu một điều khiển với $\int |u|^2 \le 1$ đưa $0$ tới $x$, thì @thm:ctrb-energy với $d = x$ cho $x^{\mathsf T} W_T^{-1} x \le \int |u|^2 \le 1$. Ngược lại, với một $x$ như vậy, điều khiển $u^*$ của @eq:ctrb-least-control tới được $x$ với năng lượng $x^{\mathsf T} W_T^{-1} x \le 1$. Elipxoit này nằm trong hình cầu bán kính $\lambda_{\max}(W_T)^{1/2}$, nên nó bị chặn và không phải là $\mathbb{R}^n$.
:::

::: solution exr:ctrb-flat
1. Với $A = 0$, $B_{i+1} = -B_i'$, nên $B_i = (-1)^i b^{(i)}$, và tất cả đều bằng không tại $0$.
2. Ở đây $\Phi = 1$, và ma trận Gram của @prop:ctrb-interval trên $[-1, 1]$ là $\int_0^1 e^{-2/t} \, dt > 0$, nên hệ điều khiển được. Trên $[-1, 0]$ ta có $b = 0$, ma trận Gram bằng $0$, và $x$ không bao giờ thay đổi.
3. Chiều ngược lại cần dữ liệu giải tích. Một hàm giải tích có mọi đạo hàm bằng $0$ tại một điểm thì bằng $0$ gần điểm đó, còn $b$ khác $0$ với $t > 0$. Vậy $b$ không giải tích tại $0$.
:::

::: solution exr:ctrb-positive-control
Vì $u \ge 0$, $x_2$ không bao giờ giảm. Nếu $x(T) = 0$, thì $x_2 \le 0$ trên $[0, T]$, và $x_1(0) = -\int_0^T x_2 \ge 0$. Nếu $x_2(0) = 0$, thì $x_2 = 0$ trên cả đoạn, nên $x_1$ không đổi và $x(0) = 0$. Cho $x_2(0) = -c < 0$. Khi đó $x_2(t) \le -c + t$ và $x_2(t) \le 0$. Từ $0 = x_2(T) \le -c + T$ ta được $T \ge c$, nên $x_1(0) = \int_0^T (-x_2) \ge \int_0^c (c - t) \, dt = c^2/2$. Ngược lại, với $x_1(0) \ge c^2/2$, cho $u = 0$ trong thời gian $\tau = (x_1(0) - c^2/2)/c$ rồi $u = 1$ trong thời gian $c$. Nghiệm này kết thúc tại $0$. @thm:ctrb-bounded cần $U = [-1, 1]^m$; ở đây $0$ không là một điểm trong của $U$, và $u \mapsto -u$ không giữ nguyên $U$.
:::

::: solution exr:ctrb-polynomial-control
1. Cho $V_N$ là tập các điểm $\int_0^T e^{A(T-s)} B u(s) \, ds$ ứng với các điều khiển có các phần tử là đa thức bậc nhiều nhất là $N$. Các $V_N$ là không gian con và lớn dần theo $N$, nên chúng trở thành không đổi, bằng một không gian $V$ nào đó. Giả sử $V \ne \mathbb{R}^n$, và lấy $w \ne 0$ trực giao với $V$. Đặt $g(s) = B^{\mathsf T} e^{A^{\mathsf T}(T-s)} w$. Khi đó $\int_0^T g \cdot p \, ds = 0$ với mọi vectơ đa thức $p$. Theo @thm:weierstrass-approximation, có những $p_j$ như vậy với $p_j \to g$ đều trên $[0, T]$, nên $\int_0^T |g|^2 = \lim_j \int_0^T g \cdot p_j = 0$. Khi đó $w^{\mathsf T} W_T w = 0$, và $w = 0$ theo @thm:ctrb-kalman, mâu thuẫn. Vậy $V_N = \mathbb{R}^n$ với một $N$ nào đó, và nó chứa $x^1 - e^{AT} x^0$.
2. Ở đây $e^{A(2\pi - s)} b = (-\sin s, \cos s)^{\mathsf T}$. Với $p = 1$, $s$ và $s^2$, các điểm cuối $\big( -\int_0^{2\pi} p \sin s \, ds, \int_0^{2\pi} p \cos s \, ds \big)$ là $(0, 0)$, $(2\pi, 0)$ và $(4\pi^2, 4\pi)$. Bậc $1$ chỉ cho đường thẳng $x_2 = 0$, còn bậc $2$ cho cả mặt phẳng.
:::

::: solution exr:ctrb-lean-rank
Vì $(S^{-1} A S)(S^{-1} B) = S^{-1} A B$, ma trận mới là $[S^{-1} B, S^{-1} AB] = S^{-1} [B, AB]$, và một thừa số khả nghịch không làm thay đổi hạng. Lean với Mathlib chấp nhận chứng minh này.

```lean
import Mathlib

open Matrix

/-- After the change of coordinates `x = S z`, the pair `(A, B)` becomes `(S⁻¹ A S, S⁻¹ B)`.
The matrix `[B, AB]` of the new pair has the same rank as that of the old pair. -/
theorem rank_ctrb_two_coords {n m : ℕ} (A S : Matrix (Fin n) (Fin n) ℝ)
    (B : Matrix (Fin n) (Fin m) ℝ) (hS : IsUnit S.det) :
    (fromCols (S⁻¹ * B) ((S⁻¹ * A * S) * (S⁻¹ * B))).rank = (fromCols B (A * B)).rank := by
  have key : fromCols (S⁻¹ * B) ((S⁻¹ * A * S) * (S⁻¹ * B)) = S⁻¹ * fromCols B (A * B) := by
    rw [mul_fromCols]
    congr 1
    rw [Matrix.mul_assoc, Matrix.mul_assoc, ← Matrix.mul_assoc S, mul_nonsing_inv _ hS,
      Matrix.one_mul]
  rw [key]
  exact rank_mul_eq_right_of_isUnit_det _ _ (isUnit_nonsing_inv_det _ hS)
```
:::
