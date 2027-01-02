---
title: Lời giải
source: content/C23-mathematical-biology/04-sir-model/solutions.md
source_hash: "72a1d987"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sirm-opening
1. Tại đỉnh $i' = \gamma i (R_0 s - 1) = 0$, nên $s = 1/3$.
2. Tốc độ $\beta s i$ có thừa số $i$. Từ ngày 0 đến ngày 20, $i \le 0.0017$. Từ ngày 40 đến ngày 60, $i$ nằm giữa $0.027$ và $0.147$, lớn hơn khoảng năm mươi lần.
3. Sau đỉnh, $s$ giảm từ $0.5$ xuống $0.20315$, tức là giảm $0.29685$. Quy mô cuối cùng là $0.79685$, nên khoảng $37$ phần trăm số ca lây nhiễm xảy ra sau đỉnh.
:::

::: answer chk:sirm-final-size
1. $i_{\max} = 1 - (1 + \ln 2.5)/2.5 = 0.2335$.
2. @thm:exu-blowup cần một tập compact mà nghiệm không thể rời khỏi. Tính dương không cho cận trên nào; $s + i \le 1$ cho cận trên đó.
3. $R_0 \sigma = 0.8 \le 1$, nên phần 2 áp dụng được: $s_\infty^n \to 0.4$, và trong giới hạn không có thêm ai bị nhiễm.
:::

::: answer chk:sirm-kermack-mckendrick
1. $A = \beta$ trên $[2, 5]$ và $A = 0$ ở những nơi khác, nên $R_0 = 3\beta$.
2. Tính bị chặn cho ánh xạ co với $\theta = 2 s_0 \lVert A \rVert_\infty + 1$, tính duy nhất và cận Lipschitz. Tính khả tích cho tính liên tục của $A * g$ và định lý hội tụ bị trội trong phần giới hạn, với $R_0 < \infty$.
3. $\Lambda_0 \ge 0$ liên tục. Nếu $\Lambda_0(t_0) > 0$, thì $\Lambda_0 > \Lambda_0(t_0)/2$ trên một khoảng quanh $t_0$, và tích phân dương.
:::

::: answer chk:sirm-growth-rate
1. $A(\tau) = \beta e^{-\gamma\tau}$, nên $g(\tau) = \gamma e^{-\gamma\tau}$ và $\int e^{-r\tau} g = \gamma/(r + \gamma)$. Khi đó $(\beta/\gamma) \gamma/(r + \gamma) = 1$ cho $r = \beta - \gamma$, tức là tốc độ của phép tuyến tính hóa.
2. $R_0 = (1 + 0.7/2)^2 = 1.8225$.
3. Hàm $\psi(r) = R_0 \int e^{-r\tau} g$ có $\psi(0) = R_0$, nên một nghiệm $r > 0$ cần $R_0 > 1$. Với $R_0 < 1$, một nghiệm nếu tồn tại thì âm, và có thể không có nghiệm nào.
:::

::: answer chk:sirm-endemic
1. $R_0 = 3/1.5 = 2$, $S^* = 1/2$ và $I^* = 0.5 \cdot 1/3 = 1/6$.
2. Các điểm xuất phát trong $D_+$ gần $(1, 0)$ dần tới $(S^*, I^*) \ne (1, 0)$. Ma trận Jacobi tại $(1, 0)$ là ma trận tam giác với các trị riêng $-\mu$ và $\beta - \gamma - \mu = (\gamma + \mu)(R_0 - 1) > 0$.
3. Điểm xuất phát $\boldsymbol\xi$ có thể có $S = 0$, nơi $V$ không được định nghĩa. Sau thời gian $1$, $S > 0$ và $I > 0$.
:::

