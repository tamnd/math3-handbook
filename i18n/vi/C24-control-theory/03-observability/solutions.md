---
title: Lời giải
source: content/C24-control-theory/03-observability/solutions.md
source_hash: "53a33b80"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:obsv-opening
1. Có, cả ba. Đầu ra cho $r_0 = y(0)$ và $r_0' = y'(0)$. Theo phương trình chuyển động thứ nhất, $y''(0) = 3 r_0 + 2 s_0'$, nên $s_0' = \tfrac12 (y''(0) - 3 y(0))$. Một đoạn ngắn của đầu ra là đủ.
2. $C = e_4^{\mathsf T}$, $CA = (0, -2, 0, 0)$, $CA^2 = (-6, 0, 0, -4)$ và $CA^3 = (0, 2, 0, 0)$. Các hàng này sinh ra không gian của $e_1$, $e_2$ và $e_4$, nên hạng là $3$. Trạm bỏ sót $s_0$.
3. $k = s_0' + 2 r_0 = 0.2$ và $r(t) = 0.4 - 0.3 \cos t$. Khi đó $s' = k - 2r = -0.6 + 0.6 \cos t$ và $s(t) = -0.6 t + 0.6 \sin t$. Góc trôi dần, nên vệ tinh không quay trở lại.
:::

::: answer chk:obsv-observability
1. $C e^{At} = (1, t)$, nên $M_2 = \int_0^2 \begin{bmatrix} 1 & t \\ t & t^2 \end{bmatrix} dt = \begin{bmatrix} 2 & 2 \\ 2 & 8/3 \end{bmatrix}$ và $\det M_2 = 16/3 - 4 = 4/3$.
2. Có. $CA = (0, 1)$, và các hàng $(1, 1)$ và $(0, 1)$ có định thức $1$, nên hạng là $2$.
3. $N(C, A) = \mathbb{R}^n$. Ở đây $\ker C = \mathbb{R}^n$ bất biến dưới $A$, nên theo @thm:obsv-kalman nó là không gian con bất biến lớn nhất trong $\ker C$.
:::

::: answer chk:obsv-duality
1. Trạm cho $C = e_1^{\mathsf T}$, và cặp đối ngẫu là $(A^{\mathsf T}, e_1)$. Theo @thm:obsv-duality, $\operatorname{rank} \mathcal{C}(A^{\mathsf T}, e_1) = \operatorname{rank} \mathcal{O}(e_1^{\mathsf T}, A) = 3$, nên cặp đối ngẫu không điều khiển được.
2. Đích là $d = (1, 1)$, và năng lượng là $d^{\mathsf T} W_1^{-1} d = 12 - 6 - 6 + 4 = 4$.
3. $\int_0^T |C e^{At} z|^2 \, dt = z^{\mathsf T} M_T z \ge \lambda_{\min} |z|^2$, với dấu bằng xảy ra tại một vectơ riêng của trị riêng nhỏ nhất $\lambda_{\min}$ của $M_T$. Vậy $c = 1/\lambda_{\min}(M_T)$.
:::

::: answer chk:obsv-detectability
1. Với $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$, $N = \operatorname{span} \{ e_2 \}$ và $A_N = 2$: cặp này không quan sát được và cũng không phát hiện được. Với $C = \begin{bmatrix} 0 & 1 \end{bmatrix}$, $N = \operatorname{span} \{ e_1 \}$ và $A_N = -1$: cặp này phát hiện được nhưng không quan sát được.
2. Tại $\lambda = 0$, ma trận có các hàng $(0, -1)$, $(0, 0)$ và $(0, 1)$, nên hạng của nó là $1$. Ở đây $N = \operatorname{span} \{ e_1 \}$ và $A_N = 0$, nên theo @thm:obsv-detectable cặp này không phát hiện được.
3. $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ và $C = 0$. Không có hàng nào khác dùng được với $A$ này: không gian con $N$ bất biến, $A$ không có vectơ riêng thực nào, nên $N$ là $0$ hoặc $\mathbb{R}^2$.
:::

