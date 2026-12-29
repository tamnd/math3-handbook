---
title: "Lời giải"
source: content/D9-boolean-functions/09-invariance-principle/solutions.md
source_hash: "dad74d6f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gsip-space

1. Với $f(z) = z_1$, ta có $U_\rho f(z) = \mathbb{E}[\rho z_1 + s W_1] = \rho z_1$. Với $f(z) = \lvert z \rvert^2$, mỗi tọa độ cho $\mathbb{E}[(\rho z_i + s W_i)^2] = \rho^2 z_i^2 + s^2$. Vậy $U_\rho f(z) = \rho^2 \lvert z \rvert^2 + n (1 - \rho^2)$.
2. Với $\rho = \pm 1$, ta có $s = 0$ và $U_\rho f(z) = f(\pm z)$. Biểu thức này không xác định tại mọi $z$ đối với một lớp trong $L^1(\gamma_n)$, và nó không trơn với $f = \mathbf{1}\{z_1 \le 0\}$. Chứng minh cũng cần $s > 0$ để $\rho z + s W$ có mật độ.
3. Ta có $\mathbb{E}[(G - G')^2] = 1 - 2 \rho + 1 = 2 - 2 \rho$.
:::

::: answer chk:gsip-hermite

1. Ta có $z_1 z_2 = h_1(z_1) h_1(z_2) = h_{(1, 1)}$. Vì $z^2 = 1 + \sqrt{2} \, h_2(z)$, ta có $z_1^2 z_2 = \sqrt{2} \, h_{(2, 1)} + h_{(0, 1)}$.
2. Ta có $U_\rho (z^2) = U_\rho (h_0 + \sqrt{2} \, h_2) = 1 + \rho^2 (z^2 - 1) = \rho^2 z^2 + 1 - \rho^2$. Đây là trường hợp $n = 1$ của câu trả lời thứ hai trong @chk:gsip-space.
3. Các hệ số là $c_{\{1, 2\}} = c_{\{3\}} = 1$. Theo @eq:gsip-multilinear, cả hai độ ổn định đều bằng $\rho^2 + \rho$.
:::

::: answer chk:gsip-hypercontractive

1. Bước 1 dùng $q > 1$ để có một số hữu hạn $q' = q/(q - 1)$, một hàm liên tục $g = \operatorname{sgn}(h) \lvert h \rvert^{q - 1}$, và $s = 1/(q - 1) > 0$. Bước này dùng $p > 1$ để có $r = p - 1 > 0$. Phần 2 của @thm:hypc-main cần $r, s > 0$.
2. Ở đây $U_\rho h_1 = \rho z$. Vậy $\lVert U_\rho h_1 \rVert_4 = \rho \, \mathbb{E}[Z^4]^{1/4} = 3^{-1/2} \, 3^{1/4} = 3^{-1/4} = 0.760$, và $\lVert h_1 \rVert_2 = 1$.
3. Bước 2 chỉ áp dụng Bước 1 cho các hàm liên tục bị chặn $f_k$. Đối với $U_\rho f$, bước này chỉ dùng hai điều: $U_\rho f$ đo được, và $U_\rho f$ là giới hạn hầu khắp nơi của một dãy con của $U_\rho f_k$. Bổ đề Fatou không cần gì hơn.
:::

::: answer chk:gsip-sums

1. Ta có $\beta = \frac{27}{125} + \frac{64}{125} = \frac{91}{125} = 0.728$, và $1.99 \cdot 0.728^{1/4} = 1.84$. Một cận lớn hơn $1$ cho một hiệu của các xác suất không cho ta biết gì.
2. Các số hạng bậc $1$ và bậc $2$ chỉ triệt tiêu khi $\mathbb{E}[X_t] = \mathbb{E}[Y_t]$ và $\mathbb{E}[X_t^2] = \mathbb{E}[Y_t^2]$. Nếu không, số hạng $a_t \mathbb{E}[\psi'(A_t)] (\mathbb{E} X_t - \mathbb{E} Y_t)$ và số hạng tương tự bậc $2$ vẫn còn lại. Chúng có cỡ $\lvert a_t \rvert$ và $a_t^2$, chứ không phải $\lvert a_t \rvert^3$.
3. Giá trị đó đạt tại $\eta = (3b/a)^{1/4}$ với $a = 1/\sqrt{2 \pi}$ và $b = 60 K \beta$. Với $K = 0.43263$ và $\beta = 10^{-4}$, số này bằng $(180 K \beta \sqrt{2 \pi})^{1/4} = 0.374$.
:::

::: answer chk:gsip-invariance

1. Ở đây $k = 1$, mỗi $\operatorname{Inf}_t[F] = \frac{1}{4}$ và $\sum_t \operatorname{Inf}_t[F]^2 = \frac{1}{4}$. Với $M = 24$, vế phải bằng $2 \cdot 9 \cdot \frac{1}{4} = 4.5$. Hiệu thật sự là $3 - 2.5 = 0.5$, vì $\mathbb{E}[(x_1 + \dots + x_4)^4] = 4 + 3 \cdot 4 \cdot 3 = 40$.
2. Các số hạng bậc $2$ không còn triệt tiêu: số hạng $\mathbb{E}[\psi''(a) b^2] (\mathbb{E}[X_t^2] - \mathbb{E}[Y_t^2])/2$ vẫn còn lại. Ngoài ra, phần 1 của @lem:gsip-bonami không còn đúng, nên các độ ảnh hưởng của $F(X)$ thay đổi.
3. Đa thức $x_t B(x)$ là phần của $F$ gồm các tập chứa $t$. Các số hạng của nó là $c_S x^S$ với $\lvert S \rvert \le k$, và thừa số $x_t$ được tính vào bậc. Bước này cần mômen bậc bốn của $b X_t$, tức là của giá trị của đa thức này, chứ không phải của $b$.
:::

::: answer chk:gsip-tests

1. Ta có $\psi_\eta(s) = s + \eta \, \mathbb{E}[Z] = s$, nên $\psi_\eta''' = 0$, với hằng số Lipschitz bằng $0$. Ở đây cận tổng quát $c_4 L/\eta^3$ còn xa giá trị này.
2. Ta có $r(\frac{1}{2}) = 1 - \frac{35}{16} + \frac{84}{32} - \frac{70}{64} + \frac{20}{128} = \frac{128 - 280 + 336 - 140 + 20}{128} = \frac{1}{2}$.
3. Ở đây $\sum_i a_i^4 = 1/n$, và $2.88 \, n^{-1/5} < 0.1$ đúng khi $n > 28.8^5$, tức là khi $n \ge 19\,813\,557$. Với hằng số tốt hơn $2.8702$ của chứng minh, chỉ cần $n > 1.948 \cdot 10^7$.
:::

::: answer chk:gsip-bounded

1. Ta có $\zeta_\eta''(a) = 2 \Phi((a - b)/\eta) + 2 \Phi(0)$, một số gần $2 \Phi(0) = 1$. Đó là trung bình của hai giá trị $0$ và $2$ của $\zeta''$ gần $a$.
2. Với $\lvert \rho \rvert \le 1$, các số $(1 + \rho a b)/4$ của @def:nstb-correlated là các xác suất, nên $T_\rho f(x)$ là một trung bình của các giá trị của $f$. Với $\rho = \frac{3}{2}$, không có cặp nào như vậy, và $T_\rho x_1 = \frac{3}{2} x_1$ ra khỏi $[-1, 1]$.
3. Ta có $\ln(10^{12})/\ln 81 = 27.631/4.394 = 6.29$, nên $k = 6$ và $3^6 = 729$. Số này nhỏ hơn $\varepsilon^{-1/4} = 1000$, như Bước 5 đã nói.
:::

## Bài tập

::: solution exr:gsip-exp-noise
Theo @prop:mgf-normal, $U_\rho f(z) = e^{\rho a z} \, \mathbb{E}[e^{a s W}] = e^{\rho a z + (1 - \rho^2) a^2/2}$. Theo @eq:gsip-generating với $t = a$, ta có $e^{a z} = e^{a^2/2} \sum_j a^j H_j(z)/j! = e^{a^2/2} \sum_j a^j h_j(z)/\sqrt{j!}$. Tổng bình phương của các hệ số là số hữu hạn $e^{a^2} e^{a^2}$, nên chuỗi hội tụ trong $L^2(\gamma_1)$. Chuỗi hội tụ tới $e^{a z}$ tại mỗi điểm, nên $e^{a z}$ cũng là giới hạn của nó trong $L^2(\gamma_1)$, và chuỗi này là khai triển Hermite. Theo @prop:gsip-eigen, $U_\rho f = e^{a^2/2} \sum_j (\rho a)^j H_j/j!$, và @eq:gsip-generating với $t = \rho a$ cho $e^{a^2/2} e^{\rho a z - \rho^2 a^2/2}$, cũng là hàm đó.
:::

::: solution exr:gsip-halfspace-stab
Cho $(G, G')$ là một cặp tương quan với hệ số $\rho$, và đặt $V = \langle a, G \rangle$ và $V' = \langle a, G' \rangle$. Cặp $(V, V')$ là ảnh tuyến tính của vectơ Gauss $(G, G')$, nên nó là vectơ Gauss theo @prop:lind-gaussian-linear, với trung bình $0$. Các phương sai của nó bằng $\sum_i a_i^2 = 1$, và hiệp phương sai của nó bằng $\sum_{i, j} a_i a_j \mathbb{E}[G_i G'_j] = \rho \sum_i a_i^2 = \rho$. Vậy $(V, V')$ có phân phối chuẩn hai chiều tiêu chuẩn với hệ số tương quan $\rho$. Khi đó, theo @lem:nstb-sheppard, $\operatorname{Stab}_\rho[f] = \Pr[V \le 0, \ V' \le 0] = \frac{1}{4} + \frac{1}{2 \pi} \arcsin \rho$. Với $\rho = 0$, số này bằng $(\frac{1}{2})^2$, đúng như phải thế.
:::

::: solution exr:gsip-h2h3
Tích $h_2 h_3 = (z^2 - 1)(z^3 - 3z)/\sqrt{12}$ là hàm lẻ và có các mômen hữu hạn, nên trung bình của nó bằng $0$. Tiếp theo, $\mathbb{E}[h_2^2] = \frac{1}{2} \mathbb{E}[Z^4 - 2 Z^2 + 1] = \frac{1}{2}(3 - 2 + 1) = 1$ và $\mathbb{E}[h_3^2] = \frac{1}{6} \mathbb{E}[Z^6 - 6 Z^4 + 9 Z^2] = \frac{1}{6}(15 - 18 + 9) = 1$.
:::

::: solution exr:gsip-cube-power
Từ $H_3 = z^3 - 3z$, ta có $z^3 = H_3 + 3 H_1 = \sqrt{6} \, h_3 + 3 h_1$. Từ $H_4 = z^4 - 6 z^2 + 3$ và $z^2 = H_2 + 1$, ta có $z^4 = H_4 + 6 H_2 + 3 = 2 \sqrt{6} \, h_4 + 6 \sqrt{2} \, h_2 + 3 h_0$. Để kiểm tra, $24 + 72 + 9 = 105 = \mathbb{E}[Z^8]$. Theo @prop:gsip-eigen, $U_\rho (z^3) = \rho^3 (z^3 - 3z) + 3 \rho z$. Tính trực tiếp, $\mathbb{E}[(\rho z + s W)^3] = \rho^3 z^3 + 3 \rho z s^2$, và đây là cùng một kết quả.
:::

::: solution exr:gsip-derivative
Đạo hàm của số hạng có chỉ số $m$ trong @eq:gsip-hermite-formula bằng $\frac{j!}{m! \, (j - 2m - 1)!} (-\frac{1}{2})^m z^{j - 1 - 2m}$ khi $j - 2m \ge 1$, và bằng $0$ khi $j = 2m$. Đây là $j$ lần số hạng có chỉ số $m$ của $H_{j-1}$, và $H_{j-1}$ có đúng các chỉ số $m \le (j - 1)/2$. Vậy $H_j' = j H_{j-1}$, và $h_j' = j H_{j-1}/\sqrt{j!} = \sqrt{j} \, h_{j-1}$. Với $j = 3$, ta có $h_3' = (3 z^2 - 3)/\sqrt{6} = \sqrt{3} \, (z^2 - 1)/\sqrt{2} = \sqrt{3} \, h_2$.
:::

::: solution exr:gsip-step-coefficients
Trước hết, $\hat{f}(0) = \Pr[Z \le \theta] = \Phi(\theta)$. Với $j \ge 1$, @eq:gsip-rodrigues cho $H_j \Phi' = -(H_{j-1} \Phi')'$. Một đa thức nhân với $\Phi'$ dần tới $0$ tại $-\infty$, nên
$$ \hat{f}(j) = \frac{1}{\sqrt{j!}} \int_{-\infty}^\theta H_j \Phi' \, dz = - \frac{H_{j-1}(\theta) \, \Phi'(\theta)}{\sqrt{j!}} = - \frac{\Phi'(\theta) \, h_{j-1}(\theta)}{\sqrt{j}} . $$
Với $j = 1$, đây là $\mathbb{E}[Z \mathbf{1}\{Z \le \theta\}] = -\Phi'(\theta)$, và một phép tính tích phân trực tiếp xác nhận điều này.
:::

::: solution exr:gsip-majority-weights
Hầu khắp nơi, $\operatorname{sgn} = 1 - 2 \cdot \mathbf{1}\{z \le 0\}$. Vậy $\widehat{\operatorname{sgn}}(0) = 1 - 2 \Phi(0) = 0$ và $\widehat{\operatorname{sgn}}(j) = 2 \Phi'(0) h_{j-1}(0)/\sqrt{j} = 2 \Phi'(0) H_{j-1}(0)/\sqrt{j!}$ với $j \ge 1$. Với $j$ chẵn, $H_{j-1}$ là hàm lẻ và hệ số bằng $0$. Với $j = 2m + 1$, số hạng $j - 1 - 2m = 0$ của @eq:gsip-hermite-formula cho $H_{2m}(0) = (-1)^m (2m)!/(m! \, 2^m) = (-1)^m (2m - 1)!!$. Với $4 \Phi'(0)^2 = 2/\pi$ và $(2m)! = 2^m m! \, (2m - 1)!!$,
$$ \widehat{\operatorname{sgn}}(2m + 1)^2 = \frac{2}{\pi} \, \frac{((2m - 1)!!)^2}{(2m + 1)!} = \frac{2}{\pi} \, \frac{(2m - 1)!!}{(2m + 1) \, 2^m m!} . $$
Cùng phép tính đó biến $c_{2m+1} = \frac{2}{\pi} \binom{2m}{m}/((2m + 1) 4^m)$ của @eq:nstb-arcsin thành $\frac{2}{\pi} (2m - 1)!!/((2m + 1) 2^m m!)$. Vậy các bình phương này chính là các số $c_j$. Theo phần 3 của @prop:gsip-eigen, $\operatorname{Stab}_\rho[\operatorname{sgn}] = \sum_j \rho^j c_j$, và theo @eq:nstb-arcsin tổng này bằng $\frac{2}{\pi} \arcsin \rho$ với $\lvert \rho \rvert < 1$. Với $\rho = \pm 1$, cả hai vế đều bằng $\pm 1$ theo đẳng thức Parseval, vì chỉ có các $j$ lẻ xuất hiện.
:::

::: solution exr:gsip-completeness
Mọi đa thức đều thuộc $L^2(\mu)$, vì $v^{2m} \le C_m e^{c \lvert v \rvert}$. Đặt $\varphi(t) = \int f(v) e^{i t v} \, d\mu(v)$.

1. Cho $\lvert t \rvert < c/2$. Các tổng riêng của $e^{i t v} = \sum_m (i t v)^m/m!$ bị chặn bởi $e^{c \lvert v \rvert/2}$, và theo bất đẳng thức Cauchy-Schwarz, $\int \lvert f \rvert e^{c \lvert v \rvert/2} \, d\mu \le \lVert f \rVert_2 \, (\int e^{c \lvert v \rvert} \, d\mu)^{1/2}$. Theo định lý hội tụ bị trội, $\varphi(t) = \sum_m \frac{(i t)^m}{m!} \int f v^m \, d\mu = 0$.
2. Cho $t_0 \in \mathbb{R}$. Cùng hàm trội đó, với thừa số $e^{i t_0 v}$ có môđun $1$, cho $\varphi(t_0 + u) = \sum_m b_m u^m$ với $\lvert u \rvert < c/2$, trong đó $b_m = \frac{i^m}{m!} \int f v^m e^{i t_0 v} \, d\mu$. Nếu $\varphi = 0$ gần $t_0$, thì chuỗi lũy thừa này triệt tiêu gần $u = 0$, nên mọi $b_m = 0$ và $\varphi = 0$ trên $(t_0 - c/2, t_0 + c/2)$.
3. Cho $T$ là cận trên đúng của các số $T'$ sao cho $\varphi = 0$ trên $(-T', T')$. Theo bước 1, $T \ge c/2$. Nếu $T < \infty$, thì bước 2 tại $t_0 = \pm (T - c/8)$ cho $\varphi = 0$ trên $(-T - 3c/8, T + 3c/8)$, mâu thuẫn với cách chọn $T$. Vậy $\varphi = 0$ trên $\mathbb{R}$.
4. Bây giờ kết thúc như trong chứng minh của @thm:gsip-hermite-basis. Các độ đo hữu hạn $A \mapsto \int_A f^\pm \, d\mu$ có cùng khối lượng và cùng hàm đặc trưng, nên chúng bằng nhau theo @prop:chf-vector-uniqueness, và $f^+ = f^- = 0$ hầu khắp nơi.

Phân phối chuẩn tắc có $\mathbb{E}[e^{c \lvert Z \rvert}] < \infty$ với mọi $c$, nên kết quả này cho lại tính đầy đủ trong @thm:gsip-hermite-basis với $n = 1$.
:::

::: solution exr:gsip-lean-h2
Trên giấy: $\mathbb{E}[Z^2] = 1$ và $\mathbb{E}[1] = 1$, nên theo tính tuyến tính $\mathbb{E}[(Z^2 - 1)/\sqrt{2}] = 0$. Trong Lean, mômen bậc hai `hsq` suy ra từ `variance_id_gaussianReal`, vì trung bình bằng $0$. Mathlib gán cho tích phân giá trị $0$ nếu hàm không khả tích. Vì thế `hsq` cũng cho thấy $x^2$ khả tích. Sau đó tách tích phân theo tính tuyến tính. Lean cùng Mathlib chấp nhận chứng minh này.

```lean
theorem hermite_two_orth_zero :
    ∫ x, (x ^ 2 - 1) / Real.sqrt 2 ∂(gaussianReal 0 1) = 0 := by
  have hsq : ∫ x, x ^ 2 ∂(gaussianReal 0 1) = 1 := by
    have hv := variance_id_gaussianReal (μ := 0) (v := 1)
    rw [variance_eq_integral measurable_id.aemeasurable] at hv
    simpa [integral_id_gaussianReal] using hv
  have hint : Integrable (fun x : ℝ => x ^ 2) (gaussianReal 0 1) := by
    by_contra h
    rw [integral_undef h] at hsq
    exact zero_ne_one hsq
  rw [integral_div, integral_sub hint (integrable_const 1), hsq]
  simp
```
:::

::: solution exr:gsip-sharp
Theo @prop:mgf-normal, $\lVert f \rVert_p^p = \mathbb{E}[e^{p a Z}] = e^{p^2 a^2/2}$, nên $\lVert f \rVert_p = e^{p a^2/2}$. Theo @exr:gsip-exp-noise, $U_\rho f = e^{(1 - \rho^2) a^2/2} \, e^{\rho a z}$, nên $\lVert U_\rho f \rVert_q = e^{(1 - \rho^2) a^2/2} \, e^{q \rho^2 a^2/2}$. Lôgarit của thương $\lVert U_\rho f \rVert_q/\lVert f \rVert_p$ bằng $\frac{a^2}{2} \big( (q - 1) \rho^2 - (p - 1) \big)$. Với $a \ne 0$, số này dương khi và chỉ khi $\rho^2 > (p - 1)/(q - 1)$.
:::

::: solution exr:gsip-sum-influences
Mỗi $\operatorname{Inf}_t[F] = \frac{1}{n}$, nên $\sum_t \operatorname{Inf}_t[F]^2 = \frac{1}{n}$, và vế phải bằng $\frac{M}{12} \cdot 9 \cdot \frac{1}{n} = \frac{3M}{4n}$. Với $\psi(s) = s^4$, giá trị $M = 24$ cho $\frac{18}{n}$. Trên hình lập phương, $\mathbb{E}[(x_1 + \dots + x_n)^4] = n + 3n(n - 1)$, nên $\mathbb{E}[F(x)^4] = 3 - \frac{2}{n}$. Ở phía Gauss, $F(G)$ có phân phối chuẩn tắc, với mômen bậc bốn bằng $3$. Hiệu thật sự $\frac{2}{n}$ bằng $\frac{1}{9}$ của cận.
:::

::: solution exr:gsip-fourth-nine
Cho $Z = \pm 3$, mỗi giá trị với xác suất $\frac{1}{18}$, và $Z = 0$ với xác suất $\frac{8}{9}$. Do tính đối xứng, các mômen bậc lẻ bằng $0$, $\mathbb{E}[Z^2] = 2 \cdot \frac{9}{18} = 1$ và $\mathbb{E}[Z^4] = 2 \cdot \frac{81}{18} = 9$. Với $Z$ có phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$, các mômen bậc lẻ bằng $0$ do tính đối xứng, $\mathbb{E}[Z^2] = \frac{1}{2\sqrt{3}} \cdot \frac{2 (\sqrt{3})^3}{3} = 1$ và $\mathbb{E}[Z^4] = \frac{1}{2\sqrt{3}} \cdot \frac{2 (\sqrt{3})^5}{5} = \frac{9}{5}$.
:::

::: solution exr:gsip-cyclic-moments
Đặt $w_e = x_i x_{i+1}$ với cạnh $e = \{i, i + 1\}$. Khi đó $n^2 f^4$ là tổng của $w_{e_1} w_{e_2} w_{e_3} w_{e_4}$ theo các bộ bốn cạnh có thứ tự. Tích này bằng $\prod_v x_v^{d_v}$, trong đó $d_v$ là số cạnh của bộ bốn tại $v$. Nếu có một $d_v$ lẻ, thì trung bình của tích bằng $0$, đối với các dấu và đối với các biến Gauss. Nếu mọi $d_v$ đều chẵn, thì các cạnh xuất hiện một số lẻ lần tạo thành một tập mà mỗi đỉnh có bậc chẵn. Trong một chu trình, tập khác rỗng duy nhất như vậy là cả chu trình, với $n \ge 5 > 4$ cạnh. Vậy mỗi cạnh xuất hiện một số chẵn lần.

Các bộ bốn còn lại gồm $n$ bộ có một cạnh lặp bốn lần và $\binom{n}{2} \cdot 6 = 3n(n - 1)$ bộ có hai cạnh, mỗi cạnh lặp hai lần. Đối với các dấu, mỗi bộ có trung bình $1$, nên $\mathbb{E}[f(x)^4] = (3n^2 - 2n)/n^2 = 3 - 2/n$. Đối với các biến Gauss, một cạnh lặp bốn lần cho $\mathbb{E}[g_u^4] \, \mathbb{E}[g_v^4] = 9$. Hai cạnh kề nhau cho $\mathbb{E}[g_v^4] = 3$ tại đỉnh chung, và có $6n$ bộ bốn như vậy. Các bộ còn lại, gồm $3n(n - 1) - 6n$ bộ, cho $1$. Tổng bằng $9n + 18n + 3n(n - 1) - 6n = 3n^2 + 18n$, nên $\mathbb{E}[f(g)^4] = 3 + 18/n$.

Với $n = 4$, ta phải đếm thêm $24$ thứ tự của bốn cạnh phân biệt, mỗi thứ tự có trung bình $1$ ở cả hai phía. Khi đó $\mathbb{E}[f(x)^4] = 64/16 = 4$ và $\mathbb{E}[f(g)^4] = 144/16 = 9$. Để kiểm tra, với $n = 4$ ta có $f = (x_1 + x_3)(x_2 + x_4)/2$.
:::

::: solution exr:gsip-two-bits
Ở đây $k = 2$, $\operatorname{Inf}_1[F] = \operatorname{Inf}_2[F] = 1$, và vế phải với $M = 24$ bằng $2 \cdot 81 \cdot 2 = 324$. Hiệu thật sự là $\mathbb{E}[G_1^4] \mathbb{E}[G_2^4] - 1 = 8$. Cận đó đúng, nhưng nó lớn hơn $8$ rất nhiều. Tiếp theo, $\lvert x_1 x_2 \rvert = 1$, nên $\Pr[\lvert F(x) \rvert \le \frac{1}{2}] = 0$. Nếu $\lvert G_1 \rvert \le \frac{1}{2}$ và $\lvert G_2 \rvert \le 1$, thì $\lvert G_1 G_2 \rvert \le \frac{1}{2}$. Vậy xác suất ở phía Gauss ít nhất bằng $0.3829 \cdot 0.6827 = 0.261$. Tổng $\sum_t \operatorname{Inf}_t[F]^2 = 2$ vẫn lớn, và việc thêm các biến không dùng đến không làm thay đổi tổng đó.
:::

::: solution exr:gsip-third-moment
Dùng các hàng $Z^{(t)}$ và cách tách $F = A + x_t B$ trong chứng minh của @thm:gsip-invariance. Mỗi hàng có các tọa độ độc lập với trung bình $0$, phương sai $1$ và hữu hạn giá trị, mỗi giá trị có xác suất ít nhất $\lambda$. Vậy phần 1 của @prop:hypc-biased cho $\mathbb{E}[(b X_t)^4] \le (9/\lambda)^k \operatorname{Inf}_t[F]^2$, và điều tương tự cho $b Y_t$. Mọi biến đều bị chặn, nên mọi trung bình đều hữu hạn. Áp dụng @eq:gsip-taylor3 với $w = a$ và $d = b X_t$, và làm tương tự cho $Y_t$. Các số hạng bậc $0$, $1$ và $2$ triệt tiêu nhau, vì $X_t$ và $Y_t$ có cùng trung bình và cùng phương sai. Theo bất đẳng thức Hölder, $\mathbb{E} \lvert b X_t \rvert^3 \le \mathbb{E}[(b X_t)^4]^{3/4}$. Vậy mỗi bước tốn không quá $\frac{M}{6} \cdot 2 \, (9/\lambda)^{3k/4} \operatorname{Inf}_t[F]^{3/2}$, và tổng theo $t$ cho điều cần chứng minh. Nếu mọi độ ảnh hưởng đều không quá $\tau$, thì tổng không vượt quá $\sqrt{\tau} \, k \operatorname{Var}$, tức là có cỡ $\sqrt{\tau}$ chứ không phải $\tau$.
:::

::: solution exr:gsip-two-polynomials
Dùng các hàng $Z^{(t)}$, và viết $F_i = A_i + x_t B_i$, $a_i = A_i(V)$ và $b_i = B_i(V)$ như trong chứng minh của @thm:gsip-invariance. Đặt $w = (a_1, a_2)$ và $d = X_t (b_1, b_2)$. Hàm $\phi(u) = \Psi(w + u d)$ có $\phi'''' = \sum_{\lvert \beta \rvert = 4} \frac{4!}{\beta!} \partial^\beta \Psi \, d^\beta$, nên $\lvert \phi'''' \rvert \le M (\lvert d_1 \rvert + \lvert d_2 \rvert)^4$. Công thức Taylor cho $\phi$ trên $[0, 1]$ chặn phần dư bởi $\frac{M}{24} (\lvert d_1 \rvert + \lvert d_2 \rvert)^4$. Các số hạng bậc $j \le 3$ là tổng của các số hạng $\partial^\beta \Psi(w) \, b^\beta X_t^j/\beta!$, và trung bình của chúng tách thành tích rồi triệt tiêu như trong định lý. Các trung bình này hữu hạn vì $\lvert \partial^\beta \Psi(w) \rvert \le C (1 + \lvert w \rvert^{4 - \lvert \beta \rvert})$. Theo tính lồi, $(u + v)^4 \le 8 (u^4 + v^4)$, và theo @lem:gsip-bonami,
$$ \mathbb{E}\big[ (\lvert b_1 X_t \rvert + \lvert b_2 X_t \rvert)^4 \big] \le 8 \cdot 9^k \big( \operatorname{Inf}_t[F_1]^2 + \operatorname{Inf}_t[F_2]^2 \big) . $$
Điều tương tự đúng cho $Y_t$. Mỗi bước tốn không quá $\frac{M}{24} \cdot 16 \cdot 9^k (\operatorname{Inf}_t[F_1]^2 + \operatorname{Inf}_t[F_2]^2)$. Lấy tổng theo $t$.
:::

::: solution exr:gsip-mean-abs
Ở đây $\psi(s) = \lvert s \rvert$ có $L = 1$, $k = 1$ và $\delta = 9 \cdot n \cdot n^{-2} = 9/n$. Biến $F(G)$ có phân phối chuẩn tắc, với $\mathbb{E} \lvert F(G) \rvert = \sqrt{2/\pi}$. Phần 1 cho $\lvert \mathbb{E} \lvert F(x) \rvert - \sqrt{2/\pi} \rvert \le 1.49 \, (9/n)^{1/4}$, và số này bằng $0.816$ khi $n = 100$. Theo công thức đã cho, $\mathbb{E} \lvert F(x) \rvert = 100 \binom{99}{49} 2^{-99}/10 = 0.795892$, so với $\sqrt{2/\pi} = 0.797885$. Hiệu thật sự là $0.00199$, nhỏ hơn cận khoảng $400$ lần.
:::

::: solution exr:gsip-cyclic-cdf
Chương trình `CDFGap` trong examples/D9/invariance thực hiện việc này. Trên hình lập phương, hàm phân phối là một hàm bậc thang với các bước nhảy $\binom{n}{m}/2^{n-1}$ tại các giá trị $(n - 2m)/\sqrt{n}$, với $m$ chẵn. Ở phía Gauss, chương trình nghịch đảo hàm đặc trưng $\prod_j (1 - 2 i \lambda_j t)^{-1/2}$, với các trị riêng $\lambda_j = \cos(2 \pi j/n)/\sqrt{n}$, bằng công thức Gil-Pelaez. Cận trên đúng đạt tại một nguyên tử, từ bên trái hoặc từ bên phải. Một vài giá trị:

| $n$ | $5$ | $10$ | $20$ | $50$ | $100$ |
| --- | --- | --- | --- | --- | --- |
| khoảng cách | $0.4239$ | $0.2736$ | $0.1762$ | $0.1163$ | $0.0796$ |

Với $5 \le n \le 100$, tích của khoảng cách này với $\sqrt{n}$ nằm giữa $0.75$ và $0.95$. Tại một bước nhảy có độ lớn $J$, một hàm liên tục chênh ít nhất $J/2$ so với giá trị ở một trong hai phía. Vậy khoảng cách ít nhất bằng một nửa khối lượng $\binom{n}{m}/2^{n-1}$ của nguyên tử lớn nhất. Gần giữa, khối lượng này xấp xỉ $2 \sqrt{2/(\pi n)}$, nên một nửa của nó xấp xỉ $\sqrt{2/(\pi n)} = 2 \Phi'(0)/\sqrt{n}$. Với $n = 100$, một nửa khối lượng của nguyên tử tại $0$ bằng $\binom{100}{50} 2^{-100} = 0.0796$, trùng với khoảng cách trên đến bốn chữ số.
:::

::: solution exr:gsip-cdf-degree
Theo phần 1 của @lem:gsip-bonami, $\operatorname{Var}(F(G)) = \operatorname{Var}(F(X)) = 1$. Vậy có một $c_S$ với $S \ne \emptyset$ khác $0$, và $\delta > 0$. Cho $\eta > 0$ và $\psi(s) = r((s - u)/\eta)$ với hàm bậc thang trơn $r$ của @cor:gsip-lipschitz, khi đó $\psi'''$ Lipschitz với $M = 840/\eta^4$. Theo @thm:gsip-invariance,
$$ \begin{aligned} \Pr[F(X) \le u] &\le \mathbb{E}[\psi(F(X))] \le \mathbb{E}[\psi(F(G))] + \frac{70 \, \delta}{\eta^4} \\ &\le \Pr[F(G) \le u + \eta] + \frac{70 \, \delta}{\eta^4} . \end{aligned} $$
Đặt $m = u + \eta/2$ và $s = \lVert F(G) - m \rVert_2 = (1 + (\mathbb{E}[F(G)] - m)^2)^{1/2} \ge 1$. Đa thức $p = (F - m)/s$ có bậc không quá $k$ và $\mathbb{E}[p(G)^2] = 1$. Theo @eq:gsip-carbery-wright,
$$ \Pr[u < F(G) \le u + \eta] \le \Pr\big[ \lvert p(G) \rvert \le \eta/(2s) \big] \le C k \, (\eta/2)^{1/k} \le C k \, \eta^{1/k} . $$
Theo cách tương tự, hàm bậc thang trơn $r((s - u + \eta)/\eta)$ cho $\Pr[F(X) \le u] \ge \Pr[F(G) \le u] - C k \, \eta^{1/k} - 70 \delta/\eta^4$. Với $\eta = \delta^{k/(4k + 1)}$, cả $\eta^{1/k}$ và $\delta/\eta^4$ đều bằng $\delta^{1/(4k + 1)}$.
:::

::: solution exr:gsip-carbery-wright-two
Đặt $E = \{ z : \lvert p(z) \rvert \le \varepsilon \}$, và viết $\kappa = 1 + 2 \cdot 3^{1/4} = 3.6321$.

1. Nếu $p$ là hằng số, thì $E$ là tập rỗng hoặc là $\mathbb{R}$. Nếu $a = 0 \ne b$, thì $E$ là một đoạn đóng. Nếu $a > 0$, thì $\{ p \le \varepsilon \}$ là một đoạn đóng hoặc tập rỗng, vì $p$ lồi, còn $\{ p \ge -\varepsilon \}$ là $\mathbb{R}$ hoặc hợp của nhiều nhất hai tia đóng. Giao của chúng có nhiều nhất hai thành phần liên thông. Với $a < 0$, dùng $-p$.
2. Cho $z_0, z_1, z_2 = c_0 - L/2, c_0, c_0 + L/2$ với $L > 0$, và cho $\ell_i$ là các đa thức Lagrange bậc $2$ với $\ell_i(z_j) = 1$ khi $i = j$ và $\ell_i(z_j) = 0$ trong các trường hợp khác. Khi đó $p = \sum_i p(z_i) \ell_i$. Với $u = \lvert z - c_0 \rvert$, các hàm $\lvert \ell_0 \rvert$ và $\lvert \ell_2 \rvert$ không vượt quá $u (u + L/2)/(L^2/2)$, và $\lvert \ell_1 \rvert \le (u + L/2)^2/(L^2/4)$. Tổng của chúng không vượt quá $8 (u + L/2)^2/L^2 = 2 (1 + 2u/L)^2$.
3. Cho $J$ là một thành phần có độ dài $L \le 1$ và tâm $c_0$. Với $L = 0$, xác suất của nó bằng $0$. Theo bước 2 và $1 + 2u/L \le (1 + 2u)/L$, ta có $1 = \mathbb{E}[p(Z)^2] \le 4 \varepsilon^2 L^{-4} \, \mathbb{E}[(1 + 2 \lvert Z - c_0 \rvert)^4]$. Bất đẳng thức Minkowski (@thm:lsp-minkowski) và $\mathbb{E}[Z^4] = 3$ chặn chuẩn $L^4$ bởi $\kappa + 2 \lvert c_0 \rvert$. Vậy $L \le \sqrt{2 \varepsilon} \, (\kappa + 2 \lvert c_0 \rvert)$. Trên $J$, ta có $\lvert z \rvert \ge \lvert c_0 \rvert - \frac{1}{2}$. Vậy $\Pr[Z \in J] \le \sqrt{2 \varepsilon} \, g(\lvert c_0 \rvert)$, với $g(c) = (\kappa + 2c) \, \Phi'(\max(c - \frac{1}{2}, 0))$. Hàm $g$ tăng khi $c \le \frac{1}{2}$. Với $c > \frac{1}{2}$, điều kiện $g'(c) = 0$ có nghĩa là $(\kappa + 2c)(c - \frac{1}{2}) = 2$, nên $c \approx 0.872$. Giá trị lớn nhất của $g$ xấp xỉ $2.0014$, và $\sqrt{2} \cdot 2.0014 = 2.8304$.
4. Cho $J$ là một thành phần có độ dài lớn hơn $1$, cách $0$ một khoảng $d$. Nó chứa một khoảng có độ dài $1$ với tâm $c_0$ thỏa mãn $\lvert c_0 \rvert \le d + \frac{1}{2}$. Bước 3 với $L = 1$ cho $1 \le 2 \varepsilon (\kappa + 1 + 2d)^2$. Ngoài ra, $\Pr[Z \in J] \le \Pr[\lvert Z \rvert \ge d] = 2 - 2 \Phi(d)$. Vậy $\Pr[Z \in J] \le \sqrt{2 \varepsilon} \, (\kappa + 1 + 2d) (2 - 2 \Phi(d))$. Thừa số $(\kappa + 1 + 2d) (2 - 2 \Phi(d))$ giảm khi $d \ge 0$. Thật vậy, $1 - \Phi(d) = \int_0^\infty \Phi'(d + v) \, dv \le \sqrt{\pi/2} \, \Phi'(d)$, vì $\Phi'(d + v) \le \Phi'(d) \, e^{-v^2/2}$. Vậy đạo hàm $4 (1 - \Phi(d)) - 2 (\kappa + 1 + 2d) \Phi'(d)$ của thừa số đó không vượt quá $(5.02 - 9.26) \, \Phi'(d) < 0$. Giá trị lớn nhất của thừa số là $\kappa + 1 = 4.6321$, đạt tại $d = 0$, và $\sqrt{2} \cdot 4.6321 = 6.5508$.

Có nhiều nhất hai thành phần, nên $\Pr[\lvert p(Z) \rvert \le \varepsilon] \le 2 \cdot 6.56 \sqrt{\varepsilon} \le 14 \sqrt{\varepsilon}$.
:::