::: answer chk:sirm-next-generation
1. $F = \begin{pmatrix} 0 & \beta \\ 0 & 0 \end{pmatrix}$, $V = \begin{pmatrix} \kappa & 0 \\ -\kappa & \gamma \end{pmatrix}$, $V^{-1} = \begin{pmatrix} 1/\kappa & 0 \\ 1/\gamma & 1/\gamma \end{pmatrix}$, nên $F V^{-1} = \begin{pmatrix} \beta/\gamma & \beta/\gamma \\ 0 & 0 \end{pmatrix}$ và $R_0 = \beta/\gamma$.
2. $R_{\mathrm{R}}$ tỉ lệ với $n$ và bằng $1$ tại $n/N = 0.569$. Vậy tại $n/N = 1$, $\rho(K) = (1/0.569)^{1/2} = 1.326$, tức là $1.325$ sai khác do làm tròn $0.569$.
3. Trong $\varepsilon = \min_i u_i/w_i > 0$. Nếu chỉ có $u \ge 0$, $\varepsilon$ có thể bằng $0$, và $M w \ge w$ không cho $\rho(M) > 1$.
:::

::: answer chk:sirm-groups
1. Các trị riêng là $\pm k$, nên $\rho(K) = k$. Với $z_1 = z_2 = z$, cả hai phương trình đều là $z = 1 - e^{-k z}$. Với $k > 1$, đây là $z^*$ do tính duy nhất.
2. $1 - e^{-2.5704} = 0.92349$ và $1 - e^{-1.2852} = 0.72340$, và $0.92349 + 0.72340/2 = 1.2852 = \theta$.
3. Ở bước cuối của $G(t z^*)_i > t \varphi((K z^*)_i) = t z_i^*$.
:::

::: answer chk:sirm-heterogeneity
1. $p = (1 - 1/3)/0.9 = 0.741$.
2. $S = (1 + e^{-2\Lambda})/2$ và $R = 2.5 e^{-2\Lambda}$. Vậy $R = 1$ tại $e^{-2\Lambda} = 0.4$, nơi $S = 0.7$: sự tăng trưởng dừng khi $0.3$ đã bị nhiễm, không phải $0.6$.
3. Bước $\mathbb{E}[X e^{-Y\Lambda}] = \mathbb{E} X \, \mathbb{E} e^{-Y\Lambda}$ cần tính độc lập. Với $Y = X$, tích bằng $0$ và không cho gì.
:::

## Bài tập

::: solution exr:sirm-r0-time
$\gamma = 1/5 = 0.2$ mỗi ngày và $R_0 = 0.4/0.2 = 2$. Với $2.5$ ngày, $\gamma = 0.4$, và $\beta = 0.8$ mỗi ngày giữ $R_0 = 2$.
:::

::: solution exr:sirm-iterate
Đặt $\varphi(u) = 1 - e^{-R_0 u}$, một ánh xạ tăng từ $[0, 1]$ vào chính nó. Vì $z_1 = 0.69881 < z_0$, quy nạp cho $z_{k + 1} \le z_k$, và $z_0 \ge z$ cho $z_k \ge z$. Giới hạn là một điểm bất động $\ge z > 0$, nên nó là $z$.

| $k$ | 1 | 2 | 3 | 5 | 10 | 20 | 40 | 60 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $z_k$ | 0.69881 | 0.56767 | 0.49399 | 0.4153 | 0.34531 | 0.31785 | 0.31378 | 0.3137 |

Vậy $z = 0.314$. Tại $z$, $\varphi'(z) = R_0 e^{-R_0 z} = R_0 (1 - z) = 0.82$, nên mỗi bước làm sai số co lại theo thừa số khoảng $0.82$, và một chữ số cần khoảng $12$ bước.
:::

::: solution exr:sirm-efficacy
$e = 0.8$ và $p = 0.6/0.8 = 0.75$. Vì $p \le 1$, không độ bao phủ nào là đủ khi $1 - 1/R_0 > 0.8$, tức là $R_0 > 5$.
:::

::: solution exr:sirm-two-groups-ngm
$K = \begin{pmatrix} 2 & 0.5 \\ 0.5 & 1 \end{pmatrix}$. Phần tử $K_{12} = 0.5$ là số trung bình những người của nhóm 1 mà một người đang nhiễm của nhóm 2 lây nhiễm. Vết là $3$ và định thức là $1.75$, nên $\rho(K) = (3 + \sqrt 2)/2 = 2.207$.
:::