::: answer chk:obsv-external
1. $G(s) = 1/(s + 1)$. Các vectơ $B$ và $AB = (-1, -3)$ sinh ra $\mathbb{R}^2$, nên $R = \mathbb{R}^2$, và $N = \operatorname{span} \{ e_2 \}$. Vậy $e_2$ sinh ra $V_1 = R \cap N$: tọa độ thứ hai tới được nhưng không thấy được.
2. $Ab = (1, -3)$ và $A^2 b = (-3, 7)$. Vậy $cb = 1$, $cAb = -2$ và $cA^2 b = 4$.
3. Chỉ với số chiều $0$. Mỗi tham số Markov bằng $0$, nên theo @eq:obsv-factor, $\mathcal{O}(C, A) \, \mathcal{C}(A, B) = H_{n,n} = 0$. Cả hai thừa số có hạng $n$, nên $n = 0$.
:::

::: answer chk:obsv-minimal
1. $TB = \tilde B$ cho $T = 3$. Khi đó $T A T^{-1} = 1$ và $C T^{-1} = 3/3 = 1$ cũng đúng.
2. $D = 1$, $d(s) = s^2 + 3s + 2$, $N_0 = 3$ và $N_1 = 2$. Vậy $A = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$, $B = e_2$ và $C = \begin{bmatrix} 3 & 2 \end{bmatrix}$. Cặp $(A, B)$ điều khiển được, và $CA = (-4, -3)$ cho $\det \mathcal{O}(C, A) = -9 + 8 = -1$. Vậy thể hiện này cực tiểu. Các tham số Markov của nó bắt đầu bằng $2, -3, 5, -9, 17$.
3. Chỉ có $T = I$. Hệ là một thể hiện cực tiểu thứ hai của chính $G$ của nó, và $T = I$ thỏa @eq:obsv-similar, nên phần 2 của @thm:obsv-minimal loại trừ mọi $T$ khác.
:::

::: answer chk:obsv-hankel
1. Mỗi hàng của $H_{r,s}$ là $3 \cdot 2^{i-1} (1, 2, 4, \dots)$, nên $\rho = 1$. Lấy $A = 2$, $B = 1$ và $C = 3$.
2. $H_{r,s}$ chỉ có phần tử $1$ ở góc trên bên trái, nên $\rho = 1$. Lấy $A = 0$, $B = 1$ và $C = 1$. Khi đó $G(s) = 1/s$.
3. Với $r \le r'$ và $s \le s'$, ma trận $H_{r,s}$ là góc trên bên trái của $H_{r',s'}$. Một phần của một ma trận có hạng không quá hạng của ma trận đó.
:::

::: answer chk:obsv-sampling
1. Có. Với $h = \pi/2$, $y(0) = x_1^0$ và $y(\pi/2) = x_2^0$, và định thức là $\sin(\pi/2) = 1$. Vậy $x^0 = (y(0), y(\pi/2))$.
2. Ở đây $x_1(t) = x_1^0 \cos 2t + \tfrac12 x_2^0 \sin 2t$. Các hàng $C$ và $C e^{Ah}$ cho định thức $\tfrac12 \sin 2h$. Vậy cặp sau khi lấy mẫu quan sát được khi và chỉ khi $h$ không là một bội của $\pi/2$.
3. Có. Ở đây $n = 1$ và $g(x) = x + x^2$, và riêng $Dg(0) = 1 \ne 0$ đã cho một đạo hàm độc lập tuyến tính.
:::

## Bài tập

::: solution exr:obsv-three-pairs
1. $CA = (0, 0)$, nên hạng là $1$ và $N = \operatorname{span} \{ e_1 \}$. Cặp này không quan sát được.
2. $CA = (1, 2)$, và các hàng $(1, 1)$ và $(1, 2)$ có định thức $1$. Cặp này quan sát được và $N = 0$.
3. $CA = (-1, 0)$, và các hàng $(0, 1)$ và $(-1, 0)$ có định thức $1$. Cặp này quan sát được và $N = 0$.
:::

::: solution exr:obsv-mass-spring
Với $x_1 = x$ và $x_2 = x'$,
$$ A = \begin{bmatrix} 0 & 1 \\ -k/m & -c/m \end{bmatrix} , \qquad B = \begin{bmatrix} 0 \\ 1/m \end{bmatrix} , \qquad C = \begin{bmatrix} 1 & 0 \end{bmatrix} , $$
và $D = 0$. Cặp này quan sát được, vì $\mathcal{O}(C, A) = I$. Ở đây $\det(sI - A) = s^2 + (c/m) s + k/m$ và $(sI - A)^{-1} B = (1, s)^{\mathsf T} / (m s^2 + c s + k)$. Vậy $G(s) = 1/(m s^2 + c s + k)$.
:::

::: solution exr:obsv-tanks
Các hàng của $A$ là $(-1, 0, 0)$, $(1, -1, 0)$ và $(0, 1, -1)$.

- $y = x_3$: các hàng $e_3^{\mathsf T}$, $(0, 1, -1)$ và $(1, -2, 1)$ có định thức $-1$. Chỉ đầu ra này cho một cặp quan sát được.
- $y = x_2$: các hàng $e_2^{\mathsf T}$, $(1, -1, 0)$ và $(-2, 1, 0)$ có hạng $2$, và $N = \operatorname{span} \{ e_3 \}$. Bể cuối không tác động lên hai bể đầu.
- $y = x_1$: các hàng là $e_1^{\mathsf T}$, $-e_1^{\mathsf T}$ và $e_1^{\mathsf T}$, và $N = \operatorname{span} \{ e_2, e_3 \}$.
:::

::: solution exr:obsv-diagonal-parts
$A^k B = ((-1)^k, (-2)^k, 0, 0)^{\mathsf T}$, nên $R = \operatorname{span} \{ e_1, e_2 \}$. $C A^k = ((-1)^k, 0, (-3)^k, 0)$, và các hàng với $k = 0, 1$ đã sinh ra không gian của $e_1$ và $e_3$, nên $N = \operatorname{span} \{ e_2, e_4 \}$. Khi đó $V_1 = R \cap N = \operatorname{span} \{ e_2 \}$, và ta có thể lấy $V_2 = \operatorname{span} \{ e_1 \}$, $V_3 = \operatorname{span} \{ e_4 \}$ và $V_4 = \operatorname{span} \{ e_3 \}$, vì $R + N = \operatorname{span} \{ e_1, e_2, e_4 \}$. Với $S = [e_2, e_1, e_4, e_3]$,
$$ S^{-1} A S = \operatorname{diag}(-2, -1, -4, -3) , \qquad S^{-1} B = (1, 1, 0, 0)^{\mathsf T} , \qquad CS = \begin{bmatrix} 0 & 1 & 0 & 1 \end{bmatrix} . $$
Phần tới được và thấy được là $A_{22} = -1$, $B_2 = 1$, $C_2 = 1$. Vậy $G(s) = 1/(s + 1)$, và các tham số Markov là $(-1)^{k-1}$.
:::

::: solution exr:obsv-discrete-duality
Từ $x_0 = 0$ ta được $x_n = \sum_{k=0}^{n-1} A^{n-1-k} B u_k$. Vậy các trạng thái tới được trong $n$ bước tạo thành $\operatorname{im} \mathcal{C}(A, B)$, và mỗi trạng thái đều tới được khi và chỉ khi $\operatorname{rank} \mathcal{C}(A, B) = n$. Các đầu ra $y_0, \dots, y_{n-1}$ tạo thành vectơ $\mathcal{O}(B^{\mathsf T}, A^{\mathsf T}) \, p = \mathcal{C}(A, B)^{\mathsf T} p$. Chúng xác định $p$ khi và chỉ khi ma trận này có hạt nhân $0$, tức là có hạng $n$. Một ma trận và chuyển vị của nó có cùng hạng.
:::