::: solution exr:sirm-large-r0
Cho $R_0 \ge 2$. Theo @thm:sirm-final-size, $R_0 s_\infty < 1$, nên $z > 1/2$ và $s_\infty = e^{-R_0 z} < e^{-R_0/2}$. Khi đó $R_0 s_\infty < R_0 e^{-R_0/2} \to 0$, và $s_\infty e^{R_0} = e^{R_0 (1 - z)} = e^{R_0 s_\infty} \to 1$. Với $R_0 = 3, 5, 8, 12$, tỉ số là $1.195$, $1.036$, $1.0027$ và $1.00007$.
:::

::: solution exr:sirm-near-one
Đặt $R = 1 + \varepsilon$ và $h(u) = e^{-R u} - 1 + u$. Theo chứng minh của @prop:sirm-final-equation, $h < 0$ trên $(0, z)$ và $h > 0$ sau $z$. Với một $\delta \in (0, 1)$ cố định, $h(\delta) \to e^{-\delta} - 1 + \delta > 0$, nên $z < \delta$ với $\varepsilon$ nhỏ, và $z \to 0$. Cận trên của $e^{-Rz}$ cho $1 - z \le 1 - Rz + R^2 z^2/2$, nên $z \ge 2\varepsilon/R^2$. Cận dưới cho $\varepsilon z \ge R^2 z^2 (1 - Rz/3)/2$, nên $z \le 2\varepsilon / (R^2 (1 - Rz/3))$. Cả hai cận chia cho $2\varepsilon$ đều dần tới $1$. Về số, $z/(2\varepsilon) = 0.881$, $0.987$, $0.9987$ với $\varepsilon = 0.1$, $0.01$, $0.001$.
:::

::: solution exr:sirm-seir
$(s + e + i)' = -\gamma i$ và $(\ln s)' = -\beta i$. Vậy $\ln s - R_0 (s + e + i)$ có đạo hàm $-\beta i + R_0 \gamma i = 0$. Các giá trị của nó tại $t = 0$ và khi $t \to \infty$ cho khẳng định.
:::

::: solution exr:sirm-latent
1. Một ca lây nhiễm tại thời điểm $0$ ở giai đoạn tiềm ẩn cho tới $U$, với mật độ $\kappa e^{-\kappa u}$, và vẫn còn khả năng lây nhiễm tại $\tau > U$ với xác suất $e^{-\gamma(\tau - U)}$. Điều này cho $A$. Đây là một tích chập, nên $\int e^{-r\tau} A = \beta \frac{\kappa}{r + \kappa} \frac{1}{r + \gamma}$. Với $R_0 = \int A = \beta/\gamma$, @eq:sirm-wallinga cho $R_0 = (1 + r/\kappa)(1 + r/\gamma)$.
2. Ma trận $\begin{pmatrix} -\kappa & \beta \\ \kappa & -\gamma \end{pmatrix}$ có các trị riêng thỏa mãn $(\mu + \kappa)(\mu + \gamma) = \beta\kappa$. Theo phần 1, $r$ là nghiệm của phương trình này.
3. $R_0 = 1.3 \cdot 1.4 = 1.82$. Mô hình SIR cho $1 + 0.7 = 1.7$.
:::

::: solution exr:sirm-mosquito
1. Với $c = b p n/N$, $V_2^{-1} = \frac{1}{a m} \begin{pmatrix} m & 0 \\ c & a \end{pmatrix} \ge 0$, và $K_2 = \begin{pmatrix} b p' c/(a m) & b p'/m \\ 0 & 0 \end{pmatrix}$.
2. $\rho(K_2) = b p' c/(a m) = R_{\mathrm{R}}$, và $K^2 = R_{\mathrm{R}} I$ cho $\rho(K)^2 = R_{\mathrm{R}}$.
3. $R_{\mathrm{R}} = 1.756$ tỉ lệ với $n$, nên $1 - 1/1.756 = 43$ phần trăm số muỗi phải mất đi.
:::