::: solution exr:obsv-invariant-direct
Cho $z \in N$ và cố định $T > 0$. Theo @eq:obsv-kernels, hàm $\phi(t) = C e^{At} z$ bằng $0$ trên $[0, T]$. Theo @prop:lsys-exp-derivative, đạo hàm của nó là $C A e^{At} z = C e^{At} (Az)$, vì $A$ giao hoán với $e^{At}$. Đạo hàm của hàm bằng $0$ là $0$ trên $(0, T)$, và do tính liên tục cũng bằng $0$ tại $0$ và $T$. Vậy $C e^{At} (Az) = 0$ trên $[0, T]$, và $Az \in N$ theo @eq:obsv-kernels.
:::

::: solution exr:obsv-known-control
Ở đây $e^{At} = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$ và $C e^{A(t-s)} B = t - s$. Tác động đã biết của điều khiển là $\int_0^t (t - s) \, ds = t^2/2$, nên $z(t) = 1 + 2t$. Như trong @ex:obsv-car,
$$ M_1 = \begin{bmatrix} 1 & 1/2 \\ 1/2 & 1/3 \end{bmatrix} , \qquad M_1^{-1} = \begin{bmatrix} 4 & -6 \\ -6 & 12 \end{bmatrix} . $$
Vì $e^{A^{\mathsf T} t} C^{\mathsf T} = (1, t)^{\mathsf T}$, tích phân trong @eq:obsv-recover là $\int_0^1 (1, t)^{\mathsf T} (1 + 2t) \, dt = (2, 7/6)^{\mathsf T}$. Vậy $x^0 = M_1^{-1} (2, 7/6)^{\mathsf T} = (1, 2)^{\mathsf T}$. Kiểm tra: $C e^{At} x^0 = 1 + 2t = z(t)$.
:::

::: solution exr:obsv-output-injection
Cho $N = N(C, A)$ và $w \in N$. Khi đó $Cw = 0$, nên $(A + LC) w = Aw$, và $Aw \in N$ theo @thm:obsv-kalman. Vậy $N$ bất biến dưới $A + LC$, và nó nằm trong $\ker C$. Theo @thm:obsv-kalman cho cặp $(C, A + LC)$, $N \subseteq N(C, A + LC)$. Cặp $(C, A)$ nhận được từ $(C, A + LC)$ khi thay $L$ bởi $-L$. Vậy cùng lập luận đó cho bao hàm thức còn lại.
:::

::: solution exr:obsv-double-integrator-forms
Với hệ thứ nhất, $A e_2 = e_1$ và $e_1^{\mathsf T} A = e_2^{\mathsf T}$, nên $\mathcal{C} = [e_2, e_1]$ và $\mathcal{O}$ có các hàng $e_1^{\mathsf T}$ và $e_2^{\mathsf T}$. Với hệ thứ hai, $\tilde A e_1 = e_2$ và $e_2^{\mathsf T} \tilde A = e_1^{\mathsf T}$, nên $\tilde{\mathcal{C}} = [e_1, e_2]$ và $\tilde{\mathcal{O}}$ có các hàng $e_2^{\mathsf T}$ và $e_1^{\mathsf T}$. Cả bốn ma trận có hạng $2$, nên theo @thm:obsv-minimal cả hai hệ đều cực tiểu. Cả hai có các tham số Markov $0, 1, 0, 0, \dots$. Từ $\tilde{\mathcal{O}} = \mathcal{O} T^{-1}$ ta được $T = \tilde{\mathcal{O}}^{-1} \mathcal{O} = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Nó đổi chỗ hai tọa độ, và nó thỏa @eq:obsv-similar.
:::

::: solution exr:obsv-noisy-ho-kalman
Tính bằng numpy. Các giá trị kỳ dị của $H_{9,9}$ bắt đầu bằng $4.571$, $0.6308$, $0.2962$ và $0.00235$, và năm giá trị còn lại nằm giữa $0.00013$ và $0.0015$. Với $\rho = 3$, các trị riêng của $A$ là $-0.60165$, $0.50175$ và $0.79991$. Các số $C A^{k-1} B$ khác các $h_k$ chính xác không quá $6.6 \cdot 10^{-4}$ với $k = 1, \dots, 19$. Với $\rho = 4$, trị riêng $-0.6$ tách thành cặp $-0.5685 \pm 0.0206 i$, và hai trị riêng còn lại là $0.5059$ và $0.7996$. Sai số lớn nhất tăng lên $1.2 \cdot 10^{-3}$. Chiều thứ tư mô hình hóa nhiễu đo chứ không mô hình hóa hệ.
:::

::: solution exr:obsv-detectable-pair
Các hàng $C$ và $CA = (-c_1, 2 c_2)$ có định thức $3 c_1 c_2$, nên cặp này quan sát được khi và chỉ khi $c_1 c_2 \ne 0$. Trị riêng duy nhất có $\operatorname{Re} \lambda \ge 0$ là $2$. Tại $\lambda = 2$, ma trận của @thm:obsv-detectable có các hàng $(3, 0)$, $(0, 0)$ và $(c_1, c_2)$, và có hạng $2$ khi và chỉ khi $c_2 \ne 0$. Vậy cặp này phát hiện được khi và chỉ khi $c_2 \ne 0$: đầu ra phải thấy được mode không ổn định.
:::

::: solution exr:obsv-four-entries
Cho $\mathbf{1} = (1, 1)^{\mathsf T}$. Khi đó $G(s) = \mathbf{1} \mathbf{1}^{\mathsf T} / (s + 1)$. Một thể hiện có số chiều $0$ cho $G = D$ là hằng, nên số chiều nhỏ nhất ít nhất là $1$. Hệ $A = -1$, $B = \mathbf{1}^{\mathsf T}$, $C = \mathbf{1}$, $D = 0$ cho $C (s + 1)^{-1} B = G(s)$, nên số chiều nhỏ nhất là $1$. Phù hợp với @thm:obsv-ho-kalman, $h_k = (-1)^{k-1} \mathbf{1} \mathbf{1}^{\mathsf T}$, và mỗi $H_{K,K}$ có hạng $1$.
:::

::: solution exr:obsv-two-output-samples
Cho $c = \cos h$ và $\sigma = \sin h$. Khi đó $x_1(h) = c x_1^0 + \sigma x_2^0$ và $x_3(h) = c x_3^0 + \sigma x_4^0$. Hai mẫu cho bốn hàng $e_1^{\mathsf T}$, $e_3^{\mathsf T}$, $(c, \sigma, 0, 0)$ và $(0, 0, c, \sigma)$. Định thức của chúng là $\pm \sigma^2$, khác $0$ khi $h$ không là một bội của $\pi$. Khi đó bốn số này xác định $x^0$. Tổng quát, $k$ mẫu cho $kp$ số phụ thuộc tuyến tính vào $x^0 \in \mathbb{R}^n$. Một ánh xạ tuyến tính từ $\mathbb{R}^n$ vào $\mathbb{R}^{kp}$ chỉ có thể là đơn ánh nếu $kp \ge n$.
:::