::: solution exr:sirm-lockdown
Một chương trình dùng phương pháp Runge-Kutta với bước $0.05$ ngày cho các số sau.

1. Không có biện pháp, $z = 0.7968$. Từ ngày $0$, $z = 0.7967$: biện pháp chỉ làm dịch bệnh đến muộn hơn. Từ ngày $40$, $z = 0.758$.
2. Ngày bắt đầu tốt nhất là khoảng ngày $58.5$, với $z = 0.625$, vài ngày trước đỉnh vào ngày $63.5$.
3. Với $\beta = 0$, ngày bắt đầu tốt nhất là ngày $63.5$, với $z = 0.544$. Trong thời gian áp dụng biện pháp, những người đang ốm hồi phục, và biện pháp kết thúc với $s$ gần $1/R_0 = 0.5$ và ít người đang ốm, nên sự vượt ngưỡng nhỏ. Theo @thm:sirm-final-size, $R_0 s_\infty < 1$ với mọi điểm xuất phát có $i > 0$, nên không biện pháp nào như vậy đưa $z$ xuống dưới $1 - 1/R_0 = 0.5$.
:::

::: solution exr:sirm-sis
Với $\rho = \beta - \gamma$, phương trình là $i' = \rho i - \beta i^2$, và nghiệm của nó là
$$ i(t) = \frac{\rho \, i_0 e^{\rho t}}{\rho + \beta i_0 (e^{\rho t} - 1)} \quad (\rho \ne 0) , \qquad i(t) = \frac{i_0}{1 + \beta i_0 t} \quad (\rho = 0) . $$
Với $\rho > 0$, giới hạn là $\rho/\beta = 1 - 1/R_0$. Với $\rho \le 0$, giới hạn là $0$.
:::

::: solution exr:sirm-ngm-general
1. $P + \varepsilon E > 0$ bất khả quy, nên nó có $x_\varepsilon > 0$ với tổng các phần tử bằng $1$ và $(P + \varepsilon E) x_\varepsilon = \rho(P + \varepsilon E) x_\varepsilon$. Một dãy $\varepsilon_k \to 0$ cho $x_{\varepsilon_k} \to x \ge 0$ với tổng các phần tử bằng $1$. Bán kính phổ liên tục, nên $P x = \rho(P) x$.
2. Với $B + cI \ge 0$, $e^{tB} = e^{-ct} e^{t(B + cI)} \ge 0$. Vì $s(B) < 0$, $\lvert e^{tB} x \rvert \le C e^{-\nu t} \lvert x \rvert$, như trong bước 3 của chứng minh @thm:sirm-next-generation. Vậy tích phân hội tụ, và cho $T \to \infty$ trong $B \int_0^T e^{tB} \, dt = e^{TB} - I$ ta được $B \int_0^\infty e^{tB} \, dt = -I$.
3. $M = V^{-1} F \ge 0$ có $\rho(M) = \rho(K) < 1$, nên $(I - M)^{-1} = \sum_k M^k \ge 0$ và $(V - F)^{-1} \ge 0$. Lấy $x \ge 0$, $x \ne 0$, từ phần 1 với $(A + cI) x = \rho(A + cI) x$. Như trong bước 1 của chứng minh @thm:sirm-next-generation, $\lambda = s(A) = \rho(A + cI) - c$ và $A x = \lambda x$. Khi đó $x = -\lambda (V - F)^{-1} x$, trong đó $(V - F)^{-1} x \ge 0$ khác $0$. Vậy $\lambda < 0$.
4. Phần 2 cho $(V - F)^{-1} \ge 0$. Lấy $x \ge 0$, $x \ne 0$, với $K x = \rho x$, và $u = V^{-1} x \ge 0$, $u \ne 0$. Khi đó $F u = \rho V u$, nên $(V - F) u = (1 - \rho) x$ và $u = (1 - \rho)(V - F)^{-1} x$. Nếu $\rho \ge 1$, vế phải $\le 0$, nên $u = 0$, điều này sai. Vậy $\rho < 1$.
5. Phần 3 với $F = 0$ cho $s(-V) < 0$. Vậy $s(-V - \delta I) < 0$, và phần 2 cho $(V + \delta I)^{-1} \ge 0$ với $\delta > 0$. Khi $\delta \to 0$, $\rho(F (V + \delta I)^{-1}) \to \rho(K) > 1$. Với $\delta$ nhỏ, phần 4 cho $V + \delta I$ cho $s(A) - \delta = s(A - \delta I) \ge 0$, nên $s(A) > 0$.
:::