::: solution exr:obsv-square
Cho $z \in N(C, A)$. Khi đó $C A^k z = 0$ với $k = 0, \dots, n - 1$, và theo @thm:obsv-kalman với mỗi $k \ge 0$, vì $N(C, A)$ bất biến dưới $A$. Đặc biệt $C (A^2)^k z = C A^{2k} z = 0$ với mỗi $k$, nên $z \in N(C, A^2)$. Vậy $N(C, A) \subseteq N(C, A^2)$, và không gian thứ hai bằng $0$ khi $(C, A^2)$ quan sát được. Chiều ngược lại không đúng. Lấy $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ và $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$. Khi đó $CA = (0, 1)$, nên $(C, A)$ quan sát được. Nhưng $A^2 = -I$, và các hàng $C$ và $-C$ có hạng $1$.
:::

::: solution exr:obsv-cube
Ở đây $f = 0$ và $g(x) = x^3$. Vậy $L_f g = Dg \cdot f = 0$, và $L_f^k g = 0$ với mỗi $k \ge 1$. Tại $x^0 = 0$ cũng có $Dg(0) = 0$. Mọi đạo hàm $D(L_f^k g)(0)$ đều triệt tiêu, và không đạo hàm nào trong số đó độc lập tuyến tính, nên giả thiết không thỏa mãn. Nhưng điểm xuất phát $a$ cho đầu ra hằng $y(t) = a^3$. Vì $t \mapsto t^3$ tăng ngặt, $a \ne b$ kéo theo $a^3 \ne b^3$, và các điểm xuất phát khác nhau cho các đầu ra khác nhau.
:::

::: solution exr:obsv-harmonic
Cho $v \in \mathbb{R}^r$ và $q(t) = \sum_{i=1}^r v_i t^{i-1}$. Theo gợi ý,
$$ v^{\mathsf T} H_{r,r} v = \sum_{i,j=1}^r \frac{v_i v_j}{i + j - 1} = \int_0^1 q(t)^2 \, dt . $$
Giá trị này dương trừ khi $q = 0$, tức là trừ khi $v = 0$. Vậy $H_{r,r}$ xác định dương và có hạng $r$. Nếu một hệ có số chiều $n$ là thể hiện của dãy, thì $H_{r,r} = \mathcal{O}_r \mathcal{C}_r$ như trong @eq:obsv-factor sẽ có hạng không quá $n$ với mỗi $r$. Cách chọn $r = n + 1$ cho một mâu thuẫn.
:::

::: solution exr:obsv-lean-kernel
Với một ma trận cỡ $2 \times 2$, $A^2 = (\operatorname{tr} A) A - (\det A) I$, theo định lý Cayley-Hamilton. Vậy $CA(Av) = C A^2 v = (\operatorname{tr} A) \, CAv - (\det A) \, Cv = 0$. Nếu $v$ nằm trong hạt nhân, thì $C(Av) = CAv = 0$ và $CA(Av) = 0$, nên $Av$ nằm trong hạt nhân. Lean với Mathlib chấp nhận chứng minh này.

```lean
import Mathlib

open Matrix

/-- If `C v = 0` and `C (A v) = 0` for a real `2 × 2` matrix `A`,
then also `C (A (A v)) = 0`. -/
theorem obsv_kernel_two {p : Type*} (A : Matrix (Fin 2) (Fin 2) ℝ)
    (C : Matrix p (Fin 2) ℝ) (v : Fin 2 → ℝ) (h0 : C *ᵥ v = 0)
    (h1 : C *ᵥ (A *ᵥ v) = 0) : C *ᵥ (A *ᵥ (A *ᵥ v)) = 0 := by
  have hA : A * A = A.trace • A - A.det • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace_fin_two, Matrix.det_fin_two] <;>
      ring
  have h2 : A *ᵥ (A *ᵥ v) = A.trace • (A *ᵥ v) - A.det • v := by
    rw [Matrix.mulVec_mulVec, hA, Matrix.sub_mulVec, Matrix.smul_mulVec,
      Matrix.smul_mulVec, Matrix.one_mulVec]
  rw [h2, Matrix.mulVec_sub, Matrix.mulVec_smul, Matrix.mulVec_smul, h0, h1]
  simp
```
:::