::: solution exr:sirm-activity
1. Một người dễ nhiễm của nhóm $i$ gặp những người đang nhiễm của nhóm $j$ với tốc độ $c a_i \pi_j a_j i_j$, và mỗi lần gặp truyền bệnh với xác suất $q$. Vậy $\beta_{ij} = \beta a_i a_j \pi_j$ và $K = (\beta/\gamma) a b^{\mathsf T}$ với $b_j = \pi_j a_j$. Ma trận này có hạng $1$ và các phần tử dương, nên $\rho(K) = (\beta/\gamma) b^{\mathsf T} a = (\beta/\gamma) \sum_j \pi_j a_j^2 = (\beta/\gamma) \, \mathbb{E} X^2$.
2. $(K z)_i = a_i \theta$, nên $z = G(z)$ là $z_i = 1 - e^{-a_i \theta}$, và định nghĩa của $\theta$ trở thành một phương trình cho $\theta$.
3. $\mathbb{E} X^2 = (1/4 + 9/4)/2 = 1.25$, nên $R_0 = 1.25 \, \beta/\gamma$.
:::

::: solution exr:sirm-two-group-bounds
Đặt $c = z(r_{\max})$. Vì $r_{\max} \ge \rho(K) > 1$, $c > 0$, và $G(c \mathbf 1)_i = 1 - e^{-(K \mathbf 1)_i c} \le 1 - e^{-r_{\max} c} = c$. Vậy $c \mathbf 1$ là một nghiệm trên $\ne 0$, và phần 3 của @thm:sirm-final-groups cho $z^* \le c \mathbf 1$. Nếu $r_{\min} \le 1$, thì $z(r_{\min}) = 0$. Nếu không, $c' = z(r_{\min}) > 0$ có $G(c' \mathbf 1) \ge c' \mathbf 1$. Các phần tử lặp của $G$ từ $c' \mathbf 1$ tăng tới một nghiệm $\ge c' \mathbf 1$, và nghiệm đó là $z^*$. Trong @ex:sirm-two-groups, các tổng hàng là $3$ và $1.5$, và $0.5828 \le 0.7234 < 0.9235 \le 0.9405$.
:::

::: solution exr:sirm-measles-period
1. Tại $(S^*, I^*)$, một người dễ nhiễm bị nhiễm với tốc độ $\beta I^* = \mu(R_0 - 1) = 1/L$.
2. $\mu(\gamma + \mu)(R_0 - 1) = 1/(L D)$, nên $T_0 = 2\pi\sqrt{L D}$.
3. $\mu = 1/75$ mỗi năm và $R_0 - 1 = 15$ cho $L = 5$ năm. Với $D = 1/(\gamma + \mu) = 6.998$ ngày, $L D = 0.09587$ tính theo năm bình phương, và $T_0 = 2\pi \sqrt{0.09587} = 1.945$ năm.
:::

::: solution exr:sirm-bbt
1. Sau dịch bệnh thứ nhất, nhóm $i$ có tỉ phần dễ nhiễm $1 - z_i$. Vậy hệ tuyến tính cho một mầm lây nhiễm mới là $i_i' = (1 - z_i) \sum_j \beta_{ij} i_j - \gamma i_i$, với ma trận $\operatorname{diag}(1 - z) K = (\beta/\gamma) ((1 - z) \circ a) \, b^{\mathsf T}$, trong đó $\circ$ nhân theo từng phần tử. Ma trận này có hạng $1$, và bán kính phổ của nó là $(\beta/\gamma) \sum_i \pi_i a_i^2 (1 - z_i)$. Theo @thm:sirm-next-generation, một dịch bệnh thứ hai có thể tăng khi và chỉ khi số này $> 1$.
2. Theo @exr:sirm-activity, $z_i = 1 - e^{-a_i \theta}$. Với $\alpha' > \alpha$, ánh xạ $G$ của $\alpha' K$ biến $z^*(\alpha)$ thành một vectơ $\ge z^*(\alpha)$, và các phần tử lặp của nó tăng tới $z^*(\alpha')$. Vậy $z^*$ tăng theo $\alpha$, bán kính phổ giảm, và do tính liên tục, $\alpha$ nhỏ nhất không có dịch bệnh thứ hai cho bán kính $1$. Với $\beta/\gamma = R_0/\mathbb{E} X^2 = 2$, điều này là $\frac14 y + \frac94 y^3 = 1$, tức là $y + 9y^3 = 4$, và $h_D = \frac12 (z_1 + z_2) = 1 - \frac12 (y + y^3)$.
3. $y = 0.71468$, $\theta = 0.6718$, $z = (0.2853, 0.6350)$ và $h_D = 0.460$. Khi đó $\alpha = \theta / (2 \sum_j \pi_j a_j z_j) = 0.613$. Vậy $h_D$ là $46$ phần trăm, so với $60$ phần trăm cho những người như nhau, và gần với $46.3$ của ba mức hoạt động của Britton, Ball và Trapman.
:::

::: solution exr:sirm-lean
Cho $0 < a < b$ là hai nghiệm. Khi đó $-R a$ là điểm nằm giữa $0$ và $-R b$ với các trọng số $1 - a/b$ và $a/b$. Tính lồi ngặt của $\exp$ cho $e^{-R a} < (1 - a/b) + (a/b) e^{-R b} = (1 - a/b) + (a/b)(1 - b) = 1 - a$, trái với $e^{-R a} = 1 - a$. Chỉ cần dùng $R > 0$. Tệp đã được kiểm tra với Mathlib; nó chỉ dùng các tiên đề `propext`, `Classical.choice` và `Quot.sound`.

```lean
import Mathlib

open Real

theorem final_size_lt_false {R a b : ℝ} (hR : 0 < R) (ha : 0 < a) (hab : a < b)
    (hfa : 1 - a = exp (-R * a)) (hfb : 1 - b = exp (-R * b)) : False := by
  have hb : 0 < b := ha.trans hab
  have hb0 : b ≠ 0 := hb.ne'
  have hne : (0 : ℝ) ≠ -R * b := by
    have : 0 < R * b := mul_pos hR hb
    linarith
  have hβ : 0 < a / b := div_pos ha hb
  have hβ1 : a / b < 1 := (div_lt_one hb).mpr hab
  have hα : 0 < 1 - a / b := by linarith
  have hab' : a / b * b = a := div_mul_cancel₀ a hb0
  have h1 : a / b * (-R * b) = -R * a := by
    calc a / b * (-R * b) = -R * (a / b * b) := by ring
      _ = -R * a := by rw [hab']
  have key := strictConvexOn_exp.2 (Set.mem_univ (0 : ℝ)) (Set.mem_univ (-R * b))
    hne hα hβ (by ring)
  simp only [smul_eq_mul] at key
  rw [mul_zero, zero_add, h1, exp_zero, ← hfa, ← hfb] at key
  have h2 : (1 - a / b) * 1 + a / b * (1 - b) = 1 - a := by
    calc (1 - a / b) * 1 + a / b * (1 - b) = 1 - a / b * b := by ring
      _ = 1 - a := by rw [hab']
  linarith

theorem final_size_unique {R a b : ℝ} (hR : 1 < R) (ha : 0 < a) (hb : 0 < b)
    (hfa : 1 - a = exp (-R * a)) (hfb : 1 - b = exp (-R * b)) : a = b := by
  have hR0 : 0 < R := by linarith
  rcases lt_trichotomy a b with h | h | h
  · exact (final_size_lt_false hR0 ha h hfa hfb).elim
  · exact h
  · exact (final_size_lt_false hR0 hb h hfb hfa).elim
```
:::
